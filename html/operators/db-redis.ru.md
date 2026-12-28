# Работа с Redis

Работа с Redis — библиотеки Apache APR-util и hiredis.

[Все группы операторов](../operators.ru.md)

**Adapter** — метод LMX, который передаёт аргументы функции внешней библиотеки. Таблицы используют имена её параметров. [Имена полей LMX, вызов и результат adapter](../operators.ru.md#adapter-use).

Группа: `db.redis`.

| Библиотека | Справка | Adapters | Что делает |
| --- | --- | --- | --- |
| hiredis | [Справка](../../docs/core_catalog/bindings/databases_hiredis.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/db.lm2#L16689) | Форматирование Redis/RESP, пошаговый разбор и операции соединения. |
| Apache APR-util | [Справка](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/db.lm2#L16210) | Дополнительные службы APR: кодирование, контейнеры, XML и доступ к данным. |

## Содержание

- [Соединения и параметры](#purpose-connection)
- [Команды и аргументы](#purpose-commands)
- [Ответы и разбор протокола](#purpose-replies)
- [Асинхронные события и callback](#purpose-async)
- [Строки и буферы](#purpose-strings)
- [Служебные операции](#purpose-resources)

<a id="purpose-connection"></a>
## Соединения и параметры

Синхронный контекст выполняет команды с ожиданием ответа. Асинхронный контекст подключают к циклу событий; callbacks сообщают о подключении, отключении и ответах.

### Асинхронное подключение

| Аргументы | Назначение и использование |
| --- | --- |
| `ac`, `c` | Объект выбранного API: синхронный/асинхронный клиент, RESP-reader, клиент/сервер APR Redis или итератор. Он хранит состояние между вызовами. |
| `ip`, `port`, `source_addr`, `path` | Адрес сервера, локальный адрес или путь Unix-сокета. fd/sockfd передают уже открытый сокет; addrlen задаёт размер структуры адреса. |
| `tv`, `timeout`, `usec`, `options`, `revents` | Настройки соединения и ожидания. tv/timeout используют предусмотренную API структуру времени, interval_ms — миллисекунды, usec — микросекунды; маски событий выбирают чтение/запись. |
| `privdata`, `fn`, `userdata` | Callback, его пользовательские данные и цикл событий. Асинхронный клиент вызывает обработчик после события или получения ответа. |

- [`db.redis\redisAsyncConnect`](../../docs/core_catalog/bindings/db.lm2#L17241)

  **Фрагмент исходного примера:**

  ```c
  }

  int main (int argc, char **argv) {
      signal(SIGPIPE, SIG_IGN);

      redisAsyncContext *c = redisAsyncConnect("127.0.0.1", 6379);
      if (c->err) {
          /* Let *c leak for now... */
          printf("Error: %s\n", c->errstr);
          return 1;
      }

      redisPollAttach(c);
  ```

  Пример обращается к Redis на 127.0.0.1:6379. Последний аргумент задаёт значение команды SET. Лицензия примера — BSD-3-Clause.

  **Форма вызова [`redisAsyncConnect`](../../docs/core_catalog/bindings/db.lm2#L17241):**

  ```lm2
  db.redis\hiredis\redisAsyncConnect(input_ip input_port)
  ```

  **Реализация C:** [async.c:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.c&lang=ru#line-201)

  Источник: [async.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.h&lang=ru#line-120) · [LMX adapter: db.lm2:17234](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17234) · [example-poll.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fhiredis%2Fexamples%2Fexample-poll.c&lang=ru#line-45)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_0c4e7861afb94ae4).

  <a id="reading-method-capi_0c4e7861afb94ae4"></a>

  [По теме: Как event loop и asynchronous I/O позволяют продолжать работу](../read.html?doc=html/reading/events-async.ru.md&lang=ru)

- [`db.redis\redisAsyncConnectBind`](../../docs/core_catalog/bindings/db.lm2#L17274)

  **Форма вызова [`redisAsyncConnectBind`](../../docs/core_catalog/bindings/db.lm2#L17274):**

  ```lm2
  db.redis\hiredis\redisAsyncConnectBind(input_ip input_port input_source_addr)
  ```

  **Реализация C:** [async.c:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.c&lang=ru#line-207)

  Источник: [async.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.h&lang=ru#line-121) · [LMX adapter: db.lm2:17265](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17265)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_83edad76e9bec3a1).

  <a id="reading-method-capi_83edad76e9bec3a1"></a>

  [По теме: Как event loop и asynchronous I/O позволяют продолжать работу](../read.html?doc=html/reading/events-async.ru.md&lang=ru)

- [`db.redis\redisAsyncConnectBindWithReuse`](../../docs/core_catalog/bindings/db.lm2#L17281)

  **Форма вызова [`redisAsyncConnectBindWithReuse`](../../docs/core_catalog/bindings/db.lm2#L17281):**

  ```lm2
  db.redis\hiredis\redisAsyncConnectBindWithReuse(input_ip input_port input_source_addr)
  ```

  **Реализация C:** [async.c:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.c&lang=ru#line-215)

  Источник: [async.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.h&lang=ru#line-122) · [LMX adapter: db.lm2:17265](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17265)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_09de4a221fa36d19).

  <a id="reading-method-capi_09de4a221fa36d19"></a>

  [По теме: Как event loop и asynchronous I/O позволяют продолжать работу](../read.html?doc=html/reading/events-async.ru.md&lang=ru)

- [`db.redis\redisAsyncConnectUnix`](../../docs/core_catalog/bindings/db.lm2#L16848)

  **Форма вызова [`redisAsyncConnectUnix`](../../docs/core_catalog/bindings/db.lm2#L16848):**

  ```lm2
  db.redis\hiredis\redisAsyncConnectUnix(input_path)
  ```

  **Реализация C:** [async.c:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.c&lang=ru#line-224)

  Источник: [async.h:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.h&lang=ru#line-124) · [LMX adapter: db.lm2:16843](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16843)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_1ecfffa584a16868).

  <a id="reading-method-capi_1ecfffa584a16868"></a>

  [По теме: Как event loop и asynchronous I/O позволяют продолжать работу](../read.html?doc=html/reading/events-async.ru.md&lang=ru)

- [`db.redis\redisAsyncConnectWithOptions`](../../docs/core_catalog/bindings/db.lm2#L19254)

  function, прокси-сервер для Hiredis

  **Форма вызова [`redisAsyncConnectWithOptions`](../../docs/core_catalog/bindings/db.lm2#L19254):**

  ```lm2
  db.redis\hiredis\redisAsyncConnectWithOptions(input_options)
  ```

  <a id="worked-capi_6ec48896532c5ceb"></a>
  **Пример на LMX · `redisAsyncConnectWithOptions`**

  Сохраним адрес, возвращённый `redisAsyncConnectWithOptions`, и проверим его перед обращением к данным.

  ```lm2
  address :@db.redis\hiredis\redisAsyncContext db.redis\hiredis\redisAsyncConnectWithOptions(options)
  hasAddress :int (address != 0)
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  **Реализация C:** [async.c:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.c&lang=ru#line-172)

  Источник: [async.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.h&lang=ru#line-118) · [LMX adapter: db.lm2:19247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19247) · [async.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.h&lang=ru#line-119) · [LMX adapter: db.lm2:19247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19247)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_6ec48896532c5ceb).

  <a id="reading-method-capi_6ec48896532c5ceb"></a>

  [По теме: Как event loop и asynchronous I/O позволяют продолжать работу](../read.html?doc=html/reading/events-async.ru.md&lang=ru)

- [`db.redis\redisAsyncDisconnect`](../../docs/core_catalog/bindings/db.lm2#L19349)

  Пытается полностью отключиться от Redis, то есть останавливает выдачу новых команд, но пытается очистить output buffer и выполнить callback для всех оставшихся ответов. Когда эта function вызывается из callback, ответов может быть больше, и мы можем безопасно отложить отключение до redisProcessCallbacks(). В противном случае мы сможем немедленно отключиться только тогда, когда нет ожидающих callback.

  **Фрагмент исходного примера:**

  ```c
      redisReply *reply = r;
      if (reply == NULL) return;
      printf("argv[%s]: %s\n", (char*)privdata, reply->str);

      /* Disconnect after receiving the reply to GET */
      redisAsyncDisconnect(c);
  }

  void connectCallback(const redisAsyncContext *c, int status) {
      if (status != REDIS_OK) {
          printf("Error: %s\n", c->errstr);
          exit_loop = 1;
          return;
  ```

  Пример обращается к Redis на 127.0.0.1:6379. Последний аргумент задаёт значение команды SET. Лицензия примера — BSD-3-Clause.

  **Форма вызова [`redisAsyncDisconnect`](../../docs/core_catalog/bindings/db.lm2#L19349):**

  ```lm2
  db.redis\hiredis\redisAsyncDisconnect(input_ac)
  ```

  **Реализация C:** [async.c:460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.c&lang=ru#line-460)

  Источник: [async.c:454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.c&lang=ru#line-454) · [async.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.h&lang=ru#line-131) · [LMX adapter: db.lm2:19341](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19341)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_58e2fd3c29629174).

  <a id="reading-method-capi_58e2fd3c29629174"></a>

  [По теме: Как event loop и asynchronous I/O позволяют продолжать работу](../read.html?doc=html/reading/events-async.ru.md&lang=ru)

- [`db.redis\redisAsyncHandleTimeout`](../../docs/core_catalog/bindings/db.lm2#L19368)

  **Форма вызова [`redisAsyncHandleTimeout`](../../docs/core_catalog/bindings/db.lm2#L19368):**

  ```lm2
  db.redis\hiredis\redisAsyncHandleTimeout(input_ac)
  ```

  **Реализация C:** [async.c:776](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.c&lang=ru#line-776)

  Источник: [async.h:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.h&lang=ru#line-137) · [LMX adapter: db.lm2:19341](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19341)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_4c8f658626d0a607).

  <a id="reading-method-capi_4c8f658626d0a607"></a>

  [По теме: Как event loop и asynchronous I/O позволяют продолжать работу](../read.html?doc=html/reading/events-async.ru.md&lang=ru)

- [`db.redis\redisAsyncSetConnectCallback`](../../docs/core_catalog/bindings/db.lm2#L17851)

  **Фрагмент исходного примера:**

  ```c
      printf("Error: %s\n", c->errstr);
      return 1;
  }

  redisPollAttach(c);
  redisAsyncSetConnectCallback(c,connectCallback);
  redisAsyncSetDisconnectCallback(c,disconnectCallback);
  redisAsyncCommand(c, NULL, NULL, "SET key %b", argv[argc-1], strlen(argv[argc-1]));
  redisAsyncCommand(c, getCallback, (char*)"end-1", "GET key");
  while (!exit_loop)
  {
      redisPollTick(c, 0.1);
  }
  ```

  Пример обращается к Redis на 127.0.0.1:6379. Последний аргумент задаёт значение команды SET. Лицензия примера — BSD-3-Clause.

  **Форма вызова [`redisAsyncSetConnectCallback`](../../docs/core_catalog/bindings/db.lm2#L17851):**

  ```lm2
  db.redis\hiredis\redisAsyncSetConnectCallback(input_ac input_fn)
  ```

  **Реализация C:** [async.c:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.c&lang=ru#line-252)

  Источник: [async.h:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.h&lang=ru#line-125) · [LMX adapter: db.lm2:17844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17844) · [example-poll.c:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fhiredis%2Fexamples%2Fexample-poll.c&lang=ru#line-53)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_ef18b315062a682b).

  <a id="reading-method-capi_ef18b315062a682b"></a>

  [По теме: Как event loop и asynchronous I/O позволяют продолжать работу](../read.html?doc=html/reading/events-async.ru.md&lang=ru)

- [`db.redis\redisAsyncSetConnectCallbackNC`](../../docs/core_catalog/bindings/db.lm2#L17863)

  **Форма вызова [`redisAsyncSetConnectCallbackNC`](../../docs/core_catalog/bindings/db.lm2#L17863):**

  ```lm2
  db.redis\hiredis\redisAsyncSetConnectCallbackNC(input_ac input_fn)
  ```

  **Реализация C:** [async.c:256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.c&lang=ru#line-256)

  Источник: [async.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.h&lang=ru#line-126) · [LMX adapter: db.lm2:17856](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17856)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_dd0ed4396cfc86f6).

  <a id="reading-method-capi_dd0ed4396cfc86f6"></a>

  [По теме: Как event loop и asynchronous I/O позволяют продолжать работу](../read.html?doc=html/reading/events-async.ru.md&lang=ru)

- [`db.redis\redisAsyncSetDisconnectCallback`](../../docs/core_catalog/bindings/db.lm2#L17875)

  **Фрагмент исходного примера:**

  ```c
      return 1;
  }

  redisPollAttach(c);
  redisAsyncSetConnectCallback(c,connectCallback);
  redisAsyncSetDisconnectCallback(c,disconnectCallback);
  redisAsyncCommand(c, NULL, NULL, "SET key %b", argv[argc-1], strlen(argv[argc-1]));
  redisAsyncCommand(c, getCallback, (char*)"end-1", "GET key");
  while (!exit_loop)
  {
      redisPollTick(c, 0.1);
  }
  return 0;
  ```

  Пример обращается к Redis на 127.0.0.1:6379. Последний аргумент задаёт значение команды SET. Лицензия примера — BSD-3-Clause.

  **Форма вызова [`redisAsyncSetDisconnectCallback`](../../docs/core_catalog/bindings/db.lm2#L17875):**

  ```lm2
  db.redis\hiredis\redisAsyncSetDisconnectCallback(input_ac input_fn)
  ```

  **Реализация C:** [async.c:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.c&lang=ru#line-260)

  Источник: [async.h:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.h&lang=ru#line-127) · [LMX adapter: db.lm2:17868](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17868) · [example-poll.c:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fhiredis%2Fexamples%2Fexample-poll.c&lang=ru#line-54)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_06aaf1ab1be2401e).

  <a id="reading-method-capi_06aaf1ab1be2401e"></a>

  [По теме: Как event loop и asynchronous I/O позволяют продолжать работу](../read.html?doc=html/reading/events-async.ru.md&lang=ru)

- [`db.redis\redisAsyncSetTimeout`](../../docs/core_catalog/bindings/db.lm2#L17924)

  **Форма вызова [`redisAsyncSetTimeout`](../../docs/core_catalog/bindings/db.lm2#L17924):**

  ```lm2
  db.redis\hiredis\redisAsyncSetTimeout(input_ac input_tv)
  ```

  **Реализация C:** [async.c:1017](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.c&lang=ru#line-1017)

  Источник: [async.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.h&lang=ru#line-130) · [LMX adapter: db.lm2:17916](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17916)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_2e09b5ef036246fd).

  <a id="reading-method-capi_2e09b5ef036246fd"></a>

  [По теме: Как event loop и asynchronous I/O позволяют продолжать работу](../read.html?doc=html/reading/events-async.ru.md&lang=ru)

- [`db.redis\redisConnectUnixWithTimeout`](../../docs/core_catalog/bindings/db.lm2#L17229)

  **Фрагмент исходного примера:**

  ```c

  int port = (argc > 2) ? atoi(argv[2]) : 6379;

  struct timeval timeout = { 1, 500000 }; // 1.5 seconds
  if (isunix) {
      c = redisConnectUnixWithTimeout(hostname, timeout);
  } else {
      c = redisConnectWithTimeout(hostname, port, timeout);
  }
  if (c == NULL || c->err) {
      if (c) {
          printf("Connection error: %s\n", c->errstr);
          redisFree(c);
  ```

  Укажите адрес и порт Redis либо сокет Unix. По умолчанию используется 127.0.0.1:6379. Лицензия примера — BSD-3-Clause.

  **Форма вызова [`redisConnectUnixWithTimeout`](../../docs/core_catalog/bindings/db.lm2#L17229):**

  ```lm2
  db.redis\hiredis\redisConnectUnixWithTimeout(input_path input_tv)
  ```

  **Реализация C:** [hiredis.c:929](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-929)

  Источник: [hiredis.h:308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=ru#line-308) · [LMX adapter: db.lm2:17221](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17221) · [example.c:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fhiredis%2Fexamples%2Fexample.c&lang=ru#line-76)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_3b8a2746a2ea4b2f).

  <a id="reading-method-capi_3b8a2746a2ea4b2f"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\redisConnectWithTimeout`](../../docs/core_catalog/bindings/db.lm2#L17336)

  **Фрагмент исходного примера:**

  ```c

  struct timeval timeout = { 1, 500000 }; // 1.5 seconds
  if (isunix) {
      c = redisConnectUnixWithTimeout(hostname, timeout);
  } else {
      c = redisConnectWithTimeout(hostname, port, timeout);
  }
  if (c == NULL || c->err) {
      if (c) {
          printf("Connection error: %s\n", c->errstr);
          redisFree(c);
      } else {
          printf("Connection error: can't allocate redis context\n");
  ```

  Укажите адрес и порт Redis либо сокет Unix. По умолчанию используется 127.0.0.1:6379. Лицензия примера — BSD-3-Clause.

  **Форма вызова [`redisConnectWithTimeout`](../../docs/core_catalog/bindings/db.lm2#L17336):**

  ```lm2
  db.redis\hiredis\redisConnectWithTimeout(input_ip input_port input_tv)
  ```

  **Реализация C:** [hiredis.c:891](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-891)

  Источник: [hiredis.h:301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=ru#line-301) · [LMX adapter: db.lm2:17326](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17326) · [example.c:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fhiredis%2Fexamples%2Fexample.c&lang=ru#line-78)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_13bae3d6d987b06a).

  <a id="reading-method-capi_13bae3d6d987b06a"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\redisContextSetTcpUserTimeout`](../../docs/core_catalog/bindings/db.lm2#L18202)

  **Форма вызова [`redisContextSetTcpUserTimeout`](../../docs/core_catalog/bindings/db.lm2#L18202):**

  ```lm2
  db.redis\hiredis\redisContextSetTcpUserTimeout(input_c input_timeout)
  ```

  **Реализация C:** [net.c:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fnet.c&lang=ru#line-265)

  Источник: [net.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fnet.h&lang=ru#line-55) · [LMX adapter: db.lm2:18195](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18195)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_b9af3248c2275f09).

  <a id="reading-method-capi_b9af3248c2275f09"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\redisContextSetTimeout`](../../docs/core_catalog/bindings/db.lm2#L18033)

  **Форма вызова [`redisContextSetTimeout`](../../docs/core_catalog/bindings/db.lm2#L18033):**

  ```lm2
  db.redis\hiredis\redisContextSetTimeout(input_c input_tv)
  ```

  **Реализация C:** [net.c:455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fnet.c&lang=ru#line-455)

  Источник: [net.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fnet.h&lang=ru#line-45) · [LMX adapter: db.lm2:18025](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18025)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_08d3713f7c867bd6).

  <a id="reading-method-capi_08d3713f7c867bd6"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\redisLibevSetTimeout`](../../docs/core_catalog/bindings/db.lm2#L17543)

  **Форма вызова [`redisLibevSetTimeout`](../../docs/core_catalog/bindings/db.lm2#L17543):**

  ```lm2
  db.redis\hiredis\redisLibevSetTimeout(input_privdata input_tv)
  ```

  **Реализация в заголовке:** [libev.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibev.h&lang=ru#line-136) · [LMX adapter: db.lm2:17536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17536)

  Источник: [libev.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibev.h&lang=ru#line-136) · [LMX adapter: db.lm2:17536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17536)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_54cea881b9a358c0).

  <a id="reading-method-capi_54cea881b9a358c0"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\redisLibevTimeout`](../../docs/core_catalog/bindings/db.lm2#L17449)

  **Форма вызова [`redisLibevTimeout`](../../docs/core_catalog/bindings/db.lm2#L17449):**

  ```lm2
  db.redis\hiredis\redisLibevTimeout(input_timer input_revents)
  ```

  **Реализация в заголовке:** [libev.h:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibev.h&lang=ru#line-127) · [LMX adapter: db.lm2:17443](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17443)

  Источник: [libev.h:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibev.h&lang=ru#line-127) · [LMX adapter: db.lm2:17443](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17443)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_b3e309904b2c4613).

  <a id="reading-method-capi_b3e309904b2c4613"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\redisLibeventSetTimeout`](../../docs/core_catalog/bindings/db.lm2#L17550)

  **Форма вызова [`redisLibeventSetTimeout`](../../docs/core_catalog/bindings/db.lm2#L17550):**

  ```lm2
  db.redis\hiredis\redisLibeventSetTimeout(input_privdata input_tv)
  ```

  **Реализация в заголовке:** [libevent.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibevent.h&lang=ru#line-138) · [LMX adapter: db.lm2:17536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17536)

  Источник: [libevent.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibevent.h&lang=ru#line-138) · [LMX adapter: db.lm2:17536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17536)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_11c24d239d2f500f).

  <a id="reading-method-capi_11c24d239d2f500f"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\redisLibhvSetTimeout`](../../docs/core_catalog/bindings/db.lm2#L17557)

  **Форма вызова [`redisLibhvSetTimeout`](../../docs/core_catalog/bindings/db.lm2#L17557):**

  ```lm2
  db.redis\hiredis\redisLibhvSetTimeout(input_privdata input_tv)
  ```

  **Реализация в заголовке:** [libhv.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibhv.h&lang=ru#line-62) · [LMX adapter: db.lm2:17536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17536)

  Источник: [libhv.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibhv.h&lang=ru#line-62) · [LMX adapter: db.lm2:17536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17536)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_078c112a5b96652b).

  <a id="reading-method-capi_078c112a5b96652b"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\redisLibhvTimeout`](../../docs/core_catalog/bindings/db.lm2#L19313)

  **Форма вызова [`redisLibhvTimeout`](../../docs/core_catalog/bindings/db.lm2#L19313):**

  ```lm2
  db.redis\hiredis\redisLibhvTimeout(input_timer)
  ```

  **Реализация в заголовке:** [libhv.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibhv.h&lang=ru#line-57) · [LMX adapter: db.lm2:19309](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19309)

  Источник: [libhv.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibhv.h&lang=ru#line-57) · [LMX adapter: db.lm2:19309](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19309)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_f74289522acbe4c3).

  <a id="reading-method-capi_f74289522acbe4c3"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\redisLibsdeventSetTimeout`](../../docs/core_catalog/bindings/db.lm2#L17582)

  **Форма вызова [`redisLibsdeventSetTimeout`](../../docs/core_catalog/bindings/db.lm2#L17582):**

  ```lm2
  db.redis\hiredis\redisLibsdeventSetTimeout(input_userdata input_tv)
  ```

  **Реализация в заголовке:** [libsdevent.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibsdevent.h&lang=ru#line-136) · [LMX adapter: db.lm2:17575](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17575)

  Источник: [libsdevent.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibsdevent.h&lang=ru#line-136) · [LMX adapter: db.lm2:17575](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17575)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_9ed609415ae2b81f).

  <a id="reading-method-capi_9ed609415ae2b81f"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\redisLibsdeventTimeoutHandler`](../../docs/core_catalog/bindings/db.lm2#L18329)

  **Форма вызова [`redisLibsdeventTimeoutHandler`](../../docs/core_catalog/bindings/db.lm2#L18329):**

  ```lm2
  db.redis\hiredis\redisLibsdeventTimeoutHandler(input_s input_usec input_userdata)
  ```

  **Реализация в заголовке:** [libsdevent.h:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibsdevent.h&lang=ru#line-31) · [LMX adapter: db.lm2:18320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18320)

  Источник: [libsdevent.h:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibsdevent.h&lang=ru#line-31) · [LMX adapter: db.lm2:18320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18320)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_02bca6d5c05d6513).

  <a id="reading-method-capi_02bca6d5c05d6513"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\redisLibuvSetTimeout`](../../docs/core_catalog/bindings/db.lm2#L17564)

  **Форма вызова [`redisLibuvSetTimeout`](../../docs/core_catalog/bindings/db.lm2#L17564):**

  ```lm2
  db.redis\hiredis\redisLibuvSetTimeout(input_privdata input_tv)
  ```

  **Реализация в заголовке:** [libuv.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibuv.h&lang=ru#line-114) · [LMX adapter: db.lm2:17536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17536)

  Источник: [libuv.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibuv.h&lang=ru#line-114) · [LMX adapter: db.lm2:17536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17536)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_2525806e8b941f68).

  <a id="reading-method-capi_2525806e8b941f68"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\redisLibuvTimeout`](../../docs/core_catalog/bindings/db.lm2#L18414)

  **Форма вызова [`redisLibuvTimeout`](../../docs/core_catalog/bindings/db.lm2#L18414):**

  ```lm2
  db.redis\hiredis\redisLibuvTimeout(input_timer input_status)
  ```

  **Реализация в заголовке:** [libuv.h:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibuv.h&lang=ru#line-105) · [LMX adapter: db.lm2:18408](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18408)

  Источник: [libuv.h:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibuv.h&lang=ru#line-105) · [LMX adapter: db.lm2:18408](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18408)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_51f37cf36ff3fa1f).

  <a id="reading-method-capi_51f37cf36ff3fa1f"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\redisModuleSetTimeout`](../../docs/core_catalog/bindings/db.lm2#L17571)

  **Форма вызова [`redisModuleSetTimeout`](../../docs/core_catalog/bindings/db.lm2#L17571):**

  ```lm2
  db.redis\hiredis\redisModuleSetTimeout(input_privdata input_tv)
  ```

  **Реализация в заголовке:** [redismoduleapi.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fredismoduleapi.h&lang=ru#line-92) · [LMX adapter: db.lm2:17536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17536)

  Источник: [redismoduleapi.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fredismoduleapi.h&lang=ru#line-92) · [LMX adapter: db.lm2:17536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17536)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_a9e5f631d07221ae).

  <a id="reading-method-capi_a9e5f631d07221ae"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\redisModuleTimeout`](../../docs/core_catalog/bindings/db.lm2#L17489)

  **Форма вызова [`redisModuleTimeout`](../../docs/core_catalog/bindings/db.lm2#L17489):**

  ```lm2
  db.redis\hiredis\redisModuleTimeout(input_ctx input_privdata)
  ```

  **Реализация в заголовке:** [redismoduleapi.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fredismoduleapi.h&lang=ru#line-84) · [LMX adapter: db.lm2:17483](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17483)

  Источник: [redismoduleapi.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fredismoduleapi.h&lang=ru#line-84) · [LMX adapter: db.lm2:17483](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17483)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_5e9bf1dc624607b2).

  <a id="reading-method-capi_5e9bf1dc624607b2"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\redisSetTcpUserTimeout`](../../docs/core_catalog/bindings/db.lm2#L18209)

  Установите опцию socket TCP_USER_TIMEOUT.

  **Форма вызова [`redisSetTcpUserTimeout`](../../docs/core_catalog/bindings/db.lm2#L18209):**

  ```lm2
  db.redis\hiredis\redisSetTcpUserTimeout(input_c input_timeout)
  ```

  **Реализация C:** [hiredis.c:967](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-967)

  Источник: [hiredis.c:966](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-966) · [hiredis.h:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=ru#line-327) · [LMX adapter: db.lm2:18195](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18195)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_fab36c0cf739fdb4).

  <a id="reading-method-capi_fab36c0cf739fdb4"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\redisSetTimeout`](../../docs/core_catalog/bindings/db.lm2#L18041)

  Установите timeout чтения/записи для блокирующего socket.

  **Форма вызова [`redisSetTimeout`](../../docs/core_catalog/bindings/db.lm2#L18041):**

  ```lm2
  db.redis\hiredis\redisSetTimeout(input_c input_tv)
  ```

  **Реализация C:** [hiredis.c:951](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-951)

  Источник: [hiredis.c:950](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-950) · [hiredis.h:324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=ru#line-324) · [LMX adapter: db.lm2:18025](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18025)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_88032263b64c4a77).

  <a id="reading-method-capi_88032263b64c4a77"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

### Создание и настройка соединения

| Аргументы | Назначение и использование |
| --- | --- |
| `c`, `redis_ssl_ctx` | Объект выбранного API: синхронный/асинхронный клиент, RESP-reader, клиент/сервер APR Redis или итератор. Он хранит состояние между вызовами. |
| `ip`, `port`, `source_addr`, `path`, `fd` | Адрес сервера, локальный адрес или путь Unix-сокета. fd/sockfd передают уже открытый сокет; addrlen задаёт размер структуры адреса. |
| `options` | Настройки соединения и ожидания. tv/timeout используют предусмотренную API структуру времени, interval_ms — миллисекунды, usec — микросекунды; маски событий выбирают чтение/запись. |

- [`db.redis\redisCheckConnectDone`](../../docs/core_catalog/bindings/db.lm2#L18116)

  **Форма вызова [`redisCheckConnectDone`](../../docs/core_catalog/bindings/db.lm2#L18116):**

  ```lm2
  db.redis\hiredis\redisCheckConnectDone(input_c input_completed)
  ```

  **Реализация C:** [net.c:375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fnet.c&lang=ru#line-375)

  Источник: [net.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fnet.h&lang=ru#line-52) · [LMX adapter: db.lm2:18109](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18109)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_5f8b85a8c33b2c87).

  <a id="reading-method-capi_5f8b85a8c33b2c87"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\redisConnect`](../../docs/core_catalog/bindings/db.lm2#L17254)

  Подключитесь к instance Redis. В случае ошибки field error в возвращаемом context будет установлено в return value function ошибки. Если набор function ответа не указан, будет использоваться набор по умолчанию.

  **Форма вызова [`redisConnect`](../../docs/core_catalog/bindings/db.lm2#L17254):**

  ```lm2
  db.redis\hiredis\redisConnect(input_ip input_port)
  ```

  **Реализация C:** [hiredis.c:885](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-885)

  Источник: [hiredis.c:882](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-882) · [hiredis.h:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=ru#line-300) · [LMX adapter: db.lm2:17245](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17245)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_0f369f836396b201).

  <a id="reading-method-capi_0f369f836396b201"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\redisConnectBindNonBlock`](../../docs/core_catalog/bindings/db.lm2#L17294)

  **Форма вызова [`redisConnectBindNonBlock`](../../docs/core_catalog/bindings/db.lm2#L17294):**

  ```lm2
  db.redis\hiredis\redisConnectBindNonBlock(input_ip input_port input_source_addr)
  ```

  **Реализация C:** [hiredis.c:905](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-905)

  Источник: [hiredis.h:303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=ru#line-303) · [LMX adapter: db.lm2:17285](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17285)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_8056b9b91dddc767).

  <a id="reading-method-capi_8056b9b91dddc767"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\redisConnectBindNonBlockWithReuse`](../../docs/core_catalog/bindings/db.lm2#L17301)

  **Форма вызова [`redisConnectBindNonBlockWithReuse`](../../docs/core_catalog/bindings/db.lm2#L17301):**

  ```lm2
  db.redis\hiredis\redisConnectBindNonBlockWithReuse(input_ip input_port input_source_addr)
  ```

  **Реализация C:** [hiredis.c:914](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-914)

  Источник: [hiredis.h:305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=ru#line-305) · [LMX adapter: db.lm2:17285](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17285)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_99d77ffa2485b14b).

  <a id="reading-method-capi_99d77ffa2485b14b"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\redisConnectFd`](../../docs/core_catalog/bindings/db.lm2#L18876)

  **Форма вызова [`redisConnectFd`](../../docs/core_catalog/bindings/db.lm2#L18876):**

  ```lm2
  db.redis\hiredis\redisConnectFd(input_fd)
  ```

  **Реализация C:** [hiredis.c:943](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-943)

  Источник: [hiredis.h:310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=ru#line-310) · [LMX adapter: db.lm2:18871](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18871)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_94582831454d18d9).

  <a id="reading-method-capi_94582831454d18d9"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\redisConnectNonBlock`](../../docs/core_catalog/bindings/db.lm2#L17260)

  **Форма вызова [`redisConnectNonBlock`](../../docs/core_catalog/bindings/db.lm2#L17260):**

  ```lm2
  db.redis\hiredis\redisConnectNonBlock(input_ip input_port)
  ```

  **Реализация C:** [hiredis.c:898](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-898)

  Источник: [hiredis.h:302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=ru#line-302) · [LMX adapter: db.lm2:17245](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17245)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_2df90ea392573b13).

  <a id="reading-method-capi_2df90ea392573b13"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\redisConnectUnix`](../../docs/core_catalog/bindings/db.lm2#L16857)

  **Форма вызова [`redisConnectUnix`](../../docs/core_catalog/bindings/db.lm2#L16857):**

  ```lm2
  db.redis\hiredis\redisConnectUnix(input_path)
  ```

  **Реализация C:** [hiredis.c:923](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-923)

  Источник: [hiredis.h:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=ru#line-307) · [LMX adapter: db.lm2:16852](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16852)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_7eb0d7c9a7b51076).

  <a id="reading-method-capi_7eb0d7c9a7b51076"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\redisConnectUnixNonBlock`](../../docs/core_catalog/bindings/db.lm2#L16862)

  **Форма вызова [`redisConnectUnixNonBlock`](../../docs/core_catalog/bindings/db.lm2#L16862):**

  ```lm2
  db.redis\hiredis\redisConnectUnixNonBlock(input_path)
  ```

  **Реализация C:** [hiredis.c:936](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-936)

  Источник: [hiredis.h:309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=ru#line-309) · [LMX adapter: db.lm2:16852](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16852)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_9e08f133778f5b47).

  <a id="reading-method-capi_9e08f133778f5b47"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\redisConnectWithOptions`](../../docs/core_catalog/bindings/db.lm2#L19264)

  **Фрагмент исходного примера:**

  ```c
  REDIS_OPTIONS_SET_PRIVDATA(&o, &invalidations, privdata_dtor);

  /* Set our custom PUSH message handler */
  o.push_cb = pushReplyHandler;

  c = redisConnectWithOptions(&o);
  if (c == NULL || c->err)
      panicAbort("Connection error:  %s", c ? c->errstr : "OOM");

  /* Enable RESP3 and turn on client tracking */
  enableClientTracking(c);

  /* Set some keys and then read them back.  Once we do that, Redis will deliver
  ```

  Используйте отдельный Redis 6 или новее с RESP3 без обязательных TLS и авторизации. Пример изменяет ключи `key:*`. Лицензия примера — BSD-3-Clause.

  **Форма вызова [`redisConnectWithOptions`](../../docs/core_catalog/bindings/db.lm2#L19264):**

  ```lm2
  db.redis\hiredis\redisConnectWithOptions(input_options)
  ```

  **Реализация C:** [hiredis.c:815](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-815)

  Источник: [hiredis.h:299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=ru#line-299) · [LMX adapter: db.lm2:19258](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19258) · [example-push.c:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fhiredis%2Fexamples%2Fexample-push.c&lang=ru#line-130)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_56cc03626d7bd5c0).

  <a id="reading-method-capi_56cc03626d7bd5c0"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\redisInitiateSSL`](../../docs/core_catalog/bindings/db.lm2#L18190)

  Инициируйте согласование SSL/TLS  для предоставленного object OpenSSL SSL.

  **Форма вызова [`redisInitiateSSL`](../../docs/core_catalog/bindings/db.lm2#L18190):**

  ```lm2
  db.redis\hiredis\redisInitiateSSL(input_c input_ssl)
  ```

  **Реализация C:** [ssl.c:499](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fssl.c&lang=ru#line-499)

  Источник: [hiredis_ssl.h:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis_ssl.h&lang=ru#line-171) · [LMX adapter: db.lm2:18182](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18182) · [hiredis_ssl.h:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis_ssl.h&lang=ru#line-175) · [LMX adapter: db.lm2:18182](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18182)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_881242c51dc4465a).

  <a id="reading-method-capi_881242c51dc4465a"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\redisInitiateSSLWithContext`](../../docs/core_catalog/bindings/db.lm2#L18155)

  Запустите SSL на существующем redisContext.

  **Форма вызова [`redisInitiateSSLWithContext`](../../docs/core_catalog/bindings/db.lm2#L18155):**

  ```lm2
  db.redis\hiredis\redisInitiateSSLWithContext(input_c input_redis_ssl_ctx)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это похоже на redisInitiateSSL(), но не требует, чтобы вызывающая сторона напрямую взаимодействовала с OpenSSL, а вместо этого использует redisSSLContext, ранее созданный с помощью redisCreateSSLContext().

  Обертка redisSSLConnect() для пользователей, которые используют redisSSLContext и не управляют собственными object SSL.

  </details>

  **Реализация C:** [ssl.c:508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fssl.c&lang=ru#line-508)

  Источник: [ssl.c:503](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fssl.c&lang=ru#line-503) · [hiredis_ssl.h:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis_ssl.h&lang=ru#line-161) · [LMX adapter: db.lm2:18146](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18146)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_bbf6dab8cef20c5c).

  <a id="reading-method-capi_bbf6dab8cef20c5c"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\redisReconnect`](../../docs/core_catalog/bindings/db.lm2#L19412)

  Восстановите данный context, используя сохраненную информацию.

  **Форма вызова [`redisReconnect`](../../docs/core_catalog/bindings/db.lm2#L19412):**

  ```lm2
  db.redis\hiredis\redisReconnect(input_c)
  ```

  <a id="worked-capi_44152a5735857fa5"></a>
  **Пример на LMX · `redisReconnect`**

  Сверим ответ `redisReconnect` с контрольным значением `expected` того же типа.

  ```lm2
  int:
      observed := db.redis\hiredis\redisReconnect(c), matches := observed = expected
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  При этом повторно используются те же параметры подключения, что и при первоначальном подключении.
  хост, IP (или путь), timeout и адрес привязки используются повторно, flag используются без изменений из существующего context.

  Возвращает REDIS_OK при успешном подключении или REDIS_ERR в противном случае.

  </details>

  **Реализация C:** [hiredis.c:771](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-771)

  Источник: [hiredis.h:312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=ru#line-312) · [LMX adapter: db.lm2:19388](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19388) · [hiredis.h:321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=ru#line-321) · [LMX adapter: db.lm2:19388](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19388)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_44152a5735857fa5).

  <a id="reading-method-capi_44152a5735857fa5"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

### Транспорт и привязка к циклу событий

| Аргументы | Назначение и использование |
| --- | --- |
| `c`, `redis_ssl_ctx` | Объект выбранного API: синхронный/асинхронный клиент, RESP-reader, клиент/сервер APR Redis или итератор. Он хранит состояние между вызовами. |
| `addr`, `port`, `sockfd`, `addrlen`, `source_addr`, `path` | Адрес сервера, локальный адрес или путь Unix-сокета. fd/sockfd передают уже открытый сокет; addrlen задаёт размер структуры адреса. |
| `timeout`, `options` | Настройки соединения и ожидания. tv/timeout используют предусмотренную API структуру времени, interval_ms — миллисекунды, usec — микросекунды; маски событий выбирают чтение/запись. |
| `error`, `cacert_filename`, `capath`, `cert_filename`, `private_key_filename`, `server_name` | Файлы доверенных сертификатов, сертификат и ключ клиента, проверяемое имя сервера; error принимает диагностический код настройки TLS. |

- [`db.redis\redisContextConnectBindTcp`](../../docs/core_catalog/bindings/db.lm2#L17958)

  **Форма вызова [`redisContextConnectBindTcp`](../../docs/core_catalog/bindings/db.lm2#L17958):**

  ```lm2
  db.redis\hiredis\redisContextConnectBindTcp(input_c input_addr input_port input_timeout input_source_addr)
  ```

  **Реализация C:** [net.c:701](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fnet.c&lang=ru#line-701)

  Источник: [net.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fnet.h&lang=ru#line-47) · [LMX adapter: db.lm2:17945](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17945)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_2d3ce92b3f6ff183).

  <a id="reading-method-capi_2d3ce92b3f6ff183"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\redisContextConnectTcp`](../../docs/core_catalog/bindings/db.lm2#L17940)

  **Форма вызова [`redisContextConnectTcp`](../../docs/core_catalog/bindings/db.lm2#L17940):**

  ```lm2
  db.redis\hiredis\redisContextConnectTcp(input_c input_addr input_port input_timeout)
  ```

  **Реализация C:** [net.c:696](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fnet.c&lang=ru#line-696)

  Источник: [net.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fnet.h&lang=ru#line-46) · [LMX adapter: db.lm2:17929](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17929)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_755dc136337c847d).

  <a id="reading-method-capi_755dc136337c847d"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\redisContextConnectUnix`](../../docs/core_catalog/bindings/db.lm2#L17972)

  **Форма вызова [`redisContextConnectUnix`](../../docs/core_catalog/bindings/db.lm2#L17972):**

  ```lm2
  db.redis\hiredis\redisContextConnectUnix(input_c input_path input_timeout)
  ```

  **Реализация C:** [net.c:707](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fnet.c&lang=ru#line-707)

  Источник: [net.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fnet.h&lang=ru#line-50) · [LMX adapter: db.lm2:17963](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17963)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_c80eaa03ef3b2bda).

  <a id="reading-method-capi_c80eaa03ef3b2bda"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\redisCreateSSLContext`](../../docs/core_catalog/bindings/db.lm2#L17128)

  Вспомогательная function для инициализации context OpenSSL, который можно использовать для инициации соединений SSL.

  **Форма вызова [`redisCreateSSLContext`](../../docs/core_catalog/bindings/db.lm2#L17128):**

  ```lm2
  db.redis\hiredis\redisCreateSSLContext(input_cacert_filename input_capath input_cert_filename input_private_key_filename input_server_name input_error)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  cacert_filename — это необязательное имя файла сертификата/пакета CA, который необходимо загрузить и использовать для проверки.

  capath — это необязательный путь к каталогу, в котором файлы доверенных сертификатов CA хранятся в structure, совместимой с OpenSSL.

  cert_filename и private_key_filename — это необязательные имена сертификата на стороне клиента и файлов private key, которые используются для аутентификации. Их необходимо либо указать, либо опустить.

  server_name является необязательным и будет использоваться в качестве указания имени сервера (SNI) TLS extension. Обратите внимание, что он не сопоставляется с сертификатом, который представляет одноранговый узел: чтобы привязать соединение к определенному идентификатору однорангового узла, используйте redisCreateSSLContextWithOptions() с опцией verify_name.

  Если ошибка не равна нулю, она будет заполнена в случае сбоя создания context (возврат инициализации context NULL).

  redisSSLContext helper.

  </details>

  **Реализация C:** [ssl.c:251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fssl.c&lang=ru#line-251)

  Источник: [ssl.c:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fssl.c&lang=ru#line-247) · [hiredis_ssl.h:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis_ssl.h&lang=ru#line-117) · [LMX adapter: db.lm2:17116](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17116)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_128bca8e69906960).

  <a id="reading-method-capi_128bca8e69906960"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\redisCreateSSLContextWithOptions`](../../docs/core_catalog/bindings/db.lm2#L18250)

  Вспомогательная function для инициализации context OpenSSL, который можно использовать для инициации соединений SSL. Это более расширяемая версия redisCreateSSLContext().

  **Форма вызова [`redisCreateSSLContextWithOptions`](../../docs/core_catalog/bindings/db.lm2#L18250):**

  ```lm2
  db.redis\hiredis\redisCreateSSLContextWithOptions(input_options input_error)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  options содержит structure используемых опций SSL.

  Если ошибка не равна нулю, она будет заполнена в случае сбоя создания context (возврат NULL).

  </details>

  **Реализация C:** [ssl.c:312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fssl.c&lang=ru#line-312)

  Источник: [hiredis_ssl.h:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis_ssl.h&lang=ru#line-144) · [LMX adapter: db.lm2:18240](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18240) · [hiredis_ssl.h:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis_ssl.h&lang=ru#line-153) · [LMX adapter: db.lm2:18240](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18240)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_45a93c32c3d73347).

  <a id="reading-method-capi_45a93c32c3d73347"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\redisFreeSSLContext`](../../docs/core_catalog/bindings/db.lm2#L19499)

  Освободите ранее созданный context OpenSSL.

  **Форма вызова [`redisFreeSSLContext`](../../docs/core_catalog/bindings/db.lm2#L19499):**

  ```lm2
  db.redis\hiredis\redisFreeSSLContext(input_redis_ssl_ctx)
  ```

  **Реализация C:** [ssl.c:228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fssl.c&lang=ru#line-228)

  Источник: [hiredis_ssl.h:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis_ssl.h&lang=ru#line-156) · [LMX adapter: db.lm2:19493](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19493) · [hiredis_ssl.h:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis_ssl.h&lang=ru#line-159) · [LMX adapter: db.lm2:19493](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19493)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_fbc98851836ec6dd).

  <a id="reading-method-capi_fbc98851836ec6dd"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\redisInitOpenSSL`](../../docs/core_catalog/bindings/db.lm2#L18835)

  Вспомогательная function для инициализации библиотеки OpenSSL.

  **Форма вызова [`redisInitOpenSSL`](../../docs/core_catalog/bindings/db.lm2#L18835):**

  ```lm2
  db.redis\hiredis\redisInitOpenSSL()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  OpenSSL требует однократной инициализации, прежде чем его можно будет использовать. Вызывающая сторона должна вызывать эту function только один раз и только в том случае, если OpenSSL не инициализирован напрямую где-либо еще.

  </details>

  **Реализация C:** [ssl.c:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fssl.c&lang=ru#line-188)

  Источник: [hiredis_ssl.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis_ssl.h&lang=ru#line-108) · [LMX adapter: db.lm2:18829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18829) · [hiredis_ssl.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis_ssl.h&lang=ru#line-115) · [LMX adapter: db.lm2:18829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18829)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_5b6ff81e5e32a64c).

  <a id="reading-method-capi_5b6ff81e5e32a64c"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\redisSSLContextGetError`](../../docs/core_catalog/bindings/db.lm2#L18887)

  Возвращает сообщение об ошибке, соответствующее указанному error code.

  **Форма вызова [`redisSSLContextGetError`](../../docs/core_catalog/bindings/db.lm2#L18887):**

  ```lm2
  db.redis\hiredis\redisSSLContextGetError(input_error)
  ```

  <a id="worked-capi_568167b3f322b8d6"></a>
  **Пример на LMX · `redisSSLContextGetError`**

  Сохраним адрес, возвращённый `redisSSLContextGetError`, и проверим его перед обращением к данным.

  ```lm2
  const: address :@char db.redis\hiredis\redisSSLContextGetError(givenError)
  hasAddress :int (address != 0)
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  redisSSLContext Уничтожение вспомогательного context.

  </details>

  **Реализация C:** [ssl.c:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fssl.c&lang=ru#line-202)

  Источник: [ssl.c:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fssl.c&lang=ru#line-198) · [hiredis_ssl.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis_ssl.h&lang=ru#line-102) · [LMX adapter: db.lm2:18881](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18881)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_568167b3f322b8d6).

  <a id="reading-method-capi_568167b3f322b8d6"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\win32_bind`](../../docs/core_catalog/bindings/db.lm2#L17090)

  **Форма вызова [`win32_bind`](../../docs/core_catalog/bindings/db.lm2#L17090):**

  ```lm2
  db.redis\hiredis\win32_bind(input_sockfd input_addr input_addrlen)
  ```

  **Реализация C:** [sockcompat.c:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsockcompat.c&lang=ru#line-171)

  Источник: [sockcompat.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsockcompat.h&lang=ru#line-65) · [LMX adapter: db.lm2:17081](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17081)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_d8ac9ee770ed0bec).

  <a id="reading-method-capi_d8ac9ee770ed0bec"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\win32_connect`](../../docs/core_catalog/bindings/db.lm2#L17097)

  **Форма вызова [`win32_connect`](../../docs/core_catalog/bindings/db.lm2#L17097):**

  ```lm2
  db.redis\hiredis\win32_connect(input_sockfd input_addr input_addrlen)
  ```

  **Реализация C:** [sockcompat.c:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsockcompat.c&lang=ru#line-177)

  Источник: [sockcompat.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsockcompat.h&lang=ru#line-66) · [LMX adapter: db.lm2:17081](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17081)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_0e6b308cc80313b5).

  <a id="reading-method-capi_0e6b308cc80313b5"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

<a id="purpose-commands"></a>
## Команды и аргументы

Команду задают строкой формата или массивом аргументов с длинами. Append добавляет её в выходной буфер, а Command выполняет отправку и получение ответа по контракту выбранного контекста.

| Аргументы | Назначение и использование |
| --- | --- |
| `c`, `ac` | Объект выбранного API: синхронный/асинхронный клиент, RESP-reader, клиент/сервер APR Redis или итератор. Он хранит состояние между вызовами. |
| `fn`, `privdata` | Callback, его пользовательские данные и цикл событий. Асинхронный клиент вызывает обработчик после события или получения ответа. |
| `argc`, `argv`, `argvlen` | argc — число аргументов команды, argv — их байты, argvlen — длина каждого аргумента. Явные длины позволяют передавать двоичные значения. |
| `format`, `varargs`, `ap`, `cmd`, `target`, `len` | Форматируемая команда и её значения либо уже собранная команда с длиной. В функциях format target получает выделенную строку команды. |

- [`db.redis\redisAppendCommand`](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_17e4234e0279bd7a)

  **Форма вызова `redisAppendCommand`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация C:** [hiredis.c:1160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-1160)

  Источник: [hiredis.h:347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=ru#line-347) · [Описание LMX: databases_hiredis.lmx:314](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_hiredis.lmx&lang=ru#line-314)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_17e4234e0279bd7a).

  <a id="reading-method-capi_17e4234e0279bd7a"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\redisAppendCommandArgv`](../../docs/core_catalog/bindings/db.lm2#L18075)

  **Форма вызова [`redisAppendCommandArgv`](../../docs/core_catalog/bindings/db.lm2#L18075):**

  ```lm2
  db.redis\hiredis\redisAppendCommandArgv(input_c input_argc input_argv input_argvlen)
  ```

  <a id="worked-capi_61a4b4b1d14d8b7a"></a>
  **Пример на LMX · `redisAppendCommandArgv`**

  Фрагмент ставит в очередь GET moon:name и GET moon:radius, не ожидая ответа после первой команды.

  ```lm2
  connection := db.redis\hiredis\redisConnect("127.0.0.1" 6379)
  get :[]uchar [71 69 84]
  nameKey :[]uchar [109 111 111 110 58 110 97 109 101]
  radiusKey :[]uchar [109 111 111 110 58 114 97 100 105 117 115]
  firstArgv :[2]@uchar [@get[0] @nameKey[0]]
  secondArgv :[2]@uchar [@get[0] @radiusKey[0]]
  firstLengths :[2]size_t [3 9]
  secondLengths :[2]size_t [3 11]
  db.redis\hiredis\redisAppendCommandArgv(connection 2 @firstArgv[0] @firstLengths[0])
  db.redis\hiredis\redisAppendCommandArgv(connection 2 @secondArgv[0] @secondLengths[0])
  ```

  После двух успешных appends ожидаются два replies. Это pipeline — несколько отправляемых запросов без ожидания после каждого, а не одна atomic transaction.

  **Реализация C:** [hiredis.c:1170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-1170)

  Источник: [hiredis.h:348](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=ru#line-348) · [LMX adapter: db.lm2:18064](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18064)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_61a4b4b1d14d8b7a).

  <a id="reading-method-capi_61a4b4b1d14d8b7a"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\redisAppendFormattedCommand`](../../docs/core_catalog/bindings/db.lm2#L17988)

  Запишите отформатированную команду в output buffer. Используйте эти function в режиме блокировки, чтобы получить конвейер команд.

  **Форма вызова [`redisAppendFormattedCommand`](../../docs/core_catalog/bindings/db.lm2#L17988):**

  ```lm2
  db.redis\hiredis\redisAppendFormattedCommand(input_c input_cmd input_len)
  ```

  **Реализация C:** [hiredis.c:1129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-1129)

  Источник: [hiredis.h:340](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=ru#line-340) · [LMX adapter: db.lm2:17977](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17977) · [hiredis.h:342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=ru#line-342) · [LMX adapter: db.lm2:17977](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17977)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_22ad5640fbe781bb).

  <a id="reading-method-capi_22ad5640fbe781bb"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\redisAsyncCommand`](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_0b1ee0ce1c286c18)

  **Форма вызова `redisAsyncCommand`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Фрагмент исходного примера:**

  ```c
      }

      redisPollAttach(c);
      redisAsyncSetConnectCallback(c,connectCallback);
      redisAsyncSetDisconnectCallback(c,disconnectCallback);
      redisAsyncCommand(c, NULL, NULL, "SET key %b", argv[argc-1], strlen(argv[argc-1]));
      redisAsyncCommand(c, getCallback, (char*)"end-1", "GET key");
      while (!exit_loop)
      {
          redisPollTick(c, 0.1);
      }
      return 0;
  }
  ```

  Пример обращается к Redis на 127.0.0.1:6379. Последний аргумент задаёт значение команды SET. Лицензия примера — BSD-3-Clause.

  **Реализация C:** [async.c:985](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.c&lang=ru#line-985)

  Источник: [async.h:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.h&lang=ru#line-144) · [Описание LMX: databases_hiredis.lmx:317](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_hiredis.lmx&lang=ru#line-317) · [example-poll.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fhiredis%2Fexamples%2Fexample-poll.c&lang=ru#line-55)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_0b1ee0ce1c286c18).

  <a id="reading-method-capi_0b1ee0ce1c286c18"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\redisAsyncCommandArgv`](../../docs/core_catalog/bindings/db.lm2#L17839)

  **Форма вызова [`redisAsyncCommandArgv`](../../docs/core_catalog/bindings/db.lm2#L17839):**

  ```lm2
  db.redis\hiredis\redisAsyncCommandArgv(input_ac input_fn input_privdata input_argc input_argv input_argvlen)
  ```

  **Реализация C:** [async.c:994](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.c&lang=ru#line-994)

  Источник: [async.h:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.h&lang=ru#line-145) · [LMX adapter: db.lm2:17824](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17824)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_a431c12dac94a1fb).

  <a id="reading-method-capi_a431c12dac94a1fb"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\redisAsyncFormattedCommand`](../../docs/core_catalog/bindings/db.lm2#L17799)

  **Форма вызова [`redisAsyncFormattedCommand`](../../docs/core_catalog/bindings/db.lm2#L17799):**

  ```lm2
  db.redis\hiredis\redisAsyncFormattedCommand(input_ac input_fn input_privdata input_cmd input_len)
  ```

  **Реализация C:** [async.c:1006](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.c&lang=ru#line-1006)

  Источник: [async.h:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.h&lang=ru#line-146) · [LMX adapter: db.lm2:17786](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17786)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_ebf5fb4dd47db3ec).

  <a id="reading-method-capi_ebf5fb4dd47db3ec"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\redisCommand`](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_180454d543fad9c2)

  **Форма вызова `redisCommand`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Фрагмент исходного примера:**

  ```c
      }
      exit(1);
  }

  /* PING server */
  reply = redisCommand(c,"PING");
  printf("PING: %s\n", reply->str);
  freeReplyObject(reply);

  /* Set a key */
  reply = redisCommand(c,"SET %s %s", "foo", "hello world");
  printf("SET: %s\n", reply->str);
  freeReplyObject(reply);
  ```

  Укажите адрес и порт Redis либо сокет Unix. По умолчанию используется 127.0.0.1:6379. Лицензия примера — BSD-3-Clause.

  **Реализация C:** [hiredis.c:1217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-1217)

  Источник: [hiredis.h:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=ru#line-356) · [Описание LMX: databases_hiredis.lmx:343](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_hiredis.lmx&lang=ru#line-343) · [example.c:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fhiredis%2Fexamples%2Fexample.c&lang=ru#line-91)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_180454d543fad9c2).

  <a id="reading-method-capi_180454d543fad9c2"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\redisCommandArgv`](../../docs/core_catalog/bindings/db.lm2#L18090)

  **Фрагмент исходного примера:**

  ```c
  }

  /* Execute the command using redisCommandArgv.  We're sending the arguments with
   * two explicit arrays.  One for each argument's string, and the other for its
   * length. */
  reply = redisCommandArgv(c, n + 2, (const char **)argv, (const size_t*)argvlen);

  if (reply == NULL || c->err) {
      fprintf(stderr, "Error:  Couldn't execute redisCommandArgv\n");
      exit(1);
  }

  if (reply->type == REDIS_REPLY_INTEGER) {
  ```

  Укажите адрес и порт Redis либо сокет Unix. По умолчанию используется 127.0.0.1:6379. Лицензия примера — BSD-3-Clause.

  **Форма вызова [`redisCommandArgv`](../../docs/core_catalog/bindings/db.lm2#L18090):**

  ```lm2
  db.redis\hiredis\redisCommandArgv(input_c input_argc input_argv input_argvlen)
  ```

  <a id="worked-capi_b917bba49abc7171"></a>
  **Пример на LMX · `redisCommandArgv`**

  Фрагмент подключается к 127.0.0.1:6379 и передаёт GET и moon:name отдельными длинами 3 и 9.

  ```lm2
  connection := db.redis\hiredis\redisConnect("127.0.0.1" 6379)
  get :[]uchar [71 69 84]
  keyName :[]uchar [109 111 111 110 58 110 97 109 101]
  argv :[2]@uchar [@get[0] @keyName[0]]
  lengths :[2]size_t [3 9]
  db.redis\hiredis\redisCommandArgv(connection 2 @argv[0] @lengths[0])
  ```

  Сначала проверяют reply на null, затем его type. Длины отделены от данных, поэтому binary values не обрываются на внутреннем NUL. Полученный reply освобождают после использования.

  **Реализация C:** [hiredis.c:1225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-1225)

  Источник: [hiredis.h:357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=ru#line-357) · [LMX adapter: db.lm2:18079](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18079) · [example.c:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fhiredis%2Fexamples%2Fexample.c&lang=ru#line-36)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_b917bba49abc7171).

  <a id="reading-method-capi_b917bba49abc7171"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\redisFormatCommand`](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_2d3cb82f2fc80432)

  **Форма вызова `redisFormatCommand`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация C:** [hiredis.c:572](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-572)

  Источник: [hiredis.h:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=ru#line-141) · [Описание LMX: databases_hiredis.lmx:367](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_hiredis.lmx&lang=ru#line-367)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_2d3cb82f2fc80432).

  <a id="reading-method-capi_2d3cb82f2fc80432"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\redisFormatCommandArgv`](../../docs/core_catalog/bindings/db.lm2#L18284)

  Отформатируйте команду в соответствии с протоколом Redis. Эта function принимает количество argument, array с argument и array с их длинами. Если для последнего установлено значение NULL, strlen будет использоваться для вычисления длин argument.

  **Форма вызова [`redisFormatCommandArgv`](../../docs/core_catalog/bindings/db.lm2#L18284):**

  ```lm2
  db.redis\hiredis\redisFormatCommandArgv(input_target input_argc input_argv input_argvlen)
  ```

  **Реализация C:** [hiredis.c:649](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-649)

  Источник: [hiredis.c:644](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-644) · [hiredis.h:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=ru#line-142) · [LMX adapter: db.lm2:18270](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18270)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_b605fa0d5546549d).

  <a id="reading-method-capi_b605fa0d5546549d"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\redisFormatSdsCommandArgv`](../../docs/core_catalog/bindings/db.lm2#L18360)

  Отформатируйте команду по протоколу Redis, используя string sds и sdscatfmt для обработки argument. Эта function принимает количество argument, array с argument и array с их длинами. Если для последнего установлено значение NULL, strlen будет использоваться для вычисления длин argument.

  **Форма вызова [`redisFormatSdsCommandArgv`](../../docs/core_catalog/bindings/db.lm2#L18360):**

  ```lm2
  db.redis\hiredis\redisFormatSdsCommandArgv(input_target input_argc input_argv input_argvlen)
  ```

  **Реализация C:** [hiredis.c:593](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-593)

  Источник: [hiredis.c:587](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-587) · [hiredis.h:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=ru#line-143) · [LMX adapter: db.lm2:18346](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18346)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_4a84191e1a0e863d).

  <a id="reading-method-capi_4a84191e1a0e863d"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\redisFreeCommand`](../../docs/core_catalog/bindings/db.lm2#L19242)

  **Форма вызова [`redisFreeCommand`](../../docs/core_catalog/bindings/db.lm2#L19242):**

  ```lm2
  db.redis\hiredis\redisFreeCommand(input_cmd)
  ```

  **Реализация C:** [hiredis.c:687](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-687)

  Источник: [hiredis.h:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=ru#line-144) · [LMX adapter: db.lm2:19238](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19238)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_2f2e9b9f58f0ccdd).

  <a id="reading-method-capi_2f2e9b9f58f0ccdd"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\redisFreeSdsCommand`](../../docs/core_catalog/bindings/db.lm2#L19542)

  **Форма вызова [`redisFreeSdsCommand`](../../docs/core_catalog/bindings/db.lm2#L19542):**

  ```lm2
  db.redis\hiredis\redisFreeSdsCommand(input_cmd)
  ```

  <a id="worked-capi_4b805eb7ae50ca2a"></a>
  **Пример на LMX · `redisFreeSdsCommand`**

  Завершим работу с ресурсом один раз, даже если до этого места можно дойти повторно.

  ```lm2
  if: releasePending
      db.redis\hiredis\redisFreeSdsCommand(cmd)
      releasePending := 0
  ```

  Владелец устанавливает `releasePending` после получения ресурса. Повторный проход с нулевым флагом пропустит вызов `redisFreeSdsCommand`.

  **Реализация C:** [hiredis.c:640](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-640)

  Источник: [hiredis.h:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=ru#line-145) · [LMX adapter: db.lm2:19538](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19538)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_4b805eb7ae50ca2a).

  <a id="reading-method-capi_4b805eb7ae50ca2a"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\redisvAppendCommand`](../../docs/core_catalog/bindings/db.lm2#L18003)

  Запишите команду в output buffer. Используйте эти function в режиме блокировки, чтобы получить конвейер команд.

  **Форма вызова [`redisvAppendCommand`](../../docs/core_catalog/bindings/db.lm2#L18003):**

  ```lm2
  db.redis\hiredis\redisvAppendCommand(input_c input_format input_ap)
  ```

  **Реализация C:** [hiredis.c:1138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-1138)

  Источник: [hiredis.h:344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=ru#line-344) · [LMX adapter: db.lm2:17993](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17993) · [hiredis.h:346](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=ru#line-346) · [LMX adapter: db.lm2:17993](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17993)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_dbfbe2817adb86ab).

  <a id="reading-method-capi_dbfbe2817adb86ab"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\redisvAsyncCommand`](../../docs/core_catalog/bindings/db.lm2#L17819)

  Командные function для асинхронного context. Запишите команду в output buffer и зарегистрируйте предоставленный callback.

  **Форма вызова [`redisvAsyncCommand`](../../docs/core_catalog/bindings/db.lm2#L17819):**

  ```lm2
  db.redis\hiredis\redisvAsyncCommand(input_ac input_fn input_privdata input_format input_ap)
  ```

  **Реализация C:** [async.c:970](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.c&lang=ru#line-970)

  Источник: [async.h:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.h&lang=ru#line-141) · [LMX adapter: db.lm2:17804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17804) · [async.h:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.h&lang=ru#line-143) · [LMX adapter: db.lm2:17804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17804)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_22af62533c2900ae).

  <a id="reading-method-capi_22af62533c2900ae"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\redisvCommand`](../../docs/core_catalog/bindings/db.lm2#L18020)

  Отправьте команду Redis. В context блокировки это идентично вызову redisAppendCommand, за которым следует redisGetReply. function вернет NULL, если при выполнении запроса произошла ошибка, в противном случае она вернет ответ. В неблокирующем context это идентично вызову redisAppendCommand и всегда возвращает NULL.

  **Форма вызова [`redisvCommand`](../../docs/core_catalog/bindings/db.lm2#L18020):**

  ```lm2
  db.redis\hiredis\redisvCommand(input_c input_format input_ap)
  ```

  **Реализация C:** [hiredis.c:1211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-1211)

  Источник: [hiredis.h:350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=ru#line-350) · [LMX adapter: db.lm2:18007](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18007) · [hiredis.h:355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=ru#line-355) · [LMX adapter: db.lm2:18007](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18007)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_7574b3cb7b6069d2).

  <a id="reading-method-capi_7574b3cb7b6069d2"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\redisvFormatCommand`](../../docs/core_catalog/bindings/db.lm2#L18265)

  function форматирования команды согласно протоколу.

  **Форма вызова [`redisvFormatCommand`](../../docs/core_catalog/bindings/db.lm2#L18265):**

  ```lm2
  db.redis\hiredis\redisvFormatCommand(input_target input_format input_ap)
  ```

  **Реализация C:** [hiredis.c:323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-323)

  Источник: [hiredis.h:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=ru#line-139) · [LMX adapter: db.lm2:18255](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18255) · [hiredis.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=ru#line-140) · [LMX adapter: db.lm2:18255](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18255)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_1a0bf8e8a4c09416).

  <a id="reading-method-capi_1a0bf8e8a4c09416"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

<a id="example-capi_4a84191e1a0e863d"></a>
### Пример на LMX · `redisFormatSdsCommandArgv`

Подготовим команду Redis из одного слова `PING`. В `words` лежит указатель на строку, в `lengths` — число 4. Для результата выделим место под пустой указатель.

```lm2
PingLength:
    command :@db.redis\hiredis\sds
    const: words :@@char
    const: lengths :@size_t
    return: longlong
    run:
        count :int 1
        return: db.redis\hiredis\redisFormatSdsCommandArgv(command count words lengths)
```

Команда с полями длины и переносами строк занимает 14 байтов. После использования освободите строку через `redisFreeSdsCommand`.

[`redisFormatSdsCommandArgv`](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_4a84191e1a0e863d) · [Исходные данные](../../docs/core_catalog/bindings/databases_hiredis.help.lm2#L65) · [Проверка вызова](../../docs/core_catalog/bindings/databases_hiredis.help.lm2#L87)

**Практические примеры**

- [Разобрать ответ Redis по частям](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#scenario-more_data_hiredis_resp)

<a id="purpose-replies"></a>
## Ответы и разбор протокола

RESP-парсер принимает порции байтов и собирает дерево ответа. Численные помощники разбирают текстовые числа, а полученный ответ освобождают после чтения его полей.

### Чтение текстовых чисел

| Аргументы | Назначение и использование |
| --- | --- |
| `len`, `input`, `base`, `out`, `outcome`, `s`, `start`, `end` | Разбираемый диапазон текста, основание счисления и место результата. out/outcome возвращают значение и сведения о ходе преобразования; start/end задают границы диапазона. |

- [`db.redis\ffc_parse_double`](../../docs/core_catalog/bindings/db.lm2#L18763)

  **Форма вызова [`ffc_parse_double`](../../docs/core_catalog/bindings/db.lm2#L18763):**

  ```lm2
  db.redis\hiredis\ffc_parse_double(input_len input_input input_out)
  ```

  **Реализация в заголовке:** [ffc.h:3265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=ru#line-3265) · [LMX adapter: db.lm2:18754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18754)

  Источник: [ffc.h:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=ru#line-211) · [LMX adapter: db.lm2:18754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18754)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_40b401407505a808).

  <a id="reading-method-capi_40b401407505a808"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\ffc_parse_double_simple`](../../docs/core_catalog/bindings/db.lm2#L18779)

  Упрощенный API; в случае ошибки результатом будет 0.0, а не неинициализированный. Если результат равен нулю, он не будет записан в

  **Форма вызова [`ffc_parse_double_simple`](../../docs/core_catalog/bindings/db.lm2#L18779):**

  ```lm2
  db.redis\hiredis\ffc_parse_double_simple(input_len input_input input_outcome)
  ```

  **Реализация в заголовке:** [ffc.h:3269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=ru#line-3269) · [LMX adapter: db.lm2:18768](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18768)

  Источник: [ffc.h:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=ru#line-206) · [LMX adapter: db.lm2:18768](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18768) · [ffc.h:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=ru#line-210) · [LMX adapter: db.lm2:18768](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18768)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_1d9bc786dd3ccf3f).

  <a id="reading-method-capi_1d9bc786dd3ccf3f"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\ffc_parse_float`](../../docs/core_catalog/bindings/db.lm2#L18808)

  **Форма вызова [`ffc_parse_float`](../../docs/core_catalog/bindings/db.lm2#L18808):**

  ```lm2
  db.redis\hiredis\ffc_parse_float(input_len input_s input_out)
  ```

  **Реализация в заголовке:** [ffc.h:3288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=ru#line-3288) · [LMX adapter: db.lm2:18799](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18799)

  Источник: [ffc.h:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=ru#line-262) · [LMX adapter: db.lm2:18799](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18799)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_1f91e9b907ca0bc7).

  <a id="reading-method-capi_1f91e9b907ca0bc7"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\ffc_parse_float_simple`](../../docs/core_catalog/bindings/db.lm2#L18794)

  Упрощенный API; в случае ошибки результатом будет 0.0, а не неинициализированный. Если результат равен нулю, он не будет записан в

  **Форма вызова [`ffc_parse_float_simple`](../../docs/core_catalog/bindings/db.lm2#L18794):**

  ```lm2
  db.redis\hiredis\ffc_parse_float_simple(input_len input_s input_outcome)
  ```

  **Реализация в заголовке:** [ffc.h:3292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=ru#line-3292) · [LMX adapter: db.lm2:18783](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18783)

  Источник: [ffc.h:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=ru#line-257) · [LMX adapter: db.lm2:18783](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18783) · [ffc.h:261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=ru#line-261) · [LMX adapter: db.lm2:18783](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18783)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_51d67e7a15bf968f).

  <a id="reading-method-capi_51d67e7a15bf968f"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\ffc_parse_i32`](../../docs/core_catalog/bindings/db.lm2#L18701)

  **Форма вызова [`ffc_parse_i32`](../../docs/core_catalog/bindings/db.lm2#L18701):**

  ```lm2
  db.redis\hiredis\ffc_parse_i32(input_len input_input input_base input_out)
  ```

  **Реализация в заголовке:** [ffc.h:3315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=ru#line-3315) · [LMX adapter: db.lm2:18690](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18690)

  Источник: [ffc.h:268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=ru#line-268) · [LMX adapter: db.lm2:18690](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18690)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_c414a583cbf0fbd3).

  <a id="reading-method-capi_c414a583cbf0fbd3"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\ffc_parse_i32_simple`](../../docs/core_catalog/bindings/db.lm2#L18638)

  **Форма вызова [`ffc_parse_i32_simple`](../../docs/core_catalog/bindings/db.lm2#L18638):**

  ```lm2
  db.redis\hiredis\ffc_parse_i32_simple(input_len input_input input_base input_outcome)
  ```

  **Реализация в заголовке:** [ffc.h:3346](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=ru#line-3346) · [LMX adapter: db.lm2:18627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18627)

  Источник: [ffc.h:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=ru#line-277) · [LMX adapter: db.lm2:18627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18627)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_486ca6eb613bbb8b).

  <a id="reading-method-capi_486ca6eb613bbb8b"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\ffc_parse_i64`](../../docs/core_catalog/bindings/db.lm2#L18717)

  **Форма вызова [`ffc_parse_i64`](../../docs/core_catalog/bindings/db.lm2#L18717):**

  ```lm2
  db.redis\hiredis\ffc_parse_i64(input_len input_input input_base input_out)
  ```

  **Реализация в заголовке:** [ffc.h:3301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=ru#line-3301) · [LMX adapter: db.lm2:18706](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18706)

  Источник: [ffc.h:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=ru#line-266) · [LMX adapter: db.lm2:18706](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18706)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_44a0be4da138442c).

  <a id="reading-method-capi_44a0be4da138442c"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\ffc_parse_i64_simple`](../../docs/core_catalog/bindings/db.lm2#L18655)

  Упрощенный API; в случае ошибки результатом будет 0, а не неинициализированный. Если результат равен нулю, он не будет записан в

  **Форма вызова [`ffc_parse_i64_simple`](../../docs/core_catalog/bindings/db.lm2#L18655):**

  ```lm2
  db.redis\hiredis\ffc_parse_i64_simple(input_len input_input input_base input_outcome)
  ```

  **Реализация в заголовке:** [ffc.h:3330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=ru#line-3330) · [LMX adapter: db.lm2:18642](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18642)

  Источник: [ffc.h:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=ru#line-271) · [LMX adapter: db.lm2:18642](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18642) · [ffc.h:275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=ru#line-275) · [LMX adapter: db.lm2:18642](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18642)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_155d64650e0de4f0).

  <a id="reading-method-capi_155d64650e0de4f0"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\ffc_parse_json_number`](../../docs/core_catalog/bindings/db.lm2#L17188)

  **Форма вызова [`ffc_parse_json_number`](../../docs/core_catalog/bindings/db.lm2#L17188):**

  ```lm2
  db.redis\hiredis\ffc_parse_json_number(input_start input_end input_out)
  ```

  <a id="worked-capi_2ad69eaf16e0f6e6"></a>
  **Пример на LMX · `ffc_parse_json_number`**

  Соберём входные данные для `ffc_parse_json_number` в одном описании метода.

  ```lm2
  ReadFfcParseJsonNumber:
      const: start :@char
      const: end :@char
      givenOut :@db.redis\hiredis\ffc_json_number
      return: db.redis\hiredis\ffc_result
      run:
          return: db.redis\hiredis\ffc_parse_json_number(start end givenOut)
  ```

  При вызове `run` получим значение типа `ffc_result`. Его можно передать следующему методу с таким же типом входа.

  **Реализация в заголовке:** [ffc.h:3363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=ru#line-3363) · [LMX adapter: db.lm2:17180](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17180)

  Источник: [ffc.h:304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=ru#line-304) · [LMX adapter: db.lm2:17180](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17180)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_2ad69eaf16e0f6e6).

  <a id="reading-method-capi_2ad69eaf16e0f6e6"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\ffc_parse_options_default`](../../docs/core_catalog/bindings/db.lm2#L18826)

  раздел: разбор

  **Форма вызова [`ffc_parse_options_default`](../../docs/core_catalog/bindings/db.lm2#L18826):**

  ```lm2
  db.redis\hiredis\ffc_parse_options_default()
  ```

  **Реализация в заголовке:** [ffc.h:1226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=ru#line-1226) · [LMX adapter: db.lm2:18820](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18820)

  Источник: [ffc.h:1224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=ru#line-1224) · [LMX adapter: db.lm2:18820](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18820) · [ffc.h:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=ru#line-185) · [LMX adapter: db.lm2:18820](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18820)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_47c6178c8c2bca40).

  <a id="reading-method-capi_47c6178c8c2bca40"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\ffc_parse_u32`](../../docs/core_catalog/bindings/db.lm2#L18733)

  **Форма вызова [`ffc_parse_u32`](../../docs/core_catalog/bindings/db.lm2#L18733):**

  ```lm2
  db.redis\hiredis\ffc_parse_u32(input_len input_input input_base input_out)
  ```

  **Реализация в заголовке:** [ffc.h:3322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=ru#line-3322) · [LMX adapter: db.lm2:18722](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18722)

  Источник: [ffc.h:269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=ru#line-269) · [LMX adapter: db.lm2:18722](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18722)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_d416b928c9cdea1d).

  <a id="reading-method-capi_d416b928c9cdea1d"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\ffc_parse_u32_simple`](../../docs/core_catalog/bindings/db.lm2#L18670)

  **Форма вызова [`ffc_parse_u32_simple`](../../docs/core_catalog/bindings/db.lm2#L18670):**

  ```lm2
  db.redis\hiredis\ffc_parse_u32_simple(input_len input_input input_base input_outcome)
  ```

  **Реализация в заголовке:** [ffc.h:3354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=ru#line-3354) · [LMX adapter: db.lm2:18659](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18659)

  Источник: [ffc.h:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=ru#line-278) · [LMX adapter: db.lm2:18659](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18659)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_184dd47bcb413711).

  <a id="reading-method-capi_184dd47bcb413711"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\ffc_parse_u64`](../../docs/core_catalog/bindings/db.lm2#L18749)

  **Форма вызова [`ffc_parse_u64`](../../docs/core_catalog/bindings/db.lm2#L18749):**

  ```lm2
  db.redis\hiredis\ffc_parse_u64(input_len input_input input_base input_out)
  ```

  **Реализация в заголовке:** [ffc.h:3308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=ru#line-3308) · [LMX adapter: db.lm2:18738](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18738)

  Источник: [ffc.h:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=ru#line-267) · [LMX adapter: db.lm2:18738](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18738)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_014edf9043f2ce65).

  <a id="reading-method-capi_014edf9043f2ce65"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\ffc_parse_u64_simple`](../../docs/core_catalog/bindings/db.lm2#L18685)

  **Форма вызова [`ffc_parse_u64_simple`](../../docs/core_catalog/bindings/db.lm2#L18685):**

  ```lm2
  db.redis\hiredis\ffc_parse_u64_simple(input_len input_input input_base input_outcome)
  ```

  **Реализация в заголовке:** [ffc.h:3338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=ru#line-3338) · [LMX adapter: db.lm2:18674](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18674)

  Источник: [ffc.h:276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=ru#line-276) · [LMX adapter: db.lm2:18674](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18674)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_88b5858c0731f8fc).

  <a id="reading-method-capi_88b5858c0731f8fc"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

### Потоковый разбор RESP

| Аргументы | Назначение и использование |
| --- | --- |
| `r` | Объект выбранного API: синхронный/асинхронный клиент, RESP-reader, клиент/сервер APR Redis или итератор. Он хранит состояние между вызовами. |
| `buf`, `len`, `reply`, `fn` | Порция входных байтов с длиной; reply принимает сформированный ответ. fn задаёт фабрику объектов ответа, bufcap ограничивает доступный буфер. |

- [`db.redis\redisReaderCreate`](../../docs/core_catalog/bindings/db.lm2#L18849)

  **Форма вызова [`redisReaderCreate`](../../docs/core_catalog/bindings/db.lm2#L18849):**

  ```lm2
  db.redis\hiredis\redisReaderCreate()
  ```

  **Реализация C:** [hiredis.c:707](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-707)

  Источник: [hiredis.h:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=ru#line-134) · [LMX adapter: db.lm2:18844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18844)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_24f2ad1183e3ec27).

  <a id="reading-method-capi_24f2ad1183e3ec27"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\redisReaderCreateWithFunctions`](../../docs/core_catalog/bindings/db.lm2#L19488)

  Публичный API для анализатора протокола.

  **Форма вызова [`redisReaderCreateWithFunctions`](../../docs/core_catalog/bindings/db.lm2#L19488):**

  ```lm2
  db.redis\hiredis\redisReaderCreateWithFunctions(input_fn)
  ```

  <a id="worked-capi_b43120338b695dd9"></a>
  **Пример на LMX · `redisReaderCreateWithFunctions`**

  Сохраним адрес, возвращённый `redisReaderCreateWithFunctions`, и проверим его перед обращением к данным.

  ```lm2
  address :@db.redis\hiredis\redisReader db.redis\hiredis\redisReaderCreateWithFunctions(fn)
  hasAddress :int (address != 0)
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  **Реализация C:** [read.c:736](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fread.c&lang=ru#line-736)

  Источник: [read.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fread.h&lang=ru#line-120) · [LMX adapter: db.lm2:19482](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19482) · [read.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fread.h&lang=ru#line-121) · [LMX adapter: db.lm2:19482](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19482)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_b43120338b695dd9).

  <a id="reading-method-capi_b43120338b695dd9"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\redisReaderFeed`](../../docs/core_catalog/bindings/db.lm2#L18223)

  **Форма вызова [`redisReaderFeed`](../../docs/core_catalog/bindings/db.lm2#L18223):**

  ```lm2
  db.redis\hiredis\redisReaderFeed(input_r input_buf input_len)
  ```

  **Реализация C:** [read.c:789](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fread.c&lang=ru#line-789)

  Источник: [read.h:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fread.h&lang=ru#line-123) · [LMX adapter: db.lm2:18214](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18214)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_c5165d3c00919540).

  <a id="reading-method-capi_c5165d3c00919540"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

  <a id="scenario-more_data_hiredis_resp"></a>
  **Разобрать ответ Redis по частям**

  Передадим парсеру RESP, протокола Redis, массив со строкой name и числом 42. Разделим вход посреди последнего числа: до получения остатка законченного ответа ещё нет.

  ```lm3
  include: "../bindings/db.lm2"
  include: "../bindings/standard.lm2"
  include: "../bindings/extensions/databases_hiredis.lm2"

  HiredisResp:
      return: int
      run:
          reader :@db.redis\hiredis\redisReader db.redis\redisReaderCreate()
          decoded :@ 0
          standard.assert(reader != 0)
          standard.assert(db.redis\redisReaderFeed(reader, "*2\r\n$4\r\nname\r\n:4", 16) = databases_hiredis.REDIS_OK())
          standard.assert(db.redis\redisReaderGetReply(reader, @decoded) = databases_hiredis.REDIS_OK() && decoded = 0)
          standard.assert(db.redis\redisReaderFeed(reader, "2\r\n", 3) = databases_hiredis.REDIS_OK())
          standard.assert(db.redis\redisReaderGetReply(reader, @decoded) = databases_hiredis.REDIS_OK() && decoded != 0)
          reply :@databases_hiredis.Reply (cast: (@(databases_hiredis.Reply)) decoded)
          standard.assert(reply\type = databases_hiredis.REDIS_REPLY_ARRAY() && reply\elements = 2)
          standard.assert(reply\element[0]\type = databases_hiredis.REDIS_REPLY_STRING() && standard.strcmp(reply\element[0]\str, "name") = 0)
          standard.assert(reply\element[1]\type = databases_hiredis.REDIS_REPLY_INTEGER() && reply\element[1]\integer = 42)
          db.redis\freeReplyObject(reply)
          db.redis\redisReaderFree(reader)
          standard.puts("RESP reply: name, 42")
          return: 0
  ```

  После второй части получаем массив из двух элементов и проверяем их типы и значения. Освобождение ответа рекурсивно удаляет его элементы; затем освобождаем парсер.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_hiredis_resp.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_hiredis_resp.lm3&lang=ru&ref=main#line-1)

- [`db.redis\redisReaderFree`](../../docs/core_catalog/bindings/db.lm2#L19477)

  **Форма вызова [`redisReaderFree`](../../docs/core_catalog/bindings/db.lm2#L19477):**

  ```lm2
  db.redis\hiredis\redisReaderFree(input_r)
  ```

  **Реализация C:** [read.c:769](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fread.c&lang=ru#line-769)

  Источник: [read.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fread.h&lang=ru#line-122) · [LMX adapter: db.lm2:19473](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19473)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_4d82c0eef00b0154).

  <a id="reading-method-capi_4d82c0eef00b0154"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\redisReaderGetReply`](../../docs/core_catalog/bindings/db.lm2#L18235)

  **Форма вызова [`redisReaderGetReply`](../../docs/core_catalog/bindings/db.lm2#L18235):**

  ```lm2
  db.redis\hiredis\redisReaderGetReply(input_r input_reply)
  ```

  **Реализация C:** [read.c:820](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fread.c&lang=ru#line-820)

  Источник: [read.h:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fread.h&lang=ru#line-124) · [LMX adapter: db.lm2:18228](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18228)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_79e1f0601dcfe170).

  <a id="reading-method-capi_79e1f0601dcfe170"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

### Ответы и передача входных байтов

| Аргументы | Назначение и использование |
| --- | --- |
| `c`, `ac` | Объект выбранного API: синхронный/асинхронный клиент, RESP-reader, клиент/сервер APR Redis или итератор. Он хранит состояние между вызовами. |
| `privdata`, `data`, `userdata`, `arg`, `watcher`, `el` | Callback, его пользовательские данные и цикл событий. Асинхронный клиент вызывает обработчик после события или получения ответа. |
| `reply`, `buf`, `bufcap` | Порция входных байтов с длиной; reply принимает сформированный ответ. fn задаёт фабрику объектов ответа, bufcap ограничивает доступный буфер. |

- [`db.redis\freeReplyObject`](../../docs/core_catalog/bindings/db.lm2#L19164)

  function освобождения object ответа Hiredis возвращается по умолчанию.

  **Фрагмент исходного примера:**

  ```c

  if (reply->type == REDIS_REPLY_INTEGER) {
      printf("%s reply: %lld\n", argv[0], reply->integer);
  }

  freeReplyObject(reply);

  /* Clean up */
  for (size_t i = 2; i < (n + 2); i++) {
      free(argv[i]);
  }

  free(argv);
  ```

  Укажите адрес и порт Redis либо сокет Unix. По умолчанию используется 127.0.0.1:6379. Лицензия примера — BSD-3-Clause.

  **Форма вызова [`freeReplyObject`](../../docs/core_catalog/bindings/db.lm2#L19164):**

  ```lm2
  db.redis\hiredis\freeReplyObject(input_reply)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Освободить object ответа

  </details>

  **Реализация C:** [hiredis.c:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-91)

  Источник: [hiredis.c:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-90) · [hiredis.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=ru#line-136) · [LMX adapter: db.lm2:19159](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19159)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_622ed1acc07f52ac).

  <a id="reading-method-capi_622ed1acc07f52ac"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\redisAeAddRead`](../../docs/core_catalog/bindings/db.lm2#L18937)

  **Форма вызова [`redisAeAddRead`](../../docs/core_catalog/bindings/db.lm2#L18937):**

  ```lm2
  db.redis\hiredis\redisAeAddRead(input_privdata)
  ```

  **Реализация в заголовке:** [ae.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fae.h&lang=ru#line-59) · [LMX adapter: db.lm2:18933](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18933)

  Источник: [ae.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fae.h&lang=ru#line-59) · [LMX adapter: db.lm2:18933](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18933)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_7662d148aeb4ac9f).

  <a id="reading-method-capi_7662d148aeb4ac9f"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\redisAeDelRead`](../../docs/core_catalog/bindings/db.lm2#L18952)

  **Форма вызова [`redisAeDelRead`](../../docs/core_catalog/bindings/db.lm2#L18952):**

  ```lm2
  db.redis\hiredis\redisAeDelRead(input_privdata)
  ```

  **Реализация в заголовке:** [ae.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fae.h&lang=ru#line-68) · [LMX adapter: db.lm2:18933](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18933)

  Источник: [ae.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fae.h&lang=ru#line-68) · [LMX adapter: db.lm2:18933](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18933)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_ab61925b09a6219d).

  <a id="reading-method-capi_ab61925b09a6219d"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\redisAeReadEvent`](../../docs/core_catalog/bindings/db.lm2#L17597)

  **Форма вызова [`redisAeReadEvent`](../../docs/core_catalog/bindings/db.lm2#L17597):**

  ```lm2
  db.redis\hiredis\redisAeReadEvent(input_el input_fd input_privdata input_mask)
  ```

  **Реализация в заголовке:** [ae.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fae.h&lang=ru#line-45) · [LMX adapter: db.lm2:17587](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17587)

  Источник: [ae.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fae.h&lang=ru#line-45) · [LMX adapter: db.lm2:17587](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17587)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_7475fa512fa446ec).

  <a id="reading-method-capi_7475fa512fa446ec"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\redisAsyncHandleRead`](../../docs/core_catalog/bindings/db.lm2#L19363)

  Обрабатывать события чтения/записи.

  **Форма вызова [`redisAsyncHandleRead`](../../docs/core_catalog/bindings/db.lm2#L19363):**

  ```lm2
  db.redis\hiredis\redisAsyncHandleRead(input_ac)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эту function следует вызывать, когда socket доступен для чтения.
  Он обрабатывает все ответы, которые можно прочитать, и выполняет их callback.

  </details>

  **Реализация C:** [async.c:724](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.c&lang=ru#line-724)

  Источник: [async.c:721](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.c&lang=ru#line-721) · [async.h:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.h&lang=ru#line-134) · [LMX adapter: db.lm2:19341](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19341)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_3ec6cf1138b5bda5).

  <a id="reading-method-capi_3ec6cf1138b5bda5"></a>

  [По теме: Как event loop и asynchronous I/O позволяют продолжать работу](../read.html?doc=html/reading/events-async.ru.md&lang=ru)

- [`db.redis\redisAsyncRead`](../../docs/core_catalog/bindings/db.lm2#L19378)

  **Форма вызова [`redisAsyncRead`](../../docs/core_catalog/bindings/db.lm2#L19378):**

  ```lm2
  db.redis\hiredis\redisAsyncRead(input_ac)
  ```

  **Реализация C:** [async.c:709](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.c&lang=ru#line-709)

  Источник: [async.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.h&lang=ru#line-138) · [LMX adapter: db.lm2:19341](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19341)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_e069a9fa84543ce1).

  <a id="reading-method-capi_e069a9fa84543ce1"></a>

  [По теме: Как event loop и asynchronous I/O позволяют продолжать работу](../read.html?doc=html/reading/events-async.ru.md&lang=ru)

- [`db.redis\redisBufferRead`](../../docs/core_catalog/bindings/db.lm2#L19395)

  Используйте эту function для обработки события чтения дескриптора. Он попытается прочитать несколько byte из socket и передать их анализатору ответа.

  **Форма вызова [`redisBufferRead`](../../docs/core_catalog/bindings/db.lm2#L19395):**

  ```lm2
  db.redis\hiredis\redisBufferRead(input_c)
  ```

  <a id="worked-capi_0105c75108213bcd"></a>
  **Пример на LMX · `redisBufferRead`**

  Сверим ответ `redisBufferRead` с контрольным значением `expected` того же типа.

  ```lm2
  int:
      observed := db.redis\hiredis\redisBufferRead(c), matches := observed = expected
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  После вызова этой function вы можете использовать redisGetReplyFromReader, чтобы узнать, доступен ли ответ.

  </details>

  **Реализация C:** [hiredis.c:983](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-983)

  Источник: [hiredis.c:978](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-978) · [hiredis.h:330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=ru#line-330) · [LMX adapter: db.lm2:19388](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19388)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_0105c75108213bcd).

  <a id="reading-method-capi_0105c75108213bcd"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\redisGetReply`](../../docs/core_catalog/bindings/db.lm2#L18170)

  В context блокировки эта function сначала проверяет, есть ли неиспользованные ответы для возврата, и возвращает один, если да. В противном случае он сбрасывает output buffer в socket и читает до тех пор, пока не получит ответ. В неблокирующем context он будет возвращать неиспользованные ответы до тех пор, пока их больше не останется.

  **Форма вызова [`redisGetReply`](../../docs/core_catalog/bindings/db.lm2#L18170):**

  ```lm2
  db.redis\hiredis\redisGetReply(input_c input_reply)
  ```

  <a id="worked-capi_f7ac7d2f306ce3e6"></a>
  **Пример на LMX · `redisGetReply`**

  Фрагмент ставит один GET и забирает первый reply.

  ```lm2
  connection := db.redis\hiredis\redisConnect("127.0.0.1" 6379)
  get :[]uchar [71 69 84]
  keyName :[]uchar [109 111 111 110 58 110 97 109 101]
  argv :[2]@uchar [@get[0] @keyName[0]]
  lengths :[2]size_t [3 9]

  db.redis\hiredis\redisAppendCommandArgv(connection 2 @argv[0] @lengths[0])
  reply :@
  db.redis\hiredis\redisGetReply(connection @reply)
  ```

  При успехе приходит reply первого command. Для второго нужен следующий get; каждый полученный reply освобождают через freeReplyObject после использования.

  **Реализация C:** [hiredis.c:1073](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-1073)

  Источник: [hiredis.h:333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=ru#line-333) · [LMX adapter: db.lm2:18160](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18160) · [hiredis.h:337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=ru#line-337) · [LMX adapter: db.lm2:18160](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18160)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_f7ac7d2f306ce3e6).

  <a id="reading-method-capi_f7ac7d2f306ce3e6"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\redisGetReplyFromReader`](../../docs/core_catalog/bindings/db.lm2#L18177)

  Получите ответ от нашего читателя или укажите ошибку в context.

  **Форма вызова [`redisGetReplyFromReader`](../../docs/core_catalog/bindings/db.lm2#L18177):**

  ```lm2
  db.redis\hiredis\redisGetReplyFromReader(input_c input_reply)
  ```

  **Реализация C:** [hiredis.c:1052](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-1052)

  Источник: [hiredis.c:1051](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-1051) · [hiredis.h:338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=ru#line-338) · [LMX adapter: db.lm2:18160](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18160)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_fa0c23fefdb1d5e7).

  <a id="reading-method-capi_fa0c23fefdb1d5e7"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\redisIvykisAddRead`](../../docs/core_catalog/bindings/db.lm2#L18962)

  **Форма вызова [`redisIvykisAddRead`](../../docs/core_catalog/bindings/db.lm2#L18962):**

  ```lm2
  db.redis\hiredis\redisIvykisAddRead(input_privdata)
  ```

  **Реализация в заголовке:** [ivykis.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fivykis.h&lang=ru#line-22) · [LMX adapter: db.lm2:18933](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18933)

  Источник: [ivykis.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fivykis.h&lang=ru#line-22) · [LMX adapter: db.lm2:18933](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18933)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_6d2b8c8fc8f22c10).

  <a id="reading-method-capi_6d2b8c8fc8f22c10"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\redisIvykisDelRead`](../../docs/core_catalog/bindings/db.lm2#L18977)

  **Форма вызова [`redisIvykisDelRead`](../../docs/core_catalog/bindings/db.lm2#L18977):**

  ```lm2
  db.redis\hiredis\redisIvykisDelRead(input_privdata)
  ```

  **Реализация в заголовке:** [ivykis.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fivykis.h&lang=ru#line-27) · [LMX adapter: db.lm2:18933](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18933)

  Источник: [ivykis.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fivykis.h&lang=ru#line-27) · [LMX adapter: db.lm2:18933](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18933)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_f15ba7c54ba3f3dd).

  <a id="reading-method-capi_f15ba7c54ba3f3dd"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\redisIvykisReadEvent`](../../docs/core_catalog/bindings/db.lm2#L18896)

  **Форма вызова [`redisIvykisReadEvent`](../../docs/core_catalog/bindings/db.lm2#L18896):**

  ```lm2
  db.redis\hiredis\redisIvykisReadEvent(input_arg)
  ```

  **Реализация в заголовке:** [ivykis.h:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fivykis.h&lang=ru#line-12) · [LMX adapter: db.lm2:18892](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18892)

  Источник: [ivykis.h:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fivykis.h&lang=ru#line-12) · [LMX adapter: db.lm2:18892](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18892)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_dc3a8b21b9b1293c).

  <a id="reading-method-capi_dc3a8b21b9b1293c"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\redisLibevAddRead`](../../docs/core_catalog/bindings/db.lm2#L18987)

  **Форма вызова [`redisLibevAddRead`](../../docs/core_catalog/bindings/db.lm2#L18987):**

  ```lm2
  db.redis\hiredis\redisLibevAddRead(input_privdata)
  ```

  **Реализация в заголовке:** [libev.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibev.h&lang=ru#line-67) · [LMX adapter: db.lm2:18933](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18933)

  Источник: [libev.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibev.h&lang=ru#line-67) · [LMX adapter: db.lm2:18933](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18933)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_02a4049c28ffb981).

  <a id="reading-method-capi_02a4049c28ffb981"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\redisLibevDelRead`](../../docs/core_catalog/bindings/db.lm2#L19002)

  **Форма вызова [`redisLibevDelRead`](../../docs/core_catalog/bindings/db.lm2#L19002):**

  ```lm2
  db.redis\hiredis\redisLibevDelRead(input_privdata)
  ```

  **Реализация в заголовке:** [libev.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibev.h&lang=ru#line-78) · [LMX adapter: db.lm2:18933](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18933)

  Источник: [libev.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibev.h&lang=ru#line-78) · [LMX adapter: db.lm2:18933](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18933)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_fc3a4bc04700f739).

  <a id="reading-method-capi_fc3a4bc04700f739"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\redisLibevReadEvent`](../../docs/core_catalog/bindings/db.lm2#L17432)

  **Форма вызова [`redisLibevReadEvent`](../../docs/core_catalog/bindings/db.lm2#L17432):**

  ```lm2
  db.redis\hiredis\redisLibevReadEvent(input_watcher input_revents)
  ```

  **Реализация в заголовке:** [libev.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibev.h&lang=ru#line-47) · [LMX adapter: db.lm2:17426](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17426)

  Источник: [libev.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibev.h&lang=ru#line-47) · [LMX adapter: db.lm2:17426](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17426)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_8556d3d5c1bc4691).

  <a id="reading-method-capi_8556d3d5c1bc4691"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\redisLibeventAddRead`](../../docs/core_catalog/bindings/db.lm2#L19017)

  **Форма вызова [`redisLibeventAddRead`](../../docs/core_catalog/bindings/db.lm2#L19017):**

  ```lm2
  db.redis\hiredis\redisLibeventAddRead(input_privdata)
  ```

  **Реализация в заголовке:** [libevent.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibevent.h&lang=ru#line-106) · [LMX adapter: db.lm2:18933](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18933)

  Источник: [libevent.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibevent.h&lang=ru#line-106) · [LMX adapter: db.lm2:18933](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18933)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_5c09ff19cea7bfc0).

  <a id="reading-method-capi_5c09ff19cea7bfc0"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\redisLibeventDelRead`](../../docs/core_catalog/bindings/db.lm2#L19032)

  **Форма вызова [`redisLibeventDelRead`](../../docs/core_catalog/bindings/db.lm2#L19032):**

  ```lm2
  db.redis\hiredis\redisLibeventDelRead(input_privdata)
  ```

  **Реализация в заголовке:** [libevent.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibevent.h&lang=ru#line-110) · [LMX adapter: db.lm2:18933](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18933)

  Источник: [libevent.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibevent.h&lang=ru#line-110) · [LMX adapter: db.lm2:18933](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18933)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_bfd091d35727bf0c).

  <a id="reading-method-capi_bfd091d35727bf0c"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\redisLibhvAddRead`](../../docs/core_catalog/bindings/db.lm2#L19042)

  **Форма вызова [`redisLibhvAddRead`](../../docs/core_catalog/bindings/db.lm2#L19042):**

  ```lm2
  db.redis\hiredis\redisLibhvAddRead(input_privdata)
  ```

  **Реализация в заголовке:** [libhv.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibhv.h&lang=ru#line-25) · [LMX adapter: db.lm2:18933](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18933)

  Источник: [libhv.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibhv.h&lang=ru#line-25) · [LMX adapter: db.lm2:18933](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18933)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_0fa11ede812434e4).

  <a id="reading-method-capi_0fa11ede812434e4"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\redisLibhvDelRead`](../../docs/core_catalog/bindings/db.lm2#L19057)

  **Форма вызова [`redisLibhvDelRead`](../../docs/core_catalog/bindings/db.lm2#L19057):**

  ```lm2
  db.redis\hiredis\redisLibhvDelRead(input_privdata)
  ```

  **Реализация в заголовке:** [libhv.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibhv.h&lang=ru#line-30) · [LMX adapter: db.lm2:18933](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18933)

  Источник: [libhv.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibhv.h&lang=ru#line-30) · [LMX adapter: db.lm2:18933](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18933)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_7422f34038b6941d).

  <a id="reading-method-capi_7422f34038b6941d"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\redisLibsdeventAddRead`](../../docs/core_catalog/bindings/db.lm2#L19172)

  **Форма вызова [`redisLibsdeventAddRead`](../../docs/core_catalog/bindings/db.lm2#L19172):**

  ```lm2
  db.redis\hiredis\redisLibsdeventAddRead(input_userdata)
  ```

  **Реализация в заголовке:** [libsdevent.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibsdevent.h&lang=ru#line-66) · [LMX adapter: db.lm2:19168](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19168)

  Источник: [libsdevent.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibsdevent.h&lang=ru#line-66) · [LMX adapter: db.lm2:19168](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19168)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_39983d8dd78b434c).

  <a id="reading-method-capi_39983d8dd78b434c"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\redisLibsdeventDelRead`](../../docs/core_catalog/bindings/db.lm2#L19187)

  **Форма вызова [`redisLibsdeventDelRead`](../../docs/core_catalog/bindings/db.lm2#L19187):**

  ```lm2
  db.redis\hiredis\redisLibsdeventDelRead(input_userdata)
  ```

  **Реализация в заголовке:** [libsdevent.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibsdevent.h&lang=ru#line-82) · [LMX adapter: db.lm2:19168](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19168)

  Источник: [libsdevent.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibsdevent.h&lang=ru#line-82) · [LMX adapter: db.lm2:19168](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19168)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_fc13878078c43c12).

  <a id="reading-method-capi_fc13878078c43c12"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\redisLibuvAddRead`](../../docs/core_catalog/bindings/db.lm2#L19067)

  **Форма вызова [`redisLibuvAddRead`](../../docs/core_catalog/bindings/db.lm2#L19067):**

  ```lm2
  db.redis\hiredis\redisLibuvAddRead(input_privdata)
  ```

  **Реализация в заголовке:** [libuv.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibuv.h&lang=ru#line-30) · [LMX adapter: db.lm2:18933](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18933)

  Источник: [libuv.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibuv.h&lang=ru#line-30) · [LMX adapter: db.lm2:18933](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18933)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_11147d9c163b7a08).

  <a id="reading-method-capi_11147d9c163b7a08"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\redisLibuvDelRead`](../../docs/core_catalog/bindings/db.lm2#L19082)

  **Форма вызова [`redisLibuvDelRead`](../../docs/core_catalog/bindings/db.lm2#L19082):**

  ```lm2
  db.redis\hiredis\redisLibuvDelRead(input_privdata)
  ```

  **Реализация в заголовке:** [libuv.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibuv.h&lang=ru#line-43) · [LMX adapter: db.lm2:18933](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18933)

  Источник: [libuv.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibuv.h&lang=ru#line-43) · [LMX adapter: db.lm2:18933](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18933)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_19d5e8b55e0611ec).

  <a id="reading-method-capi_19d5e8b55e0611ec"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\redisMacOSAddRead`](../../docs/core_catalog/bindings/db.lm2#L19092)

  **Форма вызова [`redisMacOSAddRead`](../../docs/core_catalog/bindings/db.lm2#L19092):**

  ```lm2
  db.redis\hiredis\redisMacOSAddRead(input_privdata)
  ```

  **Реализация в заголовке:** [macosx.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fmacosx.h&lang=ru#line-63) · [LMX adapter: db.lm2:18933](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18933)

  Источник: [macosx.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fmacosx.h&lang=ru#line-63) · [LMX adapter: db.lm2:18933](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18933)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_93e33681b3af9750).

  <a id="reading-method-capi_93e33681b3af9750"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\redisMacOSDelRead`](../../docs/core_catalog/bindings/db.lm2#L19107)

  **Форма вызова [`redisMacOSDelRead`](../../docs/core_catalog/bindings/db.lm2#L19107):**

  ```lm2
  db.redis\hiredis\redisMacOSDelRead(input_privdata)
  ```

  **Реализация в заголовке:** [macosx.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fmacosx.h&lang=ru#line-68) · [LMX adapter: db.lm2:18933](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18933)

  Источник: [macosx.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fmacosx.h&lang=ru#line-68) · [LMX adapter: db.lm2:18933](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18933)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_c0622d992e302e6d).

  <a id="reading-method-capi_c0622d992e302e6d"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\redisModuleAddRead`](../../docs/core_catalog/bindings/db.lm2#L19117)

  **Форма вызова [`redisModuleAddRead`](../../docs/core_catalog/bindings/db.lm2#L19117):**

  ```lm2
  db.redis\hiredis\redisModuleAddRead(input_privdata)
  ```

  **Реализация в заголовке:** [redismoduleapi.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fredismoduleapi.h&lang=ru#line-36) · [LMX adapter: db.lm2:18933](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18933)

  Источник: [redismoduleapi.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fredismoduleapi.h&lang=ru#line-36) · [LMX adapter: db.lm2:18933](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18933)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_1ad03d3962b1d439).

  <a id="reading-method-capi_1ad03d3962b1d439"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\redisModuleDelRead`](../../docs/core_catalog/bindings/db.lm2#L19132)

  **Форма вызова [`redisModuleDelRead`](../../docs/core_catalog/bindings/db.lm2#L19132):**

  ```lm2
  db.redis\hiredis\redisModuleDelRead(input_privdata)
  ```

  **Реализация в заголовке:** [redismoduleapi.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fredismoduleapi.h&lang=ru#line-44) · [LMX adapter: db.lm2:18933](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18933)

  Источник: [redismoduleapi.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fredismoduleapi.h&lang=ru#line-44) · [LMX adapter: db.lm2:18933](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18933)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_058c456774b376fc).

  <a id="reading-method-capi_058c456774b376fc"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\redisModuleReadEvent`](../../docs/core_catalog/bindings/db.lm2#L17414)

  **Форма вызова [`redisModuleReadEvent`](../../docs/core_catalog/bindings/db.lm2#L17414):**

  ```lm2
  db.redis\hiredis\redisModuleReadEvent(input_fd input_privdata input_mask)
  ```

  **Реализация в заголовке:** [redismoduleapi.h:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fredismoduleapi.h&lang=ru#line-20) · [LMX adapter: db.lm2:17406](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17406)

  Источник: [redismoduleapi.h:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fredismoduleapi.h&lang=ru#line-20) · [LMX adapter: db.lm2:17406](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17406)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_6a2392adc836261a).

  <a id="reading-method-capi_6a2392adc836261a"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\redisNetRead`](../../docs/core_catalog/bindings/db.lm2#L18104)

  **Форма вызова [`redisNetRead`](../../docs/core_catalog/bindings/db.lm2#L18104):**

  ```lm2
  db.redis\hiredis\redisNetRead(input_c input_buf input_bufcap)
  ```

  **Реализация C:** [net.c:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fnet.c&lang=ru#line-83)

  Источник: [net.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fnet.h&lang=ru#line-41) · [LMX adapter: db.lm2:18095](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18095)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_596f8725306fd670).

  <a id="reading-method-capi_596f8725306fd670"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\redisPollAddRead`](../../docs/core_catalog/bindings/db.lm2#L18909)

  **Форма вызова [`redisPollAddRead`](../../docs/core_catalog/bindings/db.lm2#L18909):**

  ```lm2
  db.redis\hiredis\redisPollAddRead(input_data)
  ```

  **Реализация в заголовке:** [poll.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fpoll.h&lang=ru#line-129) · [LMX adapter: db.lm2:18905](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18905)

  Источник: [poll.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fpoll.h&lang=ru#line-129) · [LMX adapter: db.lm2:18905](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18905)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_43dd209abb78b890).

  <a id="reading-method-capi_43dd209abb78b890"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\redisPollDelRead`](../../docs/core_catalog/bindings/db.lm2#L18924)

  **Форма вызова [`redisPollDelRead`](../../docs/core_catalog/bindings/db.lm2#L18924):**

  ```lm2
  db.redis\hiredis\redisPollDelRead(input_data)
  ```

  **Реализация в заголовке:** [poll.h:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fpoll.h&lang=ru#line-134) · [LMX adapter: db.lm2:18905](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18905)

  Источник: [poll.h:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fpoll.h&lang=ru#line-134) · [LMX adapter: db.lm2:18905](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18905)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_9a7aa526e2cc8594).

  <a id="reading-method-capi_9a7aa526e2cc8594"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\redis_source_add_read`](../../docs/core_catalog/bindings/db.lm2#L16925)

  **Форма вызова [`redis_source_add_read`](../../docs/core_catalog/bindings/db.lm2#L16925):**

  ```lm2
  db.redis\hiredis\redis_source_add_read(input_data)
  ```

  **Реализация в заголовке:** [glib.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fglib.h&lang=ru#line-17) · [LMX adapter: db.lm2:16921](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16921)

  Источник: [glib.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fglib.h&lang=ru#line-17) · [LMX adapter: db.lm2:16921](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16921)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_e21ced71d3f77542).

  <a id="reading-method-capi_e21ced71d3f77542"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\redis_source_del_read`](../../docs/core_catalog/bindings/db.lm2#L16940)

  **Форма вызова [`redis_source_del_read`](../../docs/core_catalog/bindings/db.lm2#L16940):**

  ```lm2
  db.redis\hiredis\redis_source_del_read(input_data)
  ```

  **Реализация в заголовке:** [glib.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fglib.h&lang=ru#line-26) · [LMX adapter: db.lm2:16921](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16921)

  Источник: [glib.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fglib.h&lang=ru#line-26) · [LMX adapter: db.lm2:16921](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16921)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_41b5d1a93d1a3243).

  <a id="reading-method-capi_41b5d1a93d1a3243"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

<a id="purpose-async"></a>
## Асинхронные события и callback

Adapter цикла событий регистрирует чтение, запись и таймеры для асинхронного контекста. Обработчики вызываются циклом событий, а освобождение контекста должно учитывать зарегистрированные события.

| Аргументы | Назначение и использование |
| --- | --- |
| `ac`, `c` | Объект выбранного API: синхронный/асинхронный клиент, RESP-reader, клиент/сервер APR Redis или итератор. Он хранит состояние между вызовами. |
| `timeout`, `tv`, `events`, `revents` | Настройки соединения и ожидания. tv/timeout используют предусмотренную API структуру времени, interval_ms — миллисекунды, usec — микросекунды; маски событий выбирают чтение/запись. |
| `privdata`, `data`, `userdata`, `fn`, `arg`, `watcher`, `el`, `base` | Callback, его пользовательские данные и цикл событий. Асинхронный клиент вызывает обработчик после события или получения ответа. |

- [`db.redis\on_handle_close`](../../docs/core_catalog/bindings/db.lm2#L19528)

  **Форма вызова [`on_handle_close`](../../docs/core_catalog/bindings/db.lm2#L19528):**

  ```lm2
  db.redis\hiredis\on_handle_close(input_handle)
  ```

  **Реализация в заголовке:** [libuv.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibuv.h&lang=ru#line-91) · [LMX adapter: db.lm2:19524](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19524)

  Источник: [libuv.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibuv.h&lang=ru#line-91) · [LMX adapter: db.lm2:19524](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19524)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_7fd1700a46455e14).

  <a id="reading-method-capi_7fd1700a46455e14"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\redisAeWriteEvent`](../../docs/core_catalog/bindings/db.lm2#L17605)

  **Форма вызова [`redisAeWriteEvent`](../../docs/core_catalog/bindings/db.lm2#L17605):**

  ```lm2
  db.redis\hiredis\redisAeWriteEvent(input_el input_fd input_privdata input_mask)
  ```

  **Реализация в заголовке:** [ae.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fae.h&lang=ru#line-52) · [LMX adapter: db.lm2:17587](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17587)

  Источник: [ae.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fae.h&lang=ru#line-52) · [LMX adapter: db.lm2:17587](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17587)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_5638c67dfc8c135e).

  <a id="reading-method-capi_5638c67dfc8c135e"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\redisAsyncFree`](../../docs/core_catalog/bindings/db.lm2#L19357)

  Освободите асинхронный context. Когда эта function вызывается из callback, управление необходимо вернуть в redisProcessCallbacks() перед фактическим освобождением. Для этого в context устанавливается flag, который подхватывается function redisProcessCallbacks(). В противном случае context немедленно освобождается.

  **Форма вызова [`redisAsyncFree`](../../docs/core_catalog/bindings/db.lm2#L19357):**

  ```lm2
  db.redis\hiredis\redisAsyncFree(input_ac)
  ```

  **Реализация C:** [async.c:415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.c&lang=ru#line-415)

  Источник: [async.c:411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.c&lang=ru#line-411) · [async.h:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.h&lang=ru#line-132) · [LMX adapter: db.lm2:19341](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19341)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_90ab66d82a8938c0).

  <a id="reading-method-capi_90ab66d82a8938c0"></a>

  [По теме: Как event loop и asynchronous I/O позволяют продолжать работу](../read.html?doc=html/reading/events-async.ru.md&lang=ru)

- [`db.redis\redisAsyncHandleWrite`](../../docs/core_catalog/bindings/db.lm2#L19373)

  **Форма вызова [`redisAsyncHandleWrite`](../../docs/core_catalog/bindings/db.lm2#L19373):**

  ```lm2
  db.redis\hiredis\redisAsyncHandleWrite(input_ac)
  ```

  **Реализация C:** [async.c:759](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.c&lang=ru#line-759)

  Источник: [async.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.h&lang=ru#line-136) · [LMX adapter: db.lm2:19341](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19341)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_d0b3b4254736f724).

  <a id="reading-method-capi_d0b3b4254736f724"></a>

  [По теме: Как event loop и asynchronous I/O позволяют продолжать работу](../read.html?doc=html/reading/events-async.ru.md&lang=ru)

- [`db.redis\redisAsyncSetPushCallback`](../../docs/core_catalog/bindings/db.lm2#L17781)

  **Форма вызова [`redisAsyncSetPushCallback`](../../docs/core_catalog/bindings/db.lm2#L17781):**

  ```lm2
  db.redis\hiredis\redisAsyncSetPushCallback(input_ac input_fn)
  ```

  **Реализация C:** [async.c:1011](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.c&lang=ru#line-1011)

  Источник: [async.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.h&lang=ru#line-129) · [LMX adapter: db.lm2:17774](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17774)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_a64d0373cb5c13d2).

  <a id="reading-method-capi_a64d0373cb5c13d2"></a>

  [По теме: Как event loop и asynchronous I/O позволяют продолжать работу](../read.html?doc=html/reading/events-async.ru.md&lang=ru)

- [`db.redis\redisAsyncWrite`](../../docs/core_catalog/bindings/db.lm2#L19383)

  **Форма вызова [`redisAsyncWrite`](../../docs/core_catalog/bindings/db.lm2#L19383):**

  ```lm2
  db.redis\hiredis\redisAsyncWrite(input_ac)
  ```

  **Реализация C:** [async.c:741](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.c&lang=ru#line-741)

  Источник: [async.h:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.h&lang=ru#line-139) · [LMX adapter: db.lm2:19341](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19341)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_a69c5aa3d3c638dc).

  <a id="reading-method-capi_a69c5aa3d3c638dc"></a>

  [По теме: Как event loop и asynchronous I/O позволяют продолжать работу](../read.html?doc=html/reading/events-async.ru.md&lang=ru)

- [`db.redis\redisIvykisWriteEvent`](../../docs/core_catalog/bindings/db.lm2#L18901)

  **Форма вызова [`redisIvykisWriteEvent`](../../docs/core_catalog/bindings/db.lm2#L18901):**

  ```lm2
  db.redis\hiredis\redisIvykisWriteEvent(input_arg)
  ```

  **Реализация в заголовке:** [ivykis.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fivykis.h&lang=ru#line-17) · [LMX adapter: db.lm2:18892](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18892)

  Источник: [ivykis.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fivykis.h&lang=ru#line-17) · [LMX adapter: db.lm2:18892](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18892)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_930d0977ca12c002).

  <a id="reading-method-capi_930d0977ca12c002"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\redisLibevWriteEvent`](../../docs/core_catalog/bindings/db.lm2#L17438)

  **Форма вызова [`redisLibevWriteEvent`](../../docs/core_catalog/bindings/db.lm2#L17438):**

  ```lm2
  db.redis\hiredis\redisLibevWriteEvent(input_watcher input_revents)
  ```

  **Реализация в заголовке:** [libev.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibev.h&lang=ru#line-57) · [LMX adapter: db.lm2:17426](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17426)

  Источник: [libev.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibev.h&lang=ru#line-57) · [LMX adapter: db.lm2:17426](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17426)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_cd6cf4616ddb9db4).

  <a id="reading-method-capi_cd6cf4616ddb9db4"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\redisLibeventAddWrite`](../../docs/core_catalog/bindings/db.lm2#L19022)

  **Форма вызова [`redisLibeventAddWrite`](../../docs/core_catalog/bindings/db.lm2#L19022):**

  ```lm2
  db.redis\hiredis\redisLibeventAddWrite(input_privdata)
  ```

  **Реализация в заголовке:** [libevent.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibevent.h&lang=ru#line-114) · [LMX adapter: db.lm2:18933](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18933)

  Источник: [libevent.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibevent.h&lang=ru#line-114) · [LMX adapter: db.lm2:18933](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18933)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_af62d21f7f06c418).

  <a id="reading-method-capi_af62d21f7f06c418"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\redisLibeventAttach`](../../docs/core_catalog/bindings/db.lm2#L17887)

  **Форма вызова [`redisLibeventAttach`](../../docs/core_catalog/bindings/db.lm2#L17887):**

  ```lm2
  db.redis\hiredis\redisLibeventAttach(input_ac input_base)
  ```

  **Реализация в заголовке:** [libevent.h:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibevent.h&lang=ru#line-146) · [LMX adapter: db.lm2:17880](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17880)

  Источник: [libevent.h:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibevent.h&lang=ru#line-146) · [LMX adapter: db.lm2:17880](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17880)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_c6e4e6e5477893e9).

  <a id="reading-method-capi_c6e4e6e5477893e9"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\redisLibeventCleanup`](../../docs/core_catalog/bindings/db.lm2#L19027)

  **Форма вызова [`redisLibeventCleanup`](../../docs/core_catalog/bindings/db.lm2#L19027):**

  ```lm2
  db.redis\hiredis\redisLibeventCleanup(input_privdata)
  ```

  **Реализация в заголовке:** [libevent.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibevent.h&lang=ru#line-122) · [LMX adapter: db.lm2:18933](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18933)

  Источник: [libevent.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibevent.h&lang=ru#line-122) · [LMX adapter: db.lm2:18933](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18933)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_c42ca7051f0207bf).

  <a id="reading-method-capi_c42ca7051f0207bf"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\redisLibeventDelWrite`](../../docs/core_catalog/bindings/db.lm2#L19037)

  **Форма вызова [`redisLibeventDelWrite`](../../docs/core_catalog/bindings/db.lm2#L19037):**

  ```lm2
  db.redis\hiredis\redisLibeventDelWrite(input_privdata)
  ```

  **Реализация в заголовке:** [libevent.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibevent.h&lang=ru#line-118) · [LMX adapter: db.lm2:18933](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18933)

  Источник: [libevent.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibevent.h&lang=ru#line-118) · [LMX adapter: db.lm2:18933](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18933)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_acc6f5d049aaac6a).

  <a id="reading-method-capi_acc6f5d049aaac6a"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\redisLibeventDestroy`](../../docs/core_catalog/bindings/db.lm2#L19458)

  **Форма вызова [`redisLibeventDestroy`](../../docs/core_catalog/bindings/db.lm2#L19458):**

  ```lm2
  db.redis\hiredis\redisLibeventDestroy(input_e)
  ```

  **Реализация в заголовке:** [libevent.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibevent.h&lang=ru#line-49) · [LMX adapter: db.lm2:19453](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19453)

  Источник: [libevent.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibevent.h&lang=ru#line-49) · [LMX adapter: db.lm2:19453](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19453)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_7ee98ea449cf96e8).

  <a id="reading-method-capi_7ee98ea449cf96e8"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\redisLibeventHandler`](../../docs/core_catalog/bindings/db.lm2#L17389)

  **Форма вызова [`redisLibeventHandler`](../../docs/core_catalog/bindings/db.lm2#L17389):**

  ```lm2
  db.redis\hiredis\redisLibeventHandler(input_fd input_event input_arg)
  ```

  **Реализация в заголовке:** [libevent.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibevent.h&lang=ru#line-53) · [LMX adapter: db.lm2:17381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17381)

  Источник: [libevent.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibevent.h&lang=ru#line-53) · [LMX adapter: db.lm2:17381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17381)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_6831c51d87ce20ec).

  <a id="reading-method-capi_6831c51d87ce20ec"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\redisLibeventUpdate`](../../docs/core_catalog/bindings/db.lm2#L17502)

  **Форма вызова [`redisLibeventUpdate`](../../docs/core_catalog/bindings/db.lm2#L17502):**

  ```lm2
  db.redis\hiredis\redisLibeventUpdate(input_privdata input_flag input_isRemove)
  ```

  **Реализация в заголовке:** [libevent.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibevent.h&lang=ru#line-82) · [LMX adapter: db.lm2:17494](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17494)

  Источник: [libevent.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibevent.h&lang=ru#line-82) · [LMX adapter: db.lm2:17494](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17494)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_f5c3504e33072eee).

  <a id="reading-method-capi_f5c3504e33072eee"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\redisLibhvHandleEvents`](../../docs/core_catalog/bindings/db.lm2#L19293)

  **Форма вызова [`redisLibhvHandleEvents`](../../docs/core_catalog/bindings/db.lm2#L19293):**

  ```lm2
  db.redis\hiredis\redisLibhvHandleEvents(input_io)
  ```

  **Реализация в заголовке:** [libhv.h:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibhv.h&lang=ru#line-13) · [LMX adapter: db.lm2:19289](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19289)

  Источник: [libhv.h:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibhv.h&lang=ru#line-13) · [LMX adapter: db.lm2:19289](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19289)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_a68bcc66ed08af3e).

  <a id="reading-method-capi_a68bcc66ed08af3e"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\redisLibsdeventAddWrite`](../../docs/core_catalog/bindings/db.lm2#L19177)

  **Форма вызова [`redisLibsdeventAddWrite`](../../docs/core_catalog/bindings/db.lm2#L19177):**

  ```lm2
  db.redis\hiredis\redisLibsdeventAddWrite(input_userdata)
  ```

  **Реализация в заголовке:** [libsdevent.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibsdevent.h&lang=ru#line-94) · [LMX adapter: db.lm2:19168](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19168)

  Источник: [libsdevent.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibsdevent.h&lang=ru#line-94) · [LMX adapter: db.lm2:19168](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19168)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_757142c2eface892).

  <a id="reading-method-capi_757142c2eface892"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\redisLibsdeventAttach`](../../docs/core_catalog/bindings/db.lm2#L17899)

  **Форма вызова [`redisLibsdeventAttach`](../../docs/core_catalog/bindings/db.lm2#L17899):**

  ```lm2
  db.redis\hiredis\redisLibsdeventAttach(input_ac input_event)
  ```

  **Реализация в заголовке:** [libsdevent.h:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibsdevent.h&lang=ru#line-147) · [LMX adapter: db.lm2:17892](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17892)

  Источник: [libsdevent.h:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibsdevent.h&lang=ru#line-147) · [LMX adapter: db.lm2:17892](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17892)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_0213ccb5fa33199a).

  <a id="reading-method-capi_0213ccb5fa33199a"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\redisLibsdeventCleanup`](../../docs/core_catalog/bindings/db.lm2#L19182)

  **Форма вызова [`redisLibsdeventCleanup`](../../docs/core_catalog/bindings/db.lm2#L19182):**

  ```lm2
  db.redis\hiredis\redisLibsdeventCleanup(input_userdata)
  ```

  **Реализация в заголовке:** [libsdevent.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibsdevent.h&lang=ru#line-122) · [LMX adapter: db.lm2:19168](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19168)

  Источник: [libsdevent.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibsdevent.h&lang=ru#line-122) · [LMX adapter: db.lm2:19168](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19168)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_a7ce0a505eccb1aa).

  <a id="reading-method-capi_a7ce0a505eccb1aa"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\redisLibsdeventDelWrite`](../../docs/core_catalog/bindings/db.lm2#L19192)

  **Форма вызова [`redisLibsdeventDelWrite`](../../docs/core_catalog/bindings/db.lm2#L19192):**

  ```lm2
  db.redis\hiredis\redisLibsdeventDelWrite(input_userdata)
  ```

  **Реализация в заголовке:** [libsdevent.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibsdevent.h&lang=ru#line-110) · [LMX adapter: db.lm2:19168](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19168)

  Источник: [libsdevent.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibsdevent.h&lang=ru#line-110) · [LMX adapter: db.lm2:19168](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19168)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_bf028fa7dbefae66).

  <a id="reading-method-capi_bf028fa7dbefae66"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\redisLibsdeventDestroy`](../../docs/core_catalog/bindings/db.lm2#L19468)

  **Форма вызова [`redisLibsdeventDestroy`](../../docs/core_catalog/bindings/db.lm2#L19468):**

  ```lm2
  db.redis\hiredis\redisLibsdeventDestroy(input_e)
  ```

  **Реализация в заголовке:** [libsdevent.h:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibsdevent.h&lang=ru#line-20) · [LMX adapter: db.lm2:19463](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19463)

  Источник: [libsdevent.h:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibsdevent.h&lang=ru#line-20) · [LMX adapter: db.lm2:19463](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19463)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_3eee01950962774b).

  <a id="reading-method-capi_3eee01950962774b"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\redisLibsdeventHandler`](../../docs/core_catalog/bindings/db.lm2#L18315)

  **Форма вызова [`redisLibsdeventHandler`](../../docs/core_catalog/bindings/db.lm2#L18315):**

  ```lm2
  db.redis\hiredis\redisLibsdeventHandler(input_s input_fd input_event input_userdata)
  ```

  **Реализация в заголовке:** [libsdevent.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibsdevent.h&lang=ru#line-39) · [LMX adapter: db.lm2:18304](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18304)

  Источник: [libsdevent.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibsdevent.h&lang=ru#line-39) · [LMX adapter: db.lm2:18304](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18304)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_47223b057b754518).

  <a id="reading-method-capi_47223b057b754518"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\redisLibuvPoll`](../../docs/core_catalog/bindings/db.lm2#L18403)

  **Форма вызова [`redisLibuvPoll`](../../docs/core_catalog/bindings/db.lm2#L18403):**

  ```lm2
  db.redis\hiredis\redisLibuvPoll(input_handle input_status input_events)
  ```

  **Реализация в заголовке:** [libuv.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibuv.h&lang=ru#line-17) · [LMX adapter: db.lm2:18396](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18396)

  Источник: [libuv.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibuv.h&lang=ru#line-17) · [LMX adapter: db.lm2:18396](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18396)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_afd9b90c2c11f934).

  <a id="reading-method-capi_afd9b90c2c11f934"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\redisMacOSAsyncCallback`](../../docs/core_catalog/bindings/db.lm2#L16994)

  **Форма вызова [`redisMacOSAsyncCallback`](../../docs/core_catalog/bindings/db.lm2#L16994):**

  ```lm2
  db.redis\hiredis\redisMacOSAsyncCallback(input_s input_callbackType input_address input_data input_info)
  ```

  **Реализация в заголовке:** [macosx.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fmacosx.h&lang=ru#line-88) · [LMX adapter: db.lm2:16982](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16982)

  Источник: [macosx.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fmacosx.h&lang=ru#line-88) · [LMX adapter: db.lm2:16982](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16982)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_ba029d60e4b996f1).

  <a id="reading-method-capi_ba029d60e4b996f1"></a>

  [По теме: Как event loop и asynchronous I/O позволяют продолжать работу](../read.html?doc=html/reading/events-async.ru.md&lang=ru)

- [`db.redis\redisModuleWriteEvent`](../../docs/core_catalog/bindings/db.lm2#L17421)

  **Форма вызова [`redisModuleWriteEvent`](../../docs/core_catalog/bindings/db.lm2#L17421):**

  ```lm2
  db.redis\hiredis\redisModuleWriteEvent(input_fd input_privdata input_mask)
  ```

  **Реализация в заголовке:** [redismoduleapi.h:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fredismoduleapi.h&lang=ru#line-28) · [LMX adapter: db.lm2:17406](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17406)

  Источник: [redismoduleapi.h:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fredismoduleapi.h&lang=ru#line-28) · [LMX adapter: db.lm2:17406](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17406)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_1bceb9a0ad00e5ed).

  <a id="reading-method-capi_1bceb9a0ad00e5ed"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\redisPollAddWrite`](../../docs/core_catalog/bindings/db.lm2#L18914)

  **Форма вызова [`redisPollAddWrite`](../../docs/core_catalog/bindings/db.lm2#L18914):**

  ```lm2
  db.redis\hiredis\redisPollAddWrite(input_data)
  ```

  **Реализация в заголовке:** [poll.h:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fpoll.h&lang=ru#line-139) · [LMX adapter: db.lm2:18905](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18905)

  Источник: [poll.h:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fpoll.h&lang=ru#line-139) · [LMX adapter: db.lm2:18905](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18905)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_b8ee4f1a9f53c0f8).

  <a id="reading-method-capi_b8ee4f1a9f53c0f8"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\redisPollAttach`](../../docs/core_catalog/bindings/db.lm2#L19328)

  **Фрагмент исходного примера:**

  ```c
      /* Let *c leak for now... */
      printf("Error: %s\n", c->errstr);
      return 1;
  }

  redisPollAttach(c);
  redisAsyncSetConnectCallback(c,connectCallback);
  redisAsyncSetDisconnectCallback(c,disconnectCallback);
  redisAsyncCommand(c, NULL, NULL, "SET key %b", argv[argc-1], strlen(argv[argc-1]));
  redisAsyncCommand(c, getCallback, (char*)"end-1", "GET key");
  while (!exit_loop)
  {
      redisPollTick(c, 0.1);
  ```

  Пример обращается к Redis на 127.0.0.1:6379. Последний аргумент задаёт значение команды SET. Лицензия примера — BSD-3-Clause.

  **Форма вызова [`redisPollAttach`](../../docs/core_catalog/bindings/db.lm2#L19328):**

  ```lm2
  db.redis\hiredis\redisPollAttach(input_ac)
  ```

  **Реализация в заголовке:** [poll.h:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fpoll.h&lang=ru#line-166) · [LMX adapter: db.lm2:19318](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19318)

  Источник: [poll.h:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fpoll.h&lang=ru#line-166) · [LMX adapter: db.lm2:19318](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19318) · [example-poll.c:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fhiredis%2Fexamples%2Fexample-poll.c&lang=ru#line-52)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_da040babca26d447).

  <a id="reading-method-capi_da040babca26d447"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\redisPollCleanup`](../../docs/core_catalog/bindings/db.lm2#L18919)

  **Форма вызова [`redisPollCleanup`](../../docs/core_catalog/bindings/db.lm2#L18919):**

  ```lm2
  db.redis\hiredis\redisPollCleanup(input_data)
  ```

  **Реализация в заголовке:** [poll.h:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fpoll.h&lang=ru#line-149) · [LMX adapter: db.lm2:18905](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18905)

  Источник: [poll.h:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fpoll.h&lang=ru#line-149) · [LMX adapter: db.lm2:18905](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18905)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_e473b63e32f63b44).

  <a id="reading-method-capi_e473b63e32f63b44"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\redisPollDelWrite`](../../docs/core_catalog/bindings/db.lm2#L18929)

  **Форма вызова [`redisPollDelWrite`](../../docs/core_catalog/bindings/db.lm2#L18929):**

  ```lm2
  db.redis\hiredis\redisPollDelWrite(input_data)
  ```

  **Реализация в заголовке:** [poll.h:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fpoll.h&lang=ru#line-144) · [LMX adapter: db.lm2:18905](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18905)

  Источник: [poll.h:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fpoll.h&lang=ru#line-144) · [LMX adapter: db.lm2:18905](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18905)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_b4470f35adac0394).

  <a id="reading-method-capi_b4470f35adac0394"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\redisPollGetNow`](../../docs/core_catalog/bindings/db.lm2#L18817)

  **Форма вызова [`redisPollGetNow`](../../docs/core_catalog/bindings/db.lm2#L18817):**

  ```lm2
  db.redis\hiredis\redisPollGetNow()
  ```

  <a id="worked-capi_747b5fe698787578"></a>
  **Пример на LMX · `redisPollGetNow`**

  Измерим отклонение результата `redisPollGetNow` от опорного значения `reference`.

  ```lm2
  double:
      observed := db.redis\hiredis\redisPollGetNow(), difference := observed - reference
  ```

  Знак разности показывает направление отклонения. Например, для 2,5 и 2 получим 0,5.

  **Реализация в заголовке:** [poll.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fpoll.h&lang=ru#line-34) · [LMX adapter: db.lm2:18812](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18812)

  Источник: [poll.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fpoll.h&lang=ru#line-34) · [LMX adapter: db.lm2:18812](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18812)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_747b5fe698787578).

  <a id="reading-method-capi_747b5fe698787578"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\redisPollScheduleTimer`](../../docs/core_catalog/bindings/db.lm2#L17532)

  **Форма вызова [`redisPollScheduleTimer`](../../docs/core_catalog/bindings/db.lm2#L17532):**

  ```lm2
  db.redis\hiredis\redisPollScheduleTimer(input_data input_tv)
  ```

  **Реализация в заголовке:** [poll.h:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fpoll.h&lang=ru#line-159) · [LMX adapter: db.lm2:17525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17525)

  Источник: [poll.h:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fpoll.h&lang=ru#line-159) · [LMX adapter: db.lm2:17525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17525)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_2bfe5df84cc577d6).

  <a id="reading-method-capi_2bfe5df84cc577d6"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\redisPollTick`](../../docs/core_catalog/bindings/db.lm2#L17744)

  Опрос io, обработка любых ожидающих callback. argument timeout может быть положительным для ожидания максимального заданного времени для IO, нулевым для опроса или отрицательным для бесконечного ожидания.

  **Фрагмент исходного примера:**

  ```c
      redisAsyncSetDisconnectCallback(c,disconnectCallback);
      redisAsyncCommand(c, NULL, NULL, "SET key %b", argv[argc-1], strlen(argv[argc-1]));
      redisAsyncCommand(c, getCallback, (char*)"end-1", "GET key");
      while (!exit_loop)
      {
          redisPollTick(c, 0.1);
      }
      return 0;
  }
  ```

  Пример обращается к Redis на 127.0.0.1:6379. Последний аргумент задаёт значение команды SET. Лицензия примера — BSD-3-Clause.

  **Форма вызова [`redisPollTick`](../../docs/core_catalog/bindings/db.lm2#L17744):**

  ```lm2
  db.redis\hiredis\redisPollTick(input_ac input_timeout)
  ```

  **Реализация в заголовке:** [poll.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fpoll.h&lang=ru#line-52) · [LMX adapter: db.lm2:17735](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17735)

  Источник: [poll.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fpoll.h&lang=ru#line-49) · [LMX adapter: db.lm2:17735](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17735) · [poll.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fpoll.h&lang=ru#line-52) · [LMX adapter: db.lm2:17735](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17735)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_84c7c7d74a5b2376).

  <a id="reading-method-capi_84c7c7d74a5b2376"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\redisPollTimevalToDouble`](../../docs/core_catalog/bindings/db.lm2#L19519)

  **Форма вызова [`redisPollTimevalToDouble`](../../docs/core_catalog/bindings/db.lm2#L19519):**

  ```lm2
  db.redis\hiredis\redisPollTimevalToDouble(input_tv)
  ```

  **Реализация в заголовке:** [poll.h:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fpoll.h&lang=ru#line-28) · [LMX adapter: db.lm2:19513](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19513)

  Источник: [poll.h:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fpoll.h&lang=ru#line-28) · [LMX adapter: db.lm2:19513](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19513)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_8e22746b40b4a3f1).

  <a id="reading-method-capi_8e22746b40b4a3f1"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\redisSetPushCallback`](../../docs/core_catalog/bindings/db.lm2#L18141)

  Установите предоставленный пользователем RESP3 PUSH handler и верните любой старый набор.

  **Форма вызова [`redisSetPushCallback`](../../docs/core_catalog/bindings/db.lm2#L18141):**

  ```lm2
  db.redis\hiredis\redisSetPushCallback(input_c input_fn)
  ```

  **Реализация C:** [hiredis.c:972](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-972)

  Источник: [hiredis.c:971](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-971) · [hiredis.h:323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=ru#line-323) · [LMX adapter: db.lm2:18133](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18133)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_689f3fd55904c3b9).

  <a id="reading-method-capi_689f3fd55904c3b9"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\win32_poll`](../../docs/core_catalog/bindings/db.lm2#L18391)

  **Форма вызова [`win32_poll`](../../docs/core_catalog/bindings/db.lm2#L18391):**

  ```lm2
  db.redis\hiredis\win32_poll(input_fds input_nfds input_timeout)
  ```

  **Реализация C:** [sockcompat.c:258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsockcompat.c&lang=ru#line-258)

  Источник: [sockcompat.h:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsockcompat.h&lang=ru#line-73) · [LMX adapter: db.lm2:18382](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18382)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_0ef10083ac492e03).

  <a id="reading-method-capi_0ef10083ac492e03"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

<a id="purpose-strings"></a>
## Строки и буферы

Строки SDS хранят длину и ёмкость отдельно от содержимого. Их можно расширять и сокращать; функции выделения памяти и освобождения должны соответствовать выбранным аллокаторам hiredis.

### Строки с длиной и ёмкостью

| Аргументы | Назначение и использование |
| --- | --- |
| `s`, `t`, `len`, `init`, `ptr`, `newlen`, `size`, `s1` | Изменяемая SDS-строка, добавляемые данные и длины в байтах. Возвращённый адрес сохраняют: изменение ёмкости может переместить буфер. |
| `argc`, `argv`, `sep`, `seplen`, `count`, `tokens`, `start`, `end` | Аргументы объединения и разделитель с длиной; split возвращает tokens/count. start/end выбирают диапазон, from/to задают таблицу замены символов. |
| `fmt`, `varargs`, `ap`, `value` | Формат и значения для добавления форматированного текста либо число для преобразования в SDS. |

- [`db.redis\sdsAllocPtr`](../../docs/core_catalog/bindings/db.lm2#L19564)

  Возвращает pointer фактического выделения SDS (обычно на string SDS ссылается начало строкового buffer).

  **Форма вызова [`sdsAllocPtr`](../../docs/core_catalog/bindings/db.lm2#L19564):**

  ```lm2
  db.redis\hiredis\sdsAllocPtr(input_s)
  ```

  **Реализация C:** [sds.c:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-290)

  Источник: [sds.c:288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-288) · [sds.h:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-270) · [LMX adapter: db.lm2:19557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19557)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_5ea7d1363dddcc81).

  <a id="reading-method-capi_5ea7d1363dddcc81"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\sdsAllocSize`](../../docs/core_catalog/bindings/db.lm2#L19575)

  Возвращает общий размер выделения указанной string sds, включая: 1) Заголовок sds перед pointer. 2) string. 3) Свободный buffer в конце, если есть. 4) Неявный нулевой термин.

  **Форма вызова [`sdsAllocSize`](../../docs/core_catalog/bindings/db.lm2#L19575):**

  ```lm2
  db.redis\hiredis\sdsAllocSize(input_s)
  ```

  <a id="worked-capi_c372b436a49df255"></a>
  **Пример на LMX · `sdsAllocSize`**

  Сравним результат `sdsAllocSize` с порогом 16, включая саму границу.

  ```lm2
  measured :size_t db.redis\hiredis\sdsAllocSize(s)
  atLeast16 :int (measured >= 16)
  ```

  При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

  **Реализация C:** [sds.c:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-283)

  Источник: [sds.c:276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-276) · [sds.h:269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-269) · [LMX adapter: db.lm2:19568](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19568)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_c372b436a49df255).

  <a id="reading-method-capi_c372b436a49df255"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\sdsIncrLen`](../../docs/core_catalog/bindings/db.lm2#L18553)

  Увеличьте длину sds и уменьшите левое свободное пространство в конце string в соответствии с 'incr'. Также установите нулевой термин в новом конце string.

  **Форма вызова [`sdsIncrLen`](../../docs/core_catalog/bindings/db.lm2#L18553):**

  ```lm2
  db.redis\hiredis\sdsIncrLen(input_s input_incr)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function используется для фиксации длины string после того, как пользователь вызывает sdsMakeRoomFor(), записывает что-то после конца текущей string и, наконец, ему необходимо установить новую длину.

  Примечание. Для обрезки string вправо можно использовать отрицательное приращение.

  Пример использования:

  Используя sdsIncrLen() и sdsMakeRoomFor(), можно смонтировать следующую схему, чтобы переносить byte, поступающие из ядра, в конец string sds без копирования в промежуточный buffer:

  Олдлен = SDSLEN(ы); с = sdsMakeRoomFor(s, BUFFER_SIZE); nread = read(fd, s+oldlen, BUFFER_SIZE); ... проверьте nread <= 0 и обработайте его...
  sdsIncrLen(s, nread);

  </details>

  **Реализация C:** [sds.c:317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-317)

  Источник: [sds.c:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-294) · [sds.h:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-267) · [LMX adapter: db.lm2:18545](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18545)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_d65909a53c2109f9).

  <a id="reading-method-capi_d65909a53c2109f9"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\sdsMakeRoomFor`](../../docs/core_catalog/bindings/db.lm2#L18583)

  function низкого уровня, доступные пользователю API

  **Форма вызова [`sdsMakeRoomFor`](../../docs/core_catalog/bindings/db.lm2#L18583):**

  ```lm2
  db.redis\hiredis\sdsMakeRoomFor(input_s input_addlen)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Увеличьте свободное пространство в конце string sds, чтобы вызывающая сторона была уверена, что после вызова этой function можно будет перезаписать до дополнительных byte после конца string, плюс еще один byte для нулевого термина.

  Примечание: это не меняет *длину* string sds, возвращаемой function sdslen(), а изменяет только имеющееся у нас свободное буферное пространство.

  </details>

  **Реализация C:** [sds.c:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-197)

  Источник: [sds.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-191) · [sds.h:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-265) · [LMX adapter: db.lm2:18575](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18575)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_625857ea8da979dd).

  <a id="reading-method-capi_625857ea8da979dd"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\sdsRemoveFreeSpace`](../../docs/core_catalog/bindings/db.lm2#L19553)

  Перераспределите string sds, чтобы в конце не было свободного места. Содержащаяся string остается неизменной, но следующие операции конкатенации потребуют перераспределения.

  **Форма вызова [`sdsRemoveFreeSpace`](../../docs/core_catalog/bindings/db.lm2#L19553):**

  ```lm2
  db.redis\hiredis\sdsRemoveFreeSpace(input_s)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  После вызова переданная string sds больше не действительна, и все ссылки должны быть заменены новым pointer, возвращаемым вызовом.

  </details>

  **Реализация C:** [sds.c:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-250)

  Источник: [sds.c:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-244) · [sds.h:268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-268) · [LMX adapter: db.lm2:19546](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19546)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_0e8553d2517efa63).

  <a id="reading-method-capi_0e8553d2517efa63"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\sdsTest`](../../docs/core_catalog/bindings/db.lm2#L17401)

  **Форма вызова [`sdsTest`](../../docs/core_catalog/bindings/db.lm2#L17401):**

  ```lm2
  db.redis\hiredis\sdsTest(input_argc input_argv)
  ```

  Источник: [sds.h:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-281) · [LMX adapter: db.lm2:17394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17394)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_3140008981a5ca51).

  <a id="reading-method-capi_3140008981a5ca51"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\sds_free`](../../docs/core_catalog/bindings/db.lm2#L19155)

  **Форма вызова [`sds_free`](../../docs/core_catalog/bindings/db.lm2#L19155):**

  ```lm2
  db.redis\hiredis\sds_free(input_ptr)
  ```

  **Реализация C:** [sds.c:1116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-1116)

  Источник: [sds.h:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-278) · [LMX adapter: db.lm2:19146](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19146)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_cff81671f128a4bf).

  <a id="reading-method-capi_cff81671f128a4bf"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\sds_malloc`](../../docs/core_catalog/bindings/db.lm2#L19639)

  Экспортируйте allocator, используемый SDS, в программу, используя SDS. Иногда программа SDS, с которой связана ссылка, может использовать другой набор allocator, но может захотеть выделить или освободить вещи, которые SDS соответственно освободит или выделит.

  **Форма вызова [`sds_malloc`](../../docs/core_catalog/bindings/db.lm2#L19639):**

  ```lm2
  db.redis\hiredis\sds_malloc(input_size)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Обертки для allocator, используемых SDS. Обратите внимание, что SDS на самом деле будет просто использовать макросы, определенные в sdsalloc.h, чтобы избежать накладных расходов на вызовы function. Здесь мы определяем эти оболочки только для программ, с которыми связан SDS, если они хотят использовать внутренние компоненты SDS, даже если они используют другой allocator.

  </details>

  **Реализация C:** [sds.c:1114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-1114)

  Источник: [sds.c:1109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-1109) · [sds.h:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-272) · [LMX adapter: db.lm2:19626](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19626)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_1195bd3f70855df0).

  <a id="reading-method-capi_1195bd3f70855df0"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\sds_realloc`](../../docs/core_catalog/bindings/db.lm2#L17520)

  **Форма вызова [`sds_realloc`](../../docs/core_catalog/bindings/db.lm2#L17520):**

  ```lm2
  db.redis\hiredis\sds_realloc(input_ptr input_size)
  ```

  **Реализация C:** [sds.c:1115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-1115)

  Источник: [sds.h:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-277) · [LMX adapter: db.lm2:17507](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17507)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_d5f2eea9b536de88).

  <a id="reading-method-capi_d5f2eea9b536de88"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\sdsalloc`](../../docs/core_catalog/bindings/db.lm2#L16906)

  sdsalloc() = sdsavail() + sdslen()

  **Форма вызова [`sdsalloc`](../../docs/core_catalog/bindings/db.lm2#L16906):**

  ```lm2
  db.redis\hiredis\sdsalloc(input_s)
  ```

  **Реализация в заголовке:** [sds.h:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-190) · [LMX adapter: db.lm2:16900](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16900)

  Источник: [sds.h:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-189) · [LMX adapter: db.lm2:16900](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16900) · [sds.h:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-190) · [LMX adapter: db.lm2:16900](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16900)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_a07f1f7b78e3037c).

  <a id="reading-method-capi_a07f1f7b78e3037c"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\sdsavail`](../../docs/core_catalog/bindings/db.lm2#L16911)

  **Форма вызова [`sdsavail`](../../docs/core_catalog/bindings/db.lm2#L16911):**

  ```lm2
  db.redis\hiredis\sdsavail(input_s)
  ```

  **Реализация в заголовке:** [sds.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-114) · [LMX adapter: db.lm2:16900](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16900)

  Источник: [sds.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-114) · [LMX adapter: db.lm2:16900](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16900)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_6f092252bab7e64b).

  <a id="reading-method-capi_6f092252bab7e64b"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\sdscat`](../../docs/core_catalog/bindings/db.lm2#L18440)

  Добавьте указанную string C с нулевым термином к string sds 's'.

  **Форма вызова [`sdscat`](../../docs/core_catalog/bindings/db.lm2#L18440):**

  ```lm2
  db.redis\hiredis\sdscat(input_s input_t)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  После вызова переданная string sds больше не действительна, и все ссылки должны быть заменены новым pointer, возвращаемым вызовом.

  </details>

  **Реализация C:** [sds.c:396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-396)

  Источник: [sds.c:392](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-392) · [sds.h:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-235) · [LMX adapter: db.lm2:18432](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18432)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_c663a12f3c6c3465).

  <a id="reading-method-capi_c663a12f3c6c3465"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\sdscatfmt`](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_ea1817eabf280a90)

  **Форма вызова `sdscatfmt`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация C:** [sds.c:584](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-584)

  Источник: [sds.h:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-248) · [Описание LMX: databases_hiredis.lmx:518](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_hiredis.lmx&lang=ru#line-518)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_ea1817eabf280a90).

  <a id="reading-method-capi_ea1817eabf280a90"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\sdscatlen`](../../docs/core_catalog/bindings/db.lm2#L18540)

  Добавьте указанную двоичную string, на которую указывает 't' byte 'len', в конец указанной string SDS 's'.

  **Форма вызова [`sdscatlen`](../../docs/core_catalog/bindings/db.lm2#L18540):**

  ```lm2
  db.redis\hiredis\sdscatlen(input_s input_t input_len)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  После вызова переданная string sds больше не действительна, и все ссылки должны быть заменены новым pointer, возвращаемым вызовом.

  </details>

  **Реализация C:** [sds.c:381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-381)

  Источник: [sds.c:376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-376) · [sds.h:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-234) · [LMX adapter: db.lm2:18529](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18529)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_770021b9490020c8).

  <a id="reading-method-capi_770021b9490020c8"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\sdscatprintf`](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_22804c7b2d8d47ab)

  **Форма вызова `sdscatprintf`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация C:** [sds.c:559](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-559)

  Источник: [sds.h:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-242) · [Описание LMX: databases_hiredis.lmx:520](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_hiredis.lmx&lang=ru#line-520)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_22804c7b2d8d47ab).

  <a id="reading-method-capi_22804c7b2d8d47ab"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\sdscatrepr`](../../docs/core_catalog/bindings/db.lm2#L18481)

  Добавьте к string sds "s" экранированное строковое представление, в котором все непечатаемые символы (проверенные с помощью isprint()) преобразуются в escape-символы в форме "\n\r\a...." или "\x<hex-number>".

  **Форма вызова [`sdscatrepr`](../../docs/core_catalog/bindings/db.lm2#L18481):**

  ```lm2
  db.redis\hiredis\sdscatrepr(input_s input_p input_len)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  После вызова измененная string sds больше недействительна, и все ссылки должны быть заменены новым pointer, возвращаемым вызовом.

  </details>

  **Реализация C:** [sds.c:875](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-875)

  Источник: [sds.c:869](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-869) · [sds.h:259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-259) · [LMX adapter: db.lm2:18470](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18470)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_15a8ebc275173bed).

  <a id="reading-method-capi_15a8ebc275173bed"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\sdscatsds`](../../docs/core_catalog/bindings/db.lm2#L18524)

  Добавьте указанный SDS 't' к существующему SDS 's'.

  **Форма вызова [`sdscatsds`](../../docs/core_catalog/bindings/db.lm2#L18524):**

  ```lm2
  db.redis\hiredis\sdscatsds(input_s input_t)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  После вызова измененная string sds больше недействительна, и все ссылки должны быть заменены новым pointer, возвращаемым вызовом.

  </details>

  **Реализация C:** [sds.c:404](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-404)

  Источник: [sds.c:400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-400) · [sds.h:236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-236) · [LMX adapter: db.lm2:18516](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18516)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_1219456f18aa2970).

  <a id="reading-method-capi_1219456f18aa2970"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\sdscatvprintf`](../../docs/core_catalog/bindings/db.lm2#L18511)

  Похож на sdscatprintf(), но получает va_list вместо вариативного значения.

  **Форма вызова [`sdscatvprintf`](../../docs/core_catalog/bindings/db.lm2#L18511):**

  ```lm2
  db.redis\hiredis\sdscatvprintf(input_s input_fmt input_ap)
  ```

  **Реализация C:** [sds.c:506](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-506)

  Источник: [sds.c:505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-505) · [sds.h:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-240) · [LMX adapter: db.lm2:18501](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18501)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_36effcd5d7e6769b).

  <a id="reading-method-capi_36effcd5d7e6769b"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\sdsclear`](../../docs/core_catalog/bindings/db.lm2#L19586)

  Измените string sds на месте, чтобы сделать ее пустой (нулевой длины). Однако весь существующий buffer не удаляется, а устанавливается как свободное пространство, чтобы следующие операции добавления не требовали выделения ранее доступного количества byte.

  **Форма вызова [`sdsclear`](../../docs/core_catalog/bindings/db.lm2#L19586):**

  ```lm2
  db.redis\hiredis\sdsclear(input_s)
  ```

  **Реализация C:** [sds.c:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-186)

  Источник: [sds.c:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-182) · [sds.h:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-252) · [LMX adapter: db.lm2:19579](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19579)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_904e39db26b10c4f).

  <a id="reading-method-capi_904e39db26b10c4f"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\sdscmp`](../../docs/core_catalog/bindings/db.lm2#L16886)

  Сравните две string SDS s1 и s2 с помощью memcmp().

  **Результат:** положителен, если s1 > s2.
  отрицательный, если s1 < s2.
  0, если s1 и s2 — одна и та же двоичная string.

  Если две string имеют один и тот же префикс, но одна из двух содержит дополнительные символы, считается, что более длинная string больше, чем меньшая.

  **Форма вызова [`sdscmp`](../../docs/core_catalog/bindings/db.lm2#L16886):**

  ```lm2
  db.redis\hiredis\sdscmp(input_s1 input_s2)
  ```

  **Реализация C:** [sds.c:784](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-784)

  Источник: [sds.c:773](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-773) · [sds.h:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-253) · [LMX adapter: db.lm2:16876](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16876)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_eb5f7451e448fa2e).

  <a id="reading-method-capi_eb5f7451e448fa2e"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\sdscpy`](../../docs/core_catalog/bindings/db.lm2#L18448)

  Как и sdscpylen(), но 't' должен быть string с нулевым завершением, чтобы длина string получалась с помощью strlen().

  **Форма вызова [`sdscpy`](../../docs/core_catalog/bindings/db.lm2#L18448):**

  ```lm2
  db.redis\hiredis\sdscpy(input_s input_t)
  ```

  **Реализация C:** [sds.c:423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-423)

  Источник: [sds.c:421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-421) · [sds.h:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-238) · [LMX adapter: db.lm2:18432](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18432)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_b4ce178c3dd22948).

  <a id="reading-method-capi_b4ce178c3dd22948"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\sdscpylen`](../../docs/core_catalog/bindings/db.lm2#L18496)

  Деструктивно измените string sds 's', чтобы она содержала указанную двоичную безопасную string, указанную 't', длиной 'len' byte.

  **Форма вызова [`sdscpylen`](../../docs/core_catalog/bindings/db.lm2#L18496):**

  ```lm2
  db.redis\hiredis\sdscpylen(input_s input_t input_len)
  ```

  **Реализация C:** [sds.c:410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-410)

  Источник: [sds.c:408](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-408) · [sds.h:237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-237) · [LMX adapter: db.lm2:18485](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18485)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_208fff52ff97d2c0).

  <a id="reading-method-capi_208fff52ff97d2c0"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\sdsdup`](../../docs/core_catalog/bindings/db.lm2#L16896)

  Дублируйте string SDS.

  **Форма вызова [`sdsdup`](../../docs/core_catalog/bindings/db.lm2#L16896):**

  ```lm2
  db.redis\hiredis\sdsdup(input_s)
  ```

  **Реализация C:** [sds.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-153)

  Источник: [sds.c:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-152) · [sds.h:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-231) · [LMX adapter: db.lm2:16890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16890)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_2573fd0ba47db05c).

  <a id="reading-method-capi_2573fd0ba47db05c"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\sdsempty`](../../docs/core_catalog/bindings/db.lm2#L18858)

  Создайте пустую (нулевой длины) string SDS. Даже в этом случае string всегда содержит неявный нулевой термин.

  **Форма вызова [`sdsempty`](../../docs/core_catalog/bindings/db.lm2#L18858):**

  ```lm2
  db.redis\hiredis\sdsempty()
  ```

  **Реализация C:** [sds.c:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-142)

  Источник: [sds.c:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-140) · [sds.h:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-230) · [LMX adapter: db.lm2:18852](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18852)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_71b9a254666d4ec2).

  <a id="reading-method-capi_71b9a254666d4ec2"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\sdsfree`](../../docs/core_catalog/bindings/db.lm2#L19592)

  Освободите string SDS. Никакая операция не выполняется, если 's' равен NULL.

  **Форма вызова [`sdsfree`](../../docs/core_catalog/bindings/db.lm2#L19592):**

  ```lm2
  db.redis\hiredis\sdsfree(input_s)
  ```

  **Реализация C:** [sds.c:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-158)

  Источник: [sds.c:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-157) · [sds.h:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-232) · [LMX adapter: db.lm2:19579](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19579)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_571e7a3d75625160).

  <a id="reading-method-capi_571e7a3d75625160"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\sdsfreesplitres`](../../docs/core_catalog/bindings/db.lm2#L18341)

  Освободите результат, возвращаемый функцией sdssplitlen(), или ничего не делайте, если 'tokens' равен NULL.

  **Форма вызова [`sdsfreesplitres`](../../docs/core_catalog/bindings/db.lm2#L18341):**

  ```lm2
  db.redis\hiredis\sdsfreesplitres(input_tokens input_count)
  ```

  **Реализация C:** [sds.c:862](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-862)

  Источник: [sds.c:861](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-861) · [sds.h:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-255) · [LMX adapter: db.lm2:18334](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18334)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_6070977ddb5dcee7).

  <a id="reading-method-capi_6070977ddb5dcee7"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\sdsfromlonglong`](../../docs/core_catalog/bindings/db.lm2#L16977)

  Создайте string sds из длинного значения. Это намного быстрее, чем:

  **Форма вызова [`sdsfromlonglong`](../../docs/core_catalog/bindings/db.lm2#L16977):**

  ```lm2
  db.redis\hiredis\sdsfromlonglong(input_value)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  sdscatprintf(sdsempty(),"%lld\n", значение);

  </details>

  **Реализация C:** [sds.c:498](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-498)

  Источник: [sds.c:494](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-494) · [sds.h:258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-258) · [LMX adapter: db.lm2:16971](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16971)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_7bc95fdc5e030697).

  <a id="reading-method-capi_7bc95fdc5e030697"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\sdsgrowzero`](../../docs/core_catalog/bindings/db.lm2#L18606)

  Увеличьте sds до указанной длины. byte, которые не были частью исходной длины SD, будут установлены в ноль.

  **Форма вызова [`sdsgrowzero`](../../docs/core_catalog/bindings/db.lm2#L18606):**

  ```lm2
  db.redis\hiredis\sdsgrowzero(input_s input_len)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  если указанная длина меньше текущей длины, никакая операция не выполняется.

  </details>

  **Реализация C:** [sds.c:363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-363)

  Источник: [sds.c:358](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-358) · [sds.h:233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-233) · [LMX adapter: db.lm2:18597](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18597)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_e28f98ce51d45b5a).

  <a id="reading-method-capi_e28f98ce51d45b5a"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\sdsinclen`](../../docs/core_catalog/bindings/db.lm2#L18593)

  **Форма вызова [`sdsinclen`](../../docs/core_catalog/bindings/db.lm2#L18593):**

  ```lm2
  db.redis\hiredis\sdsinclen(input_s input_inc)
  ```

  **Реализация в заголовке:** [sds.h:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-164) · [LMX adapter: db.lm2:18587](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18587)

  Источник: [sds.h:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-164) · [LMX adapter: db.lm2:18587](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18587)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_ac4646f1a3f022cb).

  <a id="reading-method-capi_ac4646f1a3f022cb"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\sdsjoin`](../../docs/core_catalog/bindings/db.lm2#L18299)

  Объедините array string C, используя указанный разделитель (также string C). Возвращает результат в виде string SDS.

  **Форма вызова [`sdsjoin`](../../docs/core_catalog/bindings/db.lm2#L18299):**

  ```lm2
  db.redis\hiredis\sdsjoin(input_argv input_argc input_sep)
  ```

  **Реализация C:** [sds.c:1086](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-1086)

  Источник: [sds.c:1084](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-1084) · [sds.h:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-262) · [LMX adapter: db.lm2:18289](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18289)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_62cc635fee6ac47e).

  <a id="reading-method-capi_62cc635fee6ac47e"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\sdsjoinsds`](../../docs/core_catalog/bindings/db.lm2#L18377)

  Аналогично sdsjoin, но объединяет array string SDS.

  **Форма вызова [`sdsjoinsds`](../../docs/core_catalog/bindings/db.lm2#L18377):**

  ```lm2
  db.redis\hiredis\sdsjoinsds(input_argv input_argc input_sep input_seplen)
  ```

  **Реализация C:** [sds.c:1098](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-1098)

  Источник: [sds.c:1097](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-1097) · [sds.h:263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-263) · [LMX adapter: db.lm2:18365](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18365)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_1aeb3ac667375cb6).

  <a id="reading-method-capi_1aeb3ac667375cb6"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\sdslen`](../../docs/core_catalog/bindings/db.lm2#L16916)

  **Форма вызова [`sdslen`](../../docs/core_catalog/bindings/db.lm2#L16916):**

  ```lm2
  db.redis\hiredis\sdslen(input_s)
  ```

  **Реализация в заголовке:** [sds.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-97) · [LMX adapter: db.lm2:16900](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16900)

  Источник: [sds.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-97) · [LMX adapter: db.lm2:16900](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16900)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_7c33f7f035161c35).

  <a id="reading-method-capi_7c33f7f035161c35"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\sdsmapchars`](../../docs/core_catalog/bindings/db.lm2#L18465)

  Измените string, заменив все вхождения набора символов, указанного в string 'from', на соответствующий символ в array 'to'.

  **Форма вызова [`sdsmapchars`](../../docs/core_catalog/bindings/db.lm2#L18465):**

  ```lm2
  db.redis\hiredis\sdsmapchars(input_s input_from input_to input_setlen)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Например: sdsmapchars(mystring, "ho", "01", 2)
   приведет к преобразованию string "hello" в "0ell1".

  function возвращает pointer string sds, который всегда совпадает с pointer ввода, поскольку изменение размера не требуется.

  </details>

  **Реализация C:** [sds.c:1070](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-1070)

  Источник: [sds.c:1061](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-1061) · [sds.h:261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-261) · [LMX adapter: db.lm2:18453](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18453)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_cb6a6d6763f47f98).

  <a id="reading-method-capi_cb6a6d6763f47f98"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\sdsnew`](../../docs/core_catalog/bindings/db.lm2#L16839)

  Создайте новую string sds, начиная с string C с нулевым завершением.

  **Форма вызова [`sdsnew`](../../docs/core_catalog/bindings/db.lm2#L16839):**

  ```lm2
  db.redis\hiredis\sdsnew(input_init)
  ```

  **Реализация C:** [sds.c:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-147)

  Источник: [sds.c:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-146) · [sds.h:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-229) · [LMX adapter: db.lm2:16833](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16833)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_de12b44eb4bf15d6).

  <a id="reading-method-capi_de12b44eb4bf15d6"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\sdsnewlen`](../../docs/core_catalog/bindings/db.lm2#L17376)

  Создайте новую string sds с содержимым, указанным pointer 'init' и 'initlen'. Если NULL используется вместо 'init', string инициализируется нулевыми byte.

  **Форма вызова [`sdsnewlen`](../../docs/core_catalog/bindings/db.lm2#L17376):**

  ```lm2
  db.redis\hiredis\sdsnewlen(input_init input_initlen)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  string всегда заканчивается нулем (все string sds всегда заканчиваются), поэтому даже если вы создаете string sds с помощью:

  mystring = sdsnewlen("abc",3);

  Вы можете напечатать string с помощью printf(), так как в конце string есть неявный \0. Однако string является двоичной и может содержать символы \0 в середине, поскольку длина хранится в заголовке sds.

  </details>

  **Реализация C:** [sds.c:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-83)

  Источник: [sds.c:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-71) · [sds.h:228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-228) · [LMX adapter: db.lm2:17367](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17367)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_de7fa1cce642e54b).

  <a id="reading-method-capi_de7fa1cce642e54b"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\sdsrange`](../../docs/core_catalog/bindings/db.lm2#L18570)

  Превратите string в меньшую (или равную) string, содержащую только подстроку, указанную index 'start' и 'end'.

  **Результат:** -1 (ошибка), если sdslen(s) больше максимального положительного значения ssize_t.
  0 об успехе.

  Пример:

  s = sdsnew("Hello World"); sdsrange(s,1,-1); => "ello World"

  **Форма вызова [`sdsrange`](../../docs/core_catalog/bindings/db.lm2#L18570):**

  ```lm2
  db.redis\hiredis\sdsrange(input_s input_start input_end)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  начало и конец могут быть отрицательными, где -1 означает последний символ string, -2 — предпоследний символ и т. д.

  Интервал является инклюзивным, поэтому начальный и конечный символы будут частью результирующей string.

  string изменяется на месте.

  </details>

  **Реализация C:** [sds.c:729](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-729)

  Источник: [sds.c:709](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-709) · [sds.h:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-250) · [LMX adapter: db.lm2:18558](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18558)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_89268329fd5df91a).

  <a id="reading-method-capi_89268329fd5df91a"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\sdssetalloc`](../../docs/core_catalog/bindings/db.lm2#L18616)

  **Форма вызова [`sdssetalloc`](../../docs/core_catalog/bindings/db.lm2#L18616):**

  ```lm2
  db.redis\hiredis\sdssetalloc(input_s input_newlen)
  ```

  **Реализация в заголовке:** [sds.h:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-207) · [LMX adapter: db.lm2:18610](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18610)

  Источник: [sds.h:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-207) · [LMX adapter: db.lm2:18610](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18610)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_b8a0ebd788edd852).

  <a id="reading-method-capi_b8a0ebd788edd852"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\sdssetlen`](../../docs/core_catalog/bindings/db.lm2#L18622)

  **Форма вызова [`sdssetlen`](../../docs/core_catalog/bindings/db.lm2#L18622):**

  ```lm2
  db.redis\hiredis\sdssetlen(input_s input_newlen)
  ```

  **Реализация в заголовке:** [sds.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-140) · [LMX adapter: db.lm2:18610](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18610)

  Источник: [sds.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-140) · [LMX adapter: db.lm2:18610](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18610)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_1ef63e9b3ad0032a).

  <a id="reading-method-capi_1ef63e9b3ad0032a"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\sdssplitargs`](../../docs/core_catalog/bindings/db.lm2#L17349)

  Разделите строку на argument, где каждый argument может быть в следующей форме, подобной языку программирования REPL:

  **Форма вызова [`sdssplitargs`](../../docs/core_catalog/bindings/db.lm2#L17349):**

  ```lm2
  db.redis\hiredis\sdssplitargs(input_line input_argc)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  foo bar "newline are supported\n" и "\xff\x00otherstuff"

  Количество argument сохраняется в *argc, и возвращается array sds.

  Вызывающая сторона должна освободить результирующий array string sds с помощью sdsfreesplitres().

  Обратите внимание, что sdscatrepr() может конвертировать string обратно в string в кавычках в том же format, который может анализировать sdssplitargs().

  function возвращает выделенные token в случае успеха, даже если входная string пуста, или NULL, если входные данные содержат несбалансированные кавычки или закрытые кавычки, за которыми следуют символы без пробелов, например: "foo"bar или «foo».

  </details>

  **Реализация C:** [sds.c:943](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-943)

  Источник: [sds.c:924](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-924) · [sds.h:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-260) · [LMX adapter: db.lm2:17341](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17341)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_9ecdf24d0dd115d4).

  <a id="reading-method-capi_9ecdf24d0dd115d4"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\sdssplitlen`](../../docs/core_catalog/bindings/db.lm2#L17321)

  Разделить 's' с помощью разделителя в 'sep'. Возвращается array string SDS. *count будет установлен в зависимости от количества возвращенных token.

  **Форма вызова [`sdssplitlen`](../../docs/core_catalog/bindings/db.lm2#L17321):**

  ```lm2
  db.redis\hiredis\sdssplitlen(input_s input_len input_sep input_seplen input_count)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  При нехватке memory возвращается string нулевой длины и разделитель нулевой длины NULL.

  Обратите внимание, что 'sep' может разбивать string с помощью многосимвольного разделителя. Например, sdssplit("foo_-_bar","_-_");  вернет два элемента "foo" и "bar".

  Эта версия function является бинарно-безопасной, но требует argument длины. sdssplit() — это та же function, но для string с нулевым завершением.

  </details>

  **Реализация C:** [sds.c:812](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-812)

  Источник: [sds.c:796](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-796) · [sds.h:254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-254) · [LMX adapter: db.lm2:17306](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17306)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_0b17891cf6ecd908).

  <a id="reading-method-capi_0b17891cf6ecd908"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\sdstolower`](../../docs/core_catalog/bindings/db.lm2#L19598)

  Примените tolower() к каждому символу string SDS 's'.

  **Форма вызова [`sdstolower`](../../docs/core_catalog/bindings/db.lm2#L19598):**

  ```lm2
  db.redis\hiredis\sdstolower(input_s)
  ```

  **Реализация C:** [sds.c:760](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-760)

  Источник: [sds.c:759](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-759) · [sds.h:256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-256) · [LMX adapter: db.lm2:19579](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19579)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_dcd2fb8040cfc31d).

  <a id="reading-method-capi_dcd2fb8040cfc31d"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\sdstoupper`](../../docs/core_catalog/bindings/db.lm2#L19604)

  Примените toupper() к каждому символу string SDS 's'.

  **Форма вызова [`sdstoupper`](../../docs/core_catalog/bindings/db.lm2#L19604):**

  ```lm2
  db.redis\hiredis\sdstoupper(input_s)
  ```

  **Реализация C:** [sds.c:767](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-767)

  Источник: [sds.c:766](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-766) · [sds.h:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-257) · [LMX adapter: db.lm2:19579](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19579)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_6c891d56da70276e).

  <a id="reading-method-capi_6c891d56da70276e"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\sdstrim`](../../docs/core_catalog/bindings/db.lm2#L18428)

  Удалите часть string слева и справа, состоящую только из смежных символов, найденных в 'cset', то есть string C с нулевым завершением.

  **Форма вызова [`sdstrim`](../../docs/core_catalog/bindings/db.lm2#L18428):**

  ```lm2
  db.redis\hiredis\sdstrim(input_s input_cset)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  После вызова измененная string sds больше не действительна, и все ссылки должны быть заменены новым pointer, возвращаемым вызовом.

  Пример:

  s = sdsnew("AA...AA.a.aa.aHelloWorld     :::"); s = sdstrim(s,"Aa. :"); printf("%s\n", с);

  Вывод будет просто "Hello World".

  </details>

  **Реализация C:** [sds.c:694](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-694)

  Источник: [sds.c:680](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-680) · [sds.h:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-249) · [LMX adapter: db.lm2:18419](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18419)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_0b44087a60a6b5ad).

  <a id="reading-method-capi_0b44087a60a6b5ad"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\sdsupdatelen`](../../docs/core_catalog/bindings/db.lm2#L19611)

  Установите длину string sds равной длине, полученной с помощью strlen(), чтобы считать содержимым только до первого символа нулевого термина.

  **Форма вызова [`sdsupdatelen`](../../docs/core_catalog/bindings/db.lm2#L19611):**

  ```lm2
  db.redis\hiredis\sdsupdatelen(input_s)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function полезна, когда string sds каким-либо образом взломана вручную, как в следующем примере:

  s = sdsnew("foobar"); s[2] = '\0';
  sdsupdatelen(s); printf("%d\n", sdslen(s));

  Выходные данные будут "2", но если мы закомментируем вызов sdsupdatelen(), выходные данные будут "6", поскольку string была изменена, но логическая длина останется 6 byte.

  </details>

  **Реализация C:** [sds.c:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-177)

  Источник: [sds.c:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-163) · [sds.h:251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-251) · [LMX adapter: db.lm2:19579](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19579)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_945373c122e9a167).

  <a id="reading-method-capi_945373c122e9a167"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

### Аллокаторы и освобождение

| Аргументы | Назначение и использование |
| --- | --- |
| `c` | Объект выбранного API: синхронный/асинхронный клиент, RESP-reader, клиент/сервер APR Redis или итератор. Он хранит состояние между вызовами. |
| `size`, `ptr`, `nmemb`, `str`, `ha`, `res` | Освобождаемая/изменяемая область, размер выделения или число элементов. ha задаёт набор согласованных аллокаторов hiredis. |

- [`db.redis\freeRedisRunLoop`](../../docs/core_catalog/bindings/db.lm2#L19233)

  **Форма вызова [`freeRedisRunLoop`](../../docs/core_catalog/bindings/db.lm2#L19233):**

  ```lm2
  db.redis\hiredis\freeRedisRunLoop(input_redisRunLoop)
  ```

  **Реализация в заголовке:** [macosx.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fmacosx.h&lang=ru#line-48) · [LMX adapter: db.lm2:19228](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19228)

  Источник: [macosx.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fmacosx.h&lang=ru#line-48) · [LMX adapter: db.lm2:19228](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19228)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_488d49dfcff1691e).

  <a id="reading-method-capi_488d49dfcff1691e"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\hi_calloc`](../../docs/core_catalog/bindings/db.lm2#L19622)

  **Форма вызова [`hi_calloc`](../../docs/core_catalog/bindings/db.lm2#L19622):**

  ```lm2
  db.redis\hiredis\hi_calloc(input_nmemb input_size)
  ```

  **Реализация C:** [alloc.c:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Falloc.c&lang=ru#line-70)

  **Реализация в заголовке:** [alloc.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Falloc.h&lang=ru#line-62) · [LMX adapter: db.lm2:19616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19616)

  Источник: [alloc.h:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Falloc.h&lang=ru#line-85) · [LMX adapter: db.lm2:19616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19616)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_bdfd54abc10f2e40).

  <a id="reading-method-capi_bdfd54abc10f2e40"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\hi_free`](../../docs/core_catalog/bindings/db.lm2#L19150)

  **Форма вызова [`hi_free`](../../docs/core_catalog/bindings/db.lm2#L19150):**

  ```lm2
  db.redis\hiredis\hi_free(input_ptr)
  ```

  **Реализация C:** [alloc.c:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Falloc.c&lang=ru#line-86)

  **Реализация в заголовке:** [alloc.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Falloc.h&lang=ru#line-78) · [LMX adapter: db.lm2:19146](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19146)

  Источник: [alloc.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Falloc.h&lang=ru#line-88) · [LMX adapter: db.lm2:19146](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19146)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_d7b9f5be111eda8f).

  <a id="reading-method-capi_d7b9f5be111eda8f"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\hi_malloc`](../../docs/core_catalog/bindings/db.lm2#L19631)

  **Форма вызова [`hi_malloc`](../../docs/core_catalog/bindings/db.lm2#L19631):**

  ```lm2
  db.redis\hiredis\hi_malloc(input_size)
  ```

  **Реализация C:** [alloc.c:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Falloc.c&lang=ru#line-66)

  **Реализация в заголовке:** [alloc.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Falloc.h&lang=ru#line-58) · [LMX adapter: db.lm2:19626](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19626)

  Источник: [alloc.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Falloc.h&lang=ru#line-84) · [LMX adapter: db.lm2:19626](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19626)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_db3d2228f8aae427).

  <a id="reading-method-capi_db3d2228f8aae427"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\hi_realloc`](../../docs/core_catalog/bindings/db.lm2#L17514)

  **Форма вызова [`hi_realloc`](../../docs/core_catalog/bindings/db.lm2#L17514):**

  ```lm2
  db.redis\hiredis\hi_realloc(input_ptr input_size)
  ```

  **Реализация C:** [alloc.c:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Falloc.c&lang=ru#line-78)

  **Реализация в заголовке:** [alloc.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Falloc.h&lang=ru#line-70) · [LMX adapter: db.lm2:17507](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17507)

  Источник: [alloc.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Falloc.h&lang=ru#line-86) · [LMX adapter: db.lm2:17507](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17507)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_5ee611f80c09ef31).

  <a id="reading-method-capi_5ee611f80c09ef31"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\hi_strdup`](../../docs/core_catalog/bindings/db.lm2#L16871)

  **Форма вызова [`hi_strdup`](../../docs/core_catalog/bindings/db.lm2#L16871):**

  ```lm2
  db.redis\hiredis\hi_strdup(input_str)
  ```

  **Реализация C:** [alloc.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Falloc.c&lang=ru#line-82)

  **Реализация в заголовке:** [alloc.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Falloc.h&lang=ru#line-74) · [LMX adapter: db.lm2:16866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16866)

  Источник: [alloc.h:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Falloc.h&lang=ru#line-87) · [LMX adapter: db.lm2:16866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16866)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_561f2934b320712c).

  <a id="reading-method-capi_561f2934b320712c"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\hiredisResetAllocators`](../../docs/core_catalog/bindings/db.lm2#L18866)

  Сбросить allocator для использования значений по умолчанию в libc

  **Форма вызова [`hiredisResetAllocators`](../../docs/core_catalog/bindings/db.lm2#L18866):**

  ```lm2
  db.redis\hiredis\hiredisResetAllocators()
  ```

  **Реализация C:** [alloc.c:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Falloc.c&lang=ru#line-54)

  Источник: [alloc.c:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Falloc.c&lang=ru#line-53) · [alloc.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Falloc.h&lang=ru#line-51) · [LMX adapter: db.lm2:18861](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18861)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_5f2e7f93f9abcdca).

  <a id="reading-method-capi_5f2e7f93f9abcdca"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\hiredisSetAllocators`](../../docs/core_catalog/bindings/db.lm2#L19304)

  Переопределить allocator Hiredis теми, которые предоставлены пользователем.

  **Форма вызова [`hiredisSetAllocators`](../../docs/core_catalog/bindings/db.lm2#L19304):**

  ```lm2
  db.redis\hiredis\hiredisSetAllocators(input_ha)
  ```

  <a id="worked-capi_1deb0c51eaec7ca4"></a>
  **Пример на LMX · `hiredisSetAllocators`**

  Соберём входные данные для `hiredisSetAllocators` в одном описании метода.

  ```lm2
  ReadHiredisSetAllocators:
      ha :@db.redis\hiredis\hiredisAllocFuncs
      return: db.redis\hiredis\hiredisAllocFuncs
      run:
          return: db.redis\hiredis\hiredisSetAllocators(ha)
  ```

  При вызове `run` получим значение типа `hiredisAllocFuncs`. Его можно передать следующему методу с таким же типом входа.

  **Реализация C:** [alloc.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Falloc.c&lang=ru#line-45)

  Источник: [alloc.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Falloc.c&lang=ru#line-44) · [alloc.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Falloc.h&lang=ru#line-50) · [LMX adapter: db.lm2:19298](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19298)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_1deb0c51eaec7ca4).

  <a id="reading-method-capi_1deb0c51eaec7ca4"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\redisFree`](../../docs/core_catalog/bindings/db.lm2#L19443)

  **Фрагмент исходного примера:**

  ```c
      c = redisConnectWithTimeout(hostname, port, timeout);
  }
  if (c == NULL || c->err) {
      if (c) {
          printf("Connection error: %s\n", c->errstr);
          redisFree(c);
      } else {
          printf("Connection error: can't allocate redis context\n");
      }
      exit(1);
  }

  /* PING server */
  ```

  Укажите адрес и порт Redis либо сокет Unix. По умолчанию используется 127.0.0.1:6379. Лицензия примера — BSD-3-Clause.

  **Форма вызова [`redisFree`](../../docs/core_catalog/bindings/db.lm2#L19443):**

  ```lm2
  db.redis\hiredis\redisFree(input_c)
  ```

  **Реализация C:** [hiredis.c:737](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-737)

  Источник: [hiredis.h:328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=ru#line-328) · [LMX adapter: db.lm2:19439](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19439) · [example.c:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fhiredis%2Fexamples%2Fexample.c&lang=ru#line-83)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_14aab942ef923835).

  <a id="reading-method-capi_14aab942ef923835"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\redisFreeKeepFd`](../../docs/core_catalog/bindings/db.lm2#L19435)

  **Форма вызова [`redisFreeKeepFd`](../../docs/core_catalog/bindings/db.lm2#L19435):**

  ```lm2
  db.redis\hiredis\redisFreeKeepFd(input_c)
  ```

  **Реализация C:** [hiredis.c:764](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-764)

  Источник: [hiredis.h:329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=ru#line-329) · [LMX adapter: db.lm2:19430](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19430)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_a5f503659de112ca).

  <a id="reading-method-capi_a5f503659de112ca"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\win32_freeaddrinfo`](../../docs/core_catalog/bindings/db.lm2#L19508)

  **Форма вызова [`win32_freeaddrinfo`](../../docs/core_catalog/bindings/db.lm2#L19508):**

  ```lm2
  db.redis\hiredis\win32_freeaddrinfo(input_res)
  ```

  **Реализация C:** [sockcompat.c:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsockcompat.c&lang=ru#line-149)

  Источник: [sockcompat.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsockcompat.h&lang=ru#line-62) · [LMX adapter: db.lm2:19504](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19504)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_5720252c7608f449).

  <a id="reading-method-capi_5720252c7608f449"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

### Буферы соединения

| Аргументы | Назначение и использование |
| --- | --- |
| `c` | Объект выбранного API: синхронный/асинхронный клиент, RESP-reader, клиент/сервер APR Redis или итератор. Он хранит состояние между вызовами. |
| `done` | Место для признака завершения redisBufferWrite: после вызова показывает, полностью ли отправлен выходной буфер. |

- [`db.redis\redisBufferWrite`](../../docs/core_catalog/bindings/db.lm2#L18128)

  Запишите output buffer в socket.

  **Форма вызова [`redisBufferWrite`](../../docs/core_catalog/bindings/db.lm2#L18128):**

  ```lm2
  db.redis\hiredis\redisBufferWrite(input_c input_done)
  ```

  <a id="worked-capi_a52bcefafbc2c14e"></a>
  **Пример на LMX · `redisBufferWrite`**

  Сверим ответ `redisBufferWrite` с контрольным значением `expected` того же типа.

  ```lm2
  int:
      observed := db.redis\hiredis\redisBufferWrite(c done), matches := observed = expected
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Возвращает REDIS_OK, когда buffer пуст или (часть) buffer была успешно записана в socket. Когда buffer пуст после операции записи, "done" устанавливается в 1 (если задан).

  Возвращает REDIS_ERR, если в базовой function c->funcs->write произошла неисправимая ошибка.

  </details>

  **Реализация C:** [hiredis.c:1011](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-1011)

  Источник: [hiredis.c:1002](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-1002) · [hiredis.h:331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=ru#line-331) · [LMX adapter: db.lm2:18120](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18120)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_a52bcefafbc2c14e).

  <a id="reading-method-capi_a52bcefafbc2c14e"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

<a id="purpose-resources"></a>
## Служебные операции

Служебные интерфейсы выбирают сервер, управляют таймерами, читают статистику и связывают клиент с внешним циклом событий. APR Redis и hiredis сохраняют собственные контексты и правила освобождения.

### Серверы, ключи и счётчики

| Аргументы | Назначение и использование |
| --- | --- |
| `rc`, `rs` | Объект выбранного API: синхронный/асинхронный клиент, RESP-reader, клиент/сервер APR Redis или итератор. Он хранит состояние между вызовами. |
| `host`, `port` | Адрес сервера, локальный адрес или путь Unix-сокета. fd/sockfd передают уже открытый сокет; addrlen задаёт размер структуры адреса. |
| `flags`, `timeout` | Настройки соединения и ожидания. tv/timeout используют предусмотренную API структуру времени, interval_ms — миллисекунды, usec — микросекунды; маски событий выбирают чтение/запись. |
| `key`, `data`, `data_len`, `data_size`, `inc`, `new_value`, `values`, `stats` | Ключ, данные и их длина; inc изменяет численный счётчик, new_value получает обновлённое значение. values/stats принимают набор ответов или статистику. |
| `baton`, `p`, `data_pool`, `temp_pool`, `min`, `smax`, `max`, `ttl` | Пулы памяти и пользовательское состояние; min/smax/max и ttl ограничивают пул соединений, rwto задаёт таймаут чтения/записи. |

- [`db.redis\redis_add_server`](../../docs/core_catalog/bindings/db.lm2#L16635)

  Добавляет сервер к клиентскому object. Добавление серверов не является thread-safe и должно выполняться один раз при запуске.

  **Форма вызова [`apr_redis_add_server`](../../docs/core_catalog/bindings/db.lm2#L16635):**

  ```lm2
  db.redis\apr_util\redis_add_server(input_rc input_server)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  предупреждение: изменение серверов после запуска может привести к тому, что ключи перейдут на другие серверы.

  </details>

  **Реализация C:** [apr_redis.c:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fredis%2Fapr_redis.c&lang=ru#line-143)

  Источник: [apr_redis.h:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=ru#line-176) · [LMX adapter: db.lm2:16627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16627) · [apr_redis.h:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=ru#line-184) · [LMX adapter: db.lm2:16627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16627)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_02111ffbc879e844).

  <a id="reading-method-capi_02111ffbc879e844"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`db.redis\redis_create`](../../docs/core_catalog/bindings/db.lm2#L16377)

  Создает новый клиентский object redisd.

  **Форма вызова [`apr_redis_create`](../../docs/core_catalog/bindings/db.lm2#L16377):**

  ```lm2
  db.redis\apr_util\redis_create(input_p input_max_servers input_flags input_rc)
  ```

  **Реализация C:** [apr_redis.c:483](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fredis%2Fapr_redis.c&lang=ru#line-483)

  Источник: [apr_redis.h:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=ru#line-239) · [LMX adapter: db.lm2:16365](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16365) · [apr_redis.h:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=ru#line-246) · [LMX adapter: db.lm2:16365](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16365)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_d0e1566f5fa06fc1).

  <a id="reading-method-capi_d0e1566f5fa06fc1"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`db.redis\redis_decr`](../../docs/core_catalog/bindings/db.lm2#L16469)

  Уменьшает значение

  **Форма вызова [`apr_redis_decr`](../../docs/core_catalog/bindings/db.lm2#L16469):**

  ```lm2
  db.redis\apr_util\redis_decr(input_rc input_key input_inc input_new_value)
  ```

  **Реализация C:** [apr_redis.c:1403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fredis%2Fapr_redis.c&lang=ru#line-1403)

  Источник: [apr_redis.h:339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=ru#line-339) · [LMX adapter: db.lm2:16457](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16457) · [apr_redis.h:346](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=ru#line-346) · [LMX adapter: db.lm2:16457](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16457)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_eaa565f194e81e59).

  <a id="reading-method-capi_eaa565f194e81e59"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`db.redis\redis_delete`](../../docs/core_catalog/bindings/db.lm2#L16509)

  Удаляет ключ с сервера

  **Форма вызова [`apr_redis_delete`](../../docs/core_catalog/bindings/db.lm2#L16509):**

  ```lm2
  db.redis\apr_util\redis_delete(input_rc input_key input_timeout)
  ```

  **Реализация C:** [apr_redis.c:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fredis%2Fapr_redis.c&lang=ru#line-1030)

  Источник: [apr_redis.h:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=ru#line-298) · [LMX adapter: db.lm2:16499](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16499) · [apr_redis.h:304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=ru#line-304) · [LMX adapter: db.lm2:16499](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16499)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_58d75b1a88e7f02f).

  <a id="reading-method-capi_58d75b1a88e7f02f"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`db.redis\redis_disable_server`](../../docs/core_catalog/bindings/db.lm2#L16616)

  Отключить сервер

  **Форма вызова [`apr_redis_disable_server`](../../docs/core_catalog/bindings/db.lm2#L16616):**

  ```lm2
  db.redis\apr_util\redis_disable_server(input_rc input_rs)
  ```

  **Реализация C:** [apr_redis.c:297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fredis%2Fapr_redis.c&lang=ru#line-297)

  Источник: [apr_redis.h:208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=ru#line-208) · [LMX adapter: db.lm2:16608](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16608) · [apr_redis.h:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=ru#line-213) · [LMX adapter: db.lm2:16608](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16608)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_0a3d190135de4c7e).

  <a id="reading-method-capi_0a3d190135de4c7e"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`db.redis\redis_enable_server`](../../docs/core_catalog/bindings/db.lm2#L16623)

  Позволяет снова использовать сервер

  **Форма вызова [`apr_redis_enable_server`](../../docs/core_catalog/bindings/db.lm2#L16623):**

  ```lm2
  db.redis\apr_util\redis_enable_server(input_rc input_rs)
  ```

  **Реализация C:** [apr_redis.c:285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fredis%2Fapr_redis.c&lang=ru#line-285)

  Источник: [apr_redis.h:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=ru#line-199) · [LMX adapter: db.lm2:16608](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16608) · [apr_redis.h:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=ru#line-204) · [LMX adapter: db.lm2:16608](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16608)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_adb2913a005881ce).

  <a id="reading-method-capi_adb2913a005881ce"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`db.redis\redis_find_server`](../../docs/core_catalog/bindings/db.lm2#L16494)

  Находит object сервера на основе пары имя хоста/порт.

  **Результат:** Сервер с совпадающим именем хоста и портом или NULL, если ничего не найдено.

  **Форма вызова [`apr_redis_find_server`](../../docs/core_catalog/bindings/db.lm2#L16494):**

  ```lm2
  db.redis\apr_util\redis_find_server(input_rc input_host input_port)
  ```

  **Реализация C:** [apr_redis.c:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fredis%2Fapr_redis.c&lang=ru#line-219)

  Источник: [apr_redis.h:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=ru#line-188) · [LMX adapter: db.lm2:16483](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16483) · [apr_redis.h:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=ru#line-195) · [LMX adapter: db.lm2:16483](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16483)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_6c9ccb4c518c0e89).

  <a id="reading-method-capi_6c9ccb4c518c0e89"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`db.redis\redis_find_server_hash`](../../docs/core_catalog/bindings/db.lm2#L16452)

  Выбирает сервер на основе хеша

  **Результат:** сервер, который контролирует указанный хэш

  **Форма вызова [`apr_redis_find_server_hash`](../../docs/core_catalog/bindings/db.lm2#L16452):**

  ```lm2
  db.redis\apr_util\redis_find_server_hash(input_rc input_hash)
  ```

  <a id="worked-capi_0ea96f1bf90f2e84"></a>
  **Пример на LMX · `apr_redis_find_server_hash`**

  Сохраним адрес, возвращённый `redis_find_server_hash`, и проверим его перед обращением к данным.

  ```lm2
  address :@db.redis\apr_util\apr_redis_server_t db.redis\apr_util\redis_find_server_hash(rc hash)
  hasAddress :int (address != 0)
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  см.: apr_redis_hash

  </details>

  **Реализация C:** [apr_redis.c:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fredis%2Fapr_redis.c&lang=ru#line-158)

  Источник: [apr_redis.h:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=ru#line-159) · [LMX adapter: db.lm2:16443](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16443) · [apr_redis.h:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=ru#line-166) · [LMX adapter: db.lm2:16443](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16443)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_0ea96f1bf90f2e84).

  <a id="reading-method-capi_0ea96f1bf90f2e84"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`db.redis\redis_find_server_hash_default`](../../docs/core_catalog/bindings/db.lm2#L16360)

  выбор сервера, совместимого со стандартным клиентом Perl.

  **Форма вызова [`apr_redis_find_server_hash_default`](../../docs/core_catalog/bindings/db.lm2#L16360):**

  ```lm2
  db.redis\apr_util\redis_find_server_hash_default(input_baton input_rc input_hash)
  ```

  **Реализация C:** [apr_redis.c:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fredis%2Fapr_redis.c&lang=ru#line-169)

  Источник: [apr_redis.h:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=ru#line-169) · [LMX adapter: db.lm2:16349](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16349) · [apr_redis.h:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=ru#line-172) · [LMX adapter: db.lm2:16349](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16349)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_a13472fb8435ba91).

  <a id="reading-method-capi_a13472fb8435ba91"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`db.redis\redis_getp`](../../docs/core_catalog/bindings/db.lm2#L16587)

  Получает значение с сервера, распределяя значение из p

  **Форма вызова [`apr_redis_getp`](../../docs/core_catalog/bindings/db.lm2#L16587):**

  ```lm2
  db.redis\apr_util\redis_getp(input_rc input_p input_key input_baton input_len input_flags)
  ```

  **Реализация C:** [apr_redis.c:938](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fredis%2Fapr_redis.c&lang=ru#line-938)

  Источник: [apr_redis.h:251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=ru#line-251) · [LMX adapter: db.lm2:16571](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16571) · [apr_redis.h:261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=ru#line-261) · [LMX adapter: db.lm2:16571](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16571)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_f21095fc223f0872).

  <a id="reading-method-capi_f21095fc223f0872"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`db.redis\redis_hash`](../../docs/core_catalog/bindings/db.lm2#L16526)

  Создает хеш crc32, используемый для разделения ключей между серверами. Хэш crc32 несовместим со старыми клиентами Redisd.

  **Результат:** crc32 хеш данных

  **Форма вызова [`apr_redis_hash`](../../docs/core_catalog/bindings/db.lm2#L16526):**

  ```lm2
  db.redis\apr_util\redis_hash(input_rc input_data input_data_len)
  ```

  **Реализация C:** [apr_redis.c:603](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fredis%2Fapr_redis.c&lang=ru#line-603)

  Источник: [apr_redis.h:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=ru#line-133) · [LMX adapter: db.lm2:16514](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16514) · [apr_redis.h:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=ru#line-141) · [LMX adapter: db.lm2:16514](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16514)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_b24fb25c54aac5c7).

  <a id="reading-method-capi_b24fb25c54aac5c7"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`db.redis\redis_hash_crc32`](../../docs/core_catalog/bindings/db.lm2#L16335)

  Чистый хеш CRC32. Используется некоторыми клиентами.

  **Форма вызова [`apr_redis_hash_crc32`](../../docs/core_catalog/bindings/db.lm2#L16335):**

  ```lm2
  db.redis\apr_util\redis_hash_crc32(input_baton input_data input_data_len)
  ```

  **Реализация C:** [apr_redis.c:579](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fredis%2Fapr_redis.c&lang=ru#line-579)

  Источник: [apr_redis.h:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=ru#line-145) · [LMX adapter: db.lm2:16324](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16324) · [apr_redis.h:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=ru#line-148) · [LMX adapter: db.lm2:16324](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16324)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_4505ddcc0ec4daa8).

  <a id="reading-method-capi_4505ddcc0ec4daa8"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`db.redis\redis_hash_default`](../../docs/core_catalog/bindings/db.lm2#L16344)

  хэш, совместимый со стандартным клиентом Perl.

  **Форма вызова [`apr_redis_hash_default`](../../docs/core_catalog/bindings/db.lm2#L16344):**

  ```lm2
  db.redis\apr_util\redis_hash_default(input_baton input_data input_data_len)
  ```

  **Реализация C:** [apr_redis.c:593](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fredis%2Fapr_redis.c&lang=ru#line-593)

  Источник: [apr_redis.h:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=ru#line-152) · [LMX adapter: db.lm2:16324](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16324) · [apr_redis.h:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=ru#line-155) · [LMX adapter: db.lm2:16324](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16324)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_960531d96badc468).

  <a id="reading-method-capi_960531d96badc468"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`db.redis\redis_incr`](../../docs/core_catalog/bindings/db.lm2#L16478)

  Увеличивает значение

  **Форма вызова [`apr_redis_incr`](../../docs/core_catalog/bindings/db.lm2#L16478):**

  ```lm2
  db.redis\apr_util\redis_incr(input_rc input_key input_inc input_new_value)
  ```

  **Реализация C:** [apr_redis.c:1397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fredis%2Fapr_redis.c&lang=ru#line-1397)

  Источник: [apr_redis.h:328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=ru#line-328) · [LMX adapter: db.lm2:16457](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16457) · [apr_redis.h:335](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=ru#line-335) · [LMX adapter: db.lm2:16457](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16457)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_ef8ec22de442f1ba).

  <a id="reading-method-capi_ef8ec22de442f1ba"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`db.redis\redis_info`](../../docs/core_catalog/bindings/db.lm2#L16430)

  Запросить INFO сервера

  **Форма вызова [`apr_redis_info`](../../docs/core_catalog/bindings/db.lm2#L16430):**

  ```lm2
  db.redis\apr_util\redis_info(input_rs input_p input_baton)
  ```

  **Реализация C:** [apr_redis.c:1159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fredis%2Fapr_redis.c&lang=ru#line-1159)

  Источник: [apr_redis.h:318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=ru#line-318) · [LMX adapter: db.lm2:16420](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16420) · [apr_redis.h:324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=ru#line-324) · [LMX adapter: db.lm2:16420](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16420)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_38172d803dec10d1).

  <a id="reading-method-capi_38172d803dec10d1"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`db.redis\redis_multgetp`](../../docs/core_catalog/bindings/db.lm2#L16603)

  Получает несколько значений с сервера, распределяя значения из p

  **Форма вызова [`apr_redis_multgetp`](../../docs/core_catalog/bindings/db.lm2#L16603):**

  ```lm2
  db.redis\apr_util\redis_multgetp(input_rc input_temp_pool input_data_pool input_values)
  ```

  **Реализация C:** [apr_redis.c:1409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fredis%2Fapr_redis.c&lang=ru#line-1409)

  Источник: [apr_redis.h:358](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=ru#line-358) · [LMX adapter: db.lm2:16592](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16592) · [apr_redis.h:368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=ru#line-368) · [LMX adapter: db.lm2:16592](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16592)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_b6263fa623c9a745).

  <a id="reading-method-capi_b6263fa623c9a745"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`db.redis\redis_ping`](../../docs/core_catalog/bindings/db.lm2#L16646)

  Пингует сервер

  **Форма вызова [`apr_redis_ping`](../../docs/core_catalog/bindings/db.lm2#L16646):**

  ```lm2
  db.redis\apr_util\redis_ping(input_rs)
  ```

  **Реализация C:** [apr_redis.c:1112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fredis%2Fapr_redis.c&lang=ru#line-1112)

  Источник: [apr_redis.h:352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=ru#line-352) · [LMX adapter: db.lm2:16640](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16640) · [apr_redis.h:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=ru#line-356) · [LMX adapter: db.lm2:16640](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16640)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_11ab2d4c063bdbd4).

  <a id="reading-method-capi_11ab2d4c063bdbd4"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`db.redis\redis_server_create`](../../docs/core_catalog/bindings/db.lm2#L16400)

  Создает новый object сервера. min, smax и max используются только при APR_HAS_THREADS.

  **Форма вызова [`apr_redis_server_create`](../../docs/core_catalog/bindings/db.lm2#L16400):**

  ```lm2
  db.redis\apr_util\redis_server_create(input_p input_host input_port input_min input_smax input_max input_ttl input_rwto input_ns)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  см.: apr_reslist_create

  </details>

  **Реализация C:** [apr_redis.c:425](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fredis%2Fapr_redis.c&lang=ru#line-425)

  Источник: [apr_redis.h:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=ru#line-216) · [LMX adapter: db.lm2:16382](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16382) · [apr_redis.h:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=ru#line-230) · [LMX adapter: db.lm2:16382](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16382)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_412f78c8ad3acb3e).

  <a id="reading-method-capi_412f78c8ad3acb3e"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`db.redis\redis_set`](../../docs/core_catalog/bindings/db.lm2#L16545)

  Устанавливает значение по ключу на сервере

  **Форма вызова [`apr_redis_set`](../../docs/core_catalog/bindings/db.lm2#L16545):**

  ```lm2
  db.redis\apr_util\redis_set(input_rc input_key input_baton input_data_size input_flags)
  ```

  **Реализация C:** [apr_redis.c:639](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fredis%2Fapr_redis.c&lang=ru#line-639)

  Источник: [apr_redis.h:268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=ru#line-268) · [LMX adapter: db.lm2:16531](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16531) · [apr_redis.h:276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=ru#line-276) · [LMX adapter: db.lm2:16531](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16531)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_80c8ecce28d0e018).

  <a id="reading-method-capi_80c8ecce28d0e018"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`db.redis\redis_setex`](../../docs/core_catalog/bindings/db.lm2#L16566)

  Устанавливает значение по ключу на сервере

  **Форма вызова [`apr_redis_setex`](../../docs/core_catalog/bindings/db.lm2#L16566):**

  ```lm2
  db.redis\apr_util\redis_setex(input_rc input_key input_baton input_data_size input_timeout input_flags)
  ```

  **Реализация C:** [apr_redis.c:740](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fredis%2Fapr_redis.c&lang=ru#line-740)

  Источник: [apr_redis.h:282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=ru#line-282) · [LMX adapter: db.lm2:16550](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16550) · [apr_redis.h:291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=ru#line-291) · [LMX adapter: db.lm2:16550](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16550)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_0a2ec092cfb05510).

  <a id="reading-method-capi_0a2ec092cfb05510"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`db.redis\redis_stats`](../../docs/core_catalog/bindings/db.lm2#L16415)

  Запросить сервер для получения статистики

  **Форма вызова [`apr_redis_stats`](../../docs/core_catalog/bindings/db.lm2#L16415):**

  ```lm2
  db.redis\apr_util\redis_stats(input_rs input_p input_stats)
  ```

  **Реализация C:** [apr_redis.c:1520](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fredis%2Fapr_redis.c&lang=ru#line-1520)

  Источник: [apr_redis.h:443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=ru#line-443) · [LMX adapter: db.lm2:16405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16405) · [apr_redis.h:449](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=ru#line-449) · [LMX adapter: db.lm2:16405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16405)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_583fa44a8e49f382).

  <a id="reading-method-capi_583fa44a8e49f382"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`db.redis\redis_version`](../../docs/core_catalog/bindings/db.lm2#L16438)

  Запросить версию сервера

  **Форма вызова [`apr_redis_version`](../../docs/core_catalog/bindings/db.lm2#L16438):**

  ```lm2
  db.redis\apr_util\redis_version(input_rs input_p input_baton)
  ```

  **Реализация C:** [apr_redis.c:1221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fredis%2Fapr_redis.c&lang=ru#line-1221)

  Источник: [apr_redis.h:308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=ru#line-308) · [LMX adapter: db.lm2:16420](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16420) · [apr_redis.h:314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=ru#line-314) · [LMX adapter: db.lm2:16420](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16420)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_1dba297c8f4325cd).

  <a id="reading-method-capi_1dba297c8f4325cd"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

### Чтение чисел из диапазона

| Аргументы | Назначение и использование |
| --- | --- |
| `start`, `end`, `out`, `options` | Start/end ограничивают читаемый диапазон символов, out получает разобранное число float/double. Options задаёт правила распознавания численной записи. |

- [`db.redis\ffc_from_chars_double`](../../docs/core_catalog/bindings/db.lm2#L17160)

  При включении из модуля трансляции FFC_IMPL function критического пути API объявляются always_inline, поэтому GCC встраивает их в сайты вызовов в тот же TU. В TU, отличных от FFC_IMPL, объявления являются простыми extern.

  **Форма вызова [`ffc_from_chars_double`](../../docs/core_catalog/bindings/db.lm2#L17160):**

  ```lm2
  db.redis\hiredis\ffc_from_chars_double(input_start input_end input_out)
  ```

  Источник: [ffc.h:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=ru#line-239) · [LMX adapter: db.lm2:17150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17150) · [ffc.h:254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=ru#line-254) · [LMX adapter: db.lm2:17150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17150)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_c20f64d947d812e6).

  <a id="reading-method-capi_c20f64d947d812e6"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\ffc_from_chars_double_options`](../../docs/core_catalog/bindings/db.lm2#L17175)

  **Форма вызова [`ffc_from_chars_double_options`](../../docs/core_catalog/bindings/db.lm2#L17175):**

  ```lm2
  db.redis\hiredis\ffc_from_chars_double_options(input_start input_end input_out input_options)
  ```

  **Реализация в заголовке:** [ffc.h:3252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=ru#line-3252) · [LMX adapter: db.lm2:17165](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17165)

  Источник: [ffc.h:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=ru#line-255) · [LMX adapter: db.lm2:17165](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17165)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_9f6bb8556ee14c00).

  <a id="reading-method-capi_9f6bb8556ee14c00"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\ffc_from_chars_float`](../../docs/core_catalog/bindings/db.lm2#L17201)

  **Форма вызова [`ffc_from_chars_float`](../../docs/core_catalog/bindings/db.lm2#L17201):**

  ```lm2
  db.redis\hiredis\ffc_from_chars_float(input_start input_end input_out)
  ```

  <a id="worked-capi_84adb41ef766db8e"></a>
  **Пример на LMX · `ffc_from_chars_float`**

  Соберём входные данные для `ffc_from_chars_float` в одном описании метода.

  ```lm2
  ReadFfcFromCharsFloat:
      const: start :@char
      const: end :@char
      givenOut :@float
      return: db.redis\hiredis\ffc_result
      run:
          return: db.redis\hiredis\ffc_from_chars_float(start end givenOut)
  ```

  При вызове `run` получим значение типа `ffc_result`. Его можно передать следующему методу с таким же типом входа.

  Источник: [ffc.h:263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=ru#line-263) · [LMX adapter: db.lm2:17193](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17193)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_84adb41ef766db8e).

  <a id="reading-method-capi_84adb41ef766db8e"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\ffc_from_chars_float_options`](../../docs/core_catalog/bindings/db.lm2#L17216)

  **Форма вызова [`ffc_from_chars_float_options`](../../docs/core_catalog/bindings/db.lm2#L17216):**

  ```lm2
  db.redis\hiredis\ffc_from_chars_float_options(input_start input_end input_out input_options)
  ```

  **Реализация в заголовке:** [ffc.h:3278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=ru#line-3278) · [LMX adapter: db.lm2:17206](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17206)

  Источник: [ffc.h:264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=ru#line-264) · [LMX adapter: db.lm2:17206](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17206)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_f85d584416170f96).

  <a id="reading-method-capi_f85d584416170f96"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

### Интеграция с циклами событий

| Аргументы | Назначение и использование |
| --- | --- |
| `ac` | Объект выбранного API: синхронный/асинхронный клиент, RESP-reader, клиент/сервер APR Redis или итератор. Он хранит состояние между вызовами. |
| `privdata`, `loop` | Callback, его пользовательские данные и цикл событий. Асинхронный клиент вызывает обработчик после события или получения ответа. |

- [`db.redis\redisAeAddWrite`](../../docs/core_catalog/bindings/db.lm2#L18942)

  **Форма вызова [`redisAeAddWrite`](../../docs/core_catalog/bindings/db.lm2#L18942):**

  ```lm2
  db.redis\hiredis\redisAeAddWrite(input_privdata)
  ```

  **Реализация в заголовке:** [ae.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fae.h&lang=ru#line-77) · [LMX adapter: db.lm2:18933](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18933)

  Источник: [ae.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fae.h&lang=ru#line-77) · [LMX adapter: db.lm2:18933](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18933)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_a729ce022c8e7f65).

  <a id="reading-method-capi_a729ce022c8e7f65"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\redisAeAttach`](../../docs/core_catalog/bindings/db.lm2#L17617)

  **Форма вызова [`redisAeAttach`](../../docs/core_catalog/bindings/db.lm2#L17617):**

  ```lm2
  db.redis\hiredis\redisAeAttach(input_loop input_ac)
  ```

  **Реализация в заголовке:** [ae.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fae.h&lang=ru#line-102) · [LMX adapter: db.lm2:17610](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17610)

  Источник: [ae.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fae.h&lang=ru#line-102) · [LMX adapter: db.lm2:17610](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17610)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_52bd84af92e0f68e).

  <a id="reading-method-capi_52bd84af92e0f68e"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\redisAeCleanup`](../../docs/core_catalog/bindings/db.lm2#L18947)

  **Форма вызова [`redisAeCleanup`](../../docs/core_catalog/bindings/db.lm2#L18947):**

  ```lm2
  db.redis\hiredis\redisAeCleanup(input_privdata)
  ```

  **Реализация в заголовке:** [ae.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fae.h&lang=ru#line-95) · [LMX adapter: db.lm2:18933](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18933)

  Источник: [ae.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fae.h&lang=ru#line-95) · [LMX adapter: db.lm2:18933](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18933)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_061c000d7963d72d).

  <a id="reading-method-capi_061c000d7963d72d"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\redisAeDelWrite`](../../docs/core_catalog/bindings/db.lm2#L18957)

  **Форма вызова [`redisAeDelWrite`](../../docs/core_catalog/bindings/db.lm2#L18957):**

  ```lm2
  db.redis\hiredis\redisAeDelWrite(input_privdata)
  ```

  **Реализация в заголовке:** [ae.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fae.h&lang=ru#line-86) · [LMX adapter: db.lm2:18933](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18933)

  Источник: [ae.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fae.h&lang=ru#line-86) · [LMX adapter: db.lm2:18933](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18933)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_bae0f1fffd9ea52f).

  <a id="reading-method-capi_bae0f1fffd9ea52f"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\redisIvykisAddWrite`](../../docs/core_catalog/bindings/db.lm2#L18967)

  **Форма вызова [`redisIvykisAddWrite`](../../docs/core_catalog/bindings/db.lm2#L18967):**

  ```lm2
  db.redis\hiredis\redisIvykisAddWrite(input_privdata)
  ```

  **Реализация в заголовке:** [ivykis.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fivykis.h&lang=ru#line-32) · [LMX adapter: db.lm2:18933](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18933)

  Источник: [ivykis.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fivykis.h&lang=ru#line-32) · [LMX adapter: db.lm2:18933](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18933)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_5344a5e34dddbe7a).

  <a id="reading-method-capi_5344a5e34dddbe7a"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\redisIvykisAttach`](../../docs/core_catalog/bindings/db.lm2#L19323)

  **Форма вызова [`redisIvykisAttach`](../../docs/core_catalog/bindings/db.lm2#L19323):**

  ```lm2
  db.redis\hiredis\redisIvykisAttach(input_ac)
  ```

  **Реализация в заголовке:** [ivykis.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fivykis.h&lang=ru#line-49) · [LMX adapter: db.lm2:19318](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19318)

  Источник: [ivykis.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fivykis.h&lang=ru#line-49) · [LMX adapter: db.lm2:19318](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19318)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_803804b828958406).

  <a id="reading-method-capi_803804b828958406"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\redisIvykisCleanup`](../../docs/core_catalog/bindings/db.lm2#L18972)

  **Форма вызова [`redisIvykisCleanup`](../../docs/core_catalog/bindings/db.lm2#L18972):**

  ```lm2
  db.redis\hiredis\redisIvykisCleanup(input_privdata)
  ```

  **Реализация в заголовке:** [ivykis.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fivykis.h&lang=ru#line-42) · [LMX adapter: db.lm2:18933](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18933)

  Источник: [ivykis.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fivykis.h&lang=ru#line-42) · [LMX adapter: db.lm2:18933](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18933)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_ad04ea2705820db9).

  <a id="reading-method-capi_ad04ea2705820db9"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\redisIvykisDelWrite`](../../docs/core_catalog/bindings/db.lm2#L18982)

  **Форма вызова [`redisIvykisDelWrite`](../../docs/core_catalog/bindings/db.lm2#L18982):**

  ```lm2
  db.redis\hiredis\redisIvykisDelWrite(input_privdata)
  ```

  **Реализация в заголовке:** [ivykis.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fivykis.h&lang=ru#line-37) · [LMX adapter: db.lm2:18933](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18933)

  Источник: [ivykis.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fivykis.h&lang=ru#line-37) · [LMX adapter: db.lm2:18933](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18933)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_2a420727fbda1435).

  <a id="reading-method-capi_2a420727fbda1435"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\redisLibevAddWrite`](../../docs/core_catalog/bindings/db.lm2#L18992)

  **Форма вызова [`redisLibevAddWrite`](../../docs/core_catalog/bindings/db.lm2#L18992):**

  ```lm2
  db.redis\hiredis\redisLibevAddWrite(input_privdata)
  ```

  **Реализация в заголовке:** [libev.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibev.h&lang=ru#line-89) · [LMX adapter: db.lm2:18933](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18933)

  Источник: [libev.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibev.h&lang=ru#line-89) · [LMX adapter: db.lm2:18933](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18933)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_0f5f29223203528c).

  <a id="reading-method-capi_0f5f29223203528c"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\redisLibevAttach`](../../docs/core_catalog/bindings/db.lm2#L19203)

  **Форма вызова [`redisLibevAttach`](../../docs/core_catalog/bindings/db.lm2#L19203):**

  ```lm2
  db.redis\hiredis\redisLibevAttach(input_ac)
  ```

  <a id="worked-capi_d697c81ed25abb1d"></a>
  **Пример на LMX · `redisLibevAttach`**

  Сверим ответ `redisLibevAttach` с контрольным значением `expected` того же типа.

  ```lm2
  int:
      observed := db.redis\hiredis\redisLibevAttach(ac), matches := observed = expected
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  **Реализация в заголовке:** [libev.h:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibev.h&lang=ru#line-151) · [LMX adapter: db.lm2:19197](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19197)

  Источник: [libev.h:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibev.h&lang=ru#line-151) · [LMX adapter: db.lm2:19197](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19197)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_d697c81ed25abb1d).

  <a id="reading-method-capi_d697c81ed25abb1d"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\redisLibevCleanup`](../../docs/core_catalog/bindings/db.lm2#L18997)

  **Форма вызова [`redisLibevCleanup`](../../docs/core_catalog/bindings/db.lm2#L18997):**

  ```lm2
  db.redis\hiredis\redisLibevCleanup(input_privdata)
  ```

  **Реализация в заголовке:** [libev.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibev.h&lang=ru#line-119) · [LMX adapter: db.lm2:18933](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18933)

  Источник: [libev.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibev.h&lang=ru#line-119) · [LMX adapter: db.lm2:18933](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18933)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_9d87d56092f09fcd).

  <a id="reading-method-capi_9d87d56092f09fcd"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\redisLibevDelWrite`](../../docs/core_catalog/bindings/db.lm2#L19007)

  **Форма вызова [`redisLibevDelWrite`](../../docs/core_catalog/bindings/db.lm2#L19007):**

  ```lm2
  db.redis\hiredis\redisLibevDelWrite(input_privdata)
  ```

  **Реализация в заголовке:** [libev.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibev.h&lang=ru#line-100) · [LMX adapter: db.lm2:18933](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18933)

  Источник: [libev.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibev.h&lang=ru#line-100) · [LMX adapter: db.lm2:18933](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18933)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_fa768db5a9553699).

  <a id="reading-method-capi_fa768db5a9553699"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\redisLibevStopTimer`](../../docs/core_catalog/bindings/db.lm2#L19012)

  **Форма вызова [`redisLibevStopTimer`](../../docs/core_catalog/bindings/db.lm2#L19012):**

  ```lm2
  db.redis\hiredis\redisLibevStopTimer(input_privdata)
  ```

  **Реализация в заголовке:** [libev.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibev.h&lang=ru#line-111) · [LMX adapter: db.lm2:18933](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18933)

  Источник: [libev.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibev.h&lang=ru#line-111) · [LMX adapter: db.lm2:18933](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18933)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_d7e12583337ca943).

  <a id="reading-method-capi_d7e12583337ca943"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\redisLibhvAddWrite`](../../docs/core_catalog/bindings/db.lm2#L19047)

  **Форма вызова [`redisLibhvAddWrite`](../../docs/core_catalog/bindings/db.lm2#L19047):**

  ```lm2
  db.redis\hiredis\redisLibhvAddWrite(input_privdata)
  ```

  **Реализация в заголовке:** [libhv.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibhv.h&lang=ru#line-35) · [LMX adapter: db.lm2:18933](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18933)

  Источник: [libhv.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibhv.h&lang=ru#line-35) · [LMX adapter: db.lm2:18933](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18933)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_6964d195f2d3ff73).

  <a id="reading-method-capi_6964d195f2d3ff73"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\redisLibhvAttach`](../../docs/core_catalog/bindings/db.lm2#L17769)

  **Форма вызова [`redisLibhvAttach`](../../docs/core_catalog/bindings/db.lm2#L17769):**

  ```lm2
  db.redis\hiredis\redisLibhvAttach(input_ac input_loop)
  ```

  **Реализация в заголовке:** [libhv.h:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibhv.h&lang=ru#line-87) · [LMX adapter: db.lm2:17762](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17762)

  Источник: [libhv.h:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibhv.h&lang=ru#line-87) · [LMX adapter: db.lm2:17762](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17762)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_512c7fb10db7b3e9).

  <a id="reading-method-capi_512c7fb10db7b3e9"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\redisLibhvCleanup`](../../docs/core_catalog/bindings/db.lm2#L19052)

  **Форма вызова [`redisLibhvCleanup`](../../docs/core_catalog/bindings/db.lm2#L19052):**

  ```lm2
  db.redis\hiredis\redisLibhvCleanup(input_privdata)
  ```

  **Реализация в заголовке:** [libhv.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibhv.h&lang=ru#line-45) · [LMX adapter: db.lm2:18933](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18933)

  Источник: [libhv.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibhv.h&lang=ru#line-45) · [LMX adapter: db.lm2:18933](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18933)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_182d170259738625).

  <a id="reading-method-capi_182d170259738625"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\redisLibhvDelWrite`](../../docs/core_catalog/bindings/db.lm2#L19062)

  **Форма вызова [`redisLibhvDelWrite`](../../docs/core_catalog/bindings/db.lm2#L19062):**

  ```lm2
  db.redis\hiredis\redisLibhvDelWrite(input_privdata)
  ```

  **Реализация в заголовке:** [libhv.h:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibhv.h&lang=ru#line-40) · [LMX adapter: db.lm2:18933](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18933)

  Источник: [libhv.h:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibhv.h&lang=ru#line-40) · [LMX adapter: db.lm2:18933](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18933)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_a83fa4edba7662e2).

  <a id="reading-method-capi_a83fa4edba7662e2"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\redisLibuvAddWrite`](../../docs/core_catalog/bindings/db.lm2#L19072)

  **Форма вызова [`redisLibuvAddWrite`](../../docs/core_catalog/bindings/db.lm2#L19072):**

  ```lm2
  db.redis\hiredis\redisLibuvAddWrite(input_privdata)
  ```

  **Реализация в заголовке:** [libuv.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibuv.h&lang=ru#line-56) · [LMX adapter: db.lm2:18933](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18933)

  Источник: [libuv.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibuv.h&lang=ru#line-56) · [LMX adapter: db.lm2:18933](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18933)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_9ee686d3535eca00).

  <a id="reading-method-capi_9ee686d3535eca00"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\redisLibuvAttach`](../../docs/core_catalog/bindings/db.lm2#L17911)

  **Форма вызова [`redisLibuvAttach`](../../docs/core_catalog/bindings/db.lm2#L17911):**

  ```lm2
  db.redis\hiredis\redisLibuvAttach(input_ac input_loop)
  ```

  **Реализация в заголовке:** [libuv.h:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibuv.h&lang=ru#line-141) · [LMX adapter: db.lm2:17904](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17904)

  Источник: [libuv.h:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibuv.h&lang=ru#line-141) · [LMX adapter: db.lm2:17904](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17904)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_0903a6bfd11a53df).

  <a id="reading-method-capi_0903a6bfd11a53df"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\redisLibuvCleanup`](../../docs/core_catalog/bindings/db.lm2#L19077)

  **Форма вызова [`redisLibuvCleanup`](../../docs/core_catalog/bindings/db.lm2#L19077):**

  ```lm2
  db.redis\hiredis\redisLibuvCleanup(input_privdata)
  ```

  **Реализация в заголовке:** [libuv.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibuv.h&lang=ru#line-130) · [LMX adapter: db.lm2:18933](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18933)

  Источник: [libuv.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibuv.h&lang=ru#line-130) · [LMX adapter: db.lm2:18933](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18933)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_876b7bc4111d9397).

  <a id="reading-method-capi_876b7bc4111d9397"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\redisLibuvDelWrite`](../../docs/core_catalog/bindings/db.lm2#L19087)

  **Форма вызова [`redisLibuvDelWrite`](../../docs/core_catalog/bindings/db.lm2#L19087):**

  ```lm2
  db.redis\hiredis\redisLibuvDelWrite(input_privdata)
  ```

  **Реализация в заголовке:** [libuv.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibuv.h&lang=ru#line-69) · [LMX adapter: db.lm2:18933](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18933)

  Источник: [libuv.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibuv.h&lang=ru#line-69) · [LMX adapter: db.lm2:18933](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18933)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_fc56578a3e0ac071).

  <a id="reading-method-capi_fc56578a3e0ac071"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

### Контекст, параметры и вспомогательные операции

| Аргументы | Назначение и использование |
| --- | --- |
| `c`, `ht`, `ac`, `iter`, `redisAsyncCtx` | Объект выбранного API: синхронный/асинхронный клиент, RESP-reader, клиент/сервер APR Redis или итератор. Он хранит состояние между вызовами. |
| `sockfd`, `fd`, `node`, `service` | Адрес сервера, локальный адрес или путь Unix-сокета. fd/sockfd передают уже открытый сокет; addrlen задаёт размер структуры адреса. |
| `interval`, `flags`, `interval_ms`, `timeout_` | Настройки соединения и ожидания. tv/timeout используют предусмотренную API структуру времени, interval_ms — миллисекунды, usec — микросекунды; маски событий выбирают чтение/запись. |
| `privdata`, `data`, `callback`, `privDataPtr`, `user_data`, `runLoop` | Callback, его пользовательские данные и цикл событий. Асинхронный клиент вызывает обработчик после события или получения ответа. |
| `key`, `source`, `buf`, `size`, `len`, `str`, `val`, `type` | Ключ/значение таблицы, байтовый диапазон либо параметр сокета. Настройку сокета задают уровнем, именем, значением и размером значения. |

- [`db.redis\c99_snprintf`](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_cafc2c3b84540eff)

  **Форма вызова `c99_snprintf`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация в заголовке:** [win32.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fwin32.h&lang=ru#line-38) · [Описание LMX: databases_hiredis.lmx:113](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_hiredis.lmx&lang=ru#line-113)

  Источник: [win32.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fwin32.h&lang=ru#line-38) · [Описание LMX: databases_hiredis.lmx:113](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_hiredis.lmx&lang=ru#line-113)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_cafc2c3b84540eff).

  <a id="reading-method-capi_cafc2c3b84540eff"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\c99_vsnprintf`](../../docs/core_catalog/bindings/db.lm2#L17633)

  **Форма вызова [`c99_vsnprintf`](../../docs/core_catalog/bindings/db.lm2#L17633):**

  ```lm2
  db.redis\hiredis\c99_vsnprintf(input_str input_size input_format input_ap)
  ```

  **Реализация в заголовке:** [win32.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fwin32.h&lang=ru#line-26) · [LMX adapter: db.lm2:17622](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17622)

  Источник: [win32.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fwin32.h&lang=ru#line-26) · [LMX adapter: db.lm2:17622](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17622)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_45d67b73f59a1b65).

  <a id="reading-method-capi_45d67b73f59a1b65"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\dictAdd`](../../docs/core_catalog/bindings/db.lm2#L17696)

  Добавить элемент в целевую hash table

  **Форма вызова [`dictAdd`](../../docs/core_catalog/bindings/db.lm2#L17696):**

  ```lm2
  db.redis\hiredis\dictAdd(input_ht input_key input_val)
  ```

  **Реализация C:** [dict.c:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fdict.c&lang=ru#line-141)

  Источник: [dict.c:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fdict.c&lang=ru#line-140) · [dict.h:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fdict.h&lang=ru#line-117) · [LMX adapter: db.lm2:17687](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17687)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_6c985de3d60a1217).

  <a id="reading-method-capi_6c985de3d60a1217"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\dictCreate`](../../docs/core_catalog/bindings/db.lm2#L17658)

  Создайте новую hash table

  **Форма вызова [`dictCreate`](../../docs/core_catalog/bindings/db.lm2#L17658):**

  ```lm2
  db.redis\hiredis\dictCreate(input_type input_privDataPtr)
  ```

  **Реализация C:** [dict.c:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fdict.c&lang=ru#line-74)

  Источник: [dict.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fdict.c&lang=ru#line-73) · [dict.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fdict.h&lang=ru#line-115) · [LMX adapter: db.lm2:17649](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17649)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_b88b58751d0c0b8d).

  <a id="reading-method-capi_b88b58751d0c0b8d"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\dictDelete`](../../docs/core_catalog/bindings/db.lm2#L17671)

  Найти и удалить элемент

  **Форма вызова [`dictDelete`](../../docs/core_catalog/bindings/db.lm2#L17671):**

  ```lm2
  db.redis\hiredis\dictDelete(input_ht input_key)
  ```

  **Реализация C:** [dict.c:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fdict.c&lang=ru#line-194)

  Источник: [dict.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fdict.c&lang=ru#line-193) · [dict.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fdict.h&lang=ru#line-119) · [LMX adapter: db.lm2:17663](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17663)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_84f36d21d82a24e4).

  <a id="reading-method-capi_84f36d21d82a24e4"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\dictExpand`](../../docs/core_catalog/bindings/db.lm2#L17718)

  Разверните или создайте хеш-таблицу

  **Форма вызова [`dictExpand`](../../docs/core_catalog/bindings/db.lm2#L17718):**

  ```lm2
  db.redis\hiredis\dictExpand(input_ht input_size)
  ```

  **Реализация C:** [dict.c:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fdict.c&lang=ru#line-92)

  Источник: [dict.c:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fdict.c&lang=ru#line-91) · [dict.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fdict.h&lang=ru#line-116) · [LMX adapter: db.lm2:17710](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17710)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_eab6179b517c14eb).

  <a id="reading-method-capi_eab6179b517c14eb"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\dictFind`](../../docs/core_catalog/bindings/db.lm2#L17682)

  **Форма вызова [`dictFind`](../../docs/core_catalog/bindings/db.lm2#L17682):**

  ```lm2
  db.redis\hiredis\dictFind(input_ht input_key)
  ```

  **Реализация C:** [dict.c:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fdict.c&lang=ru#line-255)

  Источник: [dict.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fdict.h&lang=ru#line-121) · [LMX adapter: db.lm2:17675](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17675)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_44143ce98ef4e967).

  <a id="reading-method-capi_44143ce98ef4e967"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\dictGenHashFunction`](../../docs/core_catalog/bindings/db.lm2#L17362)

  API

  **Форма вызова [`dictGenHashFunction`](../../docs/core_catalog/bindings/db.lm2#L17362):**

  ```lm2
  db.redis\hiredis\dictGenHashFunction(input_buf input_len)
  ```

  <a id="worked-capi_b61fc4bffd70b419"></a>
  **Пример на LMX · `dictGenHashFunction`**

  Сверим ответ `dictGenHashFunction` с контрольным значением `expected` того же типа.

  ```lm2
  observed :uint db.redis\hiredis\dictGenHashFunction(buf len)
  matches :int (observed = expected)
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Общая хэш-function (популярная от Бернштейна).
  Я протестировал несколько, и это было лучшее.

  </details>

  **Реализация C:** [dict.c:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fdict.c&lang=ru#line-54)

  Источник: [dict.c:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fdict.c&lang=ru#line-52) · [dict.h:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fdict.h&lang=ru#line-113) · [LMX adapter: db.lm2:17354](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17354)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_b61fc4bffd70b419).

  <a id="reading-method-capi_b61fc4bffd70b419"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\dictInitIterator`](../../docs/core_catalog/bindings/db.lm2#L17644)

  **Форма вызова [`dictInitIterator`](../../docs/core_catalog/bindings/db.lm2#L17644):**

  ```lm2
  db.redis\hiredis\dictInitIterator(input_iter input_ht)
  ```

  **Реализация C:** [dict.c:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fdict.c&lang=ru#line-270)

  Источник: [dict.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fdict.h&lang=ru#line-122) · [LMX adapter: db.lm2:17638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17638)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_8674c7657b82480d).

  <a id="reading-method-capi_8674c7657b82480d"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\dictNext`](../../docs/core_catalog/bindings/db.lm2#L19284)

  **Форма вызова [`dictNext`](../../docs/core_catalog/bindings/db.lm2#L19284):**

  ```lm2
  db.redis\hiredis\dictNext(input_iter)
  ```

  **Реализация C:** [dict.c:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fdict.c&lang=ru#line-277)

  Источник: [dict.h:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fdict.h&lang=ru#line-123) · [LMX adapter: db.lm2:19279](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19279)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_1222f651ba47fe69).

  <a id="reading-method-capi_1222f651ba47fe69"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\dictRelease`](../../docs/core_catalog/bindings/db.lm2#L19274)

  Очистить и освободить hash table

  **Форма вызова [`dictRelease`](../../docs/core_catalog/bindings/db.lm2#L19274):**

  ```lm2
  db.redis\hiredis\dictRelease(input_ht)
  ```

  **Реализация C:** [dict.c:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fdict.c&lang=ru#line-250)

  Источник: [dict.c:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fdict.c&lang=ru#line-249) · [dict.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fdict.h&lang=ru#line-120) · [LMX adapter: db.lm2:19269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19269)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_eec8535436eb8863).

  <a id="reading-method-capi_eec8535436eb8863"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\dictReplace`](../../docs/core_catalog/bindings/db.lm2#L17705)

  Добавьте элемент, отбросив старый, если ключ уже существует. Верните 1, если ключ был добавлен с нуля, 0, если элемент с таким ключом уже существовал, а dictReplace() только что выполнил операцию обновления значения.

  **Форма вызова [`dictReplace`](../../docs/core_catalog/bindings/db.lm2#L17705):**

  ```lm2
  db.redis\hiredis\dictReplace(input_ht input_key input_val)
  ```

  **Реализация C:** [dict.c:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fdict.c&lang=ru#line-169)

  Источник: [dict.c:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fdict.c&lang=ru#line-165) · [dict.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fdict.h&lang=ru#line-118) · [LMX adapter: db.lm2:17687](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17687)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_e0afef6809a7fa0e).

  <a id="reading-method-capi_e0afef6809a7fa0e"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\on_timer_close`](../../docs/core_catalog/bindings/db.lm2#L19533)

  **Форма вызова [`on_timer_close`](../../docs/core_catalog/bindings/db.lm2#L19533):**

  ```lm2
  db.redis\hiredis\on_timer_close(input_handle)
  ```

  **Реализация в заголовке:** [libuv.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibuv.h&lang=ru#line-81) · [LMX adapter: db.lm2:19524](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19524)

  Источник: [libuv.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibuv.h&lang=ru#line-81) · [LMX adapter: db.lm2:19524](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19524)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_e0726c60d4af8a88).

  <a id="reading-method-capi_e0726c60d4af8a88"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\redisCheckSocketError`](../../docs/core_catalog/bindings/db.lm2#L19400)

  **Форма вызова [`redisCheckSocketError`](../../docs/core_catalog/bindings/db.lm2#L19400):**

  ```lm2
  db.redis\hiredis\redisCheckSocketError(input_c)
  ```

  **Реализация C:** [net.c:433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fnet.c&lang=ru#line-433)

  Источник: [net.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fnet.h&lang=ru#line-44) · [LMX adapter: db.lm2:19388](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19388)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_559ad4b4f88b4b10).

  <a id="reading-method-capi_559ad4b4f88b4b10"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\redisEnableKeepAlive`](../../docs/core_catalog/bindings/db.lm2#L19406)

  Включите соединение KeepAlive.

  **Форма вызова [`redisEnableKeepAlive`](../../docs/core_catalog/bindings/db.lm2#L19406):**

  ```lm2
  db.redis\hiredis\redisEnableKeepAlive(input_c)
  ```

  **Реализация C:** [hiredis.c:962](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-962)

  Источник: [hiredis.c:961](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-961) · [hiredis.h:325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=ru#line-325) · [LMX adapter: db.lm2:19388](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19388)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_955be16b68d646f4).

  <a id="reading-method-capi_955be16b68d646f4"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\redisEnableKeepAliveWithInterval`](../../docs/core_catalog/bindings/db.lm2#L18053)

  **Форма вызова [`redisEnableKeepAliveWithInterval`](../../docs/core_catalog/bindings/db.lm2#L18053):**

  ```lm2
  db.redis\hiredis\redisEnableKeepAliveWithInterval(input_c input_interval)
  ```

  **Реализация C:** [hiredis.c:957](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-957)

  Источник: [hiredis.h:326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=ru#line-326) · [LMX adapter: db.lm2:18046](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18046)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_7f76854790dd2ded).

  <a id="reading-method-capi_7f76854790dd2ded"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\redisKeepAlive`](../../docs/core_catalog/bindings/db.lm2#L18059)

  **Форма вызова [`redisKeepAlive`](../../docs/core_catalog/bindings/db.lm2#L18059):**

  ```lm2
  db.redis\hiredis\redisKeepAlive(input_c input_interval)
  ```

  **Реализация C:** [net.c:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fnet.c&lang=ru#line-201)

  Источник: [net.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fnet.h&lang=ru#line-51) · [LMX adapter: db.lm2:18046](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18046)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_1a890f2e8ae171a5).

  <a id="reading-method-capi_1a890f2e8ae171a5"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\redisMacOSAddWrite`](../../docs/core_catalog/bindings/db.lm2#L19097)

  **Форма вызова [`redisMacOSAddWrite`](../../docs/core_catalog/bindings/db.lm2#L19097):**

  ```lm2
  db.redis\hiredis\redisMacOSAddWrite(input_privdata)
  ```

  **Реализация в заголовке:** [macosx.h:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fmacosx.h&lang=ru#line-73) · [LMX adapter: db.lm2:18933](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18933)

  Источник: [macosx.h:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fmacosx.h&lang=ru#line-73) · [LMX adapter: db.lm2:18933](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18933)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_2695bb2b37d2fcd6).

  <a id="reading-method-capi_2695bb2b37d2fcd6"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\redisMacOSAttach`](../../docs/core_catalog/bindings/db.lm2#L17730)

  **Форма вызова [`redisMacOSAttach`](../../docs/core_catalog/bindings/db.lm2#L17730):**

  ```lm2
  db.redis\hiredis\redisMacOSAttach(input_redisAsyncCtx input_runLoop)
  ```

  **Реализация в заголовке:** [macosx.h:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fmacosx.h&lang=ru#line-105) · [LMX adapter: db.lm2:17723](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17723)

  Источник: [macosx.h:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fmacosx.h&lang=ru#line-105) · [LMX adapter: db.lm2:17723](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17723)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_16f3d21c09ed15a4).

  <a id="reading-method-capi_16f3d21c09ed15a4"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\redisMacOSCleanup`](../../docs/core_catalog/bindings/db.lm2#L19102)

  **Форма вызова [`redisMacOSCleanup`](../../docs/core_catalog/bindings/db.lm2#L19102):**

  ```lm2
  db.redis\hiredis\redisMacOSCleanup(input_privdata)
  ```

  **Реализация в заголовке:** [macosx.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fmacosx.h&lang=ru#line-83) · [LMX adapter: db.lm2:18933](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18933)

  Источник: [macosx.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fmacosx.h&lang=ru#line-83) · [LMX adapter: db.lm2:18933](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18933)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_2a6f21834bd8d1de).

  <a id="reading-method-capi_2a6f21834bd8d1de"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\redisMacOSDelWrite`](../../docs/core_catalog/bindings/db.lm2#L19112)

  **Форма вызова [`redisMacOSDelWrite`](../../docs/core_catalog/bindings/db.lm2#L19112):**

  ```lm2
  db.redis\hiredis\redisMacOSDelWrite(input_privdata)
  ```

  **Реализация в заголовке:** [macosx.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fmacosx.h&lang=ru#line-78) · [LMX adapter: db.lm2:18933](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18933)

  Источник: [macosx.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fmacosx.h&lang=ru#line-78) · [LMX adapter: db.lm2:18933](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18933)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_cf81fd622f32f667).

  <a id="reading-method-capi_cf81fd622f32f667"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\redisModuleAddWrite`](../../docs/core_catalog/bindings/db.lm2#L19122)

  **Форма вызова [`redisModuleAddWrite`](../../docs/core_catalog/bindings/db.lm2#L19122):**

  ```lm2
  db.redis\hiredis\redisModuleAddWrite(input_privdata)
  ```

  **Реализация в заголовке:** [redismoduleapi.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fredismoduleapi.h&lang=ru#line-52) · [LMX adapter: db.lm2:18933](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18933)

  Источник: [redismoduleapi.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fredismoduleapi.h&lang=ru#line-52) · [LMX adapter: db.lm2:18933](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18933)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_9eb677e93dfe3e5e).

  <a id="reading-method-capi_9eb677e93dfe3e5e"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\redisModuleAttach`](../../docs/core_catalog/bindings/db.lm2#L17757)

  **Форма вызова [`redisModuleAttach`](../../docs/core_catalog/bindings/db.lm2#L17757):**

  ```lm2
  db.redis\hiredis\redisModuleAttach(input_ac input_module_ctx)
  ```

  **Реализация в заголовке:** [redismoduleapi.h:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fredismoduleapi.h&lang=ru#line-113) · [LMX adapter: db.lm2:17749](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17749)

  Источник: [redismoduleapi.h:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fredismoduleapi.h&lang=ru#line-113) · [LMX adapter: db.lm2:17749](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17749)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_e0f05508d838d2e2).

  <a id="reading-method-capi_e0f05508d838d2e2"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\redisModuleCleanup`](../../docs/core_catalog/bindings/db.lm2#L19127)

  **Форма вызова [`redisModuleCleanup`](../../docs/core_catalog/bindings/db.lm2#L19127):**

  ```lm2
  db.redis\hiredis\redisModuleCleanup(input_privdata)
  ```

  **Реализация в заголовке:** [redismoduleapi.h:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fredismoduleapi.h&lang=ru#line-76) · [LMX adapter: db.lm2:18933](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18933)

  Источник: [redismoduleapi.h:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fredismoduleapi.h&lang=ru#line-76) · [LMX adapter: db.lm2:18933](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18933)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_57cf7dc4da8adab9).

  <a id="reading-method-capi_57cf7dc4da8adab9"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\redisModuleCompatibilityCheck`](../../docs/core_catalog/bindings/db.lm2#L18841)

  Проверьте, совместима ли версия Redis с adapter.

  **Форма вызова [`redisModuleCompatibilityCheck`](../../docs/core_catalog/bindings/db.lm2#L18841):**

  ```lm2
  db.redis\hiredis\redisModuleCompatibilityCheck()
  ```

  **Реализация в заголовке:** [redismoduleapi.h:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fredismoduleapi.h&lang=ru#line-103) · [LMX adapter: db.lm2:18829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18829)

  Источник: [redismoduleapi.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fredismoduleapi.h&lang=ru#line-102) · [LMX adapter: db.lm2:18829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18829) · [redismoduleapi.h:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fredismoduleapi.h&lang=ru#line-103) · [LMX adapter: db.lm2:18829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18829)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_512bbb171abeae85).

  <a id="reading-method-capi_512bbb171abeae85"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\redisModuleDelWrite`](../../docs/core_catalog/bindings/db.lm2#L19137)

  **Форма вызова [`redisModuleDelWrite`](../../docs/core_catalog/bindings/db.lm2#L19137):**

  ```lm2
  db.redis\hiredis\redisModuleDelWrite(input_privdata)
  ```

  **Реализация в заголовке:** [redismoduleapi.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fredismoduleapi.h&lang=ru#line-60) · [LMX adapter: db.lm2:18933](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18933)

  Источник: [redismoduleapi.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fredismoduleapi.h&lang=ru#line-60) · [LMX adapter: db.lm2:18933](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18933)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_e1f7947ecaa73fd3).

  <a id="reading-method-capi_e1f7947ecaa73fd3"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\redisModuleStopTimer`](../../docs/core_catalog/bindings/db.lm2#L19142)

  **Форма вызова [`redisModuleStopTimer`](../../docs/core_catalog/bindings/db.lm2#L19142):**

  ```lm2
  db.redis\hiredis\redisModuleStopTimer(input_privdata)
  ```

  **Реализация в заголовке:** [redismoduleapi.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fredismoduleapi.h&lang=ru#line-68) · [LMX adapter: db.lm2:18933](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18933)

  Источник: [redismoduleapi.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fredismoduleapi.h&lang=ru#line-68) · [LMX adapter: db.lm2:18933](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18933)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_b45cf12e162eb917).

  <a id="reading-method-capi_b45cf12e162eb917"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\redisNetClose`](../../docs/core_catalog/bindings/db.lm2#L19448)

  **Форма вызова [`redisNetClose`](../../docs/core_catalog/bindings/db.lm2#L19448):**

  ```lm2
  db.redis\hiredis\redisNetClose(input_c)
  ```

  **Реализация C:** [net.c:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fnet.c&lang=ru#line-76)

  Источник: [net.h:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fnet.h&lang=ru#line-40) · [LMX adapter: db.lm2:19439](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19439)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_c8c1f4162486ba59).

  <a id="reading-method-capi_c8c1f4162486ba59"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\redisNetWrite`](../../docs/core_catalog/bindings/db.lm2#L19426)

  **Форма вызова [`redisNetWrite`](../../docs/core_catalog/bindings/db.lm2#L19426):**

  ```lm2
  db.redis\hiredis\redisNetWrite(input_c)
  ```

  **Реализация C:** [net.c:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fnet.c&lang=ru#line-105)

  Источник: [net.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fnet.h&lang=ru#line-42) · [LMX adapter: db.lm2:19421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19421)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_34fec9fb989d494c).

  <a id="reading-method-capi_34fec9fb989d494c"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\redisSetTcpNoDelay`](../../docs/core_catalog/bindings/db.lm2#L19417)

  **Форма вызова [`redisSetTcpNoDelay`](../../docs/core_catalog/bindings/db.lm2#L19417):**

  ```lm2
  db.redis\hiredis\redisSetTcpNoDelay(input_c)
  ```

  **Реализация C:** [net.c:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fnet.c&lang=ru#line-255)

  Источник: [net.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fnet.h&lang=ru#line-54) · [LMX adapter: db.lm2:19388](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19388)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_45f0944409996f9b).

  <a id="reading-method-capi_45f0944409996f9b"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\redis_source_add_write`](../../docs/core_catalog/bindings/db.lm2#L16930)

  **Форма вызова [`redis_source_add_write`](../../docs/core_catalog/bindings/db.lm2#L16930):**

  ```lm2
  db.redis\hiredis\redis_source_add_write(input_data)
  ```

  **Реализация в заголовке:** [glib.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fglib.h&lang=ru#line-35) · [LMX adapter: db.lm2:16921](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16921)

  Источник: [glib.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fglib.h&lang=ru#line-35) · [LMX adapter: db.lm2:16921](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16921)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_4add2314b4811bfb).

  <a id="reading-method-capi_4add2314b4811bfb"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\redis_source_check`](../../docs/core_catalog/bindings/db.lm2#L19214)

  **Форма вызова [`redis_source_check`](../../docs/core_catalog/bindings/db.lm2#L19214):**

  ```lm2
  db.redis\hiredis\redis_source_check(input_source)
  ```

  **Реализация в заголовке:** [glib.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fglib.h&lang=ru#line-81) · [LMX adapter: db.lm2:19208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19208)

  Источник: [glib.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fglib.h&lang=ru#line-81) · [LMX adapter: db.lm2:19208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19208)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_d79dc39de175364d).

  <a id="reading-method-capi_d79dc39de175364d"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\redis_source_cleanup`](../../docs/core_catalog/bindings/db.lm2#L16935)

  **Форма вызова [`redis_source_cleanup`](../../docs/core_catalog/bindings/db.lm2#L16935):**

  ```lm2
  db.redis\hiredis\redis_source_cleanup(input_data)
  ```

  **Реализация в заголовке:** [glib.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fglib.h&lang=ru#line-53) · [LMX adapter: db.lm2:16921](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16921)

  Источник: [glib.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fglib.h&lang=ru#line-53) · [LMX adapter: db.lm2:16921](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16921)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_34b877c2c0ab18a9).

  <a id="reading-method-capi_34b877c2c0ab18a9"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\redis_source_del_write`](../../docs/core_catalog/bindings/db.lm2#L16945)

  **Форма вызова [`redis_source_del_write`](../../docs/core_catalog/bindings/db.lm2#L16945):**

  ```lm2
  db.redis\hiredis\redis_source_del_write(input_data)
  ```

  **Реализация в заголовке:** [glib.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fglib.h&lang=ru#line-44) · [LMX adapter: db.lm2:16921](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16921)

  Источник: [glib.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fglib.h&lang=ru#line-44) · [LMX adapter: db.lm2:16921](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16921)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_c447784ef3bbdf40).

  <a id="reading-method-capi_c447784ef3bbdf40"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\redis_source_dispatch`](../../docs/core_catalog/bindings/db.lm2#L17465)

  **Форма вызова [`redis_source_dispatch`](../../docs/core_catalog/bindings/db.lm2#L17465):**

  ```lm2
  db.redis\hiredis\redis_source_dispatch(input_source input_callback input_user_data)
  ```

  **Реализация в заголовке:** [glib.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fglib.h&lang=ru#line-88) · [LMX adapter: db.lm2:17454](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17454)

  Источник: [glib.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fglib.h&lang=ru#line-88) · [LMX adapter: db.lm2:17454](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17454)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_d6ba2717bf01f030).

  <a id="reading-method-capi_d6ba2717bf01f030"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\redis_source_finalize`](../../docs/core_catalog/bindings/db.lm2#L19223)

  **Форма вызова [`redis_source_finalize`](../../docs/core_catalog/bindings/db.lm2#L19223):**

  ```lm2
  db.redis\hiredis\redis_source_finalize(input_source)
  ```

  **Реализация в заголовке:** [glib.h:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fglib.h&lang=ru#line-112) · [LMX adapter: db.lm2:19218](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19218)

  Источник: [glib.h:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fglib.h&lang=ru#line-112) · [LMX adapter: db.lm2:19218](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19218)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_058192825da3ede6).

  <a id="reading-method-capi_058192825da3ede6"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\redis_source_new`](../../docs/core_catalog/bindings/db.lm2#L19337)

  **Форма вызова [`redis_source_new`](../../docs/core_catalog/bindings/db.lm2#L19337):**

  ```lm2
  db.redis\hiredis\redis_source_new(input_ac)
  ```

  **Реализация в заголовке:** [glib.h:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fglib.h&lang=ru#line-123) · [LMX adapter: db.lm2:19332](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19332)

  Источник: [glib.h:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fglib.h&lang=ru#line-123) · [LMX adapter: db.lm2:19332](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19332)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_ff9f3f142ed2ba79).

  <a id="reading-method-capi_ff9f3f142ed2ba79"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\redis_source_prepare`](../../docs/core_catalog/bindings/db.lm2#L17478)

  **Форма вызова [`redis_source_prepare`](../../docs/core_catalog/bindings/db.lm2#L17478):**

  ```lm2
  db.redis\hiredis\redis_source_prepare(input_source input_timeout_)
  ```

  **Реализация в заголовке:** [glib.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fglib.h&lang=ru#line-72) · [LMX adapter: db.lm2:17470](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17470)

  Источник: [glib.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fglib.h&lang=ru#line-72) · [LMX adapter: db.lm2:17470](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17470)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_93d55d746da9d125).

  <a id="reading-method-capi_93d55d746da9d125"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\win32_close`](../../docs/core_catalog/bindings/db.lm2#L16828)

  **Форма вызова [`win32_close`](../../docs/core_catalog/bindings/db.lm2#L16828):**

  ```lm2
  db.redis\hiredis\win32_close(input_fd)
  ```

  **Реализация C:** [sockcompat.c:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsockcompat.c&lang=ru#line-240)

  Источник: [sockcompat.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsockcompat.h&lang=ru#line-69) · [LMX adapter: db.lm2:16823](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16823)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_a7762eb72fa5f09e).

  <a id="reading-method-capi_a7762eb72fa5f09e"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\win32_gai_strerror`](../../docs/core_catalog/bindings/db.lm2#L16966)

  **Форма вызова [`win32_gai_strerror`](../../docs/core_catalog/bindings/db.lm2#L16966):**

  ```lm2
  db.redis\hiredis\win32_gai_strerror(input_errcode)
  ```

  **Реализация C:** [sockcompat.c:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsockcompat.c&lang=ru#line-134)

  Источник: [sockcompat.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsockcompat.h&lang=ru#line-61) · [LMX adapter: db.lm2:16961](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16961)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_6a67ff95e916f58c).

  <a id="reading-method-capi_6a67ff95e916f58c"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\win32_getaddrinfo`](../../docs/core_catalog/bindings/db.lm2#L17145)

  Эмулируем те части socket BSD API, которые нам нужны (переопределяем подписи Winsock).

  **Форма вызова [`win32_getaddrinfo`](../../docs/core_catalog/bindings/db.lm2#L17145):**

  ```lm2
  db.redis\hiredis\win32_getaddrinfo(input_node input_service input_hints input_res)
  ```

  **Реализация C:** [sockcompat.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsockcompat.c&lang=ru#line-115)

  Источник: [sockcompat.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsockcompat.h&lang=ru#line-59) · [LMX adapter: db.lm2:17133](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17133) · [sockcompat.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsockcompat.h&lang=ru#line-60) · [LMX adapter: db.lm2:17133](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17133)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_5101ecdadc8fa69f).

  <a id="reading-method-capi_5101ecdadc8fa69f"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\win32_getsockopt`](../../docs/core_catalog/bindings/db.lm2#L17058)

  **Форма вызова [`win32_getsockopt`](../../docs/core_catalog/bindings/db.lm2#L17058):**

  ```lm2
  db.redis\hiredis\win32_getsockopt(input_sockfd input_level input_optname input_optval input_optlen)
  ```

  **Реализация C:** [sockcompat.c:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsockcompat.c&lang=ru#line-198)

  Источник: [sockcompat.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsockcompat.h&lang=ru#line-67) · [LMX adapter: db.lm2:17046](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17046)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_3b181a98bef1d52c).

  <a id="reading-method-capi_3b181a98bef1d52c"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\win32_ioctl`](../../docs/core_catalog/bindings/db.lm2#L17111)

  **Форма вызова [`win32_ioctl`](../../docs/core_catalog/bindings/db.lm2#L17111):**

  ```lm2
  db.redis\hiredis\win32_ioctl(input_fd input_request input_argp)
  ```

  **Реализация C:** [sockcompat.c:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsockcompat.c&lang=ru#line-165)

  Источник: [sockcompat.h:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsockcompat.h&lang=ru#line-64) · [LMX adapter: db.lm2:17102](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17102)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_c7627eb20901d8dc).

  <a id="reading-method-capi_c7627eb20901d8dc"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\win32_recv`](../../docs/core_catalog/bindings/db.lm2#L17076)

  **Форма вызова [`win32_recv`](../../docs/core_catalog/bindings/db.lm2#L17076):**

  ```lm2
  db.redis\hiredis\win32_recv(input_sockfd input_buf input_len input_flags)
  ```

  **Реализация C:** [sockcompat.c:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsockcompat.c&lang=ru#line-246)

  Источник: [sockcompat.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsockcompat.h&lang=ru#line-70) · [LMX adapter: db.lm2:17063](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17063)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_fec60fdb93692e5e).

  <a id="reading-method-capi_fec60fdb93692e5e"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\win32_redisKeepAlive`](../../docs/core_catalog/bindings/db.lm2#L17024)

  **Форма вызова [`win32_redisKeepAlive`](../../docs/core_catalog/bindings/db.lm2#L17024):**

  ```lm2
  db.redis\hiredis\win32_redisKeepAlive(input_sockfd input_interval_ms)
  ```

  **Реализация C:** [sockcompat.c:264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsockcompat.c&lang=ru#line-264)

  Источник: [sockcompat.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsockcompat.h&lang=ru#line-75) · [LMX adapter: db.lm2:17016](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17016)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_6cafc390fc89a60a).

  <a id="reading-method-capi_6cafc390fc89a60a"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\win32_send`](../../docs/core_catalog/bindings/db.lm2#L17011)

  **Форма вызова [`win32_send`](../../docs/core_catalog/bindings/db.lm2#L17011):**

  ```lm2
  db.redis\hiredis\win32_send(input_sockfd input_buf input_len input_flags)
  ```

  **Реализация C:** [sockcompat.c:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsockcompat.c&lang=ru#line-252)

  Источник: [sockcompat.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsockcompat.h&lang=ru#line-71) · [LMX adapter: db.lm2:16999](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16999)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_3494eb43032b7283).

  <a id="reading-method-capi_3494eb43032b7283"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\win32_setsockopt`](../../docs/core_catalog/bindings/db.lm2#L17041)

  **Форма вызова [`win32_setsockopt`](../../docs/core_catalog/bindings/db.lm2#L17041):**

  ```lm2
  db.redis\hiredis\win32_setsockopt(input_sockfd input_level input_optname input_optval input_optlen)
  ```

  **Реализация C:** [sockcompat.c:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsockcompat.c&lang=ru#line-227)

  Источник: [sockcompat.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsockcompat.h&lang=ru#line-68) · [LMX adapter: db.lm2:17029](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17029)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_397aa8afc2818807).

  <a id="reading-method-capi_397aa8afc2818807"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

- [`db.redis\win32_socket`](../../docs/core_catalog/bindings/db.lm2#L16957)

  **Форма вызова [`win32_socket`](../../docs/core_catalog/bindings/db.lm2#L16957):**

  ```lm2
  db.redis\hiredis\win32_socket(input_domain input_type input_protocol)
  ```

  **Реализация C:** [sockcompat.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsockcompat.c&lang=ru#line-153)

  Источник: [sockcompat.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsockcompat.h&lang=ru#line-63) · [LMX adapter: db.lm2:16950](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16950)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_65f8b3864284898b).

  <a id="reading-method-capi_65f8b3864284898b"></a>

  [По теме: Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)

[Все группы операторов](../operators.ru.md)
