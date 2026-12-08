# Работа с Redis

Работа с Redis — библиотеки Apache APR-util и hiredis.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `db\redis`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| hiredis | [Справка](../../docs/core_catalog/bindings/databases_hiredis.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/db.lm2#L17109) | Форматирование Redis/RESP, пошаговый разбор и операции соединения. |
| Apache APR-util | [Справка](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/db.lm2#L16609) | Дополнительные службы APR: кодирование, контейнеры, XML и доступ к данным. |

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

- [`db\redis\redisAsyncConnect`](../../docs/core_catalog/bindings/db.lm2#L17889)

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

  **Форма вызова [`redisAsyncConnect`](../../docs/core_catalog/bindings/db.lm2#L17889):**

  ```lm2
  db\redis\hiredis\redisAsyncConnect(input_ip input_port)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [async.c:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.c&lang=ru#line-201)

  Источник: [async.h:120](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L120) · [example-poll.c:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/hiredis/examples/example-poll.c#L45)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_0c4e7861afb94ae4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Асинхронный ввод-вывод](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D0%B8%D0%BD%D1%85%D1%80%D0%BE%D0%BD%D0%BD%D1%8B%D0%B9_%D0%B2%D0%B2%D0%BE%D0%B4-%D0%B2%D1%8B%D0%B2%D0%BE%D0%B4) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis: redisAsyncConnect](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L120)

- [`db\redis\redisAsyncConnectBind`](../../docs/core_catalog/bindings/db.lm2#L17922)

  **Форма вызова [`redisAsyncConnectBind`](../../docs/core_catalog/bindings/db.lm2#L17922):**

  ```lm2
  db\redis\hiredis\redisAsyncConnectBind(input_ip input_port input_source_addr)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [async.c:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.c&lang=ru#line-207)

  Источник: [async.h:121](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L121)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_83edad76e9bec3a1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Асинхронный ввод-вывод](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D0%B8%D0%BD%D1%85%D1%80%D0%BE%D0%BD%D0%BD%D1%8B%D0%B9_%D0%B2%D0%B2%D0%BE%D0%B4-%D0%B2%D1%8B%D0%B2%D0%BE%D0%B4) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis: redisAsyncConnectBind](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L121)

- [`db\redis\redisAsyncConnectBindWithReuse`](../../docs/core_catalog/bindings/db.lm2#L17929)

  **Форма вызова [`redisAsyncConnectBindWithReuse`](../../docs/core_catalog/bindings/db.lm2#L17929):**

  ```lm2
  db\redis\hiredis\redisAsyncConnectBindWithReuse(input_ip input_port input_source_addr)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [async.c:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.c&lang=ru#line-215)

  Источник: [async.h:122](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L122)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_09de4a221fa36d19).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Асинхронный ввод-вывод](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D0%B8%D0%BD%D1%85%D1%80%D0%BE%D0%BD%D0%BD%D1%8B%D0%B9_%D0%B2%D0%B2%D0%BE%D0%B4-%D0%B2%D1%8B%D0%B2%D0%BE%D0%B4) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis: redisAsyncConnectBindWithReuse](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L122)

- [`db\redis\redisAsyncConnectUnix`](../../docs/core_catalog/bindings/db.lm2#L17267)

  **Форма вызова [`redisAsyncConnectUnix`](../../docs/core_catalog/bindings/db.lm2#L17267):**

  ```lm2
  db\redis\hiredis\redisAsyncConnectUnix(input_path)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [async.c:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.c&lang=ru#line-224)

  Источник: [async.h:124](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L124)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_1ecfffa584a16868).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Асинхронный ввод-вывод](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D0%B8%D0%BD%D1%85%D1%80%D0%BE%D0%BD%D0%BD%D1%8B%D0%B9_%D0%B2%D0%B2%D0%BE%D0%B4-%D0%B2%D1%8B%D0%B2%D0%BE%D0%B4) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis: redisAsyncConnectUnix](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L124)

- [`db\redis\redisAsyncConnectWithOptions`](../../docs/core_catalog/bindings/db.lm2#L20054)

  function, прокси-сервер для Hiredis

  **Форма вызова [`redisAsyncConnectWithOptions`](../../docs/core_catalog/bindings/db.lm2#L20054):**

  ```lm2
  db\redis\hiredis\redisAsyncConnectWithOptions(input_options)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [async.c:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.c&lang=ru#line-172)

  Источник: [async.h:118](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L118) · [async.h:119](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L119)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_6ec48896532c5ceb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Асинхронный ввод-вывод](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D0%B8%D0%BD%D1%85%D1%80%D0%BE%D0%BD%D0%BD%D1%8B%D0%B9_%D0%B2%D0%B2%D0%BE%D0%B4-%D0%B2%D1%8B%D0%B2%D0%BE%D0%B4) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis: redisAsyncConnectWithOptions](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L119)

- [`db\redis\redisAsyncDisconnect`](../../docs/core_catalog/bindings/db.lm2#L20148)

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

  **Форма вызова [`redisAsyncDisconnect`](../../docs/core_catalog/bindings/db.lm2#L20148):**

  ```lm2
  db\redis\hiredis\redisAsyncDisconnect(input_ac)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [async.c:460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.c&lang=ru#line-460)

  Источник: [async.c:454](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.c#L454) · [async.h:131](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L131)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_58e2fd3c29629174).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Асинхронный ввод-вывод](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D0%B8%D0%BD%D1%85%D1%80%D0%BE%D0%BD%D0%BD%D1%8B%D0%B9_%D0%B2%D0%B2%D0%BE%D0%B4-%D0%B2%D1%8B%D0%B2%D0%BE%D0%B4) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis: redisAsyncDisconnect](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L131)

- [`db\redis\redisAsyncHandleTimeout`](../../docs/core_catalog/bindings/db.lm2#L20167)

  **Форма вызова [`redisAsyncHandleTimeout`](../../docs/core_catalog/bindings/db.lm2#L20167):**

  ```lm2
  db\redis\hiredis\redisAsyncHandleTimeout(input_ac)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [async.c:776](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.c&lang=ru#line-776)

  Источник: [async.h:137](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L137)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_4c8f658626d0a607).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Асинхронный ввод-вывод](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D0%B8%D0%BD%D1%85%D1%80%D0%BE%D0%BD%D0%BD%D1%8B%D0%B9_%D0%B2%D0%B2%D0%BE%D0%B4-%D0%B2%D1%8B%D0%B2%D0%BE%D0%B4) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis: redisAsyncHandleTimeout](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L137)

- [`db\redis\redisAsyncSetConnectCallback`](../../docs/core_catalog/bindings/db.lm2#L18487)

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

  **Форма вызова [`redisAsyncSetConnectCallback`](../../docs/core_catalog/bindings/db.lm2#L18487):**

  ```lm2
  db\redis\hiredis\redisAsyncSetConnectCallback(input_ac input_fn)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [async.c:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.c&lang=ru#line-252)

  Источник: [async.h:125](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L125) · [example-poll.c:53](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/hiredis/examples/example-poll.c#L53)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_ef18b315062a682b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Асинхронный ввод-вывод](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D0%B8%D0%BD%D1%85%D1%80%D0%BE%D0%BD%D0%BD%D1%8B%D0%B9_%D0%B2%D0%B2%D0%BE%D0%B4-%D0%B2%D1%8B%D0%B2%D0%BE%D0%B4) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis: redisAsyncSetConnectCallback](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L125)

- [`db\redis\redisAsyncSetConnectCallbackNC`](../../docs/core_catalog/bindings/db.lm2#L18499)

  **Форма вызова [`redisAsyncSetConnectCallbackNC`](../../docs/core_catalog/bindings/db.lm2#L18499):**

  ```lm2
  db\redis\hiredis\redisAsyncSetConnectCallbackNC(input_ac input_fn)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [async.c:256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.c&lang=ru#line-256)

  Источник: [async.h:126](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L126)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_dd0ed4396cfc86f6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Асинхронный ввод-вывод](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D0%B8%D0%BD%D1%85%D1%80%D0%BE%D0%BD%D0%BD%D1%8B%D0%B9_%D0%B2%D0%B2%D0%BE%D0%B4-%D0%B2%D1%8B%D0%B2%D0%BE%D0%B4) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis: redisAsyncSetConnectCallbackNC](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L126)

- [`db\redis\redisAsyncSetDisconnectCallback`](../../docs/core_catalog/bindings/db.lm2#L18511)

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

  **Форма вызова [`redisAsyncSetDisconnectCallback`](../../docs/core_catalog/bindings/db.lm2#L18511):**

  ```lm2
  db\redis\hiredis\redisAsyncSetDisconnectCallback(input_ac input_fn)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [async.c:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.c&lang=ru#line-260)

  Источник: [async.h:127](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L127) · [example-poll.c:54](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/hiredis/examples/example-poll.c#L54)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_06aaf1ab1be2401e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Асинхронный ввод-вывод](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D0%B8%D0%BD%D1%85%D1%80%D0%BE%D0%BD%D0%BD%D1%8B%D0%B9_%D0%B2%D0%B2%D0%BE%D0%B4-%D0%B2%D1%8B%D0%B2%D0%BE%D0%B4) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis: redisAsyncSetDisconnectCallback](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L127)

- [`db\redis\redisAsyncSetTimeout`](../../docs/core_catalog/bindings/db.lm2#L18559)

  **Форма вызова [`redisAsyncSetTimeout`](../../docs/core_catalog/bindings/db.lm2#L18559):**

  ```lm2
  db\redis\hiredis\redisAsyncSetTimeout(input_ac input_tv)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [async.c:1017](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.c&lang=ru#line-1017)

  Источник: [async.h:130](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L130)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_2e09b5ef036246fd).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Асинхронный ввод-вывод](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D0%B8%D0%BD%D1%85%D1%80%D0%BE%D0%BD%D0%BD%D1%8B%D0%B9_%D0%B2%D0%B2%D0%BE%D0%B4-%D0%B2%D1%8B%D0%B2%D0%BE%D0%B4) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis: redisAsyncSetTimeout](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L130)

- [`db\redis\redisConnectUnixWithTimeout`](../../docs/core_catalog/bindings/db.lm2#L17877)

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

  **Форма вызова [`redisConnectUnixWithTimeout`](../../docs/core_catalog/bindings/db.lm2#L17877):**

  ```lm2
  db\redis\hiredis\redisConnectUnixWithTimeout(input_path input_tv)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [hiredis.c:929](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-929)

  Источник: [hiredis.h:308](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L308) · [example.c:76](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/hiredis/examples/example.c#L76)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_3b8a2746a2ea4b2f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis: redisConnectUnixWithTimeout](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L308)

- [`db\redis\redisConnectWithTimeout`](../../docs/core_catalog/bindings/db.lm2#L17983)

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

  **Форма вызова [`redisConnectWithTimeout`](../../docs/core_catalog/bindings/db.lm2#L17983):**

  ```lm2
  db\redis\hiredis\redisConnectWithTimeout(input_ip input_port input_tv)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [hiredis.c:891](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-891)

  Источник: [hiredis.h:301](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L301) · [example.c:78](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/hiredis/examples/example.c#L78)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_13bae3d6d987b06a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis: redisConnectWithTimeout](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L301)

- [`db\redis\redisContextSetTcpUserTimeout`](../../docs/core_catalog/bindings/db.lm2#L18834)

  **Форма вызова [`redisContextSetTcpUserTimeout`](../../docs/core_catalog/bindings/db.lm2#L18834):**

  ```lm2
  db\redis\hiredis\redisContextSetTcpUserTimeout(input_c input_timeout)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [net.c:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fnet.c&lang=ru#line-265)

  Источник: [net.h:55](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/net.h#L55)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_b9af3248c2275f09).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisContextSetTimeout`](../../docs/core_catalog/bindings/db.lm2#L18667)

  **Форма вызова [`redisContextSetTimeout`](../../docs/core_catalog/bindings/db.lm2#L18667):**

  ```lm2
  db\redis\hiredis\redisContextSetTimeout(input_c input_tv)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [net.c:455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fnet.c&lang=ru#line-455)

  Источник: [net.h:45](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/net.h#L45)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_08d3713f7c867bd6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisLibevSetTimeout`](../../docs/core_catalog/bindings/db.lm2#L18185)

  **Форма вызова [`redisLibevSetTimeout`](../../docs/core_catalog/bindings/db.lm2#L18185):**

  ```lm2
  db\redis\hiredis\redisLibevSetTimeout(input_privdata input_tv)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [libev.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibev.h&lang=ru#line-136)

  Источник: [libev.h:136](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libev.h#L136)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_54cea881b9a358c0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisLibevTimeout`](../../docs/core_catalog/bindings/db.lm2#L18096)

  **Форма вызова [`redisLibevTimeout`](../../docs/core_catalog/bindings/db.lm2#L18096):**

  ```lm2
  db\redis\hiredis\redisLibevTimeout(input_timer input_revents)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [libev.h:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibev.h&lang=ru#line-127)

  Источник: [libev.h:127](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libev.h#L127)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_b3e309904b2c4613).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisLibeventSetTimeout`](../../docs/core_catalog/bindings/db.lm2#L18191)

  **Форма вызова [`redisLibeventSetTimeout`](../../docs/core_catalog/bindings/db.lm2#L18191):**

  ```lm2
  db\redis\hiredis\redisLibeventSetTimeout(input_privdata input_tv)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [libevent.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibevent.h&lang=ru#line-138)

  Источник: [libevent.h:138](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libevent.h#L138)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_11c24d239d2f500f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisLibhvSetTimeout`](../../docs/core_catalog/bindings/db.lm2#L18197)

  **Форма вызова [`redisLibhvSetTimeout`](../../docs/core_catalog/bindings/db.lm2#L18197):**

  ```lm2
  db\redis\hiredis\redisLibhvSetTimeout(input_privdata input_tv)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [libhv.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibhv.h&lang=ru#line-62)

  Источник: [libhv.h:62](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libhv.h#L62)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_078c112a5b96652b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisLibhvTimeout`](../../docs/core_catalog/bindings/db.lm2#L20112)

  **Форма вызова [`redisLibhvTimeout`](../../docs/core_catalog/bindings/db.lm2#L20112):**

  ```lm2
  db\redis\hiredis\redisLibhvTimeout(input_timer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [libhv.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibhv.h&lang=ru#line-57)

  Источник: [libhv.h:57](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libhv.h#L57)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_f74289522acbe4c3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisLibsdeventSetTimeout`](../../docs/core_catalog/bindings/db.lm2#L18219)

  **Форма вызова [`redisLibsdeventSetTimeout`](../../docs/core_catalog/bindings/db.lm2#L18219):**

  ```lm2
  db\redis\hiredis\redisLibsdeventSetTimeout(input_userdata input_tv)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [libsdevent.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibsdevent.h&lang=ru#line-136)

  Источник: [libsdevent.h:136](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libsdevent.h#L136)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_9ed609415ae2b81f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisLibsdeventTimeoutHandler`](../../docs/core_catalog/bindings/db.lm2#L18960)

  **Форма вызова [`redisLibsdeventTimeoutHandler`](../../docs/core_catalog/bindings/db.lm2#L18960):**

  ```lm2
  db\redis\hiredis\redisLibsdeventTimeoutHandler(input_s input_usec input_userdata)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [libsdevent.h:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibsdevent.h&lang=ru#line-31)

  Источник: [libsdevent.h:31](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libsdevent.h#L31)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_02bca6d5c05d6513).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisLibuvSetTimeout`](../../docs/core_catalog/bindings/db.lm2#L18203)

  **Форма вызова [`redisLibuvSetTimeout`](../../docs/core_catalog/bindings/db.lm2#L18203):**

  ```lm2
  db\redis\hiredis\redisLibuvSetTimeout(input_privdata input_tv)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [libuv.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibuv.h&lang=ru#line-114)

  Источник: [libuv.h:114](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libuv.h#L114)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_2525806e8b941f68).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisLibuvTimeout`](../../docs/core_catalog/bindings/db.lm2#L19046)

  **Форма вызова [`redisLibuvTimeout`](../../docs/core_catalog/bindings/db.lm2#L19046):**

  ```lm2
  db\redis\hiredis\redisLibuvTimeout(input_timer input_status)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [libuv.h:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibuv.h&lang=ru#line-105)

  Источник: [libuv.h:105](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libuv.h#L105)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_51f37cf36ff3fa1f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisModuleSetTimeout`](../../docs/core_catalog/bindings/db.lm2#L18209)

  **Форма вызова [`redisModuleSetTimeout`](../../docs/core_catalog/bindings/db.lm2#L18209):**

  ```lm2
  db\redis\hiredis\redisModuleSetTimeout(input_privdata input_tv)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [redismoduleapi.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fredismoduleapi.h&lang=ru#line-92)

  Источник: [redismoduleapi.h:92](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/redismoduleapi.h#L92)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_a9e5f631d07221ae).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisModuleTimeout`](../../docs/core_catalog/bindings/db.lm2#L18133)

  **Форма вызова [`redisModuleTimeout`](../../docs/core_catalog/bindings/db.lm2#L18133):**

  ```lm2
  db\redis\hiredis\redisModuleTimeout(input_ctx input_privdata)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [redismoduleapi.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fredismoduleapi.h&lang=ru#line-84)

  Источник: [redismoduleapi.h:84](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/redismoduleapi.h#L84)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_5e9bf1dc624607b2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisSetTcpUserTimeout`](../../docs/core_catalog/bindings/db.lm2#L18841)

  Установите опцию socket TCP_USER_TIMEOUT.

  **Форма вызова [`redisSetTcpUserTimeout`](../../docs/core_catalog/bindings/db.lm2#L18841):**

  ```lm2
  db\redis\hiredis\redisSetTcpUserTimeout(input_c input_timeout)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [hiredis.c:967](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-967)

  Источник: [hiredis.c:966](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.c#L966) · [hiredis.h:327](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L327)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_fab36c0cf739fdb4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis: redisSetTcpUserTimeout](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L327)

- [`db\redis\redisSetTimeout`](../../docs/core_catalog/bindings/db.lm2#L18674)

  Установите timeout чтения/записи для блокирующего socket.

  **Форма вызова [`redisSetTimeout`](../../docs/core_catalog/bindings/db.lm2#L18674):**

  ```lm2
  db\redis\hiredis\redisSetTimeout(input_c input_tv)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [hiredis.c:951](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-951)

  Источник: [hiredis.c:950](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.c#L950) · [hiredis.h:324](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L324)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_88032263b64c4a77).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis: redisSetTimeout](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L324)

### Создание и настройка соединения

| Аргументы | Назначение и использование |
| --- | --- |
| `c`, `redis_ssl_ctx` | Объект выбранного API: синхронный/асинхронный клиент, RESP-reader, клиент/сервер APR Redis или итератор. Он хранит состояние между вызовами. |
| `ip`, `port`, `source_addr`, `path`, `fd` | Адрес сервера, локальный адрес или путь Unix-сокета. fd/sockfd передают уже открытый сокет; addrlen задаёт размер структуры адреса. |
| `options` | Настройки соединения и ожидания. tv/timeout используют предусмотренную API структуру времени, interval_ms — миллисекунды, usec — микросекунды; маски событий выбирают чтение/запись. |

- [`db\redis\redisCheckConnectDone`](../../docs/core_catalog/bindings/db.lm2#L18749)

  **Форма вызова [`redisCheckConnectDone`](../../docs/core_catalog/bindings/db.lm2#L18749):**

  ```lm2
  db\redis\hiredis\redisCheckConnectDone(input_c input_completed)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [net.c:375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fnet.c&lang=ru#line-375)

  Источник: [net.h:52](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/net.h#L52)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_5f8b85a8c33b2c87).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisConnect`](../../docs/core_catalog/bindings/db.lm2#L17902)

  Подключитесь к instance Redis. В случае ошибки field error в возвращаемом context будет установлено в return value function ошибки. Если набор function ответа не указан, будет использоваться набор по умолчанию.

  **Форма вызова [`redisConnect`](../../docs/core_catalog/bindings/db.lm2#L17902):**

  ```lm2
  db\redis\hiredis\redisConnect(input_ip input_port)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [hiredis.c:885](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-885)

  Источник: [hiredis.c:882](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.c#L882) · [hiredis.h:300](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L300)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_0f369f836396b201).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis: redisConnect](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L300)

- [`db\redis\redisConnectBindNonBlock`](../../docs/core_catalog/bindings/db.lm2#L17942)

  **Форма вызова [`redisConnectBindNonBlock`](../../docs/core_catalog/bindings/db.lm2#L17942):**

  ```lm2
  db\redis\hiredis\redisConnectBindNonBlock(input_ip input_port input_source_addr)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [hiredis.c:905](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-905)

  Источник: [hiredis.h:303](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L303)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_8056b9b91dddc767).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis: redisConnectBindNonBlock](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L303)

- [`db\redis\redisConnectBindNonBlockWithReuse`](../../docs/core_catalog/bindings/db.lm2#L17949)

  **Форма вызова [`redisConnectBindNonBlockWithReuse`](../../docs/core_catalog/bindings/db.lm2#L17949):**

  ```lm2
  db\redis\hiredis\redisConnectBindNonBlockWithReuse(input_ip input_port input_source_addr)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [hiredis.c:914](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-914)

  Источник: [hiredis.h:305](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L305)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_99d77ffa2485b14b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis: redisConnectBindNonBlockWithReuse](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L305)

- [`db\redis\redisConnectFd`](../../docs/core_catalog/bindings/db.lm2#L19600)

  **Форма вызова [`redisConnectFd`](../../docs/core_catalog/bindings/db.lm2#L19600):**

  ```lm2
  db\redis\hiredis\redisConnectFd(input_fd)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [hiredis.c:943](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-943)

  Источник: [hiredis.h:310](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L310)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_94582831454d18d9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis: redisConnectFd](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L310)

- [`db\redis\redisConnectNonBlock`](../../docs/core_catalog/bindings/db.lm2#L17908)

  **Форма вызова [`redisConnectNonBlock`](../../docs/core_catalog/bindings/db.lm2#L17908):**

  ```lm2
  db\redis\hiredis\redisConnectNonBlock(input_ip input_port)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [hiredis.c:898](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-898)

  Источник: [hiredis.h:302](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L302)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_2df90ea392573b13).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis: redisConnectNonBlock](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L302)

- [`db\redis\redisConnectUnix`](../../docs/core_catalog/bindings/db.lm2#L17276)

  **Форма вызова [`redisConnectUnix`](../../docs/core_catalog/bindings/db.lm2#L17276):**

  ```lm2
  db\redis\hiredis\redisConnectUnix(input_path)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [hiredis.c:923](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-923)

  Источник: [hiredis.h:307](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L307)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_7eb0d7c9a7b51076).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis: redisConnectUnix](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L307)

- [`db\redis\redisConnectUnixNonBlock`](../../docs/core_catalog/bindings/db.lm2#L17281)

  **Форма вызова [`redisConnectUnixNonBlock`](../../docs/core_catalog/bindings/db.lm2#L17281):**

  ```lm2
  db\redis\hiredis\redisConnectUnixNonBlock(input_path)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [hiredis.c:936](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-936)

  Источник: [hiredis.h:309](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L309)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_9e08f133778f5b47).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis: redisConnectUnixNonBlock](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L309)

- [`db\redis\redisConnectWithOptions`](../../docs/core_catalog/bindings/db.lm2#L20063)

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

  **Форма вызова [`redisConnectWithOptions`](../../docs/core_catalog/bindings/db.lm2#L20063):**

  ```lm2
  db\redis\hiredis\redisConnectWithOptions(input_options)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [hiredis.c:815](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-815)

  Источник: [hiredis.h:299](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L299) · [example-push.c:130](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/hiredis/examples/example-push.c#L130)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_56cc03626d7bd5c0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis: redisConnectWithOptions](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L299)

- [`db\redis\redisInitiateSSL`](../../docs/core_catalog/bindings/db.lm2#L18822)

  Инициируйте согласование SSL/TLS  для предоставленного object OpenSSL SSL.

  **Форма вызова [`redisInitiateSSL`](../../docs/core_catalog/bindings/db.lm2#L18822):**

  ```lm2
  db\redis\hiredis\redisInitiateSSL(input_c input_ssl)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ssl.c:499](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fssl.c&lang=ru#line-499)

  Источник: [hiredis_ssl.h:171](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis_ssl.h#L171) · [hiredis_ssl.h:175](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis_ssl.h#L175)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_881242c51dc4465a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisInitiateSSLWithContext`](../../docs/core_catalog/bindings/db.lm2#L18787)

  Запустите SSL на существующем redisContext.

  **Форма вызова [`redisInitiateSSLWithContext`](../../docs/core_catalog/bindings/db.lm2#L18787):**

  ```lm2
  db\redis\hiredis\redisInitiateSSLWithContext(input_c input_redis_ssl_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ssl.c:508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fssl.c&lang=ru#line-508)

  Источник: [ssl.c:503](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/ssl.c#L503) · [hiredis_ssl.h:161](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis_ssl.h#L161)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_bbf6dab8cef20c5c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisReconnect`](../../docs/core_catalog/bindings/db.lm2#L20211)

  Восстановите данный context, используя сохраненную информацию.

  **Форма вызова [`redisReconnect`](../../docs/core_catalog/bindings/db.lm2#L20211):**

  ```lm2
  db\redis\hiredis\redisReconnect(input_c)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [hiredis.c:771](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-771)

  Источник: [hiredis.h:312](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L312) · [hiredis.h:321](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L321)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_44152a5735857fa5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis: redisReconnect](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L321)

### Транспорт и привязка к циклу событий

| Аргументы | Назначение и использование |
| --- | --- |
| `c`, `redis_ssl_ctx` | Объект выбранного API: синхронный/асинхронный клиент, RESP-reader, клиент/сервер APR Redis или итератор. Он хранит состояние между вызовами. |
| `addr`, `port`, `sockfd`, `addrlen`, `source_addr`, `path` | Адрес сервера, локальный адрес или путь Unix-сокета. fd/sockfd передают уже открытый сокет; addrlen задаёт размер структуры адреса. |
| `timeout`, `options` | Настройки соединения и ожидания. tv/timeout используют предусмотренную API структуру времени, interval_ms — миллисекунды, usec — микросекунды; маски событий выбирают чтение/запись. |
| `error`, `cacert_filename`, `capath`, `cert_filename`, `private_key_filename`, `server_name` | Файлы доверенных сертификатов, сертификат и ключ клиента, проверяемое имя сервера; error принимает диагностический код настройки TLS. |

- [`db\redis\redisContextConnectBindTcp`](../../docs/core_catalog/bindings/db.lm2#L18593)

  **Форма вызова [`redisContextConnectBindTcp`](../../docs/core_catalog/bindings/db.lm2#L18593):**

  ```lm2
  db\redis\hiredis\redisContextConnectBindTcp(input_c input_addr input_port input_timeout input_source_addr)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [net.c:701](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fnet.c&lang=ru#line-701)

  Источник: [net.h:47](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/net.h#L47)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_2d3ce92b3f6ff183).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisContextConnectTcp`](../../docs/core_catalog/bindings/db.lm2#L18575)

  **Форма вызова [`redisContextConnectTcp`](../../docs/core_catalog/bindings/db.lm2#L18575):**

  ```lm2
  db\redis\hiredis\redisContextConnectTcp(input_c input_addr input_port input_timeout)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [net.c:696](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fnet.c&lang=ru#line-696)

  Источник: [net.h:46](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/net.h#L46)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_755dc136337c847d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisContextConnectUnix`](../../docs/core_catalog/bindings/db.lm2#L18607)

  **Форма вызова [`redisContextConnectUnix`](../../docs/core_catalog/bindings/db.lm2#L18607):**

  ```lm2
  db\redis\hiredis\redisContextConnectUnix(input_c input_path input_timeout)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [net.c:707](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fnet.c&lang=ru#line-707)

  Источник: [net.h:50](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/net.h#L50)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_c80eaa03ef3b2bda).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisCreateSSLContext`](../../docs/core_catalog/bindings/db.lm2#L17772)

  Вспомогательная function для инициализации context OpenSSL, который можно использовать для инициации соединений SSL.

  **Форма вызова [`redisCreateSSLContext`](../../docs/core_catalog/bindings/db.lm2#L17772):**

  ```lm2
  db\redis\hiredis\redisCreateSSLContext(input_cacert_filename input_capath input_cert_filename input_private_key_filename input_server_name input_error)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ssl.c:251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fssl.c&lang=ru#line-251)

  Источник: [ssl.c:247](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/ssl.c#L247) · [hiredis_ssl.h:117](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis_ssl.h#L117)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_128bca8e69906960).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisCreateSSLContextWithOptions`](../../docs/core_catalog/bindings/db.lm2#L18881)

  Вспомогательная function для инициализации context OpenSSL, который можно использовать для инициации соединений SSL. Это более расширяемая версия redisCreateSSLContext().

  **Форма вызова [`redisCreateSSLContextWithOptions`](../../docs/core_catalog/bindings/db.lm2#L18881):**

  ```lm2
  db\redis\hiredis\redisCreateSSLContextWithOptions(input_options input_error)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ssl.c:312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fssl.c&lang=ru#line-312)

  Источник: [hiredis_ssl.h:144](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis_ssl.h#L144) · [hiredis_ssl.h:153](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis_ssl.h#L153)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_45a93c32c3d73347).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisFreeSSLContext`](../../docs/core_catalog/bindings/db.lm2#L20295)

  Освободите ранее созданный context OpenSSL.

  **Форма вызова [`redisFreeSSLContext`](../../docs/core_catalog/bindings/db.lm2#L20295):**

  ```lm2
  db\redis\hiredis\redisFreeSSLContext(input_redis_ssl_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ssl.c:228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fssl.c&lang=ru#line-228)

  Источник: [hiredis_ssl.h:156](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis_ssl.h#L156) · [hiredis_ssl.h:159](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis_ssl.h#L159)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_fbc98851836ec6dd).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisInitOpenSSL`](../../docs/core_catalog/bindings/db.lm2#L19479)

  Вспомогательная function для инициализации библиотеки OpenSSL.

  **Форма вызова [`redisInitOpenSSL`](../../docs/core_catalog/bindings/db.lm2#L19479):**

  ```lm2
  db\redis\hiredis\redisInitOpenSSL()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [ssl.c:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fssl.c&lang=ru#line-188)

  Источник: [hiredis_ssl.h:108](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis_ssl.h#L108) · [hiredis_ssl.h:115](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis_ssl.h#L115)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_5b6ff81e5e32a64c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisSSLContextGetError`](../../docs/core_catalog/bindings/db.lm2#L19681)

  Возвращает сообщение об ошибке, соответствующее указанному error code.

  **Форма вызова [`redisSSLContextGetError`](../../docs/core_catalog/bindings/db.lm2#L19681):**

  ```lm2
  db\redis\hiredis\redisSSLContextGetError(input_error)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ssl.c:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fssl.c&lang=ru#line-202)

  Источник: [ssl.c:198](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/ssl.c#L198) · [hiredis_ssl.h:102](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis_ssl.h#L102)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_568167b3f322b8d6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\win32_bind`](../../docs/core_catalog/bindings/db.lm2#L17730)

  **Форма вызова [`win32_bind`](../../docs/core_catalog/bindings/db.lm2#L17730):**

  ```lm2
  db\redis\hiredis\win32_bind(input_sockfd input_addr input_addrlen)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sockcompat.c:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsockcompat.c&lang=ru#line-171)

  Источник: [sockcompat.h:65](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sockcompat.h#L65)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_d8ac9ee770ed0bec).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\win32_connect`](../../docs/core_catalog/bindings/db.lm2#L17737)

  **Форма вызова [`win32_connect`](../../docs/core_catalog/bindings/db.lm2#L17737):**

  ```lm2
  db\redis\hiredis\win32_connect(input_sockfd input_addr input_addrlen)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sockcompat.c:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsockcompat.c&lang=ru#line-177)

  Источник: [sockcompat.h:66](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sockcompat.h#L66)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_0e6b308cc80313b5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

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

  **Форма вызова `redisAppendCommand`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация C:** [hiredis.c:1160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-1160)

  Источник: [hiredis.h:347](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L347)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_17e4234e0279bd7a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis: redisAppendCommand](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L347)

- [`db\redis\redisAppendCommandArgv`](../../docs/core_catalog/bindings/db.lm2#L18708)

  **Форма вызова [`redisAppendCommandArgv`](../../docs/core_catalog/bindings/db.lm2#L18708):**

  ```lm2
  db\redis\hiredis\redisAppendCommandArgv(input_c input_argc input_argv input_argvlen)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [hiredis.c:1170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-1170)

  Источник: [hiredis.h:348](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L348)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_61a4b4b1d14d8b7a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis: redisAppendCommandArgv](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L348)

- [`db\redis\redisAppendFormattedCommand`](../../docs/core_catalog/bindings/db.lm2#L18623)

  Запишите отформатированную команду в output buffer. Используйте эти function в режиме блокировки, чтобы получить конвейер команд.

  **Форма вызова [`redisAppendFormattedCommand`](../../docs/core_catalog/bindings/db.lm2#L18623):**

  ```lm2
  db\redis\hiredis\redisAppendFormattedCommand(input_c input_cmd input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [hiredis.c:1129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-1129)

  Источник: [hiredis.h:340](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L340) · [hiredis.h:342](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L342)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_22ad5640fbe781bb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis: redisAppendFormattedCommand](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L342)

- [`db\redis\redisAsyncCommand`](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_0b1ee0ce1c286c18)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: BSD-3-Clause. Пример не запускался (NOT_RUN). Условия запуска: Redis на 127.0.0.1:6379; значение для SET берётся из последнего argv.

  **Реализация C:** [async.c:985](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.c&lang=ru#line-985)

  Источник: [async.h:144](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L144) · [example-poll.c:55](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/hiredis/examples/example-poll.c#L55)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_0b1ee0ce1c286c18).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis: redisAsyncCommand](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L144)

- [`db\redis\redisAsyncCommandArgv`](../../docs/core_catalog/bindings/db.lm2#L18475)

  **Форма вызова [`redisAsyncCommandArgv`](../../docs/core_catalog/bindings/db.lm2#L18475):**

  ```lm2
  db\redis\hiredis\redisAsyncCommandArgv(input_ac input_fn input_privdata input_argc input_argv input_argvlen)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [async.c:994](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.c&lang=ru#line-994)

  Источник: [async.h:145](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L145)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_a431c12dac94a1fb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis: redisAsyncCommandArgv](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L145)

- [`db\redis\redisAsyncFormattedCommand`](../../docs/core_catalog/bindings/db.lm2#L18435)

  **Форма вызова [`redisAsyncFormattedCommand`](../../docs/core_catalog/bindings/db.lm2#L18435):**

  ```lm2
  db\redis\hiredis\redisAsyncFormattedCommand(input_ac input_fn input_privdata input_cmd input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [async.c:1006](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.c&lang=ru#line-1006)

  Источник: [async.h:146](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L146)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_ebf5fb4dd47db3ec).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis: redisAsyncFormattedCommand](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L146)

- [`db\redis\redisCommand`](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_180454d543fad9c2)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: BSD-3-Clause. Пример не запускался (NOT_RUN). Условия запуска: Redis по host/port либо через socket Unix; по умолчанию 127.0.0.1:6379.

  **Реализация C:** [hiredis.c:1217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-1217)

  Источник: [hiredis.h:356](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L356) · [example.c:91](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/hiredis/examples/example.c#L91)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_180454d543fad9c2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis: redisCommand](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L356)

- [`db\redis\redisCommandArgv`](../../docs/core_catalog/bindings/db.lm2#L18723)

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

  **Форма вызова [`redisCommandArgv`](../../docs/core_catalog/bindings/db.lm2#L18723):**

  ```lm2
  db\redis\hiredis\redisCommandArgv(input_c input_argc input_argv input_argvlen)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [hiredis.c:1225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-1225)

  Источник: [hiredis.h:357](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L357) · [example.c:36](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/hiredis/examples/example.c#L36)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_b917bba49abc7171).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis: redisCommandArgv](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L357)

- [`db\redis\redisFormatCommand`](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_2d3cb82f2fc80432)

  **Форма вызова `redisFormatCommand`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация C:** [hiredis.c:572](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-572)

  Источник: [hiredis.h:141](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L141)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_2d3cb82f2fc80432).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis: redisFormatCommand](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L141)

- [`db\redis\redisFormatCommandArgv`](../../docs/core_catalog/bindings/db.lm2#L18915)

  Отформатируйте команду в соответствии с протоколом Redis. Эта function принимает количество argument, array с argument и array с их длинами. Если для последнего установлено значение NULL, strlen будет использоваться для вычисления длин argument.

  **Форма вызова [`redisFormatCommandArgv`](../../docs/core_catalog/bindings/db.lm2#L18915):**

  ```lm2
  db\redis\hiredis\redisFormatCommandArgv(input_target input_argc input_argv input_argvlen)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [hiredis.c:649](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-649)

  Источник: [hiredis.c:644](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.c#L644) · [hiredis.h:142](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L142)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_b605fa0d5546549d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis: redisFormatCommandArgv](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L142)

- [`db\redis\redisFormatSdsCommandArgv`](../../docs/core_catalog/bindings/db.lm2#L18991)

  Отформатируйте команду по протоколу Redis, используя string sds и sdscatfmt для обработки argument. Эта function принимает количество argument, array с argument и array с их длинами. Если для последнего установлено значение NULL, strlen будет использоваться для вычисления длин argument.

  **Форма вызова [`redisFormatSdsCommandArgv`](../../docs/core_catalog/bindings/db.lm2#L18991):**

  ```lm2
  db\redis\hiredis\redisFormatSdsCommandArgv(input_target input_argc input_argv input_argvlen)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [hiredis.c:593](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-593)

  Источник: [hiredis.c:587](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.c#L587) · [hiredis.h:143](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L143)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_4a84191e1a0e863d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis: redisFormatSdsCommandArgv](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L143)

- [`db\redis\redisFreeCommand`](../../docs/core_catalog/bindings/db.lm2#L20043)

  **Форма вызова [`redisFreeCommand`](../../docs/core_catalog/bindings/db.lm2#L20043):**

  ```lm2
  db\redis\hiredis\redisFreeCommand(input_cmd)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [hiredis.c:687](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-687)

  Источник: [hiredis.h:144](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L144)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_2f2e9b9f58f0ccdd).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis: redisFreeCommand](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L144)

- [`db\redis\redisFreeSdsCommand`](../../docs/core_catalog/bindings/db.lm2#L20357)

  **Форма вызова [`redisFreeSdsCommand`](../../docs/core_catalog/bindings/db.lm2#L20357):**

  ```lm2
  db\redis\hiredis\redisFreeSdsCommand(input_cmd)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [hiredis.c:640](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-640)

  Источник: [hiredis.h:145](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L145)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_4b805eb7ae50ca2a).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis: redisFreeSdsCommand](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L145)

- [`db\redis\redisvAppendCommand`](../../docs/core_catalog/bindings/db.lm2#L18638)

  Запишите команду в output buffer. Используйте эти function в режиме блокировки, чтобы получить конвейер команд.

  **Форма вызова [`redisvAppendCommand`](../../docs/core_catalog/bindings/db.lm2#L18638):**

  ```lm2
  db\redis\hiredis\redisvAppendCommand(input_c input_format input_ap)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [hiredis.c:1138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-1138)

  Источник: [hiredis.h:344](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L344) · [hiredis.h:346](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L346)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_dbfbe2817adb86ab).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis: redisvAppendCommand](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L346)

- [`db\redis\redisvAsyncCommand`](../../docs/core_catalog/bindings/db.lm2#L18455)

  Командные function для асинхронного context. Запишите команду в output buffer и зарегистрируйте предоставленный callback.

  **Форма вызова [`redisvAsyncCommand`](../../docs/core_catalog/bindings/db.lm2#L18455):**

  ```lm2
  db\redis\hiredis\redisvAsyncCommand(input_ac input_fn input_privdata input_format input_ap)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [async.c:970](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.c&lang=ru#line-970)

  Источник: [async.h:141](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L141) · [async.h:143](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L143)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_22af62533c2900ae).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis: redisvAsyncCommand](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L143)

- [`db\redis\redisvCommand`](../../docs/core_catalog/bindings/db.lm2#L18655)

  Отправьте команду Redis. В context блокировки это идентично вызову redisAppendCommand, за которым следует redisGetReply. function вернет NULL, если при выполнении запроса произошла ошибка, в противном случае она вернет ответ. В неблокирующем context это идентично вызову redisAppendCommand и всегда возвращает NULL.

  **Форма вызова [`redisvCommand`](../../docs/core_catalog/bindings/db.lm2#L18655):**

  ```lm2
  db\redis\hiredis\redisvCommand(input_c input_format input_ap)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [hiredis.c:1211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-1211)

  Источник: [hiredis.h:350](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L350) · [hiredis.h:355](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L355)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_7574b3cb7b6069d2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis: redisvCommand](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L355)

- [`db\redis\redisvFormatCommand`](../../docs/core_catalog/bindings/db.lm2#L18896)

  function форматирования команды согласно протоколу.

  **Форма вызова [`redisvFormatCommand`](../../docs/core_catalog/bindings/db.lm2#L18896):**

  ```lm2
  db\redis\hiredis\redisvFormatCommand(input_target input_format input_ap)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [hiredis.c:323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-323)

  Источник: [hiredis.h:139](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L139) · [hiredis.h:140](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L140)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_1a0bf8e8a4c09416).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis: redisvFormatCommand](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L140)

<a id="example-capi_4a84191e1a0e863d"></a>
### Шаблон вызова: `db\redis\redisFormatSdsCommandArgv`

Сериализация команды PING из одного аргумента и проверка точного числа байтов RESP.

Для этого вызова вызывающий код подготавливает значения DATA, описанные ниже. Шаблон использует уже созданные нативные ресурсы и буферы; их время жизни охватывает вызов.

```lm2
Examples:
    usage:
        @db\redis\hiredis\sds: target
        int: argc
        const_char_ptr_ptr: argv
        const_size_t_ptr: argvlen
        return: longlong
        run:
            return: db\redis\redisFormatSdsCommandArgv(target argc argv argvlen)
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

[Пример LMX](../../docs/core_catalog/bindings/databases_hiredis.help.lm2#L65) · [Проверка LMX](../../docs/core_catalog/bindings/databases_hiredis.help.lm2#L87)

Статус исполнения проверок: `NOT_RUN`.

<a id="purpose-replies"></a>
## Ответы и разбор протокола

RESP-парсер принимает порции байтов и собирает дерево ответа. Численные помощники разбирают текстовые числа, а полученный ответ освобождают после чтения его полей.

### Чтение текстовых чисел

| Аргументы | Назначение и использование |
| --- | --- |
| `len`, `input`, `base`, `out`, `outcome`, `s`, `start`, `end` | Разбираемый диапазон текста, основание счисления и место результата. out/outcome возвращают значение и сведения о ходе преобразования; start/end задают границы диапазона. |

- [`db\redis\ffc_parse_double`](../../docs/core_catalog/bindings/db.lm2#L19397)

  **Форма вызова [`ffc_parse_double`](../../docs/core_catalog/bindings/db.lm2#L19397):**

  ```lm2
  db\redis\hiredis\ffc_parse_double(input_len input_input input_out)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [ffc.h:3265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=ru#line-3265)

  Источник: [ffc.h:211](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/ffc.h#L211)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_40b401407505a808).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\ffc_parse_double_simple`](../../docs/core_catalog/bindings/db.lm2#L19413)

  Упрощенный API; в случае ошибки результатом будет 0.0, а не неинициализированный. Если результат равен нулю, он не будет записан в

  **Форма вызова [`ffc_parse_double_simple`](../../docs/core_catalog/bindings/db.lm2#L19413):**

  ```lm2
  db\redis\hiredis\ffc_parse_double_simple(input_len input_input input_outcome)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [ffc.h:3269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=ru#line-3269)

  Источник: [ffc.h:206](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/ffc.h#L206) · [ffc.h:210](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/ffc.h#L210)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_1d9bc786dd3ccf3f).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\ffc_parse_float`](../../docs/core_catalog/bindings/db.lm2#L19442)

  **Форма вызова [`ffc_parse_float`](../../docs/core_catalog/bindings/db.lm2#L19442):**

  ```lm2
  db\redis\hiredis\ffc_parse_float(input_len input_s input_out)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [ffc.h:3288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=ru#line-3288)

  Источник: [ffc.h:262](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/ffc.h#L262)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_1f91e9b907ca0bc7).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\ffc_parse_float_simple`](../../docs/core_catalog/bindings/db.lm2#L19428)

  Упрощенный API; в случае ошибки результатом будет 0.0, а не неинициализированный. Если результат равен нулю, он не будет записан в

  **Форма вызова [`ffc_parse_float_simple`](../../docs/core_catalog/bindings/db.lm2#L19428):**

  ```lm2
  db\redis\hiredis\ffc_parse_float_simple(input_len input_s input_outcome)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [ffc.h:3292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=ru#line-3292)

  Источник: [ffc.h:257](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/ffc.h#L257) · [ffc.h:261](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/ffc.h#L261)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_51d67e7a15bf968f).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\ffc_parse_i32`](../../docs/core_catalog/bindings/db.lm2#L19335)

  **Форма вызова [`ffc_parse_i32`](../../docs/core_catalog/bindings/db.lm2#L19335):**

  ```lm2
  db\redis\hiredis\ffc_parse_i32(input_len input_input input_base input_out)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [ffc.h:3315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=ru#line-3315)

  Источник: [ffc.h:268](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/ffc.h#L268)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_c414a583cbf0fbd3).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\ffc_parse_i32_simple`](../../docs/core_catalog/bindings/db.lm2#L19272)

  **Форма вызова [`ffc_parse_i32_simple`](../../docs/core_catalog/bindings/db.lm2#L19272):**

  ```lm2
  db\redis\hiredis\ffc_parse_i32_simple(input_len input_input input_base input_outcome)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [ffc.h:3346](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=ru#line-3346)

  Источник: [ffc.h:277](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/ffc.h#L277)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_486ca6eb613bbb8b).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\ffc_parse_i64`](../../docs/core_catalog/bindings/db.lm2#L19351)

  **Форма вызова [`ffc_parse_i64`](../../docs/core_catalog/bindings/db.lm2#L19351):**

  ```lm2
  db\redis\hiredis\ffc_parse_i64(input_len input_input input_base input_out)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [ffc.h:3301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=ru#line-3301)

  Источник: [ffc.h:266](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/ffc.h#L266)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_44a0be4da138442c).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\ffc_parse_i64_simple`](../../docs/core_catalog/bindings/db.lm2#L19289)

  Упрощенный API; в случае ошибки результатом будет 0, а не неинициализированный. Если результат равен нулю, он не будет записан в

  **Форма вызова [`ffc_parse_i64_simple`](../../docs/core_catalog/bindings/db.lm2#L19289):**

  ```lm2
  db\redis\hiredis\ffc_parse_i64_simple(input_len input_input input_base input_outcome)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [ffc.h:3330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=ru#line-3330)

  Источник: [ffc.h:271](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/ffc.h#L271) · [ffc.h:275](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/ffc.h#L275)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_155d64650e0de4f0).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\ffc_parse_json_number`](../../docs/core_catalog/bindings/db.lm2#L17835)

  **Форма вызова [`ffc_parse_json_number`](../../docs/core_catalog/bindings/db.lm2#L17835):**

  ```lm2
  db\redis\hiredis\ffc_parse_json_number(input_start input_end input_out)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [ffc.h:3363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=ru#line-3363)

  Источник: [ffc.h:304](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/ffc.h#L304)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_2ad69eaf16e0f6e6).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\ffc_parse_options_default`](../../docs/core_catalog/bindings/db.lm2#L19470)

  раздел: разбор

  **Форма вызова [`ffc_parse_options_default`](../../docs/core_catalog/bindings/db.lm2#L19470):**

  ```lm2
  db\redis\hiredis\ffc_parse_options_default()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация в заголовке:** [ffc.h:1226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=ru#line-1226)

  Источник: [ffc.h:1224](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/ffc.h#L1224) · [ffc.h:185](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/ffc.h#L185)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_47c6178c8c2bca40).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\ffc_parse_u32`](../../docs/core_catalog/bindings/db.lm2#L19367)

  **Форма вызова [`ffc_parse_u32`](../../docs/core_catalog/bindings/db.lm2#L19367):**

  ```lm2
  db\redis\hiredis\ffc_parse_u32(input_len input_input input_base input_out)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [ffc.h:3322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=ru#line-3322)

  Источник: [ffc.h:269](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/ffc.h#L269)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_d416b928c9cdea1d).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\ffc_parse_u32_simple`](../../docs/core_catalog/bindings/db.lm2#L19304)

  **Форма вызова [`ffc_parse_u32_simple`](../../docs/core_catalog/bindings/db.lm2#L19304):**

  ```lm2
  db\redis\hiredis\ffc_parse_u32_simple(input_len input_input input_base input_outcome)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [ffc.h:3354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=ru#line-3354)

  Источник: [ffc.h:278](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/ffc.h#L278)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_184dd47bcb413711).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\ffc_parse_u64`](../../docs/core_catalog/bindings/db.lm2#L19383)

  **Форма вызова [`ffc_parse_u64`](../../docs/core_catalog/bindings/db.lm2#L19383):**

  ```lm2
  db\redis\hiredis\ffc_parse_u64(input_len input_input input_base input_out)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [ffc.h:3308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=ru#line-3308)

  Источник: [ffc.h:267](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/ffc.h#L267)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_014edf9043f2ce65).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\ffc_parse_u64_simple`](../../docs/core_catalog/bindings/db.lm2#L19319)

  **Форма вызова [`ffc_parse_u64_simple`](../../docs/core_catalog/bindings/db.lm2#L19319):**

  ```lm2
  db\redis\hiredis\ffc_parse_u64_simple(input_len input_input input_base input_outcome)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [ffc.h:3338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=ru#line-3338)

  Источник: [ffc.h:276](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/ffc.h#L276)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_88b5858c0731f8fc).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

### Потоковый разбор RESP

| Аргументы | Назначение и использование |
| --- | --- |
| `r` | Объект выбранного API: синхронный/асинхронный клиент, RESP-reader, клиент/сервер APR Redis или итератор. Он хранит состояние между вызовами. |
| `buf`, `len`, `reply`, `fn` | Порция входных байтов с длиной; reply принимает сформированный ответ. fn задаёт фабрику объектов ответа, bufcap ограничивает доступный буфер. |

- [`db\redis\redisReaderCreate`](../../docs/core_catalog/bindings/db.lm2#L19493)

  **Форма вызова [`redisReaderCreate`](../../docs/core_catalog/bindings/db.lm2#L19493):**

  ```lm2
  db\redis\hiredis\redisReaderCreate()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [hiredis.c:707](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-707)

  Источник: [hiredis.h:134](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L134)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_24f2ad1183e3ec27).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis: redisReaderCreate](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L134)

- [`db\redis\redisReaderCreateWithFunctions`](../../docs/core_catalog/bindings/db.lm2#L20285)

  Публичный API для анализатора протокола.

  **Форма вызова [`redisReaderCreateWithFunctions`](../../docs/core_catalog/bindings/db.lm2#L20285):**

  ```lm2
  db\redis\hiredis\redisReaderCreateWithFunctions(input_fn)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [read.c:736](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fread.c&lang=ru#line-736)

  Источник: [read.h:120](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/read.h#L120) · [read.h:121](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/read.h#L121)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_b43120338b695dd9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisReaderFeed`](../../docs/core_catalog/bindings/db.lm2#L18855)

  **Форма вызова [`redisReaderFeed`](../../docs/core_catalog/bindings/db.lm2#L18855):**

  ```lm2
  db\redis\hiredis\redisReaderFeed(input_r input_buf input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [read.c:789](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fread.c&lang=ru#line-789)

  Источник: [read.h:123](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/read.h#L123)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_c5165d3c00919540).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisReaderFree`](../../docs/core_catalog/bindings/db.lm2#L20274)

  **Форма вызова [`redisReaderFree`](../../docs/core_catalog/bindings/db.lm2#L20274):**

  ```lm2
  db\redis\hiredis\redisReaderFree(input_r)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [read.c:769](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fread.c&lang=ru#line-769)

  Источник: [read.h:122](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/read.h#L122)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_4d82c0eef00b0154).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisReaderGetReply`](../../docs/core_catalog/bindings/db.lm2#L18867)

  **Форма вызова [`redisReaderGetReply`](../../docs/core_catalog/bindings/db.lm2#L18867):**

  ```lm2
  db\redis\hiredis\redisReaderGetReply(input_r input_reply)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [read.c:820](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fread.c&lang=ru#line-820)

  Источник: [read.h:124](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/read.h#L124)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_79e1f0601dcfe170).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

### Ответы и передача входных байтов

| Аргументы | Назначение и использование |
| --- | --- |
| `c`, `ac` | Объект выбранного API: синхронный/асинхронный клиент, RESP-reader, клиент/сервер APR Redis или итератор. Он хранит состояние между вызовами. |
| `privdata`, `data`, `userdata`, `arg`, `watcher`, `el` | Callback, его пользовательские данные и цикл событий. Асинхронный клиент вызывает обработчик после события или получения ответа. |
| `reply`, `buf`, `bufcap` | Порция входных байтов с длиной; reply принимает сформированный ответ. fn задаёт фабрику объектов ответа, bufcap ограничивает доступный буфер. |

- [`db\redis\freeReplyObject`](../../docs/core_catalog/bindings/db.lm2#L19968)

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

  **Форма вызова [`freeReplyObject`](../../docs/core_catalog/bindings/db.lm2#L19968):**

  ```lm2
  db\redis\hiredis\freeReplyObject(input_reply)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [hiredis.c:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-91)

  Источник: [hiredis.c:90](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.c#L90) · [hiredis.h:136](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L136)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_622ed1acc07f52ac).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis: freeReplyObject](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L137)

- [`db\redis\redisAeAddRead`](../../docs/core_catalog/bindings/db.lm2#L19741)

  **Форма вызова [`redisAeAddRead`](../../docs/core_catalog/bindings/db.lm2#L19741):**

  ```lm2
  db\redis\hiredis\redisAeAddRead(input_privdata)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [ae.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fae.h&lang=ru#line-59)

  Источник: [ae.h:59](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/ae.h#L59)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_7662d148aeb4ac9f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisAeDelRead`](../../docs/core_catalog/bindings/db.lm2#L19756)

  **Форма вызова [`redisAeDelRead`](../../docs/core_catalog/bindings/db.lm2#L19756):**

  ```lm2
  db\redis\hiredis\redisAeDelRead(input_privdata)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [ae.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fae.h&lang=ru#line-68)

  Источник: [ae.h:68](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/ae.h#L68)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_ab61925b09a6219d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisAeReadEvent`](../../docs/core_catalog/bindings/db.lm2#L18234)

  **Форма вызова [`redisAeReadEvent`](../../docs/core_catalog/bindings/db.lm2#L18234):**

  ```lm2
  db\redis\hiredis\redisAeReadEvent(input_el input_fd input_privdata input_mask)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [ae.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fae.h&lang=ru#line-45)

  Источник: [ae.h:45](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/ae.h#L45)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_7475fa512fa446ec).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisAsyncHandleRead`](../../docs/core_catalog/bindings/db.lm2#L20162)

  Обрабатывать события чтения/записи.

  **Форма вызова [`redisAsyncHandleRead`](../../docs/core_catalog/bindings/db.lm2#L20162):**

  ```lm2
  db\redis\hiredis\redisAsyncHandleRead(input_ac)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [async.c:724](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.c&lang=ru#line-724)

  Источник: [async.c:721](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.c#L721) · [async.h:134](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L134)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_3ec6cf1138b5bda5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Асинхронный ввод-вывод](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D0%B8%D0%BD%D1%85%D1%80%D0%BE%D0%BD%D0%BD%D1%8B%D0%B9_%D0%B2%D0%B2%D0%BE%D0%B4-%D0%B2%D1%8B%D0%B2%D0%BE%D0%B4) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis: redisAsyncHandleRead](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L135)

- [`db\redis\redisAsyncRead`](../../docs/core_catalog/bindings/db.lm2#L20177)

  **Форма вызова [`redisAsyncRead`](../../docs/core_catalog/bindings/db.lm2#L20177):**

  ```lm2
  db\redis\hiredis\redisAsyncRead(input_ac)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [async.c:709](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.c&lang=ru#line-709)

  Источник: [async.h:138](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L138)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_e069a9fa84543ce1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Асинхронный ввод-вывод](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D0%B8%D0%BD%D1%85%D1%80%D0%BE%D0%BD%D0%BD%D1%8B%D0%B9_%D0%B2%D0%B2%D0%BE%D0%B4-%D0%B2%D1%8B%D0%B2%D0%BE%D0%B4) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis: redisAsyncRead](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L138)

- [`db\redis\redisBufferRead`](../../docs/core_catalog/bindings/db.lm2#L20194)

  Используйте эту function для обработки события чтения дескриптора. Он попытается прочитать несколько byte из socket и передать их анализатору ответа.

  **Форма вызова [`redisBufferRead`](../../docs/core_catalog/bindings/db.lm2#L20194):**

  ```lm2
  db\redis\hiredis\redisBufferRead(input_c)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [hiredis.c:983](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-983)

  Источник: [hiredis.c:978](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.c#L978) · [hiredis.h:330](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L330)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_0105c75108213bcd).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis: redisBufferRead](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L330)

- [`db\redis\redisGetReply`](../../docs/core_catalog/bindings/db.lm2#L18802)

  В context блокировки эта function сначала проверяет, есть ли неиспользованные ответы для возврата, и возвращает один, если да. В противном случае он сбрасывает output buffer в socket и читает до тех пор, пока не получит ответ. В неблокирующем context он будет возвращать неиспользованные ответы до тех пор, пока их больше не останется.

  **Форма вызова [`redisGetReply`](../../docs/core_catalog/bindings/db.lm2#L18802):**

  ```lm2
  db\redis\hiredis\redisGetReply(input_c input_reply)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [hiredis.c:1073](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-1073)

  Источник: [hiredis.h:333](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L333) · [hiredis.h:337](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L337)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_f7ac7d2f306ce3e6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis: redisGetReply](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L337)

- [`db\redis\redisGetReplyFromReader`](../../docs/core_catalog/bindings/db.lm2#L18809)

  Получите ответ от нашего читателя или укажите ошибку в context.

  **Форма вызова [`redisGetReplyFromReader`](../../docs/core_catalog/bindings/db.lm2#L18809):**

  ```lm2
  db\redis\hiredis\redisGetReplyFromReader(input_c input_reply)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [hiredis.c:1052](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-1052)

  Источник: [hiredis.c:1051](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.c#L1051) · [hiredis.h:338](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L338)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_fa0c23fefdb1d5e7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis: redisGetReplyFromReader](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L338)

- [`db\redis\redisIvykisAddRead`](../../docs/core_catalog/bindings/db.lm2#L19766)

  **Форма вызова [`redisIvykisAddRead`](../../docs/core_catalog/bindings/db.lm2#L19766):**

  ```lm2
  db\redis\hiredis\redisIvykisAddRead(input_privdata)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [ivykis.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fivykis.h&lang=ru#line-22)

  Источник: [ivykis.h:22](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/ivykis.h#L22)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_6d2b8c8fc8f22c10).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisIvykisDelRead`](../../docs/core_catalog/bindings/db.lm2#L19781)

  **Форма вызова [`redisIvykisDelRead`](../../docs/core_catalog/bindings/db.lm2#L19781):**

  ```lm2
  db\redis\hiredis\redisIvykisDelRead(input_privdata)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [ivykis.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fivykis.h&lang=ru#line-27)

  Источник: [ivykis.h:27](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/ivykis.h#L27)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_f15ba7c54ba3f3dd).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisIvykisReadEvent`](../../docs/core_catalog/bindings/db.lm2#L19700)

  **Форма вызова [`redisIvykisReadEvent`](../../docs/core_catalog/bindings/db.lm2#L19700):**

  ```lm2
  db\redis\hiredis\redisIvykisReadEvent(input_arg)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [ivykis.h:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fivykis.h&lang=ru#line-12)

  Источник: [ivykis.h:12](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/ivykis.h#L12)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_dc3a8b21b9b1293c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisLibevAddRead`](../../docs/core_catalog/bindings/db.lm2#L19791)

  **Форма вызова [`redisLibevAddRead`](../../docs/core_catalog/bindings/db.lm2#L19791):**

  ```lm2
  db\redis\hiredis\redisLibevAddRead(input_privdata)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [libev.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibev.h&lang=ru#line-67)

  Источник: [libev.h:67](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libev.h#L67)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_02a4049c28ffb981).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisLibevDelRead`](../../docs/core_catalog/bindings/db.lm2#L19806)

  **Форма вызова [`redisLibevDelRead`](../../docs/core_catalog/bindings/db.lm2#L19806):**

  ```lm2
  db\redis\hiredis\redisLibevDelRead(input_privdata)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [libev.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibev.h&lang=ru#line-78)

  Источник: [libev.h:78](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libev.h#L78)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_fc3a4bc04700f739).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisLibevReadEvent`](../../docs/core_catalog/bindings/db.lm2#L18079)

  **Форма вызова [`redisLibevReadEvent`](../../docs/core_catalog/bindings/db.lm2#L18079):**

  ```lm2
  db\redis\hiredis\redisLibevReadEvent(input_watcher input_revents)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [libev.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibev.h&lang=ru#line-47)

  Источник: [libev.h:47](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libev.h#L47)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_8556d3d5c1bc4691).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisLibeventAddRead`](../../docs/core_catalog/bindings/db.lm2#L19821)

  **Форма вызова [`redisLibeventAddRead`](../../docs/core_catalog/bindings/db.lm2#L19821):**

  ```lm2
  db\redis\hiredis\redisLibeventAddRead(input_privdata)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [libevent.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibevent.h&lang=ru#line-106)

  Источник: [libevent.h:106](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libevent.h#L106)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_5c09ff19cea7bfc0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisLibeventDelRead`](../../docs/core_catalog/bindings/db.lm2#L19836)

  **Форма вызова [`redisLibeventDelRead`](../../docs/core_catalog/bindings/db.lm2#L19836):**

  ```lm2
  db\redis\hiredis\redisLibeventDelRead(input_privdata)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [libevent.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibevent.h&lang=ru#line-110)

  Источник: [libevent.h:110](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libevent.h#L110)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_bfd091d35727bf0c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisLibhvAddRead`](../../docs/core_catalog/bindings/db.lm2#L19846)

  **Форма вызова [`redisLibhvAddRead`](../../docs/core_catalog/bindings/db.lm2#L19846):**

  ```lm2
  db\redis\hiredis\redisLibhvAddRead(input_privdata)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [libhv.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibhv.h&lang=ru#line-25)

  Источник: [libhv.h:25](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libhv.h#L25)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_0fa11ede812434e4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisLibhvDelRead`](../../docs/core_catalog/bindings/db.lm2#L19861)

  **Форма вызова [`redisLibhvDelRead`](../../docs/core_catalog/bindings/db.lm2#L19861):**

  ```lm2
  db\redis\hiredis\redisLibhvDelRead(input_privdata)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [libhv.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibhv.h&lang=ru#line-30)

  Источник: [libhv.h:30](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libhv.h#L30)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_7422f34038b6941d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisLibsdeventAddRead`](../../docs/core_catalog/bindings/db.lm2#L19976)

  **Форма вызова [`redisLibsdeventAddRead`](../../docs/core_catalog/bindings/db.lm2#L19976):**

  ```lm2
  db\redis\hiredis\redisLibsdeventAddRead(input_userdata)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [libsdevent.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibsdevent.h&lang=ru#line-66)

  Источник: [libsdevent.h:66](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libsdevent.h#L66)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_39983d8dd78b434c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisLibsdeventDelRead`](../../docs/core_catalog/bindings/db.lm2#L19991)

  **Форма вызова [`redisLibsdeventDelRead`](../../docs/core_catalog/bindings/db.lm2#L19991):**

  ```lm2
  db\redis\hiredis\redisLibsdeventDelRead(input_userdata)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [libsdevent.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibsdevent.h&lang=ru#line-82)

  Источник: [libsdevent.h:82](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libsdevent.h#L82)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_fc13878078c43c12).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisLibuvAddRead`](../../docs/core_catalog/bindings/db.lm2#L19871)

  **Форма вызова [`redisLibuvAddRead`](../../docs/core_catalog/bindings/db.lm2#L19871):**

  ```lm2
  db\redis\hiredis\redisLibuvAddRead(input_privdata)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [libuv.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibuv.h&lang=ru#line-30)

  Источник: [libuv.h:30](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libuv.h#L30)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_11147d9c163b7a08).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisLibuvDelRead`](../../docs/core_catalog/bindings/db.lm2#L19886)

  **Форма вызова [`redisLibuvDelRead`](../../docs/core_catalog/bindings/db.lm2#L19886):**

  ```lm2
  db\redis\hiredis\redisLibuvDelRead(input_privdata)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [libuv.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibuv.h&lang=ru#line-43)

  Источник: [libuv.h:43](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libuv.h#L43)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_19d5e8b55e0611ec).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisMacOSAddRead`](../../docs/core_catalog/bindings/db.lm2#L19896)

  **Форма вызова [`redisMacOSAddRead`](../../docs/core_catalog/bindings/db.lm2#L19896):**

  ```lm2
  db\redis\hiredis\redisMacOSAddRead(input_privdata)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [macosx.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fmacosx.h&lang=ru#line-63)

  Источник: [macosx.h:63](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/macosx.h#L63)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_93e33681b3af9750).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisMacOSDelRead`](../../docs/core_catalog/bindings/db.lm2#L19911)

  **Форма вызова [`redisMacOSDelRead`](../../docs/core_catalog/bindings/db.lm2#L19911):**

  ```lm2
  db\redis\hiredis\redisMacOSDelRead(input_privdata)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [macosx.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fmacosx.h&lang=ru#line-68)

  Источник: [macosx.h:68](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/macosx.h#L68)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_c0622d992e302e6d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisModuleAddRead`](../../docs/core_catalog/bindings/db.lm2#L19921)

  **Форма вызова [`redisModuleAddRead`](../../docs/core_catalog/bindings/db.lm2#L19921):**

  ```lm2
  db\redis\hiredis\redisModuleAddRead(input_privdata)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [redismoduleapi.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fredismoduleapi.h&lang=ru#line-36)

  Источник: [redismoduleapi.h:36](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/redismoduleapi.h#L36)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_1ad03d3962b1d439).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisModuleDelRead`](../../docs/core_catalog/bindings/db.lm2#L19936)

  **Форма вызова [`redisModuleDelRead`](../../docs/core_catalog/bindings/db.lm2#L19936):**

  ```lm2
  db\redis\hiredis\redisModuleDelRead(input_privdata)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [redismoduleapi.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fredismoduleapi.h&lang=ru#line-44)

  Источник: [redismoduleapi.h:44](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/redismoduleapi.h#L44)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_058c456774b376fc).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisModuleReadEvent`](../../docs/core_catalog/bindings/db.lm2#L18061)

  **Форма вызова [`redisModuleReadEvent`](../../docs/core_catalog/bindings/db.lm2#L18061):**

  ```lm2
  db\redis\hiredis\redisModuleReadEvent(input_fd input_privdata input_mask)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [redismoduleapi.h:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fredismoduleapi.h&lang=ru#line-20)

  Источник: [redismoduleapi.h:20](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/redismoduleapi.h#L20)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_6a2392adc836261a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisNetRead`](../../docs/core_catalog/bindings/db.lm2#L18737)

  **Форма вызова [`redisNetRead`](../../docs/core_catalog/bindings/db.lm2#L18737):**

  ```lm2
  db\redis\hiredis\redisNetRead(input_c input_buf input_bufcap)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [net.c:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fnet.c&lang=ru#line-83)

  Источник: [net.h:41](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/net.h#L41)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_596f8725306fd670).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisPollAddRead`](../../docs/core_catalog/bindings/db.lm2#L19713)

  **Форма вызова [`redisPollAddRead`](../../docs/core_catalog/bindings/db.lm2#L19713):**

  ```lm2
  db\redis\hiredis\redisPollAddRead(input_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [poll.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fpoll.h&lang=ru#line-129)

  Источник: [poll.h:129](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/poll.h#L129)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_43dd209abb78b890).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisPollDelRead`](../../docs/core_catalog/bindings/db.lm2#L19728)

  **Форма вызова [`redisPollDelRead`](../../docs/core_catalog/bindings/db.lm2#L19728):**

  ```lm2
  db\redis\hiredis\redisPollDelRead(input_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [poll.h:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fpoll.h&lang=ru#line-134)

  Источник: [poll.h:134](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/poll.h#L134)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_9a7aa526e2cc8594).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redis_source_add_read`](../../docs/core_catalog/bindings/db.lm2#L17525)

  **Форма вызова [`redis_source_add_read`](../../docs/core_catalog/bindings/db.lm2#L17525):**

  ```lm2
  db\redis\hiredis\redis_source_add_read(input_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [glib.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fglib.h&lang=ru#line-17)

  Источник: [glib.h:17](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/glib.h#L17)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_e21ced71d3f77542).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redis_source_del_read`](../../docs/core_catalog/bindings/db.lm2#L17540)

  **Форма вызова [`redis_source_del_read`](../../docs/core_catalog/bindings/db.lm2#L17540):**

  ```lm2
  db\redis\hiredis\redis_source_del_read(input_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [glib.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fglib.h&lang=ru#line-26)

  Источник: [glib.h:26](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/glib.h#L26)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_41b5d1a93d1a3243).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

<a id="purpose-async"></a>
## Асинхронные события и callback

Адаптер цикла событий регистрирует чтение, запись и таймеры для асинхронного контекста. Обработчики вызываются циклом событий, а освобождение контекста должно учитывать зарегистрированные события.

| Аргументы | Назначение и использование |
| --- | --- |
| `ac`, `c` | Объект выбранного API: синхронный/асинхронный клиент, RESP-reader, клиент/сервер APR Redis или итератор. Он хранит состояние между вызовами. |
| `timeout`, `tv`, `events`, `revents` | Настройки соединения и ожидания. tv/timeout используют предусмотренную API структуру времени, interval_ms — миллисекунды, usec — микросекунды; маски событий выбирают чтение/запись. |
| `privdata`, `data`, `userdata`, `fn`, `arg`, `watcher`, `el`, `base` | Callback, его пользовательские данные и цикл событий. Асинхронный клиент вызывает обработчик после события или получения ответа. |

- [`db\redis\on_handle_close`](../../docs/core_catalog/bindings/db.lm2#L20323)

  **Форма вызова [`on_handle_close`](../../docs/core_catalog/bindings/db.lm2#L20323):**

  ```lm2
  db\redis\hiredis\on_handle_close(input_handle)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [libuv.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibuv.h&lang=ru#line-91)

  Источник: [libuv.h:91](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libuv.h#L91)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_7fd1700a46455e14).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisAeWriteEvent`](../../docs/core_catalog/bindings/db.lm2#L18242)

  **Форма вызова [`redisAeWriteEvent`](../../docs/core_catalog/bindings/db.lm2#L18242):**

  ```lm2
  db\redis\hiredis\redisAeWriteEvent(input_el input_fd input_privdata input_mask)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [ae.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fae.h&lang=ru#line-52)

  Источник: [ae.h:52](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/ae.h#L52)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_5638c67dfc8c135e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisAsyncFree`](../../docs/core_catalog/bindings/db.lm2#L20156)

  Освободите асинхронный context. Когда эта function вызывается из callback, управление необходимо вернуть в redisProcessCallbacks() перед фактическим освобождением. Для этого в context устанавливается flag, который подхватывается function redisProcessCallbacks(). В противном случае context немедленно освобождается.

  **Форма вызова [`redisAsyncFree`](../../docs/core_catalog/bindings/db.lm2#L20156):**

  ```lm2
  db\redis\hiredis\redisAsyncFree(input_ac)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [async.c:415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.c&lang=ru#line-415)

  Источник: [async.c:411](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.c#L411) · [async.h:132](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L132)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_90ab66d82a8938c0).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Асинхронный ввод-вывод](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D0%B8%D0%BD%D1%85%D1%80%D0%BE%D0%BD%D0%BD%D1%8B%D0%B9_%D0%B2%D0%B2%D0%BE%D0%B4-%D0%B2%D1%8B%D0%B2%D0%BE%D0%B4) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis: redisAsyncFree](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L132)

- [`db\redis\redisAsyncHandleWrite`](../../docs/core_catalog/bindings/db.lm2#L20172)

  **Форма вызова [`redisAsyncHandleWrite`](../../docs/core_catalog/bindings/db.lm2#L20172):**

  ```lm2
  db\redis\hiredis\redisAsyncHandleWrite(input_ac)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [async.c:759](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.c&lang=ru#line-759)

  Источник: [async.h:136](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L136)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_d0b3b4254736f724).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Асинхронный ввод-вывод](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D0%B8%D0%BD%D1%85%D1%80%D0%BE%D0%BD%D0%BD%D1%8B%D0%B9_%D0%B2%D0%B2%D0%BE%D0%B4-%D0%B2%D1%8B%D0%B2%D0%BE%D0%B4) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis: redisAsyncHandleWrite](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L136)

- [`db\redis\redisAsyncSetPushCallback`](../../docs/core_catalog/bindings/db.lm2#L18417)

  **Форма вызова [`redisAsyncSetPushCallback`](../../docs/core_catalog/bindings/db.lm2#L18417):**

  ```lm2
  db\redis\hiredis\redisAsyncSetPushCallback(input_ac input_fn)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [async.c:1011](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.c&lang=ru#line-1011)

  Источник: [async.h:129](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L129)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_a64d0373cb5c13d2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Асинхронный ввод-вывод](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D0%B8%D0%BD%D1%85%D1%80%D0%BE%D0%BD%D0%BD%D1%8B%D0%B9_%D0%B2%D0%B2%D0%BE%D0%B4-%D0%B2%D1%8B%D0%B2%D0%BE%D0%B4) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis: redisAsyncSetPushCallback](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L129)

- [`db\redis\redisAsyncWrite`](../../docs/core_catalog/bindings/db.lm2#L20182)

  **Форма вызова [`redisAsyncWrite`](../../docs/core_catalog/bindings/db.lm2#L20182):**

  ```lm2
  db\redis\hiredis\redisAsyncWrite(input_ac)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [async.c:741](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.c&lang=ru#line-741)

  Источник: [async.h:139](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L139)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_a69c5aa3d3c638dc).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Асинхронный ввод-вывод](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D0%B8%D0%BD%D1%85%D1%80%D0%BE%D0%BD%D0%BD%D1%8B%D0%B9_%D0%B2%D0%B2%D0%BE%D0%B4-%D0%B2%D1%8B%D0%B2%D0%BE%D0%B4) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis: redisAsyncWrite](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L139)

- [`db\redis\redisIvykisWriteEvent`](../../docs/core_catalog/bindings/db.lm2#L19705)

  **Форма вызова [`redisIvykisWriteEvent`](../../docs/core_catalog/bindings/db.lm2#L19705):**

  ```lm2
  db\redis\hiredis\redisIvykisWriteEvent(input_arg)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [ivykis.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fivykis.h&lang=ru#line-17)

  Источник: [ivykis.h:17](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/ivykis.h#L17)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_930d0977ca12c002).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisLibevWriteEvent`](../../docs/core_catalog/bindings/db.lm2#L18085)

  **Форма вызова [`redisLibevWriteEvent`](../../docs/core_catalog/bindings/db.lm2#L18085):**

  ```lm2
  db\redis\hiredis\redisLibevWriteEvent(input_watcher input_revents)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [libev.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibev.h&lang=ru#line-57)

  Источник: [libev.h:57](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libev.h#L57)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_cd6cf4616ddb9db4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisLibeventAddWrite`](../../docs/core_catalog/bindings/db.lm2#L19826)

  **Форма вызова [`redisLibeventAddWrite`](../../docs/core_catalog/bindings/db.lm2#L19826):**

  ```lm2
  db\redis\hiredis\redisLibeventAddWrite(input_privdata)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [libevent.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibevent.h&lang=ru#line-114)

  Источник: [libevent.h:114](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libevent.h#L114)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_af62d21f7f06c418).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisLibeventAttach`](../../docs/core_catalog/bindings/db.lm2#L18523)

  **Форма вызова [`redisLibeventAttach`](../../docs/core_catalog/bindings/db.lm2#L18523):**

  ```lm2
  db\redis\hiredis\redisLibeventAttach(input_ac input_base)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [libevent.h:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibevent.h&lang=ru#line-146)

  Источник: [libevent.h:146](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libevent.h#L146)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_c6e4e6e5477893e9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisLibeventCleanup`](../../docs/core_catalog/bindings/db.lm2#L19831)

  **Форма вызова [`redisLibeventCleanup`](../../docs/core_catalog/bindings/db.lm2#L19831):**

  ```lm2
  db\redis\hiredis\redisLibeventCleanup(input_privdata)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [libevent.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibevent.h&lang=ru#line-122)

  Источник: [libevent.h:122](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libevent.h#L122)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_c42ca7051f0207bf).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisLibeventDelWrite`](../../docs/core_catalog/bindings/db.lm2#L19841)

  **Форма вызова [`redisLibeventDelWrite`](../../docs/core_catalog/bindings/db.lm2#L19841):**

  ```lm2
  db\redis\hiredis\redisLibeventDelWrite(input_privdata)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [libevent.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibevent.h&lang=ru#line-118)

  Источник: [libevent.h:118](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libevent.h#L118)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_acc6f5d049aaac6a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisLibeventDestroy`](../../docs/core_catalog/bindings/db.lm2#L20256)

  **Форма вызова [`redisLibeventDestroy`](../../docs/core_catalog/bindings/db.lm2#L20256):**

  ```lm2
  db\redis\hiredis\redisLibeventDestroy(input_e)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [libevent.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibevent.h&lang=ru#line-49)

  Источник: [libevent.h:49](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libevent.h#L49)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_7ee98ea449cf96e8).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisLibeventHandler`](../../docs/core_catalog/bindings/db.lm2#L18036)

  **Форма вызова [`redisLibeventHandler`](../../docs/core_catalog/bindings/db.lm2#L18036):**

  ```lm2
  db\redis\hiredis\redisLibeventHandler(input_fd input_event input_arg)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [libevent.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibevent.h&lang=ru#line-53)

  Источник: [libevent.h:53](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libevent.h#L53)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_6831c51d87ce20ec).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisLibeventUpdate`](../../docs/core_catalog/bindings/db.lm2#L18146)

  **Форма вызова [`redisLibeventUpdate`](../../docs/core_catalog/bindings/db.lm2#L18146):**

  ```lm2
  db\redis\hiredis\redisLibeventUpdate(input_privdata input_flag input_isRemove)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [libevent.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibevent.h&lang=ru#line-82)

  Источник: [libevent.h:82](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libevent.h#L82)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_f5c3504e33072eee).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisLibhvHandleEvents`](../../docs/core_catalog/bindings/db.lm2#L20092)

  **Форма вызова [`redisLibhvHandleEvents`](../../docs/core_catalog/bindings/db.lm2#L20092):**

  ```lm2
  db\redis\hiredis\redisLibhvHandleEvents(input_io)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [libhv.h:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibhv.h&lang=ru#line-13)

  Источник: [libhv.h:13](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libhv.h#L13)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_a68bcc66ed08af3e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisLibsdeventAddWrite`](../../docs/core_catalog/bindings/db.lm2#L19981)

  **Форма вызова [`redisLibsdeventAddWrite`](../../docs/core_catalog/bindings/db.lm2#L19981):**

  ```lm2
  db\redis\hiredis\redisLibsdeventAddWrite(input_userdata)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [libsdevent.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibsdevent.h&lang=ru#line-94)

  Источник: [libsdevent.h:94](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libsdevent.h#L94)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_757142c2eface892).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisLibsdeventAttach`](../../docs/core_catalog/bindings/db.lm2#L18535)

  **Форма вызова [`redisLibsdeventAttach`](../../docs/core_catalog/bindings/db.lm2#L18535):**

  ```lm2
  db\redis\hiredis\redisLibsdeventAttach(input_ac input_event)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [libsdevent.h:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibsdevent.h&lang=ru#line-147)

  Источник: [libsdevent.h:147](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libsdevent.h#L147)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_0213ccb5fa33199a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisLibsdeventCleanup`](../../docs/core_catalog/bindings/db.lm2#L19986)

  **Форма вызова [`redisLibsdeventCleanup`](../../docs/core_catalog/bindings/db.lm2#L19986):**

  ```lm2
  db\redis\hiredis\redisLibsdeventCleanup(input_userdata)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [libsdevent.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibsdevent.h&lang=ru#line-122)

  Источник: [libsdevent.h:122](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libsdevent.h#L122)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_a7ce0a505eccb1aa).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisLibsdeventDelWrite`](../../docs/core_catalog/bindings/db.lm2#L19996)

  **Форма вызова [`redisLibsdeventDelWrite`](../../docs/core_catalog/bindings/db.lm2#L19996):**

  ```lm2
  db\redis\hiredis\redisLibsdeventDelWrite(input_userdata)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [libsdevent.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibsdevent.h&lang=ru#line-110)

  Источник: [libsdevent.h:110](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libsdevent.h#L110)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_bf028fa7dbefae66).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisLibsdeventDestroy`](../../docs/core_catalog/bindings/db.lm2#L20265)

  **Форма вызова [`redisLibsdeventDestroy`](../../docs/core_catalog/bindings/db.lm2#L20265):**

  ```lm2
  db\redis\hiredis\redisLibsdeventDestroy(input_e)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [libsdevent.h:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibsdevent.h&lang=ru#line-20)

  Источник: [libsdevent.h:20](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libsdevent.h#L20)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_3eee01950962774b).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisLibsdeventHandler`](../../docs/core_catalog/bindings/db.lm2#L18946)

  **Форма вызова [`redisLibsdeventHandler`](../../docs/core_catalog/bindings/db.lm2#L18946):**

  ```lm2
  db\redis\hiredis\redisLibsdeventHandler(input_s input_fd input_event input_userdata)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [libsdevent.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibsdevent.h&lang=ru#line-39)

  Источник: [libsdevent.h:39](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libsdevent.h#L39)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_47223b057b754518).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisLibuvPoll`](../../docs/core_catalog/bindings/db.lm2#L19035)

  **Форма вызова [`redisLibuvPoll`](../../docs/core_catalog/bindings/db.lm2#L19035):**

  ```lm2
  db\redis\hiredis\redisLibuvPoll(input_handle input_status input_events)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [libuv.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibuv.h&lang=ru#line-17)

  Источник: [libuv.h:17](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libuv.h#L17)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_afd9b90c2c11f934).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisMacOSAsyncCallback`](../../docs/core_catalog/bindings/db.lm2#L17636)

  **Форма вызова [`redisMacOSAsyncCallback`](../../docs/core_catalog/bindings/db.lm2#L17636):**

  ```lm2
  db\redis\hiredis\redisMacOSAsyncCallback(input_s input_callbackType input_address input_data input_info)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [macosx.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fmacosx.h&lang=ru#line-88)

  Источник: [macosx.h:88](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/macosx.h#L88)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_ba029d60e4b996f1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Асинхронный ввод-вывод](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D0%B8%D0%BD%D1%85%D1%80%D0%BE%D0%BD%D0%BD%D1%8B%D0%B9_%D0%B2%D0%B2%D0%BE%D0%B4-%D0%B2%D1%8B%D0%B2%D0%BE%D0%B4) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisModuleWriteEvent`](../../docs/core_catalog/bindings/db.lm2#L18068)

  **Форма вызова [`redisModuleWriteEvent`](../../docs/core_catalog/bindings/db.lm2#L18068):**

  ```lm2
  db\redis\hiredis\redisModuleWriteEvent(input_fd input_privdata input_mask)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [redismoduleapi.h:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fredismoduleapi.h&lang=ru#line-28)

  Источник: [redismoduleapi.h:28](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/redismoduleapi.h#L28)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_1bceb9a0ad00e5ed).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisPollAddWrite`](../../docs/core_catalog/bindings/db.lm2#L19718)

  **Форма вызова [`redisPollAddWrite`](../../docs/core_catalog/bindings/db.lm2#L19718):**

  ```lm2
  db\redis\hiredis\redisPollAddWrite(input_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [poll.h:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fpoll.h&lang=ru#line-139)

  Источник: [poll.h:139](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/poll.h#L139)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_b8ee4f1a9f53c0f8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisPollAttach`](../../docs/core_catalog/bindings/db.lm2#L20127)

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

  **Форма вызова [`redisPollAttach`](../../docs/core_catalog/bindings/db.lm2#L20127):**

  ```lm2
  db\redis\hiredis\redisPollAttach(input_ac)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [poll.h:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fpoll.h&lang=ru#line-166)

  Источник: [poll.h:166](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/poll.h#L166) · [example-poll.c:52](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/hiredis/examples/example-poll.c#L52)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_da040babca26d447).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisPollCleanup`](../../docs/core_catalog/bindings/db.lm2#L19723)

  **Форма вызова [`redisPollCleanup`](../../docs/core_catalog/bindings/db.lm2#L19723):**

  ```lm2
  db\redis\hiredis\redisPollCleanup(input_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [poll.h:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fpoll.h&lang=ru#line-149)

  Источник: [poll.h:149](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/poll.h#L149)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_e473b63e32f63b44).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisPollDelWrite`](../../docs/core_catalog/bindings/db.lm2#L19733)

  **Форма вызова [`redisPollDelWrite`](../../docs/core_catalog/bindings/db.lm2#L19733):**

  ```lm2
  db\redis\hiredis\redisPollDelWrite(input_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [poll.h:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fpoll.h&lang=ru#line-144)

  Источник: [poll.h:144](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/poll.h#L144)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_b4470f35adac0394).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisPollGetNow`](../../docs/core_catalog/bindings/db.lm2#L19461)

  **Форма вызова [`redisPollGetNow`](../../docs/core_catalog/bindings/db.lm2#L19461):**

  ```lm2
  db\redis\hiredis\redisPollGetNow()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация в заголовке:** [poll.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fpoll.h&lang=ru#line-34)

  Источник: [poll.h:34](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/poll.h#L34)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_747b5fe698787578).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisPollScheduleTimer`](../../docs/core_catalog/bindings/db.lm2#L18175)

  **Форма вызова [`redisPollScheduleTimer`](../../docs/core_catalog/bindings/db.lm2#L18175):**

  ```lm2
  db\redis\hiredis\redisPollScheduleTimer(input_data input_tv)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [poll.h:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fpoll.h&lang=ru#line-159)

  Источник: [poll.h:159](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/poll.h#L159)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_2bfe5df84cc577d6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisPollTick`](../../docs/core_catalog/bindings/db.lm2#L18381)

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

  **Форма вызова [`redisPollTick`](../../docs/core_catalog/bindings/db.lm2#L18381):**

  ```lm2
  db\redis\hiredis\redisPollTick(input_ac input_timeout)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [poll.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fpoll.h&lang=ru#line-52)

  Источник: [poll.h:49](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/poll.h#L49) · [poll.h:52](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/poll.h#L52)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_84c7c7d74a5b2376).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisPollTimevalToDouble`](../../docs/core_catalog/bindings/db.lm2#L20314)

  **Форма вызова [`redisPollTimevalToDouble`](../../docs/core_catalog/bindings/db.lm2#L20314):**

  ```lm2
  db\redis\hiredis\redisPollTimevalToDouble(input_tv)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [poll.h:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fpoll.h&lang=ru#line-28)

  Источник: [poll.h:28](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/poll.h#L28)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_8e22746b40b4a3f1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisSetPushCallback`](../../docs/core_catalog/bindings/db.lm2#L18774)

  Установите предоставленный пользователем RESP3 PUSH handler и верните любой старый набор.

  **Форма вызова [`redisSetPushCallback`](../../docs/core_catalog/bindings/db.lm2#L18774):**

  ```lm2
  db\redis\hiredis\redisSetPushCallback(input_c input_fn)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [hiredis.c:972](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-972)

  Источник: [hiredis.c:971](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.c#L971) · [hiredis.h:323](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L323)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_689f3fd55904c3b9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis: redisSetPushCallback](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L323)

- [`db\redis\win32_poll`](../../docs/core_catalog/bindings/db.lm2#L19022)

  **Форма вызова [`win32_poll`](../../docs/core_catalog/bindings/db.lm2#L19022):**

  ```lm2
  db\redis\hiredis\win32_poll(input_fds input_nfds input_timeout)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sockcompat.c:258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsockcompat.c&lang=ru#line-258)

  Источник: [sockcompat.h:73](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sockcompat.h#L73)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_0ef10083ac492e03).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

<a id="purpose-strings"></a>
## Строки и буферы

Строки SDS хранят длину и ёмкость отдельно от содержимого. Их можно расширять и сокращать; функции выделения памяти и освобождения должны соответствовать выбранным аллокаторам hiredis.

### Строки с длиной и ёмкостью

| Аргументы | Назначение и использование |
| --- | --- |
| `s`, `t`, `len`, `init`, `ptr`, `newlen`, `size`, `s1` | Изменяемая SDS-строка, добавляемые данные и длины в байтах. Возвращённый адрес сохраняют: изменение ёмкости может переместить буфер. |
| `argc`, `argv`, `sep`, `seplen`, `count`, `tokens`, `start`, `end` | Аргументы объединения и разделитель с длиной; split возвращает tokens/count. start/end выбирают диапазон, from/to задают таблицу замены символов. |
| `fmt`, `varargs`, `ap`, `value` | Формат и значения для добавления форматированного текста либо число для преобразования в SDS. |

- [`db\redis\sdsAllocPtr`](../../docs/core_catalog/bindings/db.lm2#L20379)

  Возвращает pointer фактического выделения SDS (обычно на string SDS ссылается начало строкового buffer).

  **Форма вызова [`sdsAllocPtr`](../../docs/core_catalog/bindings/db.lm2#L20379):**

  ```lm2
  db\redis\hiredis\sdsAllocPtr(input_s)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sds.c:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-290)

  Источник: [sds.c:288](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L288) · [sds.h:270](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L270)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_5ea7d1363dddcc81).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis: sdsAllocPtr](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L270)

- [`db\redis\sdsAllocSize`](../../docs/core_catalog/bindings/db.lm2#L20390)

  Возвращает общий размер выделения указанной string sds, включая: 1) Заголовок sds перед pointer. 2) string. 3) Свободный buffer в конце, если есть. 4) Неявный нулевой термин.

  **Форма вызова [`sdsAllocSize`](../../docs/core_catalog/bindings/db.lm2#L20390):**

  ```lm2
  db\redis\hiredis\sdsAllocSize(input_s)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sds.c:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-283)

  Источник: [sds.c:276](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L276) · [sds.h:269](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L269)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_c372b436a49df255).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis: sdsAllocSize](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L269)

- [`db\redis\sdsIncrLen`](../../docs/core_catalog/bindings/db.lm2#L19186)

  Увеличьте длину sds и уменьшите левое свободное пространство в конце string в соответствии с 'incr'. Также установите нулевой термин в новом конце string.

  **Форма вызова [`sdsIncrLen`](../../docs/core_catalog/bindings/db.lm2#L19186):**

  ```lm2
  db\redis\hiredis\sdsIncrLen(input_s input_incr)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sds.c:317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-317)

  Источник: [sds.c:294](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L294) · [sds.h:267](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L267)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_d65909a53c2109f9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis: sdsIncrLen](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L267)

- [`db\redis\sdsMakeRoomFor`](../../docs/core_catalog/bindings/db.lm2#L19217)

  function низкого уровня, доступные пользователю API

  **Форма вызова [`sdsMakeRoomFor`](../../docs/core_catalog/bindings/db.lm2#L19217):**

  ```lm2
  db\redis\hiredis\sdsMakeRoomFor(input_s input_addlen)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sds.c:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-197)

  Источник: [sds.c:191](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L191) · [sds.h:265](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L265)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_625857ea8da979dd).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis: sdsMakeRoomFor](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L266)

- [`db\redis\sdsRemoveFreeSpace`](../../docs/core_catalog/bindings/db.lm2#L20368)

  Перераспределите string sds, чтобы в конце не было свободного места. Содержащаяся string остается неизменной, но следующие операции конкатенации потребуют перераспределения.

  **Форма вызова [`sdsRemoveFreeSpace`](../../docs/core_catalog/bindings/db.lm2#L20368):**

  ```lm2
  db\redis\hiredis\sdsRemoveFreeSpace(input_s)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sds.c:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-250)

  Источник: [sds.c:244](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L244) · [sds.h:268](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L268)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_0e8553d2517efa63).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis: sdsRemoveFreeSpace](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L268)

- [`db\redis\sdsTest`](../../docs/core_catalog/bindings/db.lm2#L18048)

  **Форма вызова [`sdsTest`](../../docs/core_catalog/bindings/db.lm2#L18048):**

  ```lm2
  db\redis\hiredis\sdsTest(input_argc input_argv)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sds.h:281](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L281)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_3140008981a5ca51).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis: sdsTest](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L281)

- [`db\redis\sds_free`](../../docs/core_catalog/bindings/db.lm2#L19959)

  **Форма вызова [`sds_free`](../../docs/core_catalog/bindings/db.lm2#L19959):**

  ```lm2
  db\redis\hiredis\sds_free(input_ptr)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sds.c:1116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-1116)

  Источник: [sds.h:278](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L278)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_cff81671f128a4bf).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis: sds_free](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L278)

- [`db\redis\sds_malloc`](../../docs/core_catalog/bindings/db.lm2#L20455)

  Экспортируйте allocator, используемый SDS, в программу, используя SDS. Иногда программа SDS, с которой связана ссылка, может использовать другой набор allocator, но может захотеть выделить или освободить вещи, которые SDS соответственно освободит или выделит.

  **Форма вызова [`sds_malloc`](../../docs/core_catalog/bindings/db.lm2#L20455):**

  ```lm2
  db\redis\hiredis\sds_malloc(input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sds.c:1114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-1114)

  Источник: [sds.c:1109](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L1109) · [sds.h:272](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L272)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_1195bd3f70855df0).

  **По теме:** [DevDocs: malloc (связанная операция C)](https://devdocs.io/c/memory/malloc) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis: sds_malloc](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L276)

- [`db\redis\sds_realloc`](../../docs/core_catalog/bindings/db.lm2#L18164)

  **Форма вызова [`sds_realloc`](../../docs/core_catalog/bindings/db.lm2#L18164):**

  ```lm2
  db\redis\hiredis\sds_realloc(input_ptr input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sds.c:1115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-1115)

  Источник: [sds.h:277](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L277)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_d5f2eea9b536de88).

  **По теме:** [DevDocs: realloc (связанная операция C)](https://devdocs.io/c/memory/realloc) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis: sds_realloc](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L277)

- [`db\redis\sdsalloc`](../../docs/core_catalog/bindings/db.lm2#L17346)

  sdsalloc() = sdsavail() + sdslen()

  **Форма вызова [`sdsalloc`](../../docs/core_catalog/bindings/db.lm2#L17346):**

  ```lm2
  db\redis\hiredis\sdsalloc(input_s)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [sds.h:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-190)

  Источник: [sds.h:189](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L189) · [sds.h:190](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L190)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_a07f1f7b78e3037c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis: sdsalloc](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L190)

- [`db\redis\sdsavail`](../../docs/core_catalog/bindings/db.lm2#L17351)

  **Форма вызова [`sdsavail`](../../docs/core_catalog/bindings/db.lm2#L17351):**

  ```lm2
  db\redis\hiredis\sdsavail(input_s)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [sds.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-114)

  Источник: [sds.h:114](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L114)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_6f092252bab7e64b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis: sdsavail](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L114)

- [`db\redis\sdscat`](../../docs/core_catalog/bindings/db.lm2#L19072)

  Добавьте указанную string C с нулевым термином к string sds 's'.

  **Форма вызова [`sdscat`](../../docs/core_catalog/bindings/db.lm2#L19072):**

  ```lm2
  db\redis\hiredis\sdscat(input_s input_t)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sds.c:396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-396)

  Источник: [sds.c:392](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L392) · [sds.h:235](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L235)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_c663a12f3c6c3465).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis: sdscat](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L235)

- [`db\redis\sdscatfmt`](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_ea1817eabf280a90)

  **Форма вызова `sdscatfmt`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация C:** [sds.c:584](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-584)

  Источник: [sds.h:248](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L248)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_ea1817eabf280a90).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis: sdscatfmt](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L248)

- [`db\redis\sdscatlen`](../../docs/core_catalog/bindings/db.lm2#L19173)

  Добавьте указанную двоичную string, на которую указывает 't' byte 'len', в конец указанной string SDS 's'.

  **Форма вызова [`sdscatlen`](../../docs/core_catalog/bindings/db.lm2#L19173):**

  ```lm2
  db\redis\hiredis\sdscatlen(input_s input_t input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sds.c:381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-381)

  Источник: [sds.c:376](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L376) · [sds.h:234](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L234)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_770021b9490020c8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis: sdscatlen](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L234)

- [`db\redis\sdscatprintf`](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_22804c7b2d8d47ab)

  **Форма вызова `sdscatprintf`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация C:** [sds.c:559](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-559)

  Источник: [sds.h:242](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L242)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_22804c7b2d8d47ab).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis: sdscatprintf](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L242)

- [`db\redis\sdscatrepr`](../../docs/core_catalog/bindings/db.lm2#L19114)

  Добавьте к string sds "s" экранированное строковое представление, в котором все непечатаемые символы (проверенные с помощью isprint()) преобразуются в escape-символы в форме "\n\r\a...." или "\x<hex-number>".

  **Форма вызова [`sdscatrepr`](../../docs/core_catalog/bindings/db.lm2#L19114):**

  ```lm2
  db\redis\hiredis\sdscatrepr(input_s input_p input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sds.c:875](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-875)

  Источник: [sds.c:869](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L869) · [sds.h:259](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L259)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_15a8ebc275173bed).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis: sdscatrepr](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L259)

- [`db\redis\sdscatsds`](../../docs/core_catalog/bindings/db.lm2#L19157)

  Добавьте указанный SDS 't' к существующему SDS 's'.

  **Форма вызова [`sdscatsds`](../../docs/core_catalog/bindings/db.lm2#L19157):**

  ```lm2
  db\redis\hiredis\sdscatsds(input_s input_t)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sds.c:404](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-404)

  Источник: [sds.c:400](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L400) · [sds.h:236](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L236)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_1219456f18aa2970).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis: sdscatsds](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L236)

- [`db\redis\sdscatvprintf`](../../docs/core_catalog/bindings/db.lm2#L19144)

  Похож на sdscatprintf(), но получает va_list вместо вариативного значения.

  **Форма вызова [`sdscatvprintf`](../../docs/core_catalog/bindings/db.lm2#L19144):**

  ```lm2
  db\redis\hiredis\sdscatvprintf(input_s input_fmt input_ap)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sds.c:506](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-506)

  Источник: [sds.c:505](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L505) · [sds.h:240](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L240)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_36effcd5d7e6769b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis: sdscatvprintf](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L240)

- [`db\redis\sdsclear`](../../docs/core_catalog/bindings/db.lm2#L20401)

  Измените string sds на месте, чтобы сделать ее пустой (нулевой длины). Однако весь существующий buffer не удаляется, а устанавливается как свободное пространство, чтобы следующие операции добавления не требовали выделения ранее доступного количества byte.

  **Форма вызова [`sdsclear`](../../docs/core_catalog/bindings/db.lm2#L20401):**

  ```lm2
  db\redis\hiredis\sdsclear(input_s)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sds.c:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-186)

  Источник: [sds.c:182](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L182) · [sds.h:252](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L252)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_904e39db26b10c4f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis: sdsclear](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L252)

- [`db\redis\sdscmp`](../../docs/core_catalog/bindings/db.lm2#L17326)

  Сравните две string SDS s1 и s2 с помощью memcmp().

  **Результат:** положителен, если s1 > s2.
  отрицательный, если s1 < s2.
  0, если s1 и s2 — одна и та же двоичная string.

  Если две string имеют один и тот же префикс, но одна из двух содержит дополнительные символы, считается, что более длинная string больше, чем меньшая.

  **Форма вызова [`sdscmp`](../../docs/core_catalog/bindings/db.lm2#L17326):**

  ```lm2
  db\redis\hiredis\sdscmp(input_s1 input_s2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sds.c:784](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-784)

  Источник: [sds.c:773](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L773) · [sds.h:253](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L253)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_eb5f7451e448fa2e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis: sdscmp](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L253)

- [`db\redis\sdscpy`](../../docs/core_catalog/bindings/db.lm2#L19080)

  Как и sdscpylen(), но 't' должен быть string с нулевым завершением, чтобы длина string получалась с помощью strlen().

  **Форма вызова [`sdscpy`](../../docs/core_catalog/bindings/db.lm2#L19080):**

  ```lm2
  db\redis\hiredis\sdscpy(input_s input_t)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sds.c:423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-423)

  Источник: [sds.c:421](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L421) · [sds.h:238](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L238)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_b4ce178c3dd22948).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis: sdscpy](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L238)

- [`db\redis\sdscpylen`](../../docs/core_catalog/bindings/db.lm2#L19129)

  Деструктивно измените string sds 's', чтобы она содержала указанную двоичную безопасную string, указанную 't', длиной 'len' byte.

  **Форма вызова [`sdscpylen`](../../docs/core_catalog/bindings/db.lm2#L19129):**

  ```lm2
  db\redis\hiredis\sdscpylen(input_s input_t input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sds.c:410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-410)

  Источник: [sds.c:408](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L408) · [sds.h:237](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L237)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_208fff52ff97d2c0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis: sdscpylen](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L237)

- [`db\redis\sdsdup`](../../docs/core_catalog/bindings/db.lm2#L17336)

  Дублируйте string SDS.

  **Форма вызова [`sdsdup`](../../docs/core_catalog/bindings/db.lm2#L17336):**

  ```lm2
  db\redis\hiredis\sdsdup(input_s)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sds.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-153)

  Источник: [sds.c:152](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L152) · [sds.h:231](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L231)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_2573fd0ba47db05c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis: sdsdup](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L231)

- [`db\redis\sdsempty`](../../docs/core_catalog/bindings/db.lm2#L19502)

  Создайте пустую (нулевой длины) string SDS. Даже в этом случае string всегда содержит неявный нулевой термин.

  **Форма вызова [`sdsempty`](../../docs/core_catalog/bindings/db.lm2#L19502):**

  ```lm2
  db\redis\hiredis\sdsempty()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [sds.c:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-142)

  Источник: [sds.c:140](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L140) · [sds.h:230](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L230)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_71b9a254666d4ec2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis: sdsempty](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L230)

- [`db\redis\sdsfree`](../../docs/core_catalog/bindings/db.lm2#L20407)

  Освободите string SDS. Никакая операция не выполняется, если 's' равен NULL.

  **Форма вызова [`sdsfree`](../../docs/core_catalog/bindings/db.lm2#L20407):**

  ```lm2
  db\redis\hiredis\sdsfree(input_s)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sds.c:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-158)

  Источник: [sds.c:157](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L157) · [sds.h:232](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L232)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_571e7a3d75625160).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis: sdsfree](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L232)

- [`db\redis\sdsfreesplitres`](../../docs/core_catalog/bindings/db.lm2#L18972)

  Освободите результат, возвращаемый функцией sdssplitlen(), или ничего не делайте, если 'tokens' равен NULL.

  **Форма вызова [`sdsfreesplitres`](../../docs/core_catalog/bindings/db.lm2#L18972):**

  ```lm2
  db\redis\hiredis\sdsfreesplitres(input_tokens input_count)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sds.c:862](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-862)

  Источник: [sds.c:861](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L861) · [sds.h:255](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L255)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_6070977ddb5dcee7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis: sdsfreesplitres](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L255)

- [`db\redis\sdsfromlonglong`](../../docs/core_catalog/bindings/db.lm2#L17619)

  Создайте string sds из длинного значения. Это намного быстрее, чем:

  **Форма вызова [`sdsfromlonglong`](../../docs/core_catalog/bindings/db.lm2#L17619):**

  ```lm2
  db\redis\hiredis\sdsfromlonglong(input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sds.c:498](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-498)

  Источник: [sds.c:494](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L494) · [sds.h:258](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L258)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_7bc95fdc5e030697).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis: sdsfromlonglong](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L258)

- [`db\redis\sdsgrowzero`](../../docs/core_catalog/bindings/db.lm2#L19240)

  Увеличьте sds до указанной длины. byte, которые не были частью исходной длины SD, будут установлены в ноль.

  **Форма вызова [`sdsgrowzero`](../../docs/core_catalog/bindings/db.lm2#L19240):**

  ```lm2
  db\redis\hiredis\sdsgrowzero(input_s input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sds.c:363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-363)

  Источник: [sds.c:358](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L358) · [sds.h:233](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L233)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_e28f98ce51d45b5a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis: sdsgrowzero](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L233)

- [`db\redis\sdsinclen`](../../docs/core_catalog/bindings/db.lm2#L19227)

  **Форма вызова [`sdsinclen`](../../docs/core_catalog/bindings/db.lm2#L19227):**

  ```lm2
  db\redis\hiredis\sdsinclen(input_s input_inc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [sds.h:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-164)

  Источник: [sds.h:164](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L164)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_ac4646f1a3f022cb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis: sdsinclen](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L164)

- [`db\redis\sdsjoin`](../../docs/core_catalog/bindings/db.lm2#L18930)

  Объедините array string C, используя указанный разделитель (также string C). Возвращает результат в виде string SDS.

  **Форма вызова [`sdsjoin`](../../docs/core_catalog/bindings/db.lm2#L18930):**

  ```lm2
  db\redis\hiredis\sdsjoin(input_argv input_argc input_sep)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sds.c:1086](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-1086)

  Источник: [sds.c:1084](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L1084) · [sds.h:262](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L262)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_62cc635fee6ac47e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis: sdsjoin](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L262)

- [`db\redis\sdsjoinsds`](../../docs/core_catalog/bindings/db.lm2#L19008)

  Аналогично sdsjoin, но объединяет array string SDS.

  **Форма вызова [`sdsjoinsds`](../../docs/core_catalog/bindings/db.lm2#L19008):**

  ```lm2
  db\redis\hiredis\sdsjoinsds(input_argv input_argc input_sep input_seplen)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sds.c:1098](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-1098)

  Источник: [sds.c:1097](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L1097) · [sds.h:263](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L263)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_1aeb3ac667375cb6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis: sdsjoinsds](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L263)

- [`db\redis\sdslen`](../../docs/core_catalog/bindings/db.lm2#L17356)

  **Форма вызова [`sdslen`](../../docs/core_catalog/bindings/db.lm2#L17356):**

  ```lm2
  db\redis\hiredis\sdslen(input_s)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [sds.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-97)

  Источник: [sds.h:97](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L97)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_7c33f7f035161c35).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis: sdslen](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L97)

- [`db\redis\sdsmapchars`](../../docs/core_catalog/bindings/db.lm2#L19098)

  Измените string, заменив все вхождения набора символов, указанного в string 'from', на соответствующий символ в array 'to'.

  **Форма вызова [`sdsmapchars`](../../docs/core_catalog/bindings/db.lm2#L19098):**

  ```lm2
  db\redis\hiredis\sdsmapchars(input_s input_from input_to input_setlen)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sds.c:1070](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-1070)

  Источник: [sds.c:1061](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L1061) · [sds.h:261](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L261)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_cb6a6d6763f47f98).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis: sdsmapchars](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L261)

- [`db\redis\sdsnew`](../../docs/core_catalog/bindings/db.lm2#L17258)

  Создайте новую string sds, начиная с string C с нулевым завершением.

  **Форма вызова [`sdsnew`](../../docs/core_catalog/bindings/db.lm2#L17258):**

  ```lm2
  db\redis\hiredis\sdsnew(input_init)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sds.c:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-147)

  Источник: [sds.c:146](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L146) · [sds.h:229](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L229)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_de12b44eb4bf15d6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis: sdsnew](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L229)

- [`db\redis\sdsnewlen`](../../docs/core_catalog/bindings/db.lm2#L18023)

  Создайте новую string sds с содержимым, указанным pointer 'init' и 'initlen'. Если NULL используется вместо 'init', string инициализируется нулевыми byte.

  **Форма вызова [`sdsnewlen`](../../docs/core_catalog/bindings/db.lm2#L18023):**

  ```lm2
  db\redis\hiredis\sdsnewlen(input_init input_initlen)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sds.c:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-83)

  Источник: [sds.c:71](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L71) · [sds.h:228](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L228)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_de7fa1cce642e54b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis: sdsnewlen](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L228)

- [`db\redis\sdsrange`](../../docs/core_catalog/bindings/db.lm2#L19204)

  Превратите string в меньшую (или равную) string, содержащую только подстроку, указанную index 'start' и 'end'.

  **Результат:** -1 (ошибка), если sdslen(s) больше максимального положительного значения ssize_t.
  0 об успехе.

  Пример:

  s = sdsnew("Hello World"); sdsrange(s,1,-1); => "ello World"

  **Форма вызова [`sdsrange`](../../docs/core_catalog/bindings/db.lm2#L19204):**

  ```lm2
  db\redis\hiredis\sdsrange(input_s input_start input_end)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sds.c:729](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-729)

  Источник: [sds.c:709](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L709) · [sds.h:250](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L250)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_89268329fd5df91a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis: sdsrange](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L250)

- [`db\redis\sdssetalloc`](../../docs/core_catalog/bindings/db.lm2#L19250)

  **Форма вызова [`sdssetalloc`](../../docs/core_catalog/bindings/db.lm2#L19250):**

  ```lm2
  db\redis\hiredis\sdssetalloc(input_s input_newlen)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [sds.h:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-207)

  Источник: [sds.h:207](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L207)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_b8a0ebd788edd852).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis: sdssetalloc](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L207)

- [`db\redis\sdssetlen`](../../docs/core_catalog/bindings/db.lm2#L19256)

  **Форма вызова [`sdssetlen`](../../docs/core_catalog/bindings/db.lm2#L19256):**

  ```lm2
  db\redis\hiredis\sdssetlen(input_s input_newlen)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [sds.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-140)

  Источник: [sds.h:140](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L140)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_1ef63e9b3ad0032a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis: sdssetlen](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L140)

- [`db\redis\sdssplitargs`](../../docs/core_catalog/bindings/db.lm2#L17996)

  Разделите строку на argument, где каждый argument может быть в следующей форме, подобной языку программирования REPL:

  **Форма вызова [`sdssplitargs`](../../docs/core_catalog/bindings/db.lm2#L17996):**

  ```lm2
  db\redis\hiredis\sdssplitargs(input_line input_argc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sds.c:943](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-943)

  Источник: [sds.c:924](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L924) · [sds.h:260](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L260)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_9ecdf24d0dd115d4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis: sdssplitargs](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L260)

- [`db\redis\sdssplitlen`](../../docs/core_catalog/bindings/db.lm2#L17969)

  Разделить 's' с помощью разделителя в 'sep'. Возвращается array string SDS. *count будет установлен в зависимости от количества возвращенных token.

  **Форма вызова [`sdssplitlen`](../../docs/core_catalog/bindings/db.lm2#L17969):**

  ```lm2
  db\redis\hiredis\sdssplitlen(input_s input_len input_sep input_seplen input_count)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sds.c:812](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-812)

  Источник: [sds.c:796](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L796) · [sds.h:254](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L254)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_0b17891cf6ecd908).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis: sdssplitlen](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L254)

- [`db\redis\sdstolower`](../../docs/core_catalog/bindings/db.lm2#L20413)

  Примените tolower() к каждому символу string SDS 's'.

  **Форма вызова [`sdstolower`](../../docs/core_catalog/bindings/db.lm2#L20413):**

  ```lm2
  db\redis\hiredis\sdstolower(input_s)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sds.c:760](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-760)

  Источник: [sds.c:759](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L759) · [sds.h:256](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L256)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_dcd2fb8040cfc31d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis: sdstolower](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L256)

- [`db\redis\sdstoupper`](../../docs/core_catalog/bindings/db.lm2#L20419)

  Примените toupper() к каждому символу string SDS 's'.

  **Форма вызова [`sdstoupper`](../../docs/core_catalog/bindings/db.lm2#L20419):**

  ```lm2
  db\redis\hiredis\sdstoupper(input_s)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sds.c:767](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-767)

  Источник: [sds.c:766](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L766) · [sds.h:257](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L257)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_6c891d56da70276e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis: sdstoupper](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L257)

- [`db\redis\sdstrim`](../../docs/core_catalog/bindings/db.lm2#L19060)

  Удалите часть string слева и справа, состоящую только из смежных символов, найденных в 'cset', то есть string C с нулевым завершением.

  **Форма вызова [`sdstrim`](../../docs/core_catalog/bindings/db.lm2#L19060):**

  ```lm2
  db\redis\hiredis\sdstrim(input_s input_cset)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sds.c:694](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-694)

  Источник: [sds.c:680](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L680) · [sds.h:249](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L249)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_0b44087a60a6b5ad).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis: sdstrim](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L249)

- [`db\redis\sdsupdatelen`](../../docs/core_catalog/bindings/db.lm2#L20426)

  Установите длину string sds равной длине, полученной с помощью strlen(), чтобы считать содержимым только до первого символа нулевого термина.

  **Форма вызова [`sdsupdatelen`](../../docs/core_catalog/bindings/db.lm2#L20426):**

  ```lm2
  db\redis\hiredis\sdsupdatelen(input_s)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sds.c:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-177)

  Источник: [sds.c:163](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L163) · [sds.h:251](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L251)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_945373c122e9a167).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis: sdsupdatelen](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L251)

### Аллокаторы и освобождение

| Аргументы | Назначение и использование |
| --- | --- |
| `c` | Объект выбранного API: синхронный/асинхронный клиент, RESP-reader, клиент/сервер APR Redis или итератор. Он хранит состояние между вызовами. |
| `size`, `ptr`, `nmemb`, `str`, `ha`, `res` | Освобождаемая/изменяемая область, размер выделения или число элементов. ha задаёт набор согласованных аллокаторов hiredis. |

- [`db\redis\freeRedisRunLoop`](../../docs/core_catalog/bindings/db.lm2#L20034)

  **Форма вызова [`freeRedisRunLoop`](../../docs/core_catalog/bindings/db.lm2#L20034):**

  ```lm2
  db\redis\hiredis\freeRedisRunLoop(input_redisRunLoop)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [macosx.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fmacosx.h&lang=ru#line-48)

  Источник: [macosx.h:48](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/macosx.h#L48)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_488d49dfcff1691e).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\hi_calloc`](../../docs/core_catalog/bindings/db.lm2#L20438)

  **Форма вызова [`hi_calloc`](../../docs/core_catalog/bindings/db.lm2#L20438):**

  ```lm2
  db\redis\hiredis\hi_calloc(input_nmemb input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [alloc.c:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Falloc.c&lang=ru#line-70)

  **Реализация в заголовке:** [alloc.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Falloc.h&lang=ru#line-62)

  Источник: [alloc.h:85](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/alloc.h#L85)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_bdfd54abc10f2e40).

  **По теме:** [DevDocs: calloc (связанная операция C)](https://devdocs.io/c/memory/calloc) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\hi_free`](../../docs/core_catalog/bindings/db.lm2#L19954)

  **Форма вызова [`hi_free`](../../docs/core_catalog/bindings/db.lm2#L19954):**

  ```lm2
  db\redis\hiredis\hi_free(input_ptr)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [alloc.c:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Falloc.c&lang=ru#line-86)

  **Реализация в заголовке:** [alloc.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Falloc.h&lang=ru#line-78)

  Источник: [alloc.h:88](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/alloc.h#L88)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_d7b9f5be111eda8f).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\hi_malloc`](../../docs/core_catalog/bindings/db.lm2#L20447)

  **Форма вызова [`hi_malloc`](../../docs/core_catalog/bindings/db.lm2#L20447):**

  ```lm2
  db\redis\hiredis\hi_malloc(input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [alloc.c:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Falloc.c&lang=ru#line-66)

  **Реализация в заголовке:** [alloc.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Falloc.h&lang=ru#line-58)

  Источник: [alloc.h:84](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/alloc.h#L84)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_db3d2228f8aae427).

  **По теме:** [DevDocs: malloc (связанная операция C)](https://devdocs.io/c/memory/malloc) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\hi_realloc`](../../docs/core_catalog/bindings/db.lm2#L18158)

  **Форма вызова [`hi_realloc`](../../docs/core_catalog/bindings/db.lm2#L18158):**

  ```lm2
  db\redis\hiredis\hi_realloc(input_ptr input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [alloc.c:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Falloc.c&lang=ru#line-78)

  **Реализация в заголовке:** [alloc.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Falloc.h&lang=ru#line-70)

  Источник: [alloc.h:86](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/alloc.h#L86)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_5ee611f80c09ef31).

  **По теме:** [DevDocs: realloc (связанная операция C)](https://devdocs.io/c/memory/realloc) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\hi_strdup`](../../docs/core_catalog/bindings/db.lm2#L17290)

  **Форма вызова [`hi_strdup`](../../docs/core_catalog/bindings/db.lm2#L17290):**

  ```lm2
  db\redis\hiredis\hi_strdup(input_str)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [alloc.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Falloc.c&lang=ru#line-82)

  **Реализация в заголовке:** [alloc.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Falloc.h&lang=ru#line-74)

  Источник: [alloc.h:87](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/alloc.h#L87)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_561f2934b320712c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\hiredisResetAllocators`](../../docs/core_catalog/bindings/db.lm2#L19510)

  Сбросить allocator для использования значений по умолчанию в libc

  **Форма вызова [`hiredisResetAllocators`](../../docs/core_catalog/bindings/db.lm2#L19510):**

  ```lm2
  db\redis\hiredis\hiredisResetAllocators()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [alloc.c:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Falloc.c&lang=ru#line-54)

  Источник: [alloc.c:53](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/alloc.c#L53) · [alloc.h:51](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/alloc.h#L51)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_5f2e7f93f9abcdca).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\hiredisSetAllocators`](../../docs/core_catalog/bindings/db.lm2#L20103)

  Переопределить allocator Hiredis теми, которые предоставлены пользователем.

  **Форма вызова [`hiredisSetAllocators`](../../docs/core_catalog/bindings/db.lm2#L20103):**

  ```lm2
  db\redis\hiredis\hiredisSetAllocators(input_ha)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [alloc.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Falloc.c&lang=ru#line-45)

  Источник: [alloc.c:44](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/alloc.c#L44) · [alloc.h:50](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/alloc.h#L50)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_1deb0c51eaec7ca4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisFree`](../../docs/core_catalog/bindings/db.lm2#L20242)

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

  **Форма вызова [`redisFree`](../../docs/core_catalog/bindings/db.lm2#L20242):**

  ```lm2
  db\redis\hiredis\redisFree(input_c)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [hiredis.c:737](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-737)

  Источник: [hiredis.h:328](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L328) · [example.c:83](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/hiredis/examples/example.c#L83)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_14aab942ef923835).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis: redisFree](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L328)

- [`db\redis\redisFreeKeepFd`](../../docs/core_catalog/bindings/db.lm2#L20234)

  **Форма вызова [`redisFreeKeepFd`](../../docs/core_catalog/bindings/db.lm2#L20234):**

  ```lm2
  db\redis\hiredis\redisFreeKeepFd(input_c)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [hiredis.c:764](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-764)

  Источник: [hiredis.h:329](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L329)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_a5f503659de112ca).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis: redisFreeKeepFd](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L329)

- [`db\redis\win32_freeaddrinfo`](../../docs/core_catalog/bindings/db.lm2#L20304)

  **Форма вызова [`win32_freeaddrinfo`](../../docs/core_catalog/bindings/db.lm2#L20304):**

  ```lm2
  db\redis\hiredis\win32_freeaddrinfo(input_res)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sockcompat.c:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsockcompat.c&lang=ru#line-149)

  Источник: [sockcompat.h:62](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sockcompat.h#L62)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_5720252c7608f449).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

### Буферы соединения

| Аргументы | Назначение и использование |
| --- | --- |
| `c` | Объект выбранного API: синхронный/асинхронный клиент, RESP-reader, клиент/сервер APR Redis или итератор. Он хранит состояние между вызовами. |
| `done` | Место для признака завершения redisBufferWrite: после вызова показывает, полностью ли отправлен выходной буфер. |

- [`db\redis\redisBufferWrite`](../../docs/core_catalog/bindings/db.lm2#L18761)

  Запишите output buffer в socket.

  **Форма вызова [`redisBufferWrite`](../../docs/core_catalog/bindings/db.lm2#L18761):**

  ```lm2
  db\redis\hiredis\redisBufferWrite(input_c input_done)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [hiredis.c:1011](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-1011)

  Источник: [hiredis.c:1002](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.c#L1002) · [hiredis.h:331](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L331)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_a52bcefafbc2c14e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis: redisBufferWrite](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L331)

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

- [`db\redis\redis_add_server`](../../docs/core_catalog/bindings/db.lm2#L17055)

  Добавляет сервер к клиентскому object. Добавление серверов не является thread-safe и должно выполняться один раз при запуске.

  **Форма вызова [`apr_redis_add_server`](../../docs/core_catalog/bindings/db.lm2#L17055):**

  ```lm2
  db\redis\apr_util\redis_add_server(input_rc input_server)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [apr_redis.c:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fredis%2Fapr_redis.c&lang=ru#line-143)

  Источник: [apr_redis.h:176](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L176) · [apr_redis.h:184](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L184)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_02111ffbc879e844).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\redis\redis_create`](../../docs/core_catalog/bindings/db.lm2#L16792)

  Создает новый клиентский object redisd.

  **Форма вызова [`apr_redis_create`](../../docs/core_catalog/bindings/db.lm2#L16792):**

  ```lm2
  db\redis\apr_util\redis_create(input_p input_max_servers input_flags input_rc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [apr_redis.c:483](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fredis%2Fapr_redis.c&lang=ru#line-483)

  Источник: [apr_redis.h:239](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L239) · [apr_redis.h:246](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L246)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_d0e1566f5fa06fc1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\redis\redis_decr`](../../docs/core_catalog/bindings/db.lm2#L16888)

  Уменьшает значение

  **Форма вызова [`apr_redis_decr`](../../docs/core_catalog/bindings/db.lm2#L16888):**

  ```lm2
  db\redis\apr_util\redis_decr(input_rc input_key input_inc input_new_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [apr_redis.c:1403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fredis%2Fapr_redis.c&lang=ru#line-1403)

  Источник: [apr_redis.h:339](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L339) · [apr_redis.h:346](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L346)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_eaa565f194e81e59).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\redis\redis_delete`](../../docs/core_catalog/bindings/db.lm2#L16928)

  Удаляет ключ с сервера

  **Форма вызова [`apr_redis_delete`](../../docs/core_catalog/bindings/db.lm2#L16928):**

  ```lm2
  db\redis\apr_util\redis_delete(input_rc input_key input_timeout)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [apr_redis.c:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fredis%2Fapr_redis.c&lang=ru#line-1030)

  Источник: [apr_redis.h:298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L298) · [apr_redis.h:304](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L304)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_58d75b1a88e7f02f).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\redis\redis_disable_server`](../../docs/core_catalog/bindings/db.lm2#L17036)

  Отключить сервер

  **Форма вызова [`apr_redis_disable_server`](../../docs/core_catalog/bindings/db.lm2#L17036):**

  ```lm2
  db\redis\apr_util\redis_disable_server(input_rc input_rs)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [apr_redis.c:297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fredis%2Fapr_redis.c&lang=ru#line-297)

  Источник: [apr_redis.h:208](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L208) · [apr_redis.h:213](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L213)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_0a3d190135de4c7e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\redis\redis_enable_server`](../../docs/core_catalog/bindings/db.lm2#L17043)

  Позволяет снова использовать сервер

  **Форма вызова [`apr_redis_enable_server`](../../docs/core_catalog/bindings/db.lm2#L17043):**

  ```lm2
  db\redis\apr_util\redis_enable_server(input_rc input_rs)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [apr_redis.c:285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fredis%2Fapr_redis.c&lang=ru#line-285)

  Источник: [apr_redis.h:199](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L199) · [apr_redis.h:204](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L204)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_adb2913a005881ce).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\redis\redis_find_server`](../../docs/core_catalog/bindings/db.lm2#L16913)

  Находит object сервера на основе пары имя хоста/порт.

  **Результат:** Сервер с совпадающим именем хоста и портом или NULL, если ничего не найдено.

  **Форма вызова [`apr_redis_find_server`](../../docs/core_catalog/bindings/db.lm2#L16913):**

  ```lm2
  db\redis\apr_util\redis_find_server(input_rc input_host input_port)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [apr_redis.c:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fredis%2Fapr_redis.c&lang=ru#line-219)

  Источник: [apr_redis.h:188](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L188) · [apr_redis.h:195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L195)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_6c9ccb4c518c0e89).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\redis\redis_find_server_hash`](../../docs/core_catalog/bindings/db.lm2#L16871)

  Выбирает сервер на основе хеша

  **Результат:** сервер, который контролирует указанный хэш

  **Форма вызова [`apr_redis_find_server_hash`](../../docs/core_catalog/bindings/db.lm2#L16871):**

  ```lm2
  db\redis\apr_util\redis_find_server_hash(input_rc input_hash)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [apr_redis.c:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fredis%2Fapr_redis.c&lang=ru#line-158)

  Источник: [apr_redis.h:159](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L159) · [apr_redis.h:166](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L166)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_0ea96f1bf90f2e84).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Хеш-таблица](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%82%D0%B0%D0%B1%D0%BB%D0%B8%D1%86%D0%B0) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\redis\redis_find_server_hash_default`](../../docs/core_catalog/bindings/db.lm2#L16775)

  выбор сервера, совместимого со стандартным клиентом Perl.

  **Форма вызова [`apr_redis_find_server_hash_default`](../../docs/core_catalog/bindings/db.lm2#L16775):**

  ```lm2
  db\redis\apr_util\redis_find_server_hash_default(input_baton input_rc input_hash)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [apr_redis.c:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fredis%2Fapr_redis.c&lang=ru#line-169)

  Источник: [apr_redis.h:169](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L169) · [apr_redis.h:172](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L172)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_a13472fb8435ba91).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Хеш-таблица](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%82%D0%B0%D0%B1%D0%BB%D0%B8%D1%86%D0%B0) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\redis\redis_getp`](../../docs/core_catalog/bindings/db.lm2#L17006)

  Получает значение с сервера, распределяя значение из p

  **Форма вызова [`apr_redis_getp`](../../docs/core_catalog/bindings/db.lm2#L17006):**

  ```lm2
  db\redis\apr_util\redis_getp(input_rc input_p input_key input_baton input_len input_flags)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [apr_redis.c:938](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fredis%2Fapr_redis.c&lang=ru#line-938)

  Источник: [apr_redis.h:251](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L251) · [apr_redis.h:261](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L261)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_f21095fc223f0872).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\redis\redis_hash`](../../docs/core_catalog/bindings/db.lm2#L16945)

  Создает хеш crc32, используемый для разделения ключей между серверами. Хэш crc32 несовместим со старыми клиентами Redisd.

  **Результат:** crc32 хеш данных

  **Форма вызова [`apr_redis_hash`](../../docs/core_catalog/bindings/db.lm2#L16945):**

  ```lm2
  db\redis\apr_util\redis_hash(input_rc input_data input_data_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [apr_redis.c:603](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fredis%2Fapr_redis.c&lang=ru#line-603)

  Источник: [apr_redis.h:133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L133) · [apr_redis.h:141](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L141)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_b24fb25c54aac5c7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Хеш-таблица](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%82%D0%B0%D0%B1%D0%BB%D0%B8%D1%86%D0%B0) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\redis\redis_hash_crc32`](../../docs/core_catalog/bindings/db.lm2#L16752)

  Чистый хеш CRC32. Используется некоторыми клиентами.

  **Форма вызова [`apr_redis_hash_crc32`](../../docs/core_catalog/bindings/db.lm2#L16752):**

  ```lm2
  db\redis\apr_util\redis_hash_crc32(input_baton input_data input_data_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [apr_redis.c:579](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fredis%2Fapr_redis.c&lang=ru#line-579)

  Источник: [apr_redis.h:145](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L145) · [apr_redis.h:148](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L148)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_4505ddcc0ec4daa8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Хеш-таблица](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%82%D0%B0%D0%B1%D0%BB%D0%B8%D1%86%D0%B0) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\redis\redis_hash_default`](../../docs/core_catalog/bindings/db.lm2#L16760)

  хэш, совместимый со стандартным клиентом Perl.

  **Форма вызова [`apr_redis_hash_default`](../../docs/core_catalog/bindings/db.lm2#L16760):**

  ```lm2
  db\redis\apr_util\redis_hash_default(input_baton input_data input_data_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [apr_redis.c:593](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fredis%2Fapr_redis.c&lang=ru#line-593)

  Источник: [apr_redis.h:152](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L152) · [apr_redis.h:155](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L155)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_960531d96badc468).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Хеш-таблица](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%82%D0%B0%D0%B1%D0%BB%D0%B8%D1%86%D0%B0) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\redis\redis_incr`](../../docs/core_catalog/bindings/db.lm2#L16897)

  Увеличивает значение

  **Форма вызова [`apr_redis_incr`](../../docs/core_catalog/bindings/db.lm2#L16897):**

  ```lm2
  db\redis\apr_util\redis_incr(input_rc input_key input_inc input_new_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [apr_redis.c:1397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fredis%2Fapr_redis.c&lang=ru#line-1397)

  Источник: [apr_redis.h:328](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L328) · [apr_redis.h:335](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L335)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_ef8ec22de442f1ba).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\redis\redis_info`](../../docs/core_catalog/bindings/db.lm2#L16849)

  Запросить INFO сервера

  **Форма вызова [`apr_redis_info`](../../docs/core_catalog/bindings/db.lm2#L16849):**

  ```lm2
  db\redis\apr_util\redis_info(input_rs input_p input_baton)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [apr_redis.c:1159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fredis%2Fapr_redis.c&lang=ru#line-1159)

  Источник: [apr_redis.h:318](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L318) · [apr_redis.h:324](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L324)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_38172d803dec10d1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\redis\redis_multgetp`](../../docs/core_catalog/bindings/db.lm2#L17023)

  Получает несколько значений с сервера, распределяя значения из p

  **Форма вызова [`apr_redis_multgetp`](../../docs/core_catalog/bindings/db.lm2#L17023):**

  ```lm2
  db\redis\apr_util\redis_multgetp(input_rc input_temp_pool input_data_pool input_values)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [apr_redis.c:1409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fredis%2Fapr_redis.c&lang=ru#line-1409)

  Источник: [apr_redis.h:358](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L358) · [apr_redis.h:368](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L368)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_b6263fa623c9a745).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\redis\redis_ping`](../../docs/core_catalog/bindings/db.lm2#L17066)

  Пингует сервер

  **Форма вызова [`apr_redis_ping`](../../docs/core_catalog/bindings/db.lm2#L17066):**

  ```lm2
  db\redis\apr_util\redis_ping(input_rs)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [apr_redis.c:1112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fredis%2Fapr_redis.c&lang=ru#line-1112)

  Источник: [apr_redis.h:352](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L352) · [apr_redis.h:356](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L356)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_11ab2d4c063bdbd4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\redis\redis_server_create`](../../docs/core_catalog/bindings/db.lm2#L16819)

  Создает новый object сервера. min, smax и max используются только при APR_HAS_THREADS.

  **Форма вызова [`apr_redis_server_create`](../../docs/core_catalog/bindings/db.lm2#L16819):**

  ```lm2
  db\redis\apr_util\redis_server_create(input_p input_host input_port input_min input_smax input_max input_ttl input_rwto input_ns)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [apr_redis.c:425](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fredis%2Fapr_redis.c&lang=ru#line-425)

  Источник: [apr_redis.h:216](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L216) · [apr_redis.h:230](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L230)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_412f78c8ad3acb3e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\redis\redis_set`](../../docs/core_catalog/bindings/db.lm2#L16964)

  Устанавливает значение по ключу на сервере

  **Форма вызова [`apr_redis_set`](../../docs/core_catalog/bindings/db.lm2#L16964):**

  ```lm2
  db\redis\apr_util\redis_set(input_rc input_key input_baton input_data_size input_flags)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [apr_redis.c:639](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fredis%2Fapr_redis.c&lang=ru#line-639)

  Источник: [apr_redis.h:268](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L268) · [apr_redis.h:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L276)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_80c8ecce28d0e018).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\redis\redis_setex`](../../docs/core_catalog/bindings/db.lm2#L16985)

  Устанавливает значение по ключу на сервере

  **Форма вызова [`apr_redis_setex`](../../docs/core_catalog/bindings/db.lm2#L16985):**

  ```lm2
  db\redis\apr_util\redis_setex(input_rc input_key input_baton input_data_size input_timeout input_flags)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [apr_redis.c:740](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fredis%2Fapr_redis.c&lang=ru#line-740)

  Источник: [apr_redis.h:282](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L282) · [apr_redis.h:291](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L291)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_0a2ec092cfb05510).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\redis\redis_stats`](../../docs/core_catalog/bindings/db.lm2#L16834)

  Запросить сервер для получения статистики

  **Форма вызова [`apr_redis_stats`](../../docs/core_catalog/bindings/db.lm2#L16834):**

  ```lm2
  db\redis\apr_util\redis_stats(input_rs input_p input_stats)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [apr_redis.c:1520](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fredis%2Fapr_redis.c&lang=ru#line-1520)

  Источник: [apr_redis.h:443](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L443) · [apr_redis.h:449](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L449)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_583fa44a8e49f382).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\redis\redis_version`](../../docs/core_catalog/bindings/db.lm2#L16857)

  Запросить версию сервера

  **Форма вызова [`apr_redis_version`](../../docs/core_catalog/bindings/db.lm2#L16857):**

  ```lm2
  db\redis\apr_util\redis_version(input_rs input_p input_baton)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [apr_redis.c:1221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fredis%2Fapr_redis.c&lang=ru#line-1221)

  Источник: [apr_redis.h:308](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L308) · [apr_redis.h:314](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L314)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_1dba297c8f4325cd).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

### Чтение чисел из диапазона

| Аргументы | Назначение и использование |
| --- | --- |
| `start`, `end`, `out`, `options` | Start/end ограничивают читаемый диапазон символов, out получает разобранное число float/double. Options задаёт правила распознавания численной записи. |

- [`db\redis\ffc_from_chars_double`](../../docs/core_catalog/bindings/db.lm2#L17805)

  При включении из модуля трансляции FFC_IMPL function критического пути API объявляются always_inline, поэтому GCC встраивает их в сайты вызовов в тот же TU. В TU, отличных от FFC_IMPL, объявления являются простыми extern.

  **Форма вызова [`ffc_from_chars_double`](../../docs/core_catalog/bindings/db.lm2#L17805):**

  ```lm2
  db\redis\hiredis\ffc_from_chars_double(input_start input_end input_out)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ffc.h:239](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/ffc.h#L239) · [ffc.h:254](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/ffc.h#L254)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_c20f64d947d812e6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\ffc_from_chars_double_options`](../../docs/core_catalog/bindings/db.lm2#L17821)

  **Форма вызова [`ffc_from_chars_double_options`](../../docs/core_catalog/bindings/db.lm2#L17821):**

  ```lm2
  db\redis\hiredis\ffc_from_chars_double_options(input_start input_end input_out input_options)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [ffc.h:3252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=ru#line-3252)

  Источник: [ffc.h:255](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/ffc.h#L255)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_9f6bb8556ee14c00).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\ffc_from_chars_float`](../../docs/core_catalog/bindings/db.lm2#L17849)

  **Форма вызова [`ffc_from_chars_float`](../../docs/core_catalog/bindings/db.lm2#L17849):**

  ```lm2
  db\redis\hiredis\ffc_from_chars_float(input_start input_end input_out)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ffc.h:263](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/ffc.h#L263)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_84adb41ef766db8e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\ffc_from_chars_float_options`](../../docs/core_catalog/bindings/db.lm2#L17865)

  **Форма вызова [`ffc_from_chars_float_options`](../../docs/core_catalog/bindings/db.lm2#L17865):**

  ```lm2
  db\redis\hiredis\ffc_from_chars_float_options(input_start input_end input_out input_options)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [ffc.h:3278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=ru#line-3278)

  Источник: [ffc.h:264](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/ffc.h#L264)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_f85d584416170f96).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

### Интеграция с циклами событий

| Аргументы | Назначение и использование |
| --- | --- |
| `ac` | Объект выбранного API: синхронный/асинхронный клиент, RESP-reader, клиент/сервер APR Redis или итератор. Он хранит состояние между вызовами. |
| `privdata`, `loop` | Callback, его пользовательские данные и цикл событий. Асинхронный клиент вызывает обработчик после события или получения ответа. |

- [`db\redis\redisAeAddWrite`](../../docs/core_catalog/bindings/db.lm2#L19746)

  **Форма вызова [`redisAeAddWrite`](../../docs/core_catalog/bindings/db.lm2#L19746):**

  ```lm2
  db\redis\hiredis\redisAeAddWrite(input_privdata)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [ae.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fae.h&lang=ru#line-77)

  Источник: [ae.h:77](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/ae.h#L77)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_a729ce022c8e7f65).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisAeAttach`](../../docs/core_catalog/bindings/db.lm2#L18254)

  **Форма вызова [`redisAeAttach`](../../docs/core_catalog/bindings/db.lm2#L18254):**

  ```lm2
  db\redis\hiredis\redisAeAttach(input_loop input_ac)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [ae.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fae.h&lang=ru#line-102)

  Источник: [ae.h:102](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/ae.h#L102)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_52bd84af92e0f68e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisAeCleanup`](../../docs/core_catalog/bindings/db.lm2#L19751)

  **Форма вызова [`redisAeCleanup`](../../docs/core_catalog/bindings/db.lm2#L19751):**

  ```lm2
  db\redis\hiredis\redisAeCleanup(input_privdata)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [ae.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fae.h&lang=ru#line-95)

  Источник: [ae.h:95](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/ae.h#L95)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_061c000d7963d72d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisAeDelWrite`](../../docs/core_catalog/bindings/db.lm2#L19761)

  **Форма вызова [`redisAeDelWrite`](../../docs/core_catalog/bindings/db.lm2#L19761):**

  ```lm2
  db\redis\hiredis\redisAeDelWrite(input_privdata)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [ae.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fae.h&lang=ru#line-86)

  Источник: [ae.h:86](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/ae.h#L86)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_bae0f1fffd9ea52f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisIvykisAddWrite`](../../docs/core_catalog/bindings/db.lm2#L19771)

  **Форма вызова [`redisIvykisAddWrite`](../../docs/core_catalog/bindings/db.lm2#L19771):**

  ```lm2
  db\redis\hiredis\redisIvykisAddWrite(input_privdata)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [ivykis.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fivykis.h&lang=ru#line-32)

  Источник: [ivykis.h:32](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/ivykis.h#L32)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_5344a5e34dddbe7a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisIvykisAttach`](../../docs/core_catalog/bindings/db.lm2#L20122)

  **Форма вызова [`redisIvykisAttach`](../../docs/core_catalog/bindings/db.lm2#L20122):**

  ```lm2
  db\redis\hiredis\redisIvykisAttach(input_ac)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [ivykis.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fivykis.h&lang=ru#line-49)

  Источник: [ivykis.h:49](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/ivykis.h#L49)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_803804b828958406).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisIvykisCleanup`](../../docs/core_catalog/bindings/db.lm2#L19776)

  **Форма вызова [`redisIvykisCleanup`](../../docs/core_catalog/bindings/db.lm2#L19776):**

  ```lm2
  db\redis\hiredis\redisIvykisCleanup(input_privdata)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [ivykis.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fivykis.h&lang=ru#line-42)

  Источник: [ivykis.h:42](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/ivykis.h#L42)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_ad04ea2705820db9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisIvykisDelWrite`](../../docs/core_catalog/bindings/db.lm2#L19786)

  **Форма вызова [`redisIvykisDelWrite`](../../docs/core_catalog/bindings/db.lm2#L19786):**

  ```lm2
  db\redis\hiredis\redisIvykisDelWrite(input_privdata)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [ivykis.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fivykis.h&lang=ru#line-37)

  Источник: [ivykis.h:37](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/ivykis.h#L37)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_2a420727fbda1435).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisLibevAddWrite`](../../docs/core_catalog/bindings/db.lm2#L19796)

  **Форма вызова [`redisLibevAddWrite`](../../docs/core_catalog/bindings/db.lm2#L19796):**

  ```lm2
  db\redis\hiredis\redisLibevAddWrite(input_privdata)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [libev.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibev.h&lang=ru#line-89)

  Источник: [libev.h:89](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libev.h#L89)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_0f5f29223203528c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisLibevAttach`](../../docs/core_catalog/bindings/db.lm2#L20006)

  **Форма вызова [`redisLibevAttach`](../../docs/core_catalog/bindings/db.lm2#L20006):**

  ```lm2
  db\redis\hiredis\redisLibevAttach(input_ac)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [libev.h:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibev.h&lang=ru#line-151)

  Источник: [libev.h:151](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libev.h#L151)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_d697c81ed25abb1d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisLibevCleanup`](../../docs/core_catalog/bindings/db.lm2#L19801)

  **Форма вызова [`redisLibevCleanup`](../../docs/core_catalog/bindings/db.lm2#L19801):**

  ```lm2
  db\redis\hiredis\redisLibevCleanup(input_privdata)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [libev.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibev.h&lang=ru#line-119)

  Источник: [libev.h:119](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libev.h#L119)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_9d87d56092f09fcd).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisLibevDelWrite`](../../docs/core_catalog/bindings/db.lm2#L19811)

  **Форма вызова [`redisLibevDelWrite`](../../docs/core_catalog/bindings/db.lm2#L19811):**

  ```lm2
  db\redis\hiredis\redisLibevDelWrite(input_privdata)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [libev.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibev.h&lang=ru#line-100)

  Источник: [libev.h:100](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libev.h#L100)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_fa768db5a9553699).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisLibevStopTimer`](../../docs/core_catalog/bindings/db.lm2#L19816)

  **Форма вызова [`redisLibevStopTimer`](../../docs/core_catalog/bindings/db.lm2#L19816):**

  ```lm2
  db\redis\hiredis\redisLibevStopTimer(input_privdata)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [libev.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibev.h&lang=ru#line-111)

  Источник: [libev.h:111](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libev.h#L111)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_d7e12583337ca943).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisLibhvAddWrite`](../../docs/core_catalog/bindings/db.lm2#L19851)

  **Форма вызова [`redisLibhvAddWrite`](../../docs/core_catalog/bindings/db.lm2#L19851):**

  ```lm2
  db\redis\hiredis\redisLibhvAddWrite(input_privdata)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [libhv.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibhv.h&lang=ru#line-35)

  Источник: [libhv.h:35](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libhv.h#L35)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_6964d195f2d3ff73).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisLibhvAttach`](../../docs/core_catalog/bindings/db.lm2#L18405)

  **Форма вызова [`redisLibhvAttach`](../../docs/core_catalog/bindings/db.lm2#L18405):**

  ```lm2
  db\redis\hiredis\redisLibhvAttach(input_ac input_loop)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [libhv.h:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibhv.h&lang=ru#line-87)

  Источник: [libhv.h:87](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libhv.h#L87)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_512c7fb10db7b3e9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisLibhvCleanup`](../../docs/core_catalog/bindings/db.lm2#L19856)

  **Форма вызова [`redisLibhvCleanup`](../../docs/core_catalog/bindings/db.lm2#L19856):**

  ```lm2
  db\redis\hiredis\redisLibhvCleanup(input_privdata)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [libhv.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibhv.h&lang=ru#line-45)

  Источник: [libhv.h:45](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libhv.h#L45)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_182d170259738625).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisLibhvDelWrite`](../../docs/core_catalog/bindings/db.lm2#L19866)

  **Форма вызова [`redisLibhvDelWrite`](../../docs/core_catalog/bindings/db.lm2#L19866):**

  ```lm2
  db\redis\hiredis\redisLibhvDelWrite(input_privdata)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [libhv.h:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibhv.h&lang=ru#line-40)

  Источник: [libhv.h:40](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libhv.h#L40)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_a83fa4edba7662e2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisLibuvAddWrite`](../../docs/core_catalog/bindings/db.lm2#L19876)

  **Форма вызова [`redisLibuvAddWrite`](../../docs/core_catalog/bindings/db.lm2#L19876):**

  ```lm2
  db\redis\hiredis\redisLibuvAddWrite(input_privdata)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [libuv.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibuv.h&lang=ru#line-56)

  Источник: [libuv.h:56](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libuv.h#L56)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_9ee686d3535eca00).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisLibuvAttach`](../../docs/core_catalog/bindings/db.lm2#L18547)

  **Форма вызова [`redisLibuvAttach`](../../docs/core_catalog/bindings/db.lm2#L18547):**

  ```lm2
  db\redis\hiredis\redisLibuvAttach(input_ac input_loop)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [libuv.h:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibuv.h&lang=ru#line-141)

  Источник: [libuv.h:141](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libuv.h#L141)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_0903a6bfd11a53df).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisLibuvCleanup`](../../docs/core_catalog/bindings/db.lm2#L19881)

  **Форма вызова [`redisLibuvCleanup`](../../docs/core_catalog/bindings/db.lm2#L19881):**

  ```lm2
  db\redis\hiredis\redisLibuvCleanup(input_privdata)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [libuv.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibuv.h&lang=ru#line-130)

  Источник: [libuv.h:130](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libuv.h#L130)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_876b7bc4111d9397).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisLibuvDelWrite`](../../docs/core_catalog/bindings/db.lm2#L19891)

  **Форма вызова [`redisLibuvDelWrite`](../../docs/core_catalog/bindings/db.lm2#L19891):**

  ```lm2
  db\redis\hiredis\redisLibuvDelWrite(input_privdata)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [libuv.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibuv.h&lang=ru#line-69)

  Источник: [libuv.h:69](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libuv.h#L69)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_fc56578a3e0ac071).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

### Контекст, параметры и вспомогательные операции

| Аргументы | Назначение и использование |
| --- | --- |
| `c`, `ht`, `ac`, `iter`, `redisAsyncCtx` | Объект выбранного API: синхронный/асинхронный клиент, RESP-reader, клиент/сервер APR Redis или итератор. Он хранит состояние между вызовами. |
| `sockfd`, `fd`, `node`, `service` | Адрес сервера, локальный адрес или путь Unix-сокета. fd/sockfd передают уже открытый сокет; addrlen задаёт размер структуры адреса. |
| `interval`, `flags`, `interval_ms`, `timeout_` | Настройки соединения и ожидания. tv/timeout используют предусмотренную API структуру времени, interval_ms — миллисекунды, usec — микросекунды; маски событий выбирают чтение/запись. |
| `privdata`, `data`, `callback`, `privDataPtr`, `user_data`, `runLoop` | Callback, его пользовательские данные и цикл событий. Асинхронный клиент вызывает обработчик после события или получения ответа. |
| `key`, `source`, `buf`, `size`, `len`, `str`, `val`, `type` | Ключ/значение таблицы, байтовый диапазон либо параметр сокета. Настройку сокета задают уровнем, именем, значением и размером значения. |

- [`db\redis\c99_snprintf`](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_cafc2c3b84540eff)

  **Форма вызова `c99_snprintf`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация в заголовке:** [win32.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fwin32.h&lang=ru#line-38)

  Источник: [win32.h:38](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/win32.h#L38)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_cafc2c3b84540eff).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\c99_vsnprintf`](../../docs/core_catalog/bindings/db.lm2#L18270)

  **Форма вызова [`c99_vsnprintf`](../../docs/core_catalog/bindings/db.lm2#L18270):**

  ```lm2
  db\redis\hiredis\c99_vsnprintf(input_str input_size input_format input_ap)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [win32.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fwin32.h&lang=ru#line-26)

  Источник: [win32.h:26](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/win32.h#L26)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_45d67b73f59a1b65).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\dictAdd`](../../docs/core_catalog/bindings/db.lm2#L18333)

  Добавить элемент в целевую hash table

  **Форма вызова [`dictAdd`](../../docs/core_catalog/bindings/db.lm2#L18333):**

  ```lm2
  db\redis\hiredis\dictAdd(input_ht input_key input_val)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [dict.c:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fdict.c&lang=ru#line-141)

  Источник: [dict.c:140](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/dict.c#L140) · [dict.h:117](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/dict.h#L117)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_6c985de3d60a1217).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\dictCreate`](../../docs/core_catalog/bindings/db.lm2#L18294)

  Создайте новую hash table

  **Форма вызова [`dictCreate`](../../docs/core_catalog/bindings/db.lm2#L18294):**

  ```lm2
  db\redis\hiredis\dictCreate(input_type input_privDataPtr)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [dict.c:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fdict.c&lang=ru#line-74)

  Источник: [dict.c:73](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/dict.c#L73) · [dict.h:115](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/dict.h#L115)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_b88b58751d0c0b8d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\dictDelete`](../../docs/core_catalog/bindings/db.lm2#L18307)

  Найти и удалить элемент

  **Форма вызова [`dictDelete`](../../docs/core_catalog/bindings/db.lm2#L18307):**

  ```lm2
  db\redis\hiredis\dictDelete(input_ht input_key)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [dict.c:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fdict.c&lang=ru#line-194)

  Источник: [dict.c:193](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/dict.c#L193) · [dict.h:119](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/dict.h#L119)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_84f36d21d82a24e4).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\dictExpand`](../../docs/core_catalog/bindings/db.lm2#L18355)

  Разверните или создайте хеш-таблицу

  **Форма вызова [`dictExpand`](../../docs/core_catalog/bindings/db.lm2#L18355):**

  ```lm2
  db\redis\hiredis\dictExpand(input_ht input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [dict.c:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fdict.c&lang=ru#line-92)

  Источник: [dict.c:91](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/dict.c#L91) · [dict.h:116](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/dict.h#L116)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_eab6179b517c14eb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\dictFind`](../../docs/core_catalog/bindings/db.lm2#L18318)

  **Форма вызова [`dictFind`](../../docs/core_catalog/bindings/db.lm2#L18318):**

  ```lm2
  db\redis\hiredis\dictFind(input_ht input_key)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [dict.c:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fdict.c&lang=ru#line-255)

  Источник: [dict.h:121](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/dict.h#L121)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_44143ce98ef4e967).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\dictGenHashFunction`](../../docs/core_catalog/bindings/db.lm2#L18009)

  API

  **Форма вызова [`dictGenHashFunction`](../../docs/core_catalog/bindings/db.lm2#L18009):**

  ```lm2
  db\redis\hiredis\dictGenHashFunction(input_buf input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [dict.c:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fdict.c&lang=ru#line-54)

  Источник: [dict.c:52](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/dict.c#L52) · [dict.h:113](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/dict.h#L113)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_b61fc4bffd70b419).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\dictInitIterator`](../../docs/core_catalog/bindings/db.lm2#L18281)

  **Форма вызова [`dictInitIterator`](../../docs/core_catalog/bindings/db.lm2#L18281):**

  ```lm2
  db\redis\hiredis\dictInitIterator(input_iter input_ht)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [dict.c:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fdict.c&lang=ru#line-270)

  Источник: [dict.h:122](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/dict.h#L122)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_8674c7657b82480d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\dictNext`](../../docs/core_catalog/bindings/db.lm2#L20083)

  **Форма вызова [`dictNext`](../../docs/core_catalog/bindings/db.lm2#L20083):**

  ```lm2
  db\redis\hiredis\dictNext(input_iter)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [dict.c:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fdict.c&lang=ru#line-277)

  Источник: [dict.h:123](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/dict.h#L123)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_1222f651ba47fe69).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\dictRelease`](../../docs/core_catalog/bindings/db.lm2#L20073)

  Очистить и освободить hash table

  **Форма вызова [`dictRelease`](../../docs/core_catalog/bindings/db.lm2#L20073):**

  ```lm2
  db\redis\hiredis\dictRelease(input_ht)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [dict.c:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fdict.c&lang=ru#line-250)

  Источник: [dict.c:249](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/dict.c#L249) · [dict.h:120](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/dict.h#L120)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_eec8535436eb8863).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\dictReplace`](../../docs/core_catalog/bindings/db.lm2#L18342)

  Добавьте элемент, отбросив старый, если ключ уже существует. Верните 1, если ключ был добавлен с нуля, 0, если элемент с таким ключом уже существовал, а dictReplace() только что выполнил операцию обновления значения.

  **Форма вызова [`dictReplace`](../../docs/core_catalog/bindings/db.lm2#L18342):**

  ```lm2
  db\redis\hiredis\dictReplace(input_ht input_key input_val)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [dict.c:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fdict.c&lang=ru#line-169)

  Источник: [dict.c:165](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/dict.c#L165) · [dict.h:118](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/dict.h#L118)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_e0afef6809a7fa0e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\on_timer_close`](../../docs/core_catalog/bindings/db.lm2#L20328)

  **Форма вызова [`on_timer_close`](../../docs/core_catalog/bindings/db.lm2#L20328):**

  ```lm2
  db\redis\hiredis\on_timer_close(input_handle)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [libuv.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibuv.h&lang=ru#line-81)

  Источник: [libuv.h:81](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libuv.h#L81)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_e0726c60d4af8a88).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisCheckSocketError`](../../docs/core_catalog/bindings/db.lm2#L20199)

  **Форма вызова [`redisCheckSocketError`](../../docs/core_catalog/bindings/db.lm2#L20199):**

  ```lm2
  db\redis\hiredis\redisCheckSocketError(input_c)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [net.c:433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fnet.c&lang=ru#line-433)

  Источник: [net.h:44](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/net.h#L44)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_559ad4b4f88b4b10).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisEnableKeepAlive`](../../docs/core_catalog/bindings/db.lm2#L20205)

  Включите соединение KeepAlive.

  **Форма вызова [`redisEnableKeepAlive`](../../docs/core_catalog/bindings/db.lm2#L20205):**

  ```lm2
  db\redis\hiredis\redisEnableKeepAlive(input_c)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [hiredis.c:962](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-962)

  Источник: [hiredis.c:961](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.c#L961) · [hiredis.h:325](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L325)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_955be16b68d646f4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis: redisEnableKeepAlive](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L325)

- [`db\redis\redisEnableKeepAliveWithInterval`](../../docs/core_catalog/bindings/db.lm2#L18686)

  **Форма вызова [`redisEnableKeepAliveWithInterval`](../../docs/core_catalog/bindings/db.lm2#L18686):**

  ```lm2
  db\redis\hiredis\redisEnableKeepAliveWithInterval(input_c input_interval)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [hiredis.c:957](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-957)

  Источник: [hiredis.h:326](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L326)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_7f76854790dd2ded).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis: redisEnableKeepAliveWithInterval](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L326)

- [`db\redis\redisKeepAlive`](../../docs/core_catalog/bindings/db.lm2#L18692)

  **Форма вызова [`redisKeepAlive`](../../docs/core_catalog/bindings/db.lm2#L18692):**

  ```lm2
  db\redis\hiredis\redisKeepAlive(input_c input_interval)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [net.c:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fnet.c&lang=ru#line-201)

  Источник: [net.h:51](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/net.h#L51)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_1a890f2e8ae171a5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisMacOSAddWrite`](../../docs/core_catalog/bindings/db.lm2#L19901)

  **Форма вызова [`redisMacOSAddWrite`](../../docs/core_catalog/bindings/db.lm2#L19901):**

  ```lm2
  db\redis\hiredis\redisMacOSAddWrite(input_privdata)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [macosx.h:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fmacosx.h&lang=ru#line-73)

  Источник: [macosx.h:73](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/macosx.h#L73)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_2695bb2b37d2fcd6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisMacOSAttach`](../../docs/core_catalog/bindings/db.lm2#L18367)

  **Форма вызова [`redisMacOSAttach`](../../docs/core_catalog/bindings/db.lm2#L18367):**

  ```lm2
  db\redis\hiredis\redisMacOSAttach(input_redisAsyncCtx input_runLoop)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [macosx.h:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fmacosx.h&lang=ru#line-105)

  Источник: [macosx.h:105](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/macosx.h#L105)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_16f3d21c09ed15a4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisMacOSCleanup`](../../docs/core_catalog/bindings/db.lm2#L19906)

  **Форма вызова [`redisMacOSCleanup`](../../docs/core_catalog/bindings/db.lm2#L19906):**

  ```lm2
  db\redis\hiredis\redisMacOSCleanup(input_privdata)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [macosx.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fmacosx.h&lang=ru#line-83)

  Источник: [macosx.h:83](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/macosx.h#L83)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_2a6f21834bd8d1de).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisMacOSDelWrite`](../../docs/core_catalog/bindings/db.lm2#L19916)

  **Форма вызова [`redisMacOSDelWrite`](../../docs/core_catalog/bindings/db.lm2#L19916):**

  ```lm2
  db\redis\hiredis\redisMacOSDelWrite(input_privdata)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [macosx.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fmacosx.h&lang=ru#line-78)

  Источник: [macosx.h:78](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/macosx.h#L78)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_cf81fd622f32f667).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisModuleAddWrite`](../../docs/core_catalog/bindings/db.lm2#L19926)

  **Форма вызова [`redisModuleAddWrite`](../../docs/core_catalog/bindings/db.lm2#L19926):**

  ```lm2
  db\redis\hiredis\redisModuleAddWrite(input_privdata)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [redismoduleapi.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fredismoduleapi.h&lang=ru#line-52)

  Источник: [redismoduleapi.h:52](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/redismoduleapi.h#L52)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_9eb677e93dfe3e5e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisModuleAttach`](../../docs/core_catalog/bindings/db.lm2#L18393)

  **Форма вызова [`redisModuleAttach`](../../docs/core_catalog/bindings/db.lm2#L18393):**

  ```lm2
  db\redis\hiredis\redisModuleAttach(input_ac input_module_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [redismoduleapi.h:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fredismoduleapi.h&lang=ru#line-113)

  Источник: [redismoduleapi.h:113](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/redismoduleapi.h#L113)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_e0f05508d838d2e2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisModuleCleanup`](../../docs/core_catalog/bindings/db.lm2#L19931)

  **Форма вызова [`redisModuleCleanup`](../../docs/core_catalog/bindings/db.lm2#L19931):**

  ```lm2
  db\redis\hiredis\redisModuleCleanup(input_privdata)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [redismoduleapi.h:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fredismoduleapi.h&lang=ru#line-76)

  Источник: [redismoduleapi.h:76](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/redismoduleapi.h#L76)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_57cf7dc4da8adab9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisModuleCompatibilityCheck`](../../docs/core_catalog/bindings/db.lm2#L19485)

  Проверьте, совместима ли версия Redis с адаптером.

  **Форма вызова [`redisModuleCompatibilityCheck`](../../docs/core_catalog/bindings/db.lm2#L19485):**

  ```lm2
  db\redis\hiredis\redisModuleCompatibilityCheck()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация в заголовке:** [redismoduleapi.h:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fredismoduleapi.h&lang=ru#line-103)

  Источник: [redismoduleapi.h:102](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/redismoduleapi.h#L102) · [redismoduleapi.h:103](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/redismoduleapi.h#L103)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_512bbb171abeae85).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisModuleDelWrite`](../../docs/core_catalog/bindings/db.lm2#L19941)

  **Форма вызова [`redisModuleDelWrite`](../../docs/core_catalog/bindings/db.lm2#L19941):**

  ```lm2
  db\redis\hiredis\redisModuleDelWrite(input_privdata)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [redismoduleapi.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fredismoduleapi.h&lang=ru#line-60)

  Источник: [redismoduleapi.h:60](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/redismoduleapi.h#L60)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_e1f7947ecaa73fd3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisModuleStopTimer`](../../docs/core_catalog/bindings/db.lm2#L19946)

  **Форма вызова [`redisModuleStopTimer`](../../docs/core_catalog/bindings/db.lm2#L19946):**

  ```lm2
  db\redis\hiredis\redisModuleStopTimer(input_privdata)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [redismoduleapi.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fredismoduleapi.h&lang=ru#line-68)

  Источник: [redismoduleapi.h:68](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/redismoduleapi.h#L68)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_b45cf12e162eb917).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisNetClose`](../../docs/core_catalog/bindings/db.lm2#L20247)

  **Форма вызова [`redisNetClose`](../../docs/core_catalog/bindings/db.lm2#L20247):**

  ```lm2
  db\redis\hiredis\redisNetClose(input_c)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [net.c:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fnet.c&lang=ru#line-76)

  Источник: [net.h:40](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/net.h#L40)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_c8c1f4162486ba59).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisNetWrite`](../../docs/core_catalog/bindings/db.lm2#L20225)

  **Форма вызова [`redisNetWrite`](../../docs/core_catalog/bindings/db.lm2#L20225):**

  ```lm2
  db\redis\hiredis\redisNetWrite(input_c)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [net.c:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fnet.c&lang=ru#line-105)

  Источник: [net.h:42](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/net.h#L42)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_34fec9fb989d494c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisSetTcpNoDelay`](../../docs/core_catalog/bindings/db.lm2#L20216)

  **Форма вызова [`redisSetTcpNoDelay`](../../docs/core_catalog/bindings/db.lm2#L20216):**

  ```lm2
  db\redis\hiredis\redisSetTcpNoDelay(input_c)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [net.c:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fnet.c&lang=ru#line-255)

  Источник: [net.h:54](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/net.h#L54)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_45f0944409996f9b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redis_source_add_write`](../../docs/core_catalog/bindings/db.lm2#L17530)

  **Форма вызова [`redis_source_add_write`](../../docs/core_catalog/bindings/db.lm2#L17530):**

  ```lm2
  db\redis\hiredis\redis_source_add_write(input_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [glib.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fglib.h&lang=ru#line-35)

  Источник: [glib.h:35](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/glib.h#L35)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_4add2314b4811bfb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redis_source_check`](../../docs/core_catalog/bindings/db.lm2#L20016)

  **Форма вызова [`redis_source_check`](../../docs/core_catalog/bindings/db.lm2#L20016):**

  ```lm2
  db\redis\hiredis\redis_source_check(input_source)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [glib.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fglib.h&lang=ru#line-81)

  Источник: [glib.h:81](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/glib.h#L81)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_d79dc39de175364d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redis_source_cleanup`](../../docs/core_catalog/bindings/db.lm2#L17535)

  **Форма вызова [`redis_source_cleanup`](../../docs/core_catalog/bindings/db.lm2#L17535):**

  ```lm2
  db\redis\hiredis\redis_source_cleanup(input_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [glib.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fglib.h&lang=ru#line-53)

  Источник: [glib.h:53](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/glib.h#L53)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_34b877c2c0ab18a9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redis_source_del_write`](../../docs/core_catalog/bindings/db.lm2#L17545)

  **Форма вызова [`redis_source_del_write`](../../docs/core_catalog/bindings/db.lm2#L17545):**

  ```lm2
  db\redis\hiredis\redis_source_del_write(input_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [glib.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fglib.h&lang=ru#line-44)

  Источник: [glib.h:44](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/glib.h#L44)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_c447784ef3bbdf40).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redis_source_dispatch`](../../docs/core_catalog/bindings/db.lm2#L18110)

  **Форма вызова [`redis_source_dispatch`](../../docs/core_catalog/bindings/db.lm2#L18110):**

  ```lm2
  db\redis\hiredis\redis_source_dispatch(input_source input_callback input_user_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [glib.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fglib.h&lang=ru#line-88)

  Источник: [glib.h:88](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/glib.h#L88)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_d6ba2717bf01f030).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redis_source_finalize`](../../docs/core_catalog/bindings/db.lm2#L20024)

  **Форма вызова [`redis_source_finalize`](../../docs/core_catalog/bindings/db.lm2#L20024):**

  ```lm2
  db\redis\hiredis\redis_source_finalize(input_source)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [glib.h:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fglib.h&lang=ru#line-112)

  Источник: [glib.h:112](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/glib.h#L112)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_058192825da3ede6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redis_source_new`](../../docs/core_catalog/bindings/db.lm2#L20136)

  **Форма вызова [`redis_source_new`](../../docs/core_catalog/bindings/db.lm2#L20136):**

  ```lm2
  db\redis\hiredis\redis_source_new(input_ac)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [glib.h:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fglib.h&lang=ru#line-123)

  Источник: [glib.h:123](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/glib.h#L123)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_ff9f3f142ed2ba79).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redis_source_prepare`](../../docs/core_catalog/bindings/db.lm2#L18122)

  **Форма вызова [`redis_source_prepare`](../../docs/core_catalog/bindings/db.lm2#L18122):**

  ```lm2
  db\redis\hiredis\redis_source_prepare(input_source input_timeout_)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [glib.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fglib.h&lang=ru#line-72)

  Источник: [glib.h:72](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/glib.h#L72)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_93d55d746da9d125).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\win32_close`](../../docs/core_catalog/bindings/db.lm2#L17237)

  **Форма вызова [`win32_close`](../../docs/core_catalog/bindings/db.lm2#L17237):**

  ```lm2
  db\redis\hiredis\win32_close(input_fd)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sockcompat.c:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsockcompat.c&lang=ru#line-240)

  Источник: [sockcompat.h:69](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sockcompat.h#L69)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_a7762eb72fa5f09e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\win32_gai_strerror`](../../docs/core_catalog/bindings/db.lm2#L17608)

  **Форма вызова [`win32_gai_strerror`](../../docs/core_catalog/bindings/db.lm2#L17608):**

  ```lm2
  db\redis\hiredis\win32_gai_strerror(input_errcode)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sockcompat.c:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsockcompat.c&lang=ru#line-134)

  Источник: [sockcompat.h:61](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sockcompat.h#L61)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_6a67ff95e916f58c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\win32_getaddrinfo`](../../docs/core_catalog/bindings/db.lm2#L17789)

  Эмулируем те части socket BSD API, которые нам нужны (переопределяем подписи Winsock).

  **Форма вызова [`win32_getaddrinfo`](../../docs/core_catalog/bindings/db.lm2#L17789):**

  ```lm2
  db\redis\hiredis\win32_getaddrinfo(input_node input_service input_hints input_res)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sockcompat.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsockcompat.c&lang=ru#line-115)

  Источник: [sockcompat.h:59](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sockcompat.h#L59) · [sockcompat.h:60](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sockcompat.h#L60)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_5101ecdadc8fa69f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\win32_getsockopt`](../../docs/core_catalog/bindings/db.lm2#L17700)

  **Форма вызова [`win32_getsockopt`](../../docs/core_catalog/bindings/db.lm2#L17700):**

  ```lm2
  db\redis\hiredis\win32_getsockopt(input_sockfd input_level input_optname input_optval input_optlen)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sockcompat.c:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsockcompat.c&lang=ru#line-198)

  Источник: [sockcompat.h:67](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sockcompat.h#L67)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_3b181a98bef1d52c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\win32_ioctl`](../../docs/core_catalog/bindings/db.lm2#L17751)

  **Форма вызова [`win32_ioctl`](../../docs/core_catalog/bindings/db.lm2#L17751):**

  ```lm2
  db\redis\hiredis\win32_ioctl(input_fd input_request input_argp)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sockcompat.c:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsockcompat.c&lang=ru#line-165)

  Источник: [sockcompat.h:64](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sockcompat.h#L64)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_c7627eb20901d8dc).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\win32_recv`](../../docs/core_catalog/bindings/db.lm2#L17716)

  **Форма вызова [`win32_recv`](../../docs/core_catalog/bindings/db.lm2#L17716):**

  ```lm2
  db\redis\hiredis\win32_recv(input_sockfd input_buf input_len input_flags)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sockcompat.c:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsockcompat.c&lang=ru#line-246)

  Источник: [sockcompat.h:70](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sockcompat.h#L70)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_fec60fdb93692e5e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\win32_redisKeepAlive`](../../docs/core_catalog/bindings/db.lm2#L17664)

  **Форма вызова [`win32_redisKeepAlive`](../../docs/core_catalog/bindings/db.lm2#L17664):**

  ```lm2
  db\redis\hiredis\win32_redisKeepAlive(input_sockfd input_interval_ms)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sockcompat.c:264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsockcompat.c&lang=ru#line-264)

  Источник: [sockcompat.h:75](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sockcompat.h#L75)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_6cafc390fc89a60a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\win32_send`](../../docs/core_catalog/bindings/db.lm2#L17652)

  **Форма вызова [`win32_send`](../../docs/core_catalog/bindings/db.lm2#L17652):**

  ```lm2
  db\redis\hiredis\win32_send(input_sockfd input_buf input_len input_flags)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sockcompat.c:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsockcompat.c&lang=ru#line-252)

  Источник: [sockcompat.h:71](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sockcompat.h#L71)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_3494eb43032b7283).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\win32_setsockopt`](../../docs/core_catalog/bindings/db.lm2#L17682)

  **Форма вызова [`win32_setsockopt`](../../docs/core_catalog/bindings/db.lm2#L17682):**

  ```lm2
  db\redis\hiredis\win32_setsockopt(input_sockfd input_level input_optname input_optval input_optlen)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sockcompat.c:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsockcompat.c&lang=ru#line-227)

  Источник: [sockcompat.h:68](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sockcompat.h#L68)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_397aa8afc2818807).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\win32_socket`](../../docs/core_catalog/bindings/db.lm2#L17599)

  **Форма вызова [`win32_socket`](../../docs/core_catalog/bindings/db.lm2#L17599):**

  ```lm2
  db\redis\hiredis\win32_socket(input_domain input_type input_protocol)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sockcompat.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsockcompat.c&lang=ru#line-153)

  Источник: [sockcompat.h:63](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sockcompat.h#L63)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_65f8b3864284898b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

[Все группы операторов](../operators.ru.md)
