# Работа с Redis

Работа с Redis — библиотеки Apache APR-util и hiredis.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `db\redis`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| hiredis | [Справка](../../docs/core_catalog/bindings/databases_hiredis.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/db.lm2#L14005) | Форматирование Redis/RESP, пошаговый разбор и операции соединения. |
| Apache APR-util | [Справка](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/db.lm2#L13635) | Дополнительные службы APR: кодирование, контейнеры, XML и доступ к данным. |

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

- [`db\redis\redisAsyncConnect`](../../docs/core_catalog/bindings/db.lm2#L14624)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: BSD-3-Clause. Пример не запускался (NOT_RUN). Условия запуска: Redis на 127.0.0.1:6379; значение для SET берётся из последнего argv.

  Источник: [async.h:120](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L120) · [example-poll.c:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/hiredis/examples/example-poll.c#L45)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_0c4e7861afb94ae4).

- [`db\redis\redisAsyncConnectBind`](../../docs/core_catalog/bindings/db.lm2#L14657)

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\redisAsyncConnectBind(ip := input_ip; port := input_port; source_addr := input_source_addr)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [async.h:121](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L121)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_83edad76e9bec3a1).

- [`db\redis\redisAsyncConnectBindWithReuse`](../../docs/core_catalog/bindings/db.lm2#L14664)

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\redisAsyncConnectBindWithReuse(ip := input_ip; port := input_port; source_addr := input_source_addr)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [async.h:122](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L122)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_09de4a221fa36d19).

- [`db\redis\redisAsyncConnectUnix`](../../docs/core_catalog/bindings/db.lm2#L14083)

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\redisAsyncConnectUnix(path := input_path)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [async.h:124](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L124)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_1ecfffa584a16868).

- [`db\redis\redisAsyncConnectWithOptions`](../../docs/core_catalog/bindings/db.lm2#L14117)

  function, прокси-сервер для Hiredis

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\redisAsyncConnectWithOptions(options := input_options)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [async.h:118](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L118) · [async.h:119](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L119)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_6ec48896532c5ceb).

- [`db\redis\redisAsyncDisconnect`](../../docs/core_catalog/bindings/db.lm2#L16612)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: BSD-3-Clause. Пример не запускался (NOT_RUN). Условия запуска: Redis на 127.0.0.1:6379; значение для SET берётся из последнего argv.

  Источник: [async.c:454](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.c#L454) · [async.h:131](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L131)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_58e2fd3c29629174).

- [`db\redis\redisAsyncHandleTimeout`](../../docs/core_catalog/bindings/db.lm2#L16631)

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\redisAsyncHandleTimeout(ac := input_ac)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [async.h:137](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L137)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_4c8f658626d0a607).

- [`db\redis\redisAsyncSetConnectCallback`](../../docs/core_catalog/bindings/db.lm2#L15425)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: BSD-3-Clause. Пример не запускался (NOT_RUN). Условия запуска: Redis на 127.0.0.1:6379; значение для SET берётся из последнего argv.

  Источник: [async.h:125](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L125) · [example-poll.c:53](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/hiredis/examples/example-poll.c#L53)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_ef18b315062a682b).

- [`db\redis\redisAsyncSetConnectCallbackNC`](../../docs/core_catalog/bindings/db.lm2#L15437)

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\redisAsyncSetConnectCallbackNC(ac := input_ac; fn := input_fn)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [async.h:126](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L126)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_dd0ed4396cfc86f6).

- [`db\redis\redisAsyncSetDisconnectCallback`](../../docs/core_catalog/bindings/db.lm2#L15449)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: BSD-3-Clause. Пример не запускался (NOT_RUN). Условия запуска: Redis на 127.0.0.1:6379; значение для SET берётся из последнего argv.

  Источник: [async.h:127](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L127) · [example-poll.c:54](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/hiredis/examples/example-poll.c#L54)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_06aaf1ab1be2401e).

- [`db\redis\redisAsyncSetTimeout`](../../docs/core_catalog/bindings/db.lm2#L15305)

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\redisAsyncSetTimeout(ac := input_ac; tv := input_tv)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [async.h:130](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L130)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_2e09b5ef036246fd).

- [`db\redis\redisConnectUnixWithTimeout`](../../docs/core_catalog/bindings/db.lm2#L14612)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: BSD-3-Clause. Пример не запускался (NOT_RUN). Условия запуска: Redis по host/port либо через socket Unix; по умолчанию 127.0.0.1:6379.

  Источник: [hiredis.h:308](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L308) · [example.c:76](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/hiredis/examples/example.c#L76)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_3b8a2746a2ea4b2f).

- [`db\redis\redisConnectWithTimeout`](../../docs/core_catalog/bindings/db.lm2#L14698)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: BSD-3-Clause. Пример не запускался (NOT_RUN). Условия запуска: Redis по host/port либо через socket Unix; по умолчанию 127.0.0.1:6379.

  Источник: [hiredis.h:301](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L301) · [example.c:78](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/hiredis/examples/example.c#L78)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_13bae3d6d987b06a).

- [`db\redis\redisContextSetTcpUserTimeout`](../../docs/core_catalog/bindings/db.lm2#L15736)

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\redisContextSetTcpUserTimeout(c := input_c; timeout := input_timeout)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [net.h:55](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/net.h#L55)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_b9af3248c2275f09).

- [`db\redis\redisContextSetTimeout`](../../docs/core_catalog/bindings/db.lm2#L15569)

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\redisContextSetTimeout(c := input_c; tv := input_tv)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [net.h:45](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/net.h#L45)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_08d3713f7c867bd6).

- [`db\redis\redisLibevSetTimeout`](../../docs/core_catalog/bindings/db.lm2#L15035)

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\redisLibevSetTimeout(privdata := input_privdata; tv := input_tv)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [libev.h:136](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libev.h#L136)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_54cea881b9a358c0).

- [`db\redis\redisLibevTimeout`](../../docs/core_catalog/bindings/db.lm2#L14486)

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\redisLibevTimeout(timer := input_timer; revents := input_revents)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [libev.h:127](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libev.h#L127)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_b3e309904b2c4613).

- [`db\redis\redisLibeventSetTimeout`](../../docs/core_catalog/bindings/db.lm2#L15041)

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\redisLibeventSetTimeout(privdata := input_privdata; tv := input_tv)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [libevent.h:138](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libevent.h#L138)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_11c24d239d2f500f).

- [`db\redis\redisLibhvSetTimeout`](../../docs/core_catalog/bindings/db.lm2#L15047)

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\redisLibhvSetTimeout(privdata := input_privdata; tv := input_tv)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [libhv.h:62](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libhv.h#L62)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_078c112a5b96652b).

- [`db\redis\redisLibhvTimeout`](../../docs/core_catalog/bindings/db.lm2#L16576)

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\redisLibhvTimeout(timer := input_timer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [libhv.h:57](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libhv.h#L57)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_f74289522acbe4c3).

- [`db\redis\redisLibsdeventSetTimeout`](../../docs/core_catalog/bindings/db.lm2#L15069)

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\redisLibsdeventSetTimeout(userdata := input_userdata; tv := input_tv)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [libsdevent.h:136](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libsdevent.h#L136)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_9ed609415ae2b81f).

- [`db\redis\redisLibsdeventTimeoutHandler`](../../docs/core_catalog/bindings/db.lm2#L15797)

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\redisLibsdeventTimeoutHandler(s := input_s; usec := input_usec; userdata := input_userdata)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [libsdevent.h:31](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libsdevent.h#L31)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_02bca6d5c05d6513).

- [`db\redis\redisLibuvSetTimeout`](../../docs/core_catalog/bindings/db.lm2#L15053)

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\redisLibuvSetTimeout(privdata := input_privdata; tv := input_tv)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [libuv.h:114](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libuv.h#L114)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_2525806e8b941f68).

- [`db\redis\redisLibuvTimeout`](../../docs/core_catalog/bindings/db.lm2#L15885)

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\redisLibuvTimeout(timer := input_timer; status := input_status)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [libuv.h:105](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libuv.h#L105)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_51f37cf36ff3fa1f).

- [`db\redis\redisModuleSetTimeout`](../../docs/core_catalog/bindings/db.lm2#L15059)

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\redisModuleSetTimeout(privdata := input_privdata; tv := input_tv)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [redismoduleapi.h:92](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/redismoduleapi.h#L92)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_a9e5f631d07221ae).

- [`db\redis\redisModuleTimeout`](../../docs/core_catalog/bindings/db.lm2#L15137)

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\redisModuleTimeout(ctx := input_ctx; privdata := input_privdata)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [redismoduleapi.h:84](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/redismoduleapi.h#L84)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_5e9bf1dc624607b2).

- [`db\redis\redisSetTcpUserTimeout`](../../docs/core_catalog/bindings/db.lm2#L15743)

  Установите опцию socket TCP_USER_TIMEOUT.

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\redisSetTcpUserTimeout(c := input_c; timeout := input_timeout)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [hiredis.c:966](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.c#L966) · [hiredis.h:327](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L327)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_fab36c0cf739fdb4).

- [`db\redis\redisSetTimeout`](../../docs/core_catalog/bindings/db.lm2#L15576)

  Установите timeout чтения/записи для блокирующего socket.

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\redisSetTimeout(c := input_c; tv := input_tv)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [hiredis.c:950](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.c#L950) · [hiredis.h:324](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L324)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_88032263b64c4a77).

### Создание и настройка соединения

| Аргументы | Назначение и использование |
| --- | --- |
| `c`, `redis_ssl_ctx` | Объект выбранного API: синхронный/асинхронный клиент, RESP-reader, клиент/сервер APR Redis или итератор. Он хранит состояние между вызовами. |
| `ip`, `port`, `source_addr`, `path`, `fd` | Адрес сервера, локальный адрес или путь Unix-сокета. fd/sockfd передают уже открытый сокет; addrlen задаёт размер структуры адреса. |
| `options` | Настройки соединения и ожидания. tv/timeout используют предусмотренную API структуру времени, interval_ms — миллисекунды, usec — микросекунды; маски событий выбирают чтение/запись. |

- [`db\redis\redisCheckConnectDone`](../../docs/core_catalog/bindings/db.lm2#L15690)

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\redisCheckConnectDone(c := input_c; completed := input_completed)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [net.h:52](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/net.h#L52)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_5f8b85a8c33b2c87).

- [`db\redis\redisConnect`](../../docs/core_catalog/bindings/db.lm2#L14637)

  Подключитесь к instance Redis. В случае ошибки field error в возвращаемом context будет установлено в return value function ошибки. Если набор function ответа не указан, будет использоваться набор по умолчанию.

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\redisConnect(ip := input_ip; port := input_port)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [hiredis.c:882](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.c#L882) · [hiredis.h:300](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L300)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_0f369f836396b201).

- [`db\redis\redisConnectBindNonBlock`](../../docs/core_catalog/bindings/db.lm2#L14677)

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\redisConnectBindNonBlock(ip := input_ip; port := input_port; source_addr := input_source_addr)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [hiredis.h:303](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L303)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_8056b9b91dddc767).

- [`db\redis\redisConnectBindNonBlockWithReuse`](../../docs/core_catalog/bindings/db.lm2#L14684)

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\redisConnectBindNonBlockWithReuse(ip := input_ip; port := input_port; source_addr := input_source_addr)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [hiredis.h:305](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L305)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_99d77ffa2485b14b).

- [`db\redis\redisConnectFd`](../../docs/core_catalog/bindings/db.lm2#L14201)

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\redisConnectFd(fd := input_fd)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [hiredis.h:310](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L310)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_94582831454d18d9).

- [`db\redis\redisConnectNonBlock`](../../docs/core_catalog/bindings/db.lm2#L14643)

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\redisConnectNonBlock(ip := input_ip; port := input_port)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [hiredis.h:302](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L302)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_2df90ea392573b13).

- [`db\redis\redisConnectUnix`](../../docs/core_catalog/bindings/db.lm2#L14092)

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\redisConnectUnix(path := input_path)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [hiredis.h:307](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L307)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_7eb0d7c9a7b51076).

- [`db\redis\redisConnectUnixNonBlock`](../../docs/core_catalog/bindings/db.lm2#L14097)

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\redisConnectUnixNonBlock(path := input_path)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [hiredis.h:309](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L309)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_9e08f133778f5b47).

- [`db\redis\redisConnectWithOptions`](../../docs/core_catalog/bindings/db.lm2#L14126)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: BSD-3-Clause. Пример не запускался (NOT_RUN). Условия запуска: Redis 6+ с RESP3, без обязательных TLS и аутентификации; тестовые key:* будут изменены.

  Источник: [hiredis.h:299](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L299) · [example-push.c:130](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/hiredis/examples/example-push.c#L130)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_56cc03626d7bd5c0).

- [`db\redis\redisInitiateSSL`](../../docs/core_catalog/bindings/db.lm2#L15589)

  Инициируйте согласование SSL/TLS  для предоставленного object OpenSSL SSL.

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\redisInitiateSSL(c := input_c; ssl := input_ssl)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [hiredis_ssl.h:171](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis_ssl.h#L171) · [hiredis_ssl.h:175](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis_ssl.h#L175)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_881242c51dc4465a).

- [`db\redis\redisInitiateSSLWithContext`](../../docs/core_catalog/bindings/db.lm2#L15664)

  Запустите SSL на существующем redisContext.

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\redisInitiateSSLWithContext(c := input_c; redis_ssl_ctx := input_redis_ssl_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ssl.c:503](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/ssl.c#L503) · [hiredis_ssl.h:161](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis_ssl.h#L161)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_bbf6dab8cef20c5c).

- [`db\redis\redisReconnect`](../../docs/core_catalog/bindings/db.lm2#L16693)

  Восстановите данный context, используя сохраненную информацию.

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\redisReconnect(c := input_c)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [hiredis.h:312](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L312) · [hiredis.h:321](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L321)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_44152a5735857fa5).

### Транспорт и привязка к циклу событий

| Аргументы | Назначение и использование |
| --- | --- |
| `c`, `redis_ssl_ctx` | Объект выбранного API: синхронный/асинхронный клиент, RESP-reader, клиент/сервер APR Redis или итератор. Он хранит состояние между вызовами. |
| `addr`, `port`, `sockfd`, `addrlen`, `source_addr`, `path` | Адрес сервера, локальный адрес или путь Unix-сокета. fd/sockfd передают уже открытый сокет; addrlen задаёт размер структуры адреса. |
| `timeout`, `options` | Настройки соединения и ожидания. tv/timeout используют предусмотренную API структуру времени, interval_ms — миллисекунды, usec — микросекунды; маски событий выбирают чтение/запись. |
| `error`, `cacert_filename`, `capath`, `cert_filename`, `private_key_filename`, `server_name` | Файлы доверенных сертификатов, сертификат и ключ клиента, проверяемое имя сервера; error принимает диагностический код настройки TLS. |

- [`db\redis\redisContextConnectBindTcp`](../../docs/core_catalog/bindings/db.lm2#L15543)

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\redisContextConnectBindTcp(c := input_c; addr := input_addr; port := input_port; timeout := input_timeout; source_addr := input_source_addr)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [net.h:47](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/net.h#L47)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_2d3ce92b3f6ff183).

- [`db\redis\redisContextConnectTcp`](../../docs/core_catalog/bindings/db.lm2#L15525)

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\redisContextConnectTcp(c := input_c; addr := input_addr; port := input_port; timeout := input_timeout)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [net.h:46](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/net.h#L46)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_755dc136337c847d).

- [`db\redis\redisContextConnectUnix`](../../docs/core_catalog/bindings/db.lm2#L15557)

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\redisContextConnectUnix(c := input_c; path := input_path; timeout := input_timeout)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [net.h:50](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/net.h#L50)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_c80eaa03ef3b2bda).

- [`db\redis\redisCreateSSLContext`](../../docs/core_catalog/bindings/db.lm2#L14570)

  Вспомогательная function для инициализации context OpenSSL, который можно использовать для инициации соединений SSL.

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\redisCreateSSLContext(cacert_filename := input_cacert_filename; capath := input_capath; cert_filename := input_cert_filename; private_key_filename := input_private_key_filename; server_name := input_server_name; error := input_error)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ssl.c:247](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/ssl.c#L247) · [hiredis_ssl.h:117](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis_ssl.h#L117)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_128bca8e69906960).

- [`db\redis\redisCreateSSLContextWithOptions`](../../docs/core_catalog/bindings/db.lm2#L15783)

  Вспомогательная function для инициализации context OpenSSL, который можно использовать для инициации соединений SSL. Это более расширяемая версия redisCreateSSLContext().

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\redisCreateSSLContextWithOptions(options := input_options; error := input_error)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [hiredis_ssl.h:144](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis_ssl.h#L144) · [hiredis_ssl.h:153](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis_ssl.h#L153)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_45a93c32c3d73347).

- [`db\redis\redisFreeSSLContext`](../../docs/core_catalog/bindings/db.lm2#L16759)

  Освободите ранее созданный context OpenSSL.

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\redisFreeSSLContext(redis_ssl_ctx := input_redis_ssl_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [hiredis_ssl.h:156](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis_ssl.h#L156) · [hiredis_ssl.h:159](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis_ssl.h#L159)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_fbc98851836ec6dd).

- [`db\redis\redisInitOpenSSL`](../../docs/core_catalog/bindings/db.lm2#L16172)

  Вспомогательная function для инициализации библиотеки OpenSSL.

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\redisInitOpenSSL()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [hiredis_ssl.h:108](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis_ssl.h#L108) · [hiredis_ssl.h:115](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis_ssl.h#L115)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_5b6ff81e5e32a64c).

- [`db\redis\redisSSLContextGetError`](../../docs/core_catalog/bindings/db.lm2#L14212)

  Возвращает сообщение об ошибке, соответствующее указанному error code.

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\redisSSLContextGetError(error := input_error)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ssl.c:198](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/ssl.c#L198) · [hiredis_ssl.h:102](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis_ssl.h#L102)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_568167b3f322b8d6).

- [`db\redis\win32_bind`](../../docs/core_catalog/bindings/db.lm2#L14327)

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\win32_bind(sockfd := input_sockfd; addr := input_addr; addrlen := input_addrlen)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sockcompat.h:65](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sockcompat.h#L65)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_d8ac9ee770ed0bec).

- [`db\redis\win32_connect`](../../docs/core_catalog/bindings/db.lm2#L14334)

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\win32_connect(sockfd := input_sockfd; addr := input_addr; addrlen := input_addrlen)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sockcompat.h:66](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sockcompat.h#L66)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_0e6b308cc80313b5).

<a id="purpose-commands"></a>
## Команды и аргументы

Команду задают строкой формата или массивом аргументов с длинами. Append добавляет её в выходной буфер, а Command выполняет отправку и получение ответа по контракту выбранного контекста.

| Аргументы | Назначение и использование |
| --- | --- |
| `c`, `ac` | Объект выбранного API: синхронный/асинхронный клиент, RESP-reader, клиент/сервер APR Redis или итератор. Он хранит состояние между вызовами. |
| `fn`, `privdata` | Callback, его пользовательские данные и цикл событий. Асинхронный клиент вызывает обработчик после события или получения ответа. |
| `argc`, `argv`, `argvlen` | argc — число аргументов команды, argv — их байты, argvlen — длина каждого аргумента. Явные длины позволяют передавать двоичные значения. |
| `format`, `varargs`, `ap`, `cmd`, `target`, `len` | Форматируемая команда и её значения либо уже собранная команда с длиной. В функциях format target получает выделенную строку команды. |

- [`db\redis\redisAppendCommand`](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_17e4234e0279bd7a)

  **Форма вызова:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  Источник: [hiredis.h:347](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L347)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_17e4234e0279bd7a).

- [`db\redis\redisAppendCommandArgv`](../../docs/core_catalog/bindings/db.lm2#L15623)

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\redisAppendCommandArgv(c := input_c; argc := input_argc; argv := input_argv; argvlen := input_argvlen)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [hiredis.h:348](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L348)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_61a4b4b1d14d8b7a).

- [`db\redis\redisAppendFormattedCommand`](../../docs/core_catalog/bindings/db.lm2#L15509)

  Запишите отформатированную команду в output buffer. Используйте эти function в режиме блокировки, чтобы получить конвейер команд.

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\redisAppendFormattedCommand(c := input_c; cmd := input_cmd; len := input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [hiredis.h:340](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L340) · [hiredis.h:342](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L342)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_22ad5640fbe781bb).

- [`db\redis\redisAsyncCommand`](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_0b1ee0ce1c286c18)

  **Форма вызова:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: BSD-3-Clause. Пример не запускался (NOT_RUN). Условия запуска: Redis на 127.0.0.1:6379; значение для SET берётся из последнего argv.

  Источник: [async.h:144](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L144) · [example-poll.c:55](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/hiredis/examples/example-poll.c#L55)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_0b1ee0ce1c286c18).

- [`db\redis\redisAsyncCommandArgv`](../../docs/core_catalog/bindings/db.lm2#L15413)

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\redisAsyncCommandArgv(ac := input_ac; fn := input_fn; privdata := input_privdata; argc := input_argc; argv := input_argv; argvlen := input_argvlen)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [async.h:145](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L145)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_a431c12dac94a1fb).

- [`db\redis\redisAsyncFormattedCommand`](../../docs/core_catalog/bindings/db.lm2#L15373)

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\redisAsyncFormattedCommand(ac := input_ac; fn := input_fn; privdata := input_privdata; cmd := input_cmd; len := input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [async.h:146](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L146)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_ebf5fb4dd47db3ec).

- [`db\redis\redisCommand`](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_180454d543fad9c2)

  **Форма вызова:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: BSD-3-Clause. Пример не запускался (NOT_RUN). Условия запуска: Redis по host/port либо через socket Unix; по умолчанию 127.0.0.1:6379.

  Источник: [hiredis.h:356](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L356) · [example.c:91](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/hiredis/examples/example.c#L91)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_180454d543fad9c2).

- [`db\redis\redisCommandArgv`](../../docs/core_catalog/bindings/db.lm2#L15638)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: BSD-3-Clause. Пример не запускался (NOT_RUN). Условия запуска: Redis по host/port либо через socket Unix; по умолчанию 127.0.0.1:6379.

  Источник: [hiredis.h:357](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L357) · [example.c:36](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/hiredis/examples/example.c#L36)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_b917bba49abc7171).

- [`db\redis\redisFormatCommand`](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_2d3cb82f2fc80432)

  **Форма вызова:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  Источник: [hiredis.h:141](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L141)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_2d3cb82f2fc80432).

- [`db\redis\redisFormatCommandArgv`](../../docs/core_catalog/bindings/db.lm2#L15935)

  Отформатируйте команду в соответствии с протоколом Redis. Эта function принимает количество argument, array с argument и array с их длинами. Если для последнего установлено значение NULL, strlen будет использоваться для вычисления длин argument.

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\redisFormatCommandArgv(target := input_target; argc := input_argc; argv := input_argv; argvlen := input_argvlen)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [hiredis.c:644](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.c#L644) · [hiredis.h:142](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L142)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_b605fa0d5546549d).

- [`db\redis\redisFormatSdsCommandArgv`](../../docs/core_catalog/bindings/db.lm2#L15844)

  Отформатируйте команду по протоколу Redis, используя string sds и sdscatfmt для обработки argument. Эта function принимает количество argument, array с argument и array с их длинами. Если для последнего установлено значение NULL, strlen будет использоваться для вычисления длин argument.

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\redisFormatSdsCommandArgv(target := input_target; argc := input_argc; argv := input_argv; argvlen := input_argvlen)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [hiredis.c:587](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.c#L587) · [hiredis.h:143](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L143)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_4a84191e1a0e863d).

- [`db\redis\redisFreeCommand`](../../docs/core_catalog/bindings/db.lm2#L16782)

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\redisFreeCommand(cmd := input_cmd)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [hiredis.h:144](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L144)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_2f2e9b9f58f0ccdd).

- [`db\redis\redisFreeSdsCommand`](../../docs/core_catalog/bindings/db.lm2#L14221)

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\redisFreeSdsCommand(cmd := input_cmd)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [hiredis.h:145](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L145)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_4b805eb7ae50ca2a).

- [`db\redis\redisvAppendCommand`](../../docs/core_catalog/bindings/db.lm2#L15476)

  Запишите команду в output buffer. Используйте эти function в режиме блокировки, чтобы получить конвейер команд.

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\redisvAppendCommand(c := input_c; format := input_format; ap := input_ap)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [hiredis.h:344](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L344) · [hiredis.h:346](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L346)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_dbfbe2817adb86ab).

- [`db\redis\redisvAsyncCommand`](../../docs/core_catalog/bindings/db.lm2#L15393)

  Командные function для асинхронного context. Запишите команду в output buffer и зарегистрируйте предоставленный callback.

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\redisvAsyncCommand(ac := input_ac; fn := input_fn; privdata := input_privdata; format := input_format; ap := input_ap)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [async.h:141](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L141) · [async.h:143](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L143)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_22af62533c2900ae).

- [`db\redis\redisvCommand`](../../docs/core_catalog/bindings/db.lm2#L15493)

  Отправьте команду Redis. В context блокировки это идентично вызову redisAppendCommand, за которым следует redisGetReply. function вернет NULL, если при выполнении запроса произошла ошибка, в противном случае она вернет ответ. В неблокирующем context это идентично вызову redisAppendCommand и всегда возвращает NULL.

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\redisvCommand(c := input_c; format := input_format; ap := input_ap)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [hiredis.h:350](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L350) · [hiredis.h:355](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L355)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_7574b3cb7b6069d2).

- [`db\redis\redisvFormatCommand`](../../docs/core_catalog/bindings/db.lm2#L15916)

  function форматирования команды согласно протоколу.

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\redisvFormatCommand(target := input_target; format := input_format; ap := input_ap)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [hiredis.h:139](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L139) · [hiredis.h:140](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L140)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_1a0bf8e8a4c09416).

<a id="example-capi_4a84191e1a0e863d"></a>
### Шаблон вызова: `db\redis\redisFormatSdsCommandArgv`

Сериализация команды PING из одного аргумента и проверка точного числа байтов RESP.

Для этого вызова вызывающий код подготавливает значения DATA, описанные ниже. Шаблон использует уже созданные нативные ресурсы и буферы; их время жизни охватывает вызов.

```lm2
Examples:
    usage:
        @c.sds: target
        int: argc
        c.lmx_databases_hiredis_readonly_char_5cf187b9a7: argv
        c.lmx_databases_hiredis_readonly_size_t_13549e12b0: argvlen
        return: c.lmx_databases_hiredis_long_long_ab8c7467e7
        run:
            return: db\redis\redisFormatSdsCommandArgv(target := target; argc := argc; argv := argv; argvlen := argvlen)
```

Нативные входы этого примера:

| Аргумент | Значение и смысл |
| --- | --- |
| `target` | A writable sds output slot initialized to native null; receives an owned allocated command. |
| `argc` | `1` — Argument count. |
| `argv` | A native pointer array containing one zero-terminated string PING. |
| `argvlen` | A readable native size_t array [4] giving the exact argument byte length. |

Условия этого примера:

- Release the returned command with redisFreeSdsCommand after inspecting it. The example does not open a Redis connection.

Проверка ожидает нативный результат: `14`.

Проверка наблюдает результат и выходные данные:

| Наблюдение | Ожидается |
| --- | --- |
| Read the bytes produced in target. Return exactly these published output bytes as a live LMX []u8 array; comparison is performed by the LMX check. | `[42, 49, 13, 10, 36, 52, 13, 10, 80, 73, 78, 71, 13, 10]` |

[Пример LMX](../../docs/core_catalog/bindings/databases_hiredis.help.lm2#L64) · [Проверка LMX](../../docs/core_catalog/bindings/databases_hiredis.help.lm2#L86)

Статус исполнения проверок: `NOT_RUN`.

<a id="purpose-replies"></a>
## Ответы и разбор протокола

RESP-парсер принимает порции байтов и собирает дерево ответа. Численные помощники разбирают текстовые числа, а полученный ответ освобождают после чтения его полей.

### Чтение текстовых чисел

| Аргументы | Назначение и использование |
| --- | --- |
| `len`, `input`, `base`, `out`, `outcome`, `s`, `start`, `end` | Разбираемый диапазон текста, основание счисления и место результата. out/outcome возвращают значение и сведения о ходе преобразования; start/end задают границы диапазона. |

- [`db\redis\ffc_parse_double`](../../docs/core_catalog/bindings/db.lm2#L16122)

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\ffc_parse_double(len := input_len; input := input_input; out := input_out)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ffc.h:211](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/ffc.h#L211)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_40b401407505a808).

- [`db\redis\ffc_parse_double_simple`](../../docs/core_catalog/bindings/db.lm2#L16093)

  Упрощенный API; в случае ошибки результатом будет 0.0, а не неинициализированный. Если результат равен нулю, он не будет записан в

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\ffc_parse_double_simple(len := input_len; input := input_input; outcome := input_outcome)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ffc.h:206](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/ffc.h#L206) · [ffc.h:210](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/ffc.h#L210)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_1d9bc786dd3ccf3f).

- [`db\redis\ffc_parse_float`](../../docs/core_catalog/bindings/db.lm2#L16136)

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\ffc_parse_float(len := input_len; s := input_s; out := input_out)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ffc.h:262](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/ffc.h#L262)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_1f91e9b907ca0bc7).

- [`db\redis\ffc_parse_float_simple`](../../docs/core_catalog/bindings/db.lm2#L16108)

  Упрощенный API; в случае ошибки результатом будет 0.0, а не неинициализированный. Если результат равен нулю, он не будет записан в

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\ffc_parse_float_simple(len := input_len; s := input_s; outcome := input_outcome)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ffc.h:257](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/ffc.h#L257) · [ffc.h:261](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/ffc.h#L261)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_51d67e7a15bf968f).

- [`db\redis\ffc_parse_i32`](../../docs/core_catalog/bindings/db.lm2#L16029)

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\ffc_parse_i32(len := input_len; input := input_input; base := input_base; out := input_out)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ffc.h:268](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/ffc.h#L268)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_c414a583cbf0fbd3).

- [`db\redis\ffc_parse_i32_simple`](../../docs/core_catalog/bindings/db.lm2#L15966)

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\ffc_parse_i32_simple(len := input_len; input := input_input; base := input_base; outcome := input_outcome)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ffc.h:277](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/ffc.h#L277)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_486ca6eb613bbb8b).

- [`db\redis\ffc_parse_i64`](../../docs/core_catalog/bindings/db.lm2#L16045)

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\ffc_parse_i64(len := input_len; input := input_input; base := input_base; out := input_out)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ffc.h:266](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/ffc.h#L266)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_44a0be4da138442c).

- [`db\redis\ffc_parse_i64_simple`](../../docs/core_catalog/bindings/db.lm2#L15983)

  Упрощенный API; в случае ошибки результатом будет 0, а не неинициализированный. Если результат равен нулю, он не будет записан в

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\ffc_parse_i64_simple(len := input_len; input := input_input; base := input_base; outcome := input_outcome)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ffc.h:271](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/ffc.h#L271) · [ffc.h:275](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/ffc.h#L275)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_155d64650e0de4f0).

- [`db\redis\ffc_parse_json_number`](../../docs/core_catalog/bindings/db.lm2#L14584)

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\ffc_parse_json_number(start := input_start; end := input_end; out := input_out)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ffc.h:304](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/ffc.h#L304)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_2ad69eaf16e0f6e6).

- [`db\redis\ffc_parse_options_default`](../../docs/core_catalog/bindings/db.lm2#L16146)

  раздел: разбор

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\ffc_parse_options_default()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [ffc.h:1224](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/ffc.h#L1224) · [ffc.h:185](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/ffc.h#L185)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_47c6178c8c2bca40).

- [`db\redis\ffc_parse_u32`](../../docs/core_catalog/bindings/db.lm2#L16061)

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\ffc_parse_u32(len := input_len; input := input_input; base := input_base; out := input_out)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ffc.h:269](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/ffc.h#L269)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_d416b928c9cdea1d).

- [`db\redis\ffc_parse_u32_simple`](../../docs/core_catalog/bindings/db.lm2#L15998)

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\ffc_parse_u32_simple(len := input_len; input := input_input; base := input_base; outcome := input_outcome)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ffc.h:278](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/ffc.h#L278)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_184dd47bcb413711).

- [`db\redis\ffc_parse_u64`](../../docs/core_catalog/bindings/db.lm2#L16077)

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\ffc_parse_u64(len := input_len; input := input_input; base := input_base; out := input_out)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ffc.h:267](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/ffc.h#L267)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_014edf9043f2ce65).

- [`db\redis\ffc_parse_u64_simple`](../../docs/core_catalog/bindings/db.lm2#L16013)

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\ffc_parse_u64_simple(len := input_len; input := input_input; base := input_base; outcome := input_outcome)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ffc.h:276](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/ffc.h#L276)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_88b5858c0731f8fc).

### Потоковый разбор RESP

| Аргументы | Назначение и использование |
| --- | --- |
| `r` | Объект выбранного API: синхронный/асинхронный клиент, RESP-reader, клиент/сервер APR Redis или итератор. Он хранит состояние между вызовами. |
| `buf`, `len`, `reply`, `fn` | Порция входных байтов с длиной; reply принимает сформированный ответ. fn задаёт фабрику объектов ответа, bufcap ограничивает доступный буфер. |

- [`db\redis\redisReaderCreate`](../../docs/core_catalog/bindings/db.lm2#L16186)

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\redisReaderCreate()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [hiredis.h:134](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L134)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_24f2ad1183e3ec27).

- [`db\redis\redisReaderCreateWithFunctions`](../../docs/core_catalog/bindings/db.lm2#L16749)

  Публичный API для анализатора протокола.

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\redisReaderCreateWithFunctions(fn := input_fn)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [read.h:120](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/read.h#L120) · [read.h:121](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/read.h#L121)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_b43120338b695dd9).

- [`db\redis\redisReaderFeed`](../../docs/core_catalog/bindings/db.lm2#L15757)

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\redisReaderFeed(r := input_r; buf := input_buf; len := input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [read.h:123](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/read.h#L123)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_c5165d3c00919540).

- [`db\redis\redisReaderFree`](../../docs/core_catalog/bindings/db.lm2#L16738)

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\redisReaderFree(r := input_r)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [read.h:122](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/read.h#L122)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_4d82c0eef00b0154).

- [`db\redis\redisReaderGetReply`](../../docs/core_catalog/bindings/db.lm2#L15769)

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\redisReaderGetReply(r := input_r; reply := input_reply)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [read.h:124](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/read.h#L124)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_79e1f0601dcfe170).

### Ответы и передача входных байтов

| Аргументы | Назначение и использование |
| --- | --- |
| `c`, `ac` | Объект выбранного API: синхронный/асинхронный клиент, RESP-reader, клиент/сервер APR Redis или итератор. Он хранит состояние между вызовами. |
| `privdata`, `data`, `userdata`, `arg`, `watcher`, `el` | Callback, его пользовательские данные и цикл событий. Асинхронный клиент вызывает обработчик после события или получения ответа. |
| `reply`, `buf`, `bufcap` | Порция входных байтов с длиной; reply принимает сформированный ответ. fn задаёт фабрику объектов ответа, bufcap ограничивает доступный буфер. |

- [`db\redis\freeReplyObject`](../../docs/core_catalog/bindings/db.lm2#L16471)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: BSD-3-Clause. Пример не запускался (NOT_RUN). Условия запуска: Redis по host/port либо через socket Unix; по умолчанию 127.0.0.1:6379.

  Источник: [hiredis.c:90](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.c#L90) · [hiredis.h:136](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L136)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_622ed1acc07f52ac).

- [`db\redis\redisAeAddRead`](../../docs/core_catalog/bindings/db.lm2#L16244)

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\redisAeAddRead(privdata := input_privdata)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ae.h:59](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/ae.h#L59)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_7662d148aeb4ac9f).

- [`db\redis\redisAeDelRead`](../../docs/core_catalog/bindings/db.lm2#L16259)

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\redisAeDelRead(privdata := input_privdata)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ae.h:68](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/ae.h#L68)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_ab61925b09a6219d).

- [`db\redis\redisAeReadEvent`](../../docs/core_catalog/bindings/db.lm2#L15152)

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\redisAeReadEvent(el := input_el; fd := input_fd; privdata := input_privdata; mask := input_mask)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ae.h:45](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/ae.h#L45)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_7475fa512fa446ec).

- [`db\redis\redisAsyncHandleRead`](../../docs/core_catalog/bindings/db.lm2#L16626)

  Обрабатывать события чтения/записи.

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\redisAsyncHandleRead(ac := input_ac)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [async.c:721](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.c#L721) · [async.h:134](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L134)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_3ec6cf1138b5bda5).

- [`db\redis\redisAsyncRead`](../../docs/core_catalog/bindings/db.lm2#L16641)

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\redisAsyncRead(ac := input_ac)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [async.h:138](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L138)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_e069a9fa84543ce1).

- [`db\redis\redisBufferRead`](../../docs/core_catalog/bindings/db.lm2#L16676)

  Используйте эту function для обработки события чтения дескриптора. Он попытается прочитать несколько byte из socket и передать их анализатору ответа.

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\redisBufferRead(c := input_c)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [hiredis.c:978](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.c#L978) · [hiredis.h:330](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L330)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_0105c75108213bcd).

- [`db\redis\redisGetReply`](../../docs/core_catalog/bindings/db.lm2#L15717)

  В context блокировки эта function сначала проверяет, есть ли неиспользованные ответы для возврата, и возвращает один, если да. В противном случае он сбрасывает output buffer в socket и читает до тех пор, пока не получит ответ. В неблокирующем context он будет возвращать неиспользованные ответы до тех пор, пока их больше не останется.

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\redisGetReply(c := input_c; reply := input_reply)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [hiredis.h:333](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L333) · [hiredis.h:337](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L337)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_f7ac7d2f306ce3e6).

- [`db\redis\redisGetReplyFromReader`](../../docs/core_catalog/bindings/db.lm2#L15724)

  Получите ответ от нашего читателя или укажите ошибку в context.

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\redisGetReplyFromReader(c := input_c; reply := input_reply)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [hiredis.c:1051](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.c#L1051) · [hiredis.h:338](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L338)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_fa0c23fefdb1d5e7).

- [`db\redis\redisIvykisAddRead`](../../docs/core_catalog/bindings/db.lm2#L16269)

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\redisIvykisAddRead(privdata := input_privdata)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ivykis.h:22](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/ivykis.h#L22)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_6d2b8c8fc8f22c10).

- [`db\redis\redisIvykisDelRead`](../../docs/core_catalog/bindings/db.lm2#L16284)

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\redisIvykisDelRead(privdata := input_privdata)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ivykis.h:27](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/ivykis.h#L27)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_f15ba7c54ba3f3dd).

- [`db\redis\redisIvykisReadEvent`](../../docs/core_catalog/bindings/db.lm2#L16203)

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\redisIvykisReadEvent(arg := input_arg)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ivykis.h:12](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/ivykis.h#L12)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_dc3a8b21b9b1293c).

- [`db\redis\redisLibevAddRead`](../../docs/core_catalog/bindings/db.lm2#L16294)

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\redisLibevAddRead(privdata := input_privdata)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [libev.h:67](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libev.h#L67)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_02a4049c28ffb981).

- [`db\redis\redisLibevDelRead`](../../docs/core_catalog/bindings/db.lm2#L16309)

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\redisLibevDelRead(privdata := input_privdata)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [libev.h:78](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libev.h#L78)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_fc3a4bc04700f739).

- [`db\redis\redisLibevReadEvent`](../../docs/core_catalog/bindings/db.lm2#L14469)

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\redisLibevReadEvent(watcher := input_watcher; revents := input_revents)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [libev.h:47](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libev.h#L47)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_8556d3d5c1bc4691).

- [`db\redis\redisLibeventAddRead`](../../docs/core_catalog/bindings/db.lm2#L16324)

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\redisLibeventAddRead(privdata := input_privdata)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [libevent.h:106](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libevent.h#L106)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_5c09ff19cea7bfc0).

- [`db\redis\redisLibeventDelRead`](../../docs/core_catalog/bindings/db.lm2#L16339)

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\redisLibeventDelRead(privdata := input_privdata)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [libevent.h:110](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libevent.h#L110)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_bfd091d35727bf0c).

- [`db\redis\redisLibhvAddRead`](../../docs/core_catalog/bindings/db.lm2#L16349)

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\redisLibhvAddRead(privdata := input_privdata)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [libhv.h:25](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libhv.h#L25)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_0fa11ede812434e4).

- [`db\redis\redisLibhvDelRead`](../../docs/core_catalog/bindings/db.lm2#L16364)

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\redisLibhvDelRead(privdata := input_privdata)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [libhv.h:30](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libhv.h#L30)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_7422f34038b6941d).

- [`db\redis\redisLibsdeventAddRead`](../../docs/core_catalog/bindings/db.lm2#L16479)

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\redisLibsdeventAddRead(userdata := input_userdata)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [libsdevent.h:66](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libsdevent.h#L66)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_39983d8dd78b434c).

- [`db\redis\redisLibsdeventDelRead`](../../docs/core_catalog/bindings/db.lm2#L16494)

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\redisLibsdeventDelRead(userdata := input_userdata)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [libsdevent.h:82](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libsdevent.h#L82)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_fc13878078c43c12).

- [`db\redis\redisLibuvAddRead`](../../docs/core_catalog/bindings/db.lm2#L16374)

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\redisLibuvAddRead(privdata := input_privdata)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [libuv.h:30](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libuv.h#L30)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_11147d9c163b7a08).

- [`db\redis\redisLibuvDelRead`](../../docs/core_catalog/bindings/db.lm2#L16389)

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\redisLibuvDelRead(privdata := input_privdata)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [libuv.h:43](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libuv.h#L43)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_19d5e8b55e0611ec).

- [`db\redis\redisMacOSAddRead`](../../docs/core_catalog/bindings/db.lm2#L16399)

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\redisMacOSAddRead(privdata := input_privdata)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [macosx.h:63](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/macosx.h#L63)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_93e33681b3af9750).

- [`db\redis\redisMacOSDelRead`](../../docs/core_catalog/bindings/db.lm2#L16414)

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\redisMacOSDelRead(privdata := input_privdata)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [macosx.h:68](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/macosx.h#L68)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_c0622d992e302e6d).

- [`db\redis\redisModuleAddRead`](../../docs/core_catalog/bindings/db.lm2#L16424)

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\redisModuleAddRead(privdata := input_privdata)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [redismoduleapi.h:36](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/redismoduleapi.h#L36)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_1ad03d3962b1d439).

- [`db\redis\redisModuleDelRead`](../../docs/core_catalog/bindings/db.lm2#L16439)

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\redisModuleDelRead(privdata := input_privdata)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [redismoduleapi.h:44](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/redismoduleapi.h#L44)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_058c456774b376fc).

- [`db\redis\redisModuleReadEvent`](../../docs/core_catalog/bindings/db.lm2#L15007)

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\redisModuleReadEvent(fd := input_fd; privdata := input_privdata; mask := input_mask)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [redismoduleapi.h:20](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/redismoduleapi.h#L20)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_6a2392adc836261a).

- [`db\redis\redisNetRead`](../../docs/core_catalog/bindings/db.lm2#L15678)

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\redisNetRead(c := input_c; buf := input_buf; bufcap := input_bufcap)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [net.h:41](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/net.h#L41)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_596f8725306fd670).

- [`db\redis\redisPollAddRead`](../../docs/core_catalog/bindings/db.lm2#L16216)

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\redisPollAddRead(data := input_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [poll.h:129](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/poll.h#L129)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_43dd209abb78b890).

- [`db\redis\redisPollDelRead`](../../docs/core_catalog/bindings/db.lm2#L16231)

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\redisPollDelRead(data := input_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [poll.h:134](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/poll.h#L134)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_9a7aa526e2cc8594).

- [`db\redis\redis_source_add_read`](../../docs/core_catalog/bindings/db.lm2#L14022)

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\redis_source_add_read(data := input_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [glib.h:17](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/glib.h#L17)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_e21ced71d3f77542).

- [`db\redis\redis_source_del_read`](../../docs/core_catalog/bindings/db.lm2#L14037)

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\redis_source_del_read(data := input_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [glib.h:26](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/glib.h#L26)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_41b5d1a93d1a3243).

<a id="purpose-async"></a>
## Асинхронные события и callback

Адаптер цикла событий регистрирует чтение, запись и таймеры для асинхронного контекста. Обработчики вызываются циклом событий, а освобождение контекста должно учитывать зарегистрированные события.

| Аргументы | Назначение и использование |
| --- | --- |
| `ac`, `c` | Объект выбранного API: синхронный/асинхронный клиент, RESP-reader, клиент/сервер APR Redis или итератор. Он хранит состояние между вызовами. |
| `timeout`, `tv`, `events`, `revents` | Настройки соединения и ожидания. tv/timeout используют предусмотренную API структуру времени, interval_ms — миллисекунды, usec — микросекунды; маски событий выбирают чтение/запись. |
| `privdata`, `data`, `userdata`, `fn`, `arg`, `watcher`, `el`, `base` | Callback, его пользовательские данные и цикл событий. Асинхронный клиент вызывает обработчик после события или получения ответа. |

- [`db\redis\on_handle_close`](../../docs/core_catalog/bindings/db.lm2#L16768)

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\on_handle_close(handle := input_handle)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [libuv.h:91](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libuv.h#L91)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_7fd1700a46455e14).

- [`db\redis\redisAeWriteEvent`](../../docs/core_catalog/bindings/db.lm2#L15160)

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\redisAeWriteEvent(el := input_el; fd := input_fd; privdata := input_privdata; mask := input_mask)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ae.h:52](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/ae.h#L52)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_5638c67dfc8c135e).

- [`db\redis\redisAsyncFree`](../../docs/core_catalog/bindings/db.lm2#L16620)

  Освободите асинхронный context. Когда эта function вызывается из callback, управление необходимо вернуть в redisProcessCallbacks() перед фактическим освобождением. Для этого в context устанавливается flag, который подхватывается function redisProcessCallbacks(). В противном случае context немедленно освобождается.

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\redisAsyncFree(ac := input_ac)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [async.c:411](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.c#L411) · [async.h:132](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L132)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_90ab66d82a8938c0).

- [`db\redis\redisAsyncHandleWrite`](../../docs/core_catalog/bindings/db.lm2#L16636)

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\redisAsyncHandleWrite(ac := input_ac)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [async.h:136](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L136)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_d0b3b4254736f724).

- [`db\redis\redisAsyncSetPushCallback`](../../docs/core_catalog/bindings/db.lm2#L15355)

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\redisAsyncSetPushCallback(ac := input_ac; fn := input_fn)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [async.h:129](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L129)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_a64d0373cb5c13d2).

- [`db\redis\redisAsyncWrite`](../../docs/core_catalog/bindings/db.lm2#L16646)

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\redisAsyncWrite(ac := input_ac)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [async.h:139](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L139)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_a69c5aa3d3c638dc).

- [`db\redis\redisIvykisWriteEvent`](../../docs/core_catalog/bindings/db.lm2#L16208)

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\redisIvykisWriteEvent(arg := input_arg)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ivykis.h:17](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/ivykis.h#L17)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_930d0977ca12c002).

- [`db\redis\redisLibevWriteEvent`](../../docs/core_catalog/bindings/db.lm2#L14475)

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\redisLibevWriteEvent(watcher := input_watcher; revents := input_revents)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [libev.h:57](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libev.h#L57)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_cd6cf4616ddb9db4).

- [`db\redis\redisLibeventAddWrite`](../../docs/core_catalog/bindings/db.lm2#L16329)

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\redisLibeventAddWrite(privdata := input_privdata)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [libevent.h:114](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libevent.h#L114)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_af62d21f7f06c418).

- [`db\redis\redisLibeventAttach`](../../docs/core_catalog/bindings/db.lm2#L15281)

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\redisLibeventAttach(ac := input_ac; base := input_base)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [libevent.h:146](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libevent.h#L146)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_c6e4e6e5477893e9).

- [`db\redis\redisLibeventCleanup`](../../docs/core_catalog/bindings/db.lm2#L16334)

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\redisLibeventCleanup(privdata := input_privdata)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [libevent.h:122](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libevent.h#L122)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_c42ca7051f0207bf).

- [`db\redis\redisLibeventDelWrite`](../../docs/core_catalog/bindings/db.lm2#L16344)

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\redisLibeventDelWrite(privdata := input_privdata)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [libevent.h:118](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libevent.h#L118)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_acc6f5d049aaac6a).

- [`db\redis\redisLibeventDestroy`](../../docs/core_catalog/bindings/db.lm2#L16720)

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\redisLibeventDestroy(e := input_e)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [libevent.h:49](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libevent.h#L49)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_7ee98ea449cf96e8).

- [`db\redis\redisLibeventHandler`](../../docs/core_catalog/bindings/db.lm2#L14441)

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\redisLibeventHandler(fd := input_fd; event := input_event; arg := input_arg)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [libevent.h:53](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libevent.h#L53)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_6831c51d87ce20ec).

- [`db\redis\redisLibeventUpdate`](../../docs/core_catalog/bindings/db.lm2#L15082)

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\redisLibeventUpdate(privdata := input_privdata; flag := input_flag; isRemove := input_isRemove)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [libevent.h:82](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libevent.h#L82)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_f5c3504e33072eee).

- [`db\redis\redisLibhvHandleEvents`](../../docs/core_catalog/bindings/db.lm2#L16556)

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\redisLibhvHandleEvents(io := input_io)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [libhv.h:13](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libhv.h#L13)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_a68bcc66ed08af3e).

- [`db\redis\redisLibsdeventAddWrite`](../../docs/core_catalog/bindings/db.lm2#L16484)

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\redisLibsdeventAddWrite(userdata := input_userdata)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [libsdevent.h:94](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libsdevent.h#L94)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_757142c2eface892).

- [`db\redis\redisLibsdeventAttach`](../../docs/core_catalog/bindings/db.lm2#L15293)

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\redisLibsdeventAttach(ac := input_ac; event := input_event)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [libsdevent.h:147](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libsdevent.h#L147)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_0213ccb5fa33199a).

- [`db\redis\redisLibsdeventCleanup`](../../docs/core_catalog/bindings/db.lm2#L16489)

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\redisLibsdeventCleanup(userdata := input_userdata)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [libsdevent.h:122](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libsdevent.h#L122)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_a7ce0a505eccb1aa).

- [`db\redis\redisLibsdeventDelWrite`](../../docs/core_catalog/bindings/db.lm2#L16499)

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\redisLibsdeventDelWrite(userdata := input_userdata)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [libsdevent.h:110](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libsdevent.h#L110)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_bf028fa7dbefae66).

- [`db\redis\redisLibsdeventDestroy`](../../docs/core_catalog/bindings/db.lm2#L16729)

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\redisLibsdeventDestroy(e := input_e)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [libsdevent.h:20](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libsdevent.h#L20)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_3eee01950962774b).

- [`db\redis\redisLibsdeventHandler`](../../docs/core_catalog/bindings/db.lm2#L15813)

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\redisLibsdeventHandler(s := input_s; fd := input_fd; event := input_event; userdata := input_userdata)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [libsdevent.h:39](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libsdevent.h#L39)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_47223b057b754518).

- [`db\redis\redisLibuvPoll`](../../docs/core_catalog/bindings/db.lm2#L15874)

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\redisLibuvPoll(handle := input_handle; status := input_status; events := input_events)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [libuv.h:17](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libuv.h#L17)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_afd9b90c2c11f934).

- [`db\redis\redisMacOSAsyncCallback`](../../docs/core_catalog/bindings/db.lm2#L14458)

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\redisMacOSAsyncCallback(s := input_s; callbackType := input_callbackType; address := input_address; data := input_data; info := input_info)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [macosx.h:88](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/macosx.h#L88)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_ba029d60e4b996f1).

- [`db\redis\redisModuleWriteEvent`](../../docs/core_catalog/bindings/db.lm2#L15014)

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\redisModuleWriteEvent(fd := input_fd; privdata := input_privdata; mask := input_mask)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [redismoduleapi.h:28](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/redismoduleapi.h#L28)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_1bceb9a0ad00e5ed).

- [`db\redis\redisPollAddWrite`](../../docs/core_catalog/bindings/db.lm2#L16221)

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\redisPollAddWrite(data := input_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [poll.h:139](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/poll.h#L139)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_b8ee4f1a9f53c0f8).

- [`db\redis\redisPollAttach`](../../docs/core_catalog/bindings/db.lm2#L16591)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: BSD-3-Clause. Пример не запускался (NOT_RUN). Условия запуска: Redis на 127.0.0.1:6379; значение для SET берётся из последнего argv.

  Источник: [poll.h:166](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/poll.h#L166) · [example-poll.c:52](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/hiredis/examples/example-poll.c#L52)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_da040babca26d447).

- [`db\redis\redisPollCleanup`](../../docs/core_catalog/bindings/db.lm2#L16226)

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\redisPollCleanup(data := input_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [poll.h:149](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/poll.h#L149)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_e473b63e32f63b44).

- [`db\redis\redisPollDelWrite`](../../docs/core_catalog/bindings/db.lm2#L16236)

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\redisPollDelWrite(data := input_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [poll.h:144](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/poll.h#L144)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_b4470f35adac0394).

- [`db\redis\redisPollGetNow`](../../docs/core_catalog/bindings/db.lm2#L16163)

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\redisPollGetNow()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [poll.h:34](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/poll.h#L34)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_747b5fe698787578).

- [`db\redis\redisPollScheduleTimer`](../../docs/core_catalog/bindings/db.lm2#L15025)

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\redisPollScheduleTimer(data := input_data; tv := input_tv)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [poll.h:159](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/poll.h#L159)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_2bfe5df84cc577d6).

- [`db\redis\redisPollTick`](../../docs/core_catalog/bindings/db.lm2#L15319)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: BSD-3-Clause. Пример не запускался (NOT_RUN). Условия запуска: Redis на 127.0.0.1:6379; значение для SET берётся из последнего argv.

  Источник: [poll.h:49](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/poll.h#L49) · [poll.h:52](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/poll.h#L52)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_84c7c7d74a5b2376).

- [`db\redis\redisPollTimevalToDouble`](../../docs/core_catalog/bindings/db.lm2#L14191)

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\redisPollTimevalToDouble(tv := input_tv)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [poll.h:28](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/poll.h#L28)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_8e22746b40b4a3f1).

- [`db\redis\redisSetPushCallback`](../../docs/core_catalog/bindings/db.lm2#L15651)

  Установите предоставленный пользователем RESP3 PUSH handler и верните любой старый набор.

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\redisSetPushCallback(c := input_c; fn := input_fn)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [hiredis.c:971](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.c#L971) · [hiredis.h:323](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L323)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_689f3fd55904c3b9).

- [`db\redis\win32_poll`](../../docs/core_catalog/bindings/db.lm2#L14772)

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\win32_poll(fds := input_fds; nfds := input_nfds; timeout := input_timeout)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sockcompat.h:73](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sockcompat.h#L73)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_0ef10083ac492e03).

<a id="purpose-strings"></a>
## Строки и буферы

Строки SDS хранят длину и ёмкость отдельно от содержимого. Их можно расширять и сокращать; функции выделения памяти и освобождения должны соответствовать выбранным аллокаторам hiredis.

### Строки с длиной и ёмкостью

| Аргументы | Назначение и использование |
| --- | --- |
| `s`, `t`, `len`, `init`, `ptr`, `newlen`, `size`, `s1` | Изменяемая SDS-строка, добавляемые данные и длины в байтах. Возвращённый адрес сохраняют: изменение ёмкости может переместить буфер. |
| `argc`, `argv`, `sep`, `seplen`, `count`, `tokens`, `start`, `end` | Аргументы объединения и разделитель с длиной; split возвращает tokens/count. start/end выбирают диапазон, from/to задают таблицу замены символов. |
| `fmt`, `varargs`, `ap`, `value` | Формат и значения для добавления форматированного текста либо число для преобразования в SDS. |

- [`db\redis\sdsAllocPtr`](../../docs/core_catalog/bindings/db.lm2#L14243)

  Возвращает pointer фактического выделения SDS (обычно на string SDS ссылается начало строкового buffer).

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\sdsAllocPtr(s := input_s)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sds.c:288](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L288) · [sds.h:270](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L270)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_5ea7d1363dddcc81).

- [`db\redis\sdsAllocSize`](../../docs/core_catalog/bindings/db.lm2#L14254)

  Возвращает общий размер выделения указанной string sds, включая: 1) Заголовок sds перед pointer. 2) string. 3) Свободный buffer в конце, если есть. 4) Неявный нулевой термин.

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\sdsAllocSize(s := input_s)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sds.c:276](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L276) · [sds.h:269](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L269)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_c372b436a49df255).

- [`db\redis\sdsIncrLen`](../../docs/core_catalog/bindings/db.lm2#L14930)

  Увеличьте длину sds и уменьшите левое свободное пространство в конце string в соответствии с 'incr'. Также установите нулевой термин в новом конце string.

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\sdsIncrLen(s := input_s; incr := input_incr)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sds.c:294](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L294) · [sds.h:267](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L267)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_d65909a53c2109f9).

- [`db\redis\sdsMakeRoomFor`](../../docs/core_catalog/bindings/db.lm2#L14943)

  function низкого уровня, доступные пользователю API

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\sdsMakeRoomFor(s := input_s; addlen := input_addlen)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sds.c:191](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L191) · [sds.h:265](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L265)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_625857ea8da979dd).

- [`db\redis\sdsRemoveFreeSpace`](../../docs/core_catalog/bindings/db.lm2#L14232)

  Перераспределите string sds, чтобы в конце не было свободного места. Содержащаяся string остается неизменной, но следующие операции конкатенации потребуют перераспределения.

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\sdsRemoveFreeSpace(s := input_s)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sds.c:244](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L244) · [sds.h:268](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L268)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_0e8553d2517efa63).

- [`db\redis\sdsTest`](../../docs/core_catalog/bindings/db.lm2#L14994)

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\sdsTest(argc := input_argc; argv := input_argv)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sds.h:281](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L281)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_3140008981a5ca51).

- [`db\redis\sds_free`](../../docs/core_catalog/bindings/db.lm2#L16462)

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\sds_free(ptr := input_ptr)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sds.h:278](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L278)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_cff81671f128a4bf).

- [`db\redis\sds_malloc`](../../docs/core_catalog/bindings/db.lm2#L16811)

  Экспортируйте allocator, используемый SDS, в программу, используя SDS. Иногда программа SDS, с которой связана ссылка, может использовать другой набор allocator, но может захотеть выделить или освободить вещи, которые SDS соответственно освободит или выделит.

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\sds_malloc(size := input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sds.c:1109](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L1109) · [sds.h:272](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L272)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_1195bd3f70855df0).

- [`db\redis\sds_realloc`](../../docs/core_catalog/bindings/db.lm2#L15100)

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\sds_realloc(ptr := input_ptr; size := input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sds.h:277](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L277)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_d5f2eea9b536de88).

- [`db\redis\sdsalloc`](../../docs/core_catalog/bindings/db.lm2#L14162)

  sdsalloc() = sdsavail() + sdslen()

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\sdsalloc(s := input_s)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sds.h:189](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L189) · [sds.h:190](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L190)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_a07f1f7b78e3037c).

- [`db\redis\sdsavail`](../../docs/core_catalog/bindings/db.lm2#L14167)

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\sdsavail(s := input_s)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sds.h:114](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L114)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_6f092252bab7e64b).

- [`db\redis\sdscat`](../../docs/core_catalog/bindings/db.lm2#L14798)

  Добавьте указанную string C с нулевым термином к string sds 's'.

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\sdscat(s := input_s; t := input_t)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sds.c:392](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L392) · [sds.h:235](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L235)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_c663a12f3c6c3465).

- [`db\redis\sdscatfmt`](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_ea1817eabf280a90)

  **Форма вызова:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  Источник: [sds.h:248](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L248)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_ea1817eabf280a90).

- [`db\redis\sdscatlen`](../../docs/core_catalog/bindings/db.lm2#L14899)

  Добавьте указанную двоичную string, на которую указывает 't' byte 'len', в конец указанной string SDS 's'.

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\sdscatlen(s := input_s; t := input_t; len := input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sds.c:376](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L376) · [sds.h:234](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L234)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_770021b9490020c8).

- [`db\redis\sdscatprintf`](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_22804c7b2d8d47ab)

  **Форма вызова:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  Источник: [sds.h:242](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L242)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_22804c7b2d8d47ab).

- [`db\redis\sdscatrepr`](../../docs/core_catalog/bindings/db.lm2#L14855)

  Добавьте к string sds "s" экранированное строковое представление, в котором все непечатаемые символы (проверенные с помощью isprint()) преобразуются в escape-символы в форме "\n\r\a...." или "\x<hex-number>".

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\sdscatrepr(s := input_s; p := input_p; len := input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sds.c:869](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L869) · [sds.h:259](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L259)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_15a8ebc275173bed).

- [`db\redis\sdscatsds`](../../docs/core_catalog/bindings/db.lm2#L14883)

  Добавьте указанный SDS 't' к существующему SDS 's'.

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\sdscatsds(s := input_s; t := input_t)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sds.c:400](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L400) · [sds.h:236](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L236)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_1219456f18aa2970).

- [`db\redis\sdscatvprintf`](../../docs/core_catalog/bindings/db.lm2#L14839)

  Похож на sdscatprintf(), но получает va_list вместо вариативного значения.

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\sdscatvprintf(s := input_s; fmt := input_fmt; ap := input_ap)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sds.c:505](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L505) · [sds.h:240](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L240)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_36effcd5d7e6769b).

- [`db\redis\sdsclear`](../../docs/core_catalog/bindings/db.lm2#L14265)

  Измените string sds на месте, чтобы сделать ее пустой (нулевой длины). Однако весь существующий buffer не удаляется, а устанавливается как свободное пространство, чтобы следующие операции добавления не требовали выделения ранее доступного количества byte.

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\sdsclear(s := input_s)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sds.c:182](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L182) · [sds.h:252](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L252)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_904e39db26b10c4f).

- [`db\redis\sdscmp`](../../docs/core_catalog/bindings/db.lm2#L14142)

  Сравните две string SDS s1 и s2 с помощью memcmp().

  **Результат:** положителен, если s1 > s2.
  отрицательный, если s1 < s2.
  0, если s1 и s2 — одна и та же двоичная string.

  Если две string имеют один и тот же префикс, но одна из двух содержит дополнительные символы, считается, что более длинная string больше, чем меньшая.

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\sdscmp(s1 := input_s1; s2 := input_s2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sds.c:773](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L773) · [sds.h:253](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L253)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_eb5f7451e448fa2e).

- [`db\redis\sdscpy`](../../docs/core_catalog/bindings/db.lm2#L14806)

  Как и sdscpylen(), но 't' должен быть string с нулевым завершением, чтобы длина string получалась с помощью strlen().

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\sdscpy(s := input_s; t := input_t)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sds.c:421](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L421) · [sds.h:238](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L238)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_b4ce178c3dd22948).

- [`db\redis\sdscpylen`](../../docs/core_catalog/bindings/db.lm2#L14870)

  Деструктивно измените string sds 's', чтобы она содержала указанную двоичную безопасную string, указанную 't', длиной 'len' byte.

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\sdscpylen(s := input_s; t := input_t; len := input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sds.c:408](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L408) · [sds.h:237](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L237)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_208fff52ff97d2c0).

- [`db\redis\sdsdup`](../../docs/core_catalog/bindings/db.lm2#L14152)

  Дублируйте string SDS.

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\sdsdup(s := input_s)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sds.c:152](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L152) · [sds.h:231](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L231)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_2573fd0ba47db05c).

- [`db\redis\sdsempty`](../../docs/core_catalog/bindings/db.lm2#L16155)

  Создайте пустую (нулевой длины) string SDS. Даже в этом случае string всегда содержит неявный нулевой термин.

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\sdsempty()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [sds.c:140](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L140) · [sds.h:230](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L230)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_71b9a254666d4ec2).

- [`db\redis\sdsfree`](../../docs/core_catalog/bindings/db.lm2#L14271)

  Освободите string SDS. Никакая операция не выполняется, если 's' равен NULL.

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\sdsfree(s := input_s)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sds.c:157](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L157) · [sds.h:232](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L232)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_571e7a3d75625160).

- [`db\redis\sdsfreesplitres`](../../docs/core_catalog/bindings/db.lm2#L15825)

  Освободите результат, возвращаемый функцией sdssplitlen(), или ничего не делайте, если 'tokens' равен NULL.

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\sdsfreesplitres(tokens := input_tokens; count := input_count)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sds.c:861](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L861) · [sds.h:255](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L255)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_6070977ddb5dcee7).

- [`db\redis\sdsfromlonglong`](../../docs/core_catalog/bindings/db.lm2#L14063)

  Создайте string sds из длинного значения. Это намного быстрее, чем:

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\sdsfromlonglong(value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sds.c:494](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L494) · [sds.h:258](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L258)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_7bc95fdc5e030697).

- [`db\redis\sdsgrowzero`](../../docs/core_catalog/bindings/db.lm2#L14966)

  Увеличьте sds до указанной длины. byte, которые не были частью исходной длины SD, будут установлены в ноль.

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\sdsgrowzero(s := input_s; len := input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sds.c:358](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L358) · [sds.h:233](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L233)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_e28f98ce51d45b5a).

- [`db\redis\sdsinclen`](../../docs/core_catalog/bindings/db.lm2#L14953)

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\sdsinclen(s := input_s; inc := input_inc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sds.h:164](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L164)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_ac4646f1a3f022cb).

- [`db\redis\sdsjoin`](../../docs/core_catalog/bindings/db.lm2#L15950)

  Объедините array string C, используя указанный разделитель (также string C). Возвращает результат в виде string SDS.

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\sdsjoin(argv := input_argv; argc := input_argc; sep := input_sep)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sds.c:1084](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L1084) · [sds.h:262](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L262)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_62cc635fee6ac47e).

- [`db\redis\sdsjoinsds`](../../docs/core_catalog/bindings/db.lm2#L15861)

  Аналогично sdsjoin, но объединяет array string SDS.

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\sdsjoinsds(argv := input_argv; argc := input_argc; sep := input_sep; seplen := input_seplen)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sds.c:1097](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L1097) · [sds.h:263](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L263)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_1aeb3ac667375cb6).

- [`db\redis\sdslen`](../../docs/core_catalog/bindings/db.lm2#L14172)

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\sdslen(s := input_s)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sds.h:97](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L97)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_7c33f7f035161c35).

- [`db\redis\sdsmapchars`](../../docs/core_catalog/bindings/db.lm2#L14824)

  Измените string, заменив все вхождения набора символов, указанного в string 'from', на соответствующий символ в array 'to'.

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\sdsmapchars(s := input_s; from := input_from; to := input_to; setlen := input_setlen)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sds.c:1061](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L1061) · [sds.h:261](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L261)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_cb6a6d6763f47f98).

- [`db\redis\sdsnew`](../../docs/core_catalog/bindings/db.lm2#L14074)

  Создайте новую string sds, начиная с string C с нулевым завершением.

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\sdsnew(init := input_init)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sds.c:146](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L146) · [sds.h:229](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L229)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_de12b44eb4bf15d6).

- [`db\redis\sdsnewlen`](../../docs/core_catalog/bindings/db.lm2#L14758)

  Создайте новую string sds с содержимым, указанным pointer 'init' и 'initlen'. Если NULL используется вместо 'init', string инициализируется нулевыми byte.

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\sdsnewlen(init := input_init; initlen := input_initlen)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sds.c:71](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L71) · [sds.h:228](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L228)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_de7fa1cce642e54b).

- [`db\redis\sdsrange`](../../docs/core_catalog/bindings/db.lm2#L14917)

  Превратите string в меньшую (или равную) string, содержащую только подстроку, указанную index 'start' и 'end'.

  **Результат:** -1 (ошибка), если sdslen(s) больше максимального положительного значения ssize_t.
  0 об успехе.

  Пример:

  s = sdsnew("Hello World"); sdsrange(s,1,-1); => "ello World"

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\sdsrange(s := input_s; start := input_start; end := input_end)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sds.c:709](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L709) · [sds.h:250](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L250)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_89268329fd5df91a).

- [`db\redis\sdssetalloc`](../../docs/core_catalog/bindings/db.lm2#L14976)

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\sdssetalloc(s := input_s; newlen := input_newlen)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sds.h:207](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L207)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_b8a0ebd788edd852).

- [`db\redis\sdssetlen`](../../docs/core_catalog/bindings/db.lm2#L14982)

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\sdssetlen(s := input_s; newlen := input_newlen)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sds.h:140](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L140)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_1ef63e9b3ad0032a).

- [`db\redis\sdssplitargs`](../../docs/core_catalog/bindings/db.lm2#L14731)

  Разделите строку на argument, где каждый argument может быть в следующей форме, подобной языку программирования REPL:

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\sdssplitargs(line := input_line; argc := input_argc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sds.c:924](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L924) · [sds.h:260](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L260)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_9ecdf24d0dd115d4).

- [`db\redis\sdssplitlen`](../../docs/core_catalog/bindings/db.lm2#L14718)

  Разделить 's' с помощью разделителя в 'sep'. Возвращается array string SDS. *count будет установлен в зависимости от количества возвращенных token.

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\sdssplitlen(s := input_s; len := input_len; sep := input_sep; seplen := input_seplen; count := input_count)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sds.c:796](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L796) · [sds.h:254](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L254)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_0b17891cf6ecd908).

- [`db\redis\sdstolower`](../../docs/core_catalog/bindings/db.lm2#L14277)

  Примените tolower() к каждому символу string SDS 's'.

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\sdstolower(s := input_s)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sds.c:759](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L759) · [sds.h:256](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L256)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_dcd2fb8040cfc31d).

- [`db\redis\sdstoupper`](../../docs/core_catalog/bindings/db.lm2#L14283)

  Примените toupper() к каждому символу string SDS 's'.

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\sdstoupper(s := input_s)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sds.c:766](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L766) · [sds.h:257](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L257)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_6c891d56da70276e).

- [`db\redis\sdstrim`](../../docs/core_catalog/bindings/db.lm2#L14786)

  Удалите часть string слева и справа, состоящую только из смежных символов, найденных в 'cset', то есть string C с нулевым завершением.

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\sdstrim(s := input_s; cset := input_cset)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sds.c:680](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L680) · [sds.h:249](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L249)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_0b44087a60a6b5ad).

- [`db\redis\sdsupdatelen`](../../docs/core_catalog/bindings/db.lm2#L14290)

  Установите длину string sds равной длине, полученной с помощью strlen(), чтобы считать содержимым только до первого символа нулевого термина.

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\sdsupdatelen(s := input_s)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sds.c:163](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L163) · [sds.h:251](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L251)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_945373c122e9a167).

### Аллокаторы и освобождение

| Аргументы | Назначение и использование |
| --- | --- |
| `c` | Объект выбранного API: синхронный/асинхронный клиент, RESP-reader, клиент/сервер APR Redis или итератор. Он хранит состояние между вызовами. |
| `size`, `ptr`, `nmemb`, `str`, `ha`, `res` | Освобождаемая/изменяемая область, размер выделения или число элементов. ha задаёт набор согласованных аллокаторов hiredis. |

- [`db\redis\freeRedisRunLoop`](../../docs/core_catalog/bindings/db.lm2#L16527)

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\freeRedisRunLoop(redisRunLoop := input_redisRunLoop)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [macosx.h:48](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/macosx.h#L48)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_488d49dfcff1691e).

- [`db\redis\hi_calloc`](../../docs/core_catalog/bindings/db.lm2#L16794)

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\hi_calloc(nmemb := input_nmemb; size := input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [alloc.h:85](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/alloc.h#L85)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_bdfd54abc10f2e40).

- [`db\redis\hi_free`](../../docs/core_catalog/bindings/db.lm2#L16457)

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\hi_free(ptr := input_ptr)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [alloc.h:88](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/alloc.h#L88)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_d7b9f5be111eda8f).

- [`db\redis\hi_malloc`](../../docs/core_catalog/bindings/db.lm2#L16803)

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\hi_malloc(size := input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [alloc.h:84](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/alloc.h#L84)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_db3d2228f8aae427).

- [`db\redis\hi_realloc`](../../docs/core_catalog/bindings/db.lm2#L15094)

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\hi_realloc(ptr := input_ptr; size := input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [alloc.h:86](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/alloc.h#L86)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_5ee611f80c09ef31).

- [`db\redis\hi_strdup`](../../docs/core_catalog/bindings/db.lm2#L14106)

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\hi_strdup(str := input_str)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [alloc.h:87](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/alloc.h#L87)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_561f2934b320712c).

- [`db\redis\hiredisResetAllocators`](../../docs/core_catalog/bindings/db.lm2#L16194)

  Сбросить allocator для использования значений по умолчанию в libc

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\hiredisResetAllocators()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [alloc.c:53](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/alloc.c#L53) · [alloc.h:51](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/alloc.h#L51)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_5f2e7f93f9abcdca).

- [`db\redis\hiredisSetAllocators`](../../docs/core_catalog/bindings/db.lm2#L16567)

  Переопределить allocator Hiredis теми, которые предоставлены пользователем.

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\hiredisSetAllocators(ha := input_ha)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [alloc.c:44](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/alloc.c#L44) · [alloc.h:50](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/alloc.h#L50)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_1deb0c51eaec7ca4).

- [`db\redis\redisFree`](../../docs/core_catalog/bindings/db.lm2#L16706)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: BSD-3-Clause. Пример не запускался (NOT_RUN). Условия запуска: Redis по host/port либо через socket Unix; по умолчанию 127.0.0.1:6379.

  Источник: [hiredis.h:328](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L328) · [example.c:83](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/hiredis/examples/example.c#L83)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_14aab942ef923835).

- [`db\redis\redisFreeKeepFd`](../../docs/core_catalog/bindings/db.lm2#L16656)

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\redisFreeKeepFd(c := input_c)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [hiredis.h:329](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L329)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_a5f503659de112ca).

- [`db\redis\win32_freeaddrinfo`](../../docs/core_catalog/bindings/db.lm2#L14181)

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\win32_freeaddrinfo(res := input_res)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sockcompat.h:62](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sockcompat.h#L62)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_5720252c7608f449).

### Буферы соединения

| Аргументы | Назначение и использование |
| --- | --- |
| `c` | Объект выбранного API: синхронный/асинхронный клиент, RESP-reader, клиент/сервер APR Redis или итератор. Он хранит состояние между вызовами. |
| `done` | Место для признака завершения redisBufferWrite: после вызова показывает, полностью ли отправлен выходной буфер. |

- [`db\redis\redisBufferWrite`](../../docs/core_catalog/bindings/db.lm2#L15702)

  Запишите output buffer в socket.

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\redisBufferWrite(c := input_c; done := input_done)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [hiredis.c:1002](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.c#L1002) · [hiredis.h:331](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L331)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_a52bcefafbc2c14e).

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

- [`db\redis\redis_add_server`](../../docs/core_catalog/bindings/db.lm2#L13951)

  Добавляет сервер к клиентскому object. Добавление серверов не является thread-safe и должно выполняться один раз при запуске.

  **Форма вызова:**

  ```lm2
  db\redis\apr_util\redis_add_server(rc := input_rc; server := input_server)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_redis.h:176](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L176) · [apr_redis.h:184](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L184)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_02111ffbc879e844).

- [`db\redis\redis_create`](../../docs/core_catalog/bindings/db.lm2#L13688)

  Создает новый клиентский object redisd.

  **Форма вызова:**

  ```lm2
  db\redis\apr_util\redis_create(p := input_p; max_servers := input_max_servers; flags := input_flags; rc := input_rc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_redis.h:239](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L239) · [apr_redis.h:246](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L246)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_d0e1566f5fa06fc1).

- [`db\redis\redis_decr`](../../docs/core_catalog/bindings/db.lm2#L13819)

  Уменьшает значение

  **Форма вызова:**

  ```lm2
  db\redis\apr_util\redis_decr(rc := input_rc; key := input_key; inc := input_inc; new_value := input_new_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_redis.h:339](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L339) · [apr_redis.h:346](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L346)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_eaa565f194e81e59).

- [`db\redis\redis_delete`](../../docs/core_catalog/bindings/db.lm2#L13860)

  Удаляет ключ с сервера

  **Форма вызова:**

  ```lm2
  db\redis\apr_util\redis_delete(rc := input_rc; key := input_key; timeout := input_timeout)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_redis.h:298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L298) · [apr_redis.h:304](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L304)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_58d75b1a88e7f02f).

- [`db\redis\redis_disable_server`](../../docs/core_catalog/bindings/db.lm2#L13932)

  Отключить сервер

  **Форма вызова:**

  ```lm2
  db\redis\apr_util\redis_disable_server(rc := input_rc; rs := input_rs)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_redis.h:208](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L208) · [apr_redis.h:213](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L213)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_0a3d190135de4c7e).

- [`db\redis\redis_enable_server`](../../docs/core_catalog/bindings/db.lm2#L13939)

  Позволяет снова использовать сервер

  **Форма вызова:**

  ```lm2
  db\redis\apr_util\redis_enable_server(rc := input_rc; rs := input_rs)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_redis.h:199](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L199) · [apr_redis.h:204](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L204)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_adb2913a005881ce).

- [`db\redis\redis_find_server`](../../docs/core_catalog/bindings/db.lm2#L13783)

  Находит object сервера на основе пары имя хоста/порт.

  **Результат:** Сервер с совпадающим именем хоста и портом или NULL, если ничего не найдено.

  **Форма вызова:**

  ```lm2
  db\redis\apr_util\redis_find_server(rc := input_rc; host := input_host; port := input_port)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_redis.h:188](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L188) · [apr_redis.h:195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L195)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_6c9ccb4c518c0e89).

- [`db\redis\redis_find_server_hash`](../../docs/core_catalog/bindings/db.lm2#L13767)

  Выбирает сервер на основе хеша

  **Результат:** сервер, который контролирует указанный хэш

  **Форма вызова:**

  ```lm2
  db\redis\apr_util\redis_find_server_hash(rc := input_rc; hash := input_hash)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_redis.h:159](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L159) · [apr_redis.h:166](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L166)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_0ea96f1bf90f2e84).

- [`db\redis\redis_find_server_hash_default`](../../docs/core_catalog/bindings/db.lm2#L13671)

  выбор сервера, совместимого со стандартным клиентом Perl.

  **Форма вызова:**

  ```lm2
  db\redis\apr_util\redis_find_server_hash_default(baton := input_baton; rc := input_rc; hash := input_hash)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_redis.h:169](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L169) · [apr_redis.h:172](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L172)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_a13472fb8435ba91).

- [`db\redis\redis_getp`](../../docs/core_catalog/bindings/db.lm2#L13902)

  Получает значение с сервера, распределяя значение из p

  **Форма вызова:**

  ```lm2
  db\redis\apr_util\redis_getp(rc := input_rc; p := input_p; key := input_key; baton := input_baton; len := input_len; flags := input_flags)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_redis.h:251](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L251) · [apr_redis.h:261](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L261)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_f21095fc223f0872).

- [`db\redis\redis_hash`](../../docs/core_catalog/bindings/db.lm2#L13845)

  Создает хеш crc32, используемый для разделения ключей между серверами. Хэш crc32 несовместим со старыми клиентами Redisd.

  **Результат:** crc32 хеш данных

  **Форма вызова:**

  ```lm2
  db\redis\apr_util\redis_hash(rc := input_rc; data := input_data; data_len := input_data_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_redis.h:133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L133) · [apr_redis.h:141](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L141)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_b24fb25c54aac5c7).

- [`db\redis\redis_hash_crc32`](../../docs/core_catalog/bindings/db.lm2#L13648)

  Чистый хеш CRC32. Используется некоторыми клиентами.

  **Форма вызова:**

  ```lm2
  db\redis\apr_util\redis_hash_crc32(baton := input_baton; data := input_data; data_len := input_data_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_redis.h:145](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L145) · [apr_redis.h:148](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L148)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_4505ddcc0ec4daa8).

- [`db\redis\redis_hash_default`](../../docs/core_catalog/bindings/db.lm2#L13656)

  хэш, совместимый со стандартным клиентом Perl.

  **Форма вызова:**

  ```lm2
  db\redis\apr_util\redis_hash_default(baton := input_baton; data := input_data; data_len := input_data_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_redis.h:152](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L152) · [apr_redis.h:155](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L155)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_960531d96badc468).

- [`db\redis\redis_incr`](../../docs/core_catalog/bindings/db.lm2#L13828)

  Увеличивает значение

  **Форма вызова:**

  ```lm2
  db\redis\apr_util\redis_incr(rc := input_rc; key := input_key; inc := input_inc; new_value := input_new_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_redis.h:328](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L328) · [apr_redis.h:335](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L335)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_ef8ec22de442f1ba).

- [`db\redis\redis_info`](../../docs/core_catalog/bindings/db.lm2#L13745)

  Запросить INFO сервера

  **Форма вызова:**

  ```lm2
  db\redis\apr_util\redis_info(rs := input_rs; p := input_p; baton := input_baton)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_redis.h:318](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L318) · [apr_redis.h:324](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L324)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_38172d803dec10d1).

- [`db\redis\redis_multgetp`](../../docs/core_catalog/bindings/db.lm2#L13919)

  Получает несколько значений с сервера, распределяя значения из p

  **Форма вызова:**

  ```lm2
  db\redis\apr_util\redis_multgetp(rc := input_rc; temp_pool := input_temp_pool; data_pool := input_data_pool; values := input_values)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_redis.h:358](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L358) · [apr_redis.h:368](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L368)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_b6263fa623c9a745).

- [`db\redis\redis_ping`](../../docs/core_catalog/bindings/db.lm2#L13962)

  Пингует сервер

  **Форма вызова:**

  ```lm2
  db\redis\apr_util\redis_ping(rs := input_rs)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_redis.h:352](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L352) · [apr_redis.h:356](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L356)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_11ab2d4c063bdbd4).

- [`db\redis\redis_server_create`](../../docs/core_catalog/bindings/db.lm2#L13715)

  Создает новый object сервера. min, smax и max используются только при APR_HAS_THREADS.

  **Форма вызова:**

  ```lm2
  db\redis\apr_util\redis_server_create(p := input_p; host := input_host; port := input_port; min := input_min; smax := input_smax; max := input_max; ttl := input_ttl; rwto := input_rwto; ns := input_ns)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_redis.h:216](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L216) · [apr_redis.h:230](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L230)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_412f78c8ad3acb3e).

- [`db\redis\redis_set`](../../docs/core_catalog/bindings/db.lm2#L13802)

  Устанавливает значение по ключу на сервере

  **Форма вызова:**

  ```lm2
  db\redis\apr_util\redis_set(rc := input_rc; key := input_key; baton := input_baton; data_size := input_data_size; flags := input_flags)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_redis.h:268](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L268) · [apr_redis.h:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L276)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_80c8ecce28d0e018).

- [`db\redis\redis_setex`](../../docs/core_catalog/bindings/db.lm2#L13881)

  Устанавливает значение по ключу на сервере

  **Форма вызова:**

  ```lm2
  db\redis\apr_util\redis_setex(rc := input_rc; key := input_key; baton := input_baton; data_size := input_data_size; timeout := input_timeout; flags := input_flags)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_redis.h:282](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L282) · [apr_redis.h:291](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L291)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_0a2ec092cfb05510).

- [`db\redis\redis_stats`](../../docs/core_catalog/bindings/db.lm2#L13730)

  Запросить сервер для получения статистики

  **Форма вызова:**

  ```lm2
  db\redis\apr_util\redis_stats(rs := input_rs; p := input_p; stats := input_stats)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_redis.h:443](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L443) · [apr_redis.h:449](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L449)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_583fa44a8e49f382).

- [`db\redis\redis_version`](../../docs/core_catalog/bindings/db.lm2#L13753)

  Запросить версию сервера

  **Форма вызова:**

  ```lm2
  db\redis\apr_util\redis_version(rs := input_rs; p := input_p; baton := input_baton)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_redis.h:308](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L308) · [apr_redis.h:314](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L314)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_1dba297c8f4325cd).

### Чтение чисел из диапазона

| Аргументы | Назначение и использование |
| --- | --- |
| `start`, `end`, `out`, `options` | Start/end ограничивают читаемый диапазон символов, out получает разобранное число float/double. Options задаёт правила распознавания численной записи. |

- [`db\redis\ffc_from_chars_double`](../../docs/core_catalog/bindings/db.lm2#L14549)

  При включении из модуля трансляции FFC_IMPL function критического пути API объявляются always_inline, поэтому GCC встраивает их в сайты вызовов в тот же TU. В TU, отличных от FFC_IMPL, объявления являются простыми extern.

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\ffc_from_chars_double(start := input_start; end := input_end; out := input_out)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ffc.h:239](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/ffc.h#L239) · [ffc.h:254](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/ffc.h#L254)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_c20f64d947d812e6).

- [`db\redis\ffc_from_chars_double_options`](../../docs/core_catalog/bindings/db.lm2#L14519)

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\ffc_from_chars_double_options(start := input_start; end := input_end; out := input_out; options := input_options)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ffc.h:255](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/ffc.h#L255)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_9f6bb8556ee14c00).

- [`db\redis\ffc_from_chars_float`](../../docs/core_catalog/bindings/db.lm2#L14533)

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\ffc_from_chars_float(start := input_start; end := input_end; out := input_out)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ffc.h:263](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/ffc.h#L263)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_84adb41ef766db8e).

- [`db\redis\ffc_from_chars_float_options`](../../docs/core_catalog/bindings/db.lm2#L14600)

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\ffc_from_chars_float_options(start := input_start; end := input_end; out := input_out; options := input_options)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ffc.h:264](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/ffc.h#L264)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_f85d584416170f96).

### Интеграция с циклами событий

| Аргументы | Назначение и использование |
| --- | --- |
| `ac` | Объект выбранного API: синхронный/асинхронный клиент, RESP-reader, клиент/сервер APR Redis или итератор. Он хранит состояние между вызовами. |
| `privdata`, `loop` | Callback, его пользовательские данные и цикл событий. Асинхронный клиент вызывает обработчик после события или получения ответа. |

- [`db\redis\redisAeAddWrite`](../../docs/core_catalog/bindings/db.lm2#L16249)

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\redisAeAddWrite(privdata := input_privdata)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ae.h:77](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/ae.h#L77)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_a729ce022c8e7f65).

- [`db\redis\redisAeAttach`](../../docs/core_catalog/bindings/db.lm2#L15172)

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\redisAeAttach(loop := input_loop; ac := input_ac)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ae.h:102](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/ae.h#L102)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_52bd84af92e0f68e).

- [`db\redis\redisAeCleanup`](../../docs/core_catalog/bindings/db.lm2#L16254)

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\redisAeCleanup(privdata := input_privdata)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ae.h:95](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/ae.h#L95)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_061c000d7963d72d).

- [`db\redis\redisAeDelWrite`](../../docs/core_catalog/bindings/db.lm2#L16264)

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\redisAeDelWrite(privdata := input_privdata)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ae.h:86](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/ae.h#L86)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_bae0f1fffd9ea52f).

- [`db\redis\redisIvykisAddWrite`](../../docs/core_catalog/bindings/db.lm2#L16274)

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\redisIvykisAddWrite(privdata := input_privdata)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ivykis.h:32](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/ivykis.h#L32)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_5344a5e34dddbe7a).

- [`db\redis\redisIvykisAttach`](../../docs/core_catalog/bindings/db.lm2#L16586)

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\redisIvykisAttach(ac := input_ac)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ivykis.h:49](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/ivykis.h#L49)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_803804b828958406).

- [`db\redis\redisIvykisCleanup`](../../docs/core_catalog/bindings/db.lm2#L16279)

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\redisIvykisCleanup(privdata := input_privdata)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ivykis.h:42](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/ivykis.h#L42)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_ad04ea2705820db9).

- [`db\redis\redisIvykisDelWrite`](../../docs/core_catalog/bindings/db.lm2#L16289)

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\redisIvykisDelWrite(privdata := input_privdata)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ivykis.h:37](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/ivykis.h#L37)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_2a420727fbda1435).

- [`db\redis\redisLibevAddWrite`](../../docs/core_catalog/bindings/db.lm2#L16299)

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\redisLibevAddWrite(privdata := input_privdata)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [libev.h:89](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libev.h#L89)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_0f5f29223203528c).

- [`db\redis\redisLibevAttach`](../../docs/core_catalog/bindings/db.lm2#L14052)

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\redisLibevAttach(ac := input_ac)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [libev.h:151](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libev.h#L151)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_d697c81ed25abb1d).

- [`db\redis\redisLibevCleanup`](../../docs/core_catalog/bindings/db.lm2#L16304)

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\redisLibevCleanup(privdata := input_privdata)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [libev.h:119](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libev.h#L119)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_9d87d56092f09fcd).

- [`db\redis\redisLibevDelWrite`](../../docs/core_catalog/bindings/db.lm2#L16314)

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\redisLibevDelWrite(privdata := input_privdata)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [libev.h:100](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libev.h#L100)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_fa768db5a9553699).

- [`db\redis\redisLibevStopTimer`](../../docs/core_catalog/bindings/db.lm2#L16319)

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\redisLibevStopTimer(privdata := input_privdata)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [libev.h:111](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libev.h#L111)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_d7e12583337ca943).

- [`db\redis\redisLibhvAddWrite`](../../docs/core_catalog/bindings/db.lm2#L16354)

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\redisLibhvAddWrite(privdata := input_privdata)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [libhv.h:35](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libhv.h#L35)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_6964d195f2d3ff73).

- [`db\redis\redisLibhvAttach`](../../docs/core_catalog/bindings/db.lm2#L15343)

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\redisLibhvAttach(ac := input_ac; loop := input_loop)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [libhv.h:87](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libhv.h#L87)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_512c7fb10db7b3e9).

- [`db\redis\redisLibhvCleanup`](../../docs/core_catalog/bindings/db.lm2#L16359)

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\redisLibhvCleanup(privdata := input_privdata)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [libhv.h:45](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libhv.h#L45)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_182d170259738625).

- [`db\redis\redisLibhvDelWrite`](../../docs/core_catalog/bindings/db.lm2#L16369)

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\redisLibhvDelWrite(privdata := input_privdata)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [libhv.h:40](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libhv.h#L40)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_a83fa4edba7662e2).

- [`db\redis\redisLibuvAddWrite`](../../docs/core_catalog/bindings/db.lm2#L16379)

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\redisLibuvAddWrite(privdata := input_privdata)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [libuv.h:56](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libuv.h#L56)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_9ee686d3535eca00).

- [`db\redis\redisLibuvAttach`](../../docs/core_catalog/bindings/db.lm2#L15461)

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\redisLibuvAttach(ac := input_ac; loop := input_loop)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [libuv.h:141](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libuv.h#L141)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_0903a6bfd11a53df).

- [`db\redis\redisLibuvCleanup`](../../docs/core_catalog/bindings/db.lm2#L16384)

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\redisLibuvCleanup(privdata := input_privdata)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [libuv.h:130](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libuv.h#L130)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_876b7bc4111d9397).

- [`db\redis\redisLibuvDelWrite`](../../docs/core_catalog/bindings/db.lm2#L16394)

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\redisLibuvDelWrite(privdata := input_privdata)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [libuv.h:69](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libuv.h#L69)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_fc56578a3e0ac071).

### Контекст, параметры и вспомогательные операции

| Аргументы | Назначение и использование |
| --- | --- |
| `c`, `ht`, `ac`, `iter`, `redisAsyncCtx` | Объект выбранного API: синхронный/асинхронный клиент, RESP-reader, клиент/сервер APR Redis или итератор. Он хранит состояние между вызовами. |
| `sockfd`, `fd`, `node`, `service` | Адрес сервера, локальный адрес или путь Unix-сокета. fd/sockfd передают уже открытый сокет; addrlen задаёт размер структуры адреса. |
| `interval`, `flags`, `interval_ms`, `timeout_` | Настройки соединения и ожидания. tv/timeout используют предусмотренную API структуру времени, interval_ms — миллисекунды, usec — микросекунды; маски событий выбирают чтение/запись. |
| `privdata`, `data`, `callback`, `privDataPtr`, `user_data`, `runLoop` | Callback, его пользовательские данные и цикл событий. Асинхронный клиент вызывает обработчик после события или получения ответа. |
| `key`, `source`, `buf`, `size`, `len`, `str`, `val`, `type` | Ключ/значение таблицы, байтовый диапазон либо параметр сокета. Настройку сокета задают уровнем, именем, значением и размером значения. |

- [`db\redis\c99_snprintf`](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_cafc2c3b84540eff)

  **Форма вызова:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  Источник: [win32.h:38](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/win32.h#L38)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_cafc2c3b84540eff).

- [`db\redis\c99_vsnprintf`](../../docs/core_catalog/bindings/db.lm2#L15901)

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\c99_vsnprintf(str := input_str; size := input_size; format := input_format; ap := input_ap)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [win32.h:26](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/win32.h#L26)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_45d67b73f59a1b65).

- [`db\redis\dictAdd`](../../docs/core_catalog/bindings/db.lm2#L15248)

  Добавить элемент в целевую hash table

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\dictAdd(ht := input_ht; key := input_key; val := input_val)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [dict.c:140](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/dict.c#L140) · [dict.h:117](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/dict.h#L117)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_6c985de3d60a1217).

- [`db\redis\dictCreate`](../../docs/core_catalog/bindings/db.lm2#L15196)

  Создайте новую hash table

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\dictCreate(type := input_type; privDataPtr := input_privDataPtr)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [dict.c:73](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/dict.c#L73) · [dict.h:115](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/dict.h#L115)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_b88b58751d0c0b8d).

- [`db\redis\dictDelete`](../../docs/core_catalog/bindings/db.lm2#L15209)

  Найти и удалить элемент

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\dictDelete(ht := input_ht; key := input_key)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [dict.c:193](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/dict.c#L193) · [dict.h:119](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/dict.h#L119)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_84f36d21d82a24e4).

- [`db\redis\dictExpand`](../../docs/core_catalog/bindings/db.lm2#L15233)

  Разверните или создайте хеш-таблицу

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\dictExpand(ht := input_ht; size := input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [dict.c:91](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/dict.c#L91) · [dict.h:116](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/dict.h#L116)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_eab6179b517c14eb).

- [`db\redis\dictFind`](../../docs/core_catalog/bindings/db.lm2#L15220)

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\dictFind(ht := input_ht; key := input_key)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [dict.h:121](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/dict.h#L121)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_44143ce98ef4e967).

- [`db\redis\dictGenHashFunction`](../../docs/core_catalog/bindings/db.lm2#L14744)

  API

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\dictGenHashFunction(buf := input_buf; len := input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [dict.c:52](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/dict.c#L52) · [dict.h:113](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/dict.h#L113)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_b61fc4bffd70b419).

- [`db\redis\dictInitIterator`](../../docs/core_catalog/bindings/db.lm2#L15183)

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\dictInitIterator(iter := input_iter; ht := input_ht)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [dict.h:122](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/dict.h#L122)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_8674c7657b82480d).

- [`db\redis\dictNext`](../../docs/core_catalog/bindings/db.lm2#L16547)

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\dictNext(iter := input_iter)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [dict.h:123](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/dict.h#L123)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_1222f651ba47fe69).

- [`db\redis\dictRelease`](../../docs/core_catalog/bindings/db.lm2#L16537)

  Очистить и освободить hash table

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\dictRelease(ht := input_ht)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [dict.c:249](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/dict.c#L249) · [dict.h:120](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/dict.h#L120)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_eec8535436eb8863).

- [`db\redis\dictReplace`](../../docs/core_catalog/bindings/db.lm2#L15257)

  Добавьте элемент, отбросив старый, если ключ уже существует. Верните 1, если ключ был добавлен с нуля, 0, если элемент с таким ключом уже существовал, а dictReplace() только что выполнил операцию обновления значения.

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\dictReplace(ht := input_ht; key := input_key; val := input_val)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [dict.c:165](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/dict.c#L165) · [dict.h:118](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/dict.h#L118)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_e0afef6809a7fa0e).

- [`db\redis\on_timer_close`](../../docs/core_catalog/bindings/db.lm2#L16773)

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\on_timer_close(handle := input_handle)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [libuv.h:81](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libuv.h#L81)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_e0726c60d4af8a88).

- [`db\redis\redisCheckSocketError`](../../docs/core_catalog/bindings/db.lm2#L16681)

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\redisCheckSocketError(c := input_c)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [net.h:44](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/net.h#L44)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_559ad4b4f88b4b10).

- [`db\redis\redisEnableKeepAlive`](../../docs/core_catalog/bindings/db.lm2#L16687)

  Включите соединение KeepAlive.

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\redisEnableKeepAlive(c := input_c)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [hiredis.c:961](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.c#L961) · [hiredis.h:325](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L325)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_955be16b68d646f4).

- [`db\redis\redisEnableKeepAliveWithInterval`](../../docs/core_catalog/bindings/db.lm2#L15601)

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\redisEnableKeepAliveWithInterval(c := input_c; interval := input_interval)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [hiredis.h:326](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L326)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_7f76854790dd2ded).

- [`db\redis\redisKeepAlive`](../../docs/core_catalog/bindings/db.lm2#L15607)

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\redisKeepAlive(c := input_c; interval := input_interval)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [net.h:51](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/net.h#L51)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_1a890f2e8ae171a5).

- [`db\redis\redisMacOSAddWrite`](../../docs/core_catalog/bindings/db.lm2#L16404)

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\redisMacOSAddWrite(privdata := input_privdata)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [macosx.h:73](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/macosx.h#L73)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_2695bb2b37d2fcd6).

- [`db\redis\redisMacOSAttach`](../../docs/core_catalog/bindings/db.lm2#L15269)

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\redisMacOSAttach(redisAsyncCtx := input_redisAsyncCtx; runLoop := input_runLoop)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [macosx.h:105](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/macosx.h#L105)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_16f3d21c09ed15a4).

- [`db\redis\redisMacOSCleanup`](../../docs/core_catalog/bindings/db.lm2#L16409)

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\redisMacOSCleanup(privdata := input_privdata)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [macosx.h:83](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/macosx.h#L83)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_2a6f21834bd8d1de).

- [`db\redis\redisMacOSDelWrite`](../../docs/core_catalog/bindings/db.lm2#L16419)

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\redisMacOSDelWrite(privdata := input_privdata)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [macosx.h:78](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/macosx.h#L78)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_cf81fd622f32f667).

- [`db\redis\redisModuleAddWrite`](../../docs/core_catalog/bindings/db.lm2#L16429)

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\redisModuleAddWrite(privdata := input_privdata)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [redismoduleapi.h:52](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/redismoduleapi.h#L52)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_9eb677e93dfe3e5e).

- [`db\redis\redisModuleAttach`](../../docs/core_catalog/bindings/db.lm2#L15331)

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\redisModuleAttach(ac := input_ac; module_ctx := input_module_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [redismoduleapi.h:113](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/redismoduleapi.h#L113)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_e0f05508d838d2e2).

- [`db\redis\redisModuleCleanup`](../../docs/core_catalog/bindings/db.lm2#L16434)

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\redisModuleCleanup(privdata := input_privdata)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [redismoduleapi.h:76](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/redismoduleapi.h#L76)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_57cf7dc4da8adab9).

- [`db\redis\redisModuleCompatibilityCheck`](../../docs/core_catalog/bindings/db.lm2#L16178)

  Проверьте, совместима ли версия Redis с адаптером.

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\redisModuleCompatibilityCheck()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [redismoduleapi.h:102](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/redismoduleapi.h#L102) · [redismoduleapi.h:103](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/redismoduleapi.h#L103)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_512bbb171abeae85).

- [`db\redis\redisModuleDelWrite`](../../docs/core_catalog/bindings/db.lm2#L16444)

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\redisModuleDelWrite(privdata := input_privdata)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [redismoduleapi.h:60](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/redismoduleapi.h#L60)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_e1f7947ecaa73fd3).

- [`db\redis\redisModuleStopTimer`](../../docs/core_catalog/bindings/db.lm2#L16449)

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\redisModuleStopTimer(privdata := input_privdata)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [redismoduleapi.h:68](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/redismoduleapi.h#L68)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_b45cf12e162eb917).

- [`db\redis\redisNetClose`](../../docs/core_catalog/bindings/db.lm2#L16711)

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\redisNetClose(c := input_c)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [net.h:40](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/net.h#L40)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_c8c1f4162486ba59).

- [`db\redis\redisNetWrite`](../../docs/core_catalog/bindings/db.lm2#L16665)

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\redisNetWrite(c := input_c)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [net.h:42](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/net.h#L42)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_34fec9fb989d494c).

- [`db\redis\redisSetTcpNoDelay`](../../docs/core_catalog/bindings/db.lm2#L16698)

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\redisSetTcpNoDelay(c := input_c)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [net.h:54](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/net.h#L54)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_45f0944409996f9b).

- [`db\redis\redis_source_add_write`](../../docs/core_catalog/bindings/db.lm2#L14027)

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\redis_source_add_write(data := input_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [glib.h:35](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/glib.h#L35)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_4add2314b4811bfb).

- [`db\redis\redis_source_check`](../../docs/core_catalog/bindings/db.lm2#L16509)

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\redis_source_check(source := input_source)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [glib.h:81](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/glib.h#L81)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_d79dc39de175364d).

- [`db\redis\redis_source_cleanup`](../../docs/core_catalog/bindings/db.lm2#L14032)

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\redis_source_cleanup(data := input_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [glib.h:53](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/glib.h#L53)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_34b877c2c0ab18a9).

- [`db\redis\redis_source_del_write`](../../docs/core_catalog/bindings/db.lm2#L14042)

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\redis_source_del_write(data := input_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [glib.h:44](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/glib.h#L44)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_c447784ef3bbdf40).

- [`db\redis\redis_source_dispatch`](../../docs/core_catalog/bindings/db.lm2#L15114)

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\redis_source_dispatch(source := input_source; callback := input_callback; user_data := input_user_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [glib.h:88](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/glib.h#L88)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_d6ba2717bf01f030).

- [`db\redis\redis_source_finalize`](../../docs/core_catalog/bindings/db.lm2#L16517)

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\redis_source_finalize(source := input_source)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [glib.h:112](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/glib.h#L112)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_058192825da3ede6).

- [`db\redis\redis_source_new`](../../docs/core_catalog/bindings/db.lm2#L16600)

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\redis_source_new(ac := input_ac)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [glib.h:123](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/glib.h#L123)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_ff9f3f142ed2ba79).

- [`db\redis\redis_source_prepare`](../../docs/core_catalog/bindings/db.lm2#L15126)

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\redis_source_prepare(source := input_source; timeout_ := input_timeout_)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [glib.h:72](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/glib.h#L72)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_93d55d746da9d125).

- [`db\redis\win32_close`](../../docs/core_catalog/bindings/db.lm2#L14013)

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\win32_close(fd := input_fd)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sockcompat.h:69](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sockcompat.h#L69)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_a7762eb72fa5f09e).

- [`db\redis\win32_gai_strerror`](../../docs/core_catalog/bindings/db.lm2#L14313)

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\win32_gai_strerror(errcode := input_errcode)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sockcompat.h:61](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sockcompat.h#L61)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_6a67ff95e916f58c).

- [`db\redis\win32_getaddrinfo`](../../docs/core_catalog/bindings/db.lm2#L14503)

  Эмулируем те части socket BSD API, которые нам нужны (переопределяем подписи Winsock).

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\win32_getaddrinfo(node := input_node; service := input_service; hints := input_hints; res := input_res)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sockcompat.h:59](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sockcompat.h#L59) · [sockcompat.h:60](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sockcompat.h#L60)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_5101ecdadc8fa69f).

- [`db\redis\win32_getsockopt`](../../docs/core_catalog/bindings/db.lm2#L14412)

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\win32_getsockopt(sockfd := input_sockfd; level := input_level; optname := input_optname; optval := input_optval; optlen := input_optlen)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sockcompat.h:67](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sockcompat.h#L67)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_3b181a98bef1d52c).

- [`db\redis\win32_ioctl`](../../docs/core_catalog/bindings/db.lm2#L14364)

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\win32_ioctl(fd := input_fd; request := input_request; argp := input_argp)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sockcompat.h:64](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sockcompat.h#L64)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_c7627eb20901d8dc).

- [`db\redis\win32_recv`](../../docs/core_catalog/bindings/db.lm2#L14428)

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\win32_recv(sockfd := input_sockfd; buf := input_buf; len := input_len; flags := input_flags)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sockcompat.h:70](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sockcompat.h#L70)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_fec60fdb93692e5e).

- [`db\redis\win32_redisKeepAlive`](../../docs/core_catalog/bindings/db.lm2#L14376)

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\win32_redisKeepAlive(sockfd := input_sockfd; interval_ms := input_interval_ms)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sockcompat.h:75](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sockcompat.h#L75)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_6cafc390fc89a60a).

- [`db\redis\win32_send`](../../docs/core_catalog/bindings/db.lm2#L14350)

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\win32_send(sockfd := input_sockfd; buf := input_buf; len := input_len; flags := input_flags)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sockcompat.h:71](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sockcompat.h#L71)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_3494eb43032b7283).

- [`db\redis\win32_setsockopt`](../../docs/core_catalog/bindings/db.lm2#L14394)

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\win32_setsockopt(sockfd := input_sockfd; level := input_level; optname := input_optname; optval := input_optval; optlen := input_optlen)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sockcompat.h:68](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sockcompat.h#L68)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_397aa8afc2818807).

- [`db\redis\win32_socket`](../../docs/core_catalog/bindings/db.lm2#L14304)

  **Форма вызова:**

  ```lm2
  db\redis\hiredis\win32_socket(domain := input_domain; type := input_type; protocol := input_protocol)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sockcompat.h:63](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sockcompat.h#L63)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_65f8b3864284898b).

[Все группы операторов](../operators.ru.md)
