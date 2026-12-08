# Redis access

Redis access — the Apache APR-util and hiredis libraries.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `db\redis`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| hiredis | [Help](../../docs/core_catalog/bindings/databases_hiredis.help.lm2) | [Adapters](../../docs/core_catalog/bindings/db.lm2#L17109) | Redis/RESP formatting, incremental parsing and connection helpers. |
| Apache APR-util | [Help](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lm2) | [Adapters](../../docs/core_catalog/bindings/db.lm2#L16609) | Additional APR services: encoding, containers, XML and data access. |

## Contents

- [Connections and options](#purpose-connection)
- [Commands and arguments](#purpose-commands)
- [Replies and protocol parsing](#purpose-replies)
- [Asynchronous events and callbacks](#purpose-async)
- [Strings and buffers](#purpose-strings)
- [Support operations](#purpose-resources)

<a id="purpose-connection"></a>
## Connections and options

A synchronous context waits for command replies. An asynchronous context attaches to an event loop; callbacks report connection, disconnection and replies.

### Asynchronous connections

| Arguments | Meaning and use |
| --- | --- |
| `ac`, `c` | The selected API object: synchronous/asynchronous client, RESP reader, APR Redis client/server or iterator. It retains state between calls. |
| `ip`, `port`, `source_addr`, `path` | A server/local address or Unix-socket path. fd/sockfd supplies an open socket; addrlen specifies the address-structure size. |
| `tv`, `timeout`, `usec`, `options`, `revents` | Connection/wait settings. tv/timeout uses the time representation defined by the API, interval_ms uses milliseconds and usec uses microseconds; event masks select reads/writes. |
| `privdata`, `fn`, `userdata` | A callback, its user data and the event loop. The asynchronous client invokes the handler after an event or reply. |

- [`db\redis\redisAsyncConnect`](../../docs/core_catalog/bindings/db.lm2#L17889)

  **Upstream usage excerpt:**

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

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: BSD-3-Clause. Execution: NOT_RUN. Source prerequisites: Redis на 127.0.0.1:6379; значение для SET берётся из последнего argv.

  **Call shape [`redisAsyncConnect`](../../docs/core_catalog/bindings/db.lm2#L17889):**

  ```lm2
  db\redis\hiredis\redisAsyncConnect(input_ip input_port)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [async.c:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.c&lang=en#line-201)

  Source: [async.h:120](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L120) · [example-poll.c:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/hiredis/examples/example-poll.c#L45)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_0c4e7861afb94ae4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Asynchronous I/O](https://en.wikipedia.org/wiki/Asynchronous_I/O) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis: redisAsyncConnect](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L120)

- [`db\redis\redisAsyncConnectBind`](../../docs/core_catalog/bindings/db.lm2#L17922)

  **Call shape [`redisAsyncConnectBind`](../../docs/core_catalog/bindings/db.lm2#L17922):**

  ```lm2
  db\redis\hiredis\redisAsyncConnectBind(input_ip input_port input_source_addr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [async.c:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.c&lang=en#line-207)

  Source: [async.h:121](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L121)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_83edad76e9bec3a1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Asynchronous I/O](https://en.wikipedia.org/wiki/Asynchronous_I/O) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis: redisAsyncConnectBind](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L121)

- [`db\redis\redisAsyncConnectBindWithReuse`](../../docs/core_catalog/bindings/db.lm2#L17929)

  **Call shape [`redisAsyncConnectBindWithReuse`](../../docs/core_catalog/bindings/db.lm2#L17929):**

  ```lm2
  db\redis\hiredis\redisAsyncConnectBindWithReuse(input_ip input_port input_source_addr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [async.c:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.c&lang=en#line-215)

  Source: [async.h:122](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L122)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_09de4a221fa36d19).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Asynchronous I/O](https://en.wikipedia.org/wiki/Asynchronous_I/O) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis: redisAsyncConnectBindWithReuse](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L122)

- [`db\redis\redisAsyncConnectUnix`](../../docs/core_catalog/bindings/db.lm2#L17267)

  **Call shape [`redisAsyncConnectUnix`](../../docs/core_catalog/bindings/db.lm2#L17267):**

  ```lm2
  db\redis\hiredis\redisAsyncConnectUnix(input_path)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [async.c:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.c&lang=en#line-224)

  Source: [async.h:124](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L124)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_1ecfffa584a16868).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Asynchronous I/O](https://en.wikipedia.org/wiki/Asynchronous_I/O) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis: redisAsyncConnectUnix](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L124)

- [`db\redis\redisAsyncConnectWithOptions`](../../docs/core_catalog/bindings/db.lm2#L20054)

  Functions that proxy to hiredis

  **Call shape [`redisAsyncConnectWithOptions`](../../docs/core_catalog/bindings/db.lm2#L20054):**

  ```lm2
  db\redis\hiredis\redisAsyncConnectWithOptions(input_options)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [async.c:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.c&lang=en#line-172)

  Source: [async.h:118](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L118) · [async.h:119](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L119)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_6ec48896532c5ceb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Asynchronous I/O](https://en.wikipedia.org/wiki/Asynchronous_I/O) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis: redisAsyncConnectWithOptions](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L119)

- [`db\redis\redisAsyncDisconnect`](../../docs/core_catalog/bindings/db.lm2#L20148)

  Tries to do a clean disconnect from Redis, meaning it stops new commands from being issued, but tries to flush the output buffer and execute callbacks for all remaining replies. When this function is called from a callback, there might be more replies and we can safely defer disconnecting to redisProcessCallbacks(). Otherwise, we can only disconnect immediately when there are no pending callbacks.

  **Upstream usage excerpt:**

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

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: BSD-3-Clause. Execution: NOT_RUN. Source prerequisites: Redis на 127.0.0.1:6379; значение для SET берётся из последнего argv.

  **Call shape [`redisAsyncDisconnect`](../../docs/core_catalog/bindings/db.lm2#L20148):**

  ```lm2
  db\redis\hiredis\redisAsyncDisconnect(input_ac)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [async.c:460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.c&lang=en#line-460)

  Source: [async.c:454](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.c#L454) · [async.h:131](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L131)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_58e2fd3c29629174).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Asynchronous I/O](https://en.wikipedia.org/wiki/Asynchronous_I/O) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis: redisAsyncDisconnect](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L131)

- [`db\redis\redisAsyncHandleTimeout`](../../docs/core_catalog/bindings/db.lm2#L20167)

  **Call shape [`redisAsyncHandleTimeout`](../../docs/core_catalog/bindings/db.lm2#L20167):**

  ```lm2
  db\redis\hiredis\redisAsyncHandleTimeout(input_ac)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [async.c:776](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.c&lang=en#line-776)

  Source: [async.h:137](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L137)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_4c8f658626d0a607).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Asynchronous I/O](https://en.wikipedia.org/wiki/Asynchronous_I/O) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis: redisAsyncHandleTimeout](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L137)

- [`db\redis\redisAsyncSetConnectCallback`](../../docs/core_catalog/bindings/db.lm2#L18487)

  **Upstream usage excerpt:**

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

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: BSD-3-Clause. Execution: NOT_RUN. Source prerequisites: Redis на 127.0.0.1:6379; значение для SET берётся из последнего argv.

  **Call shape [`redisAsyncSetConnectCallback`](../../docs/core_catalog/bindings/db.lm2#L18487):**

  ```lm2
  db\redis\hiredis\redisAsyncSetConnectCallback(input_ac input_fn)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [async.c:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.c&lang=en#line-252)

  Source: [async.h:125](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L125) · [example-poll.c:53](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/hiredis/examples/example-poll.c#L53)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_ef18b315062a682b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Asynchronous I/O](https://en.wikipedia.org/wiki/Asynchronous_I/O) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis: redisAsyncSetConnectCallback](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L125)

- [`db\redis\redisAsyncSetConnectCallbackNC`](../../docs/core_catalog/bindings/db.lm2#L18499)

  **Call shape [`redisAsyncSetConnectCallbackNC`](../../docs/core_catalog/bindings/db.lm2#L18499):**

  ```lm2
  db\redis\hiredis\redisAsyncSetConnectCallbackNC(input_ac input_fn)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [async.c:256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.c&lang=en#line-256)

  Source: [async.h:126](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L126)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_dd0ed4396cfc86f6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Asynchronous I/O](https://en.wikipedia.org/wiki/Asynchronous_I/O) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis: redisAsyncSetConnectCallbackNC](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L126)

- [`db\redis\redisAsyncSetDisconnectCallback`](../../docs/core_catalog/bindings/db.lm2#L18511)

  **Upstream usage excerpt:**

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

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: BSD-3-Clause. Execution: NOT_RUN. Source prerequisites: Redis на 127.0.0.1:6379; значение для SET берётся из последнего argv.

  **Call shape [`redisAsyncSetDisconnectCallback`](../../docs/core_catalog/bindings/db.lm2#L18511):**

  ```lm2
  db\redis\hiredis\redisAsyncSetDisconnectCallback(input_ac input_fn)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [async.c:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.c&lang=en#line-260)

  Source: [async.h:127](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L127) · [example-poll.c:54](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/hiredis/examples/example-poll.c#L54)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_06aaf1ab1be2401e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Asynchronous I/O](https://en.wikipedia.org/wiki/Asynchronous_I/O) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis: redisAsyncSetDisconnectCallback](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L127)

- [`db\redis\redisAsyncSetTimeout`](../../docs/core_catalog/bindings/db.lm2#L18559)

  **Call shape [`redisAsyncSetTimeout`](../../docs/core_catalog/bindings/db.lm2#L18559):**

  ```lm2
  db\redis\hiredis\redisAsyncSetTimeout(input_ac input_tv)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [async.c:1017](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.c&lang=en#line-1017)

  Source: [async.h:130](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L130)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_2e09b5ef036246fd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Asynchronous I/O](https://en.wikipedia.org/wiki/Asynchronous_I/O) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis: redisAsyncSetTimeout](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L130)

- [`db\redis\redisConnectUnixWithTimeout`](../../docs/core_catalog/bindings/db.lm2#L17877)

  **Upstream usage excerpt:**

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

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: BSD-3-Clause. Execution: NOT_RUN. Source prerequisites: Redis по host/port либо Unix socket; по умолчанию 127.0.0.1:6379.

  **Call shape [`redisConnectUnixWithTimeout`](../../docs/core_catalog/bindings/db.lm2#L17877):**

  ```lm2
  db\redis\hiredis\redisConnectUnixWithTimeout(input_path input_tv)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [hiredis.c:929](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=en#line-929)

  Source: [hiredis.h:308](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L308) · [example.c:76](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/hiredis/examples/example.c#L76)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_3b8a2746a2ea4b2f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis: redisConnectUnixWithTimeout](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L308)

- [`db\redis\redisConnectWithTimeout`](../../docs/core_catalog/bindings/db.lm2#L17983)

  **Upstream usage excerpt:**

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

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: BSD-3-Clause. Execution: NOT_RUN. Source prerequisites: Redis по host/port либо Unix socket; по умолчанию 127.0.0.1:6379.

  **Call shape [`redisConnectWithTimeout`](../../docs/core_catalog/bindings/db.lm2#L17983):**

  ```lm2
  db\redis\hiredis\redisConnectWithTimeout(input_ip input_port input_tv)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [hiredis.c:891](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=en#line-891)

  Source: [hiredis.h:301](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L301) · [example.c:78](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/hiredis/examples/example.c#L78)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_13bae3d6d987b06a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis: redisConnectWithTimeout](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L301)

- [`db\redis\redisContextSetTcpUserTimeout`](../../docs/core_catalog/bindings/db.lm2#L18834)

  **Call shape [`redisContextSetTcpUserTimeout`](../../docs/core_catalog/bindings/db.lm2#L18834):**

  ```lm2
  db\redis\hiredis\redisContextSetTcpUserTimeout(input_c input_timeout)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [net.c:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fnet.c&lang=en#line-265)

  Source: [net.h:55](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/net.h#L55)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_b9af3248c2275f09).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisContextSetTimeout`](../../docs/core_catalog/bindings/db.lm2#L18667)

  **Call shape [`redisContextSetTimeout`](../../docs/core_catalog/bindings/db.lm2#L18667):**

  ```lm2
  db\redis\hiredis\redisContextSetTimeout(input_c input_tv)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [net.c:455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fnet.c&lang=en#line-455)

  Source: [net.h:45](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/net.h#L45)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_08d3713f7c867bd6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisLibevSetTimeout`](../../docs/core_catalog/bindings/db.lm2#L18185)

  **Call shape [`redisLibevSetTimeout`](../../docs/core_catalog/bindings/db.lm2#L18185):**

  ```lm2
  db\redis\hiredis\redisLibevSetTimeout(input_privdata input_tv)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [libev.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibev.h&lang=en#line-136)

  Source: [libev.h:136](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libev.h#L136)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_54cea881b9a358c0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisLibevTimeout`](../../docs/core_catalog/bindings/db.lm2#L18096)

  **Call shape [`redisLibevTimeout`](../../docs/core_catalog/bindings/db.lm2#L18096):**

  ```lm2
  db\redis\hiredis\redisLibevTimeout(input_timer input_revents)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [libev.h:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibev.h&lang=en#line-127)

  Source: [libev.h:127](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libev.h#L127)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_b3e309904b2c4613).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisLibeventSetTimeout`](../../docs/core_catalog/bindings/db.lm2#L18191)

  **Call shape [`redisLibeventSetTimeout`](../../docs/core_catalog/bindings/db.lm2#L18191):**

  ```lm2
  db\redis\hiredis\redisLibeventSetTimeout(input_privdata input_tv)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [libevent.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibevent.h&lang=en#line-138)

  Source: [libevent.h:138](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libevent.h#L138)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_11c24d239d2f500f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisLibhvSetTimeout`](../../docs/core_catalog/bindings/db.lm2#L18197)

  **Call shape [`redisLibhvSetTimeout`](../../docs/core_catalog/bindings/db.lm2#L18197):**

  ```lm2
  db\redis\hiredis\redisLibhvSetTimeout(input_privdata input_tv)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [libhv.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibhv.h&lang=en#line-62)

  Source: [libhv.h:62](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libhv.h#L62)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_078c112a5b96652b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisLibhvTimeout`](../../docs/core_catalog/bindings/db.lm2#L20112)

  **Call shape [`redisLibhvTimeout`](../../docs/core_catalog/bindings/db.lm2#L20112):**

  ```lm2
  db\redis\hiredis\redisLibhvTimeout(input_timer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [libhv.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibhv.h&lang=en#line-57)

  Source: [libhv.h:57](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libhv.h#L57)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_f74289522acbe4c3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisLibsdeventSetTimeout`](../../docs/core_catalog/bindings/db.lm2#L18219)

  **Call shape [`redisLibsdeventSetTimeout`](../../docs/core_catalog/bindings/db.lm2#L18219):**

  ```lm2
  db\redis\hiredis\redisLibsdeventSetTimeout(input_userdata input_tv)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [libsdevent.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibsdevent.h&lang=en#line-136)

  Source: [libsdevent.h:136](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libsdevent.h#L136)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_9ed609415ae2b81f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisLibsdeventTimeoutHandler`](../../docs/core_catalog/bindings/db.lm2#L18960)

  **Call shape [`redisLibsdeventTimeoutHandler`](../../docs/core_catalog/bindings/db.lm2#L18960):**

  ```lm2
  db\redis\hiredis\redisLibsdeventTimeoutHandler(input_s input_usec input_userdata)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [libsdevent.h:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibsdevent.h&lang=en#line-31)

  Source: [libsdevent.h:31](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libsdevent.h#L31)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_02bca6d5c05d6513).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisLibuvSetTimeout`](../../docs/core_catalog/bindings/db.lm2#L18203)

  **Call shape [`redisLibuvSetTimeout`](../../docs/core_catalog/bindings/db.lm2#L18203):**

  ```lm2
  db\redis\hiredis\redisLibuvSetTimeout(input_privdata input_tv)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [libuv.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibuv.h&lang=en#line-114)

  Source: [libuv.h:114](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libuv.h#L114)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_2525806e8b941f68).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisLibuvTimeout`](../../docs/core_catalog/bindings/db.lm2#L19046)

  **Call shape [`redisLibuvTimeout`](../../docs/core_catalog/bindings/db.lm2#L19046):**

  ```lm2
  db\redis\hiredis\redisLibuvTimeout(input_timer input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [libuv.h:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibuv.h&lang=en#line-105)

  Source: [libuv.h:105](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libuv.h#L105)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_51f37cf36ff3fa1f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisModuleSetTimeout`](../../docs/core_catalog/bindings/db.lm2#L18209)

  **Call shape [`redisModuleSetTimeout`](../../docs/core_catalog/bindings/db.lm2#L18209):**

  ```lm2
  db\redis\hiredis\redisModuleSetTimeout(input_privdata input_tv)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [redismoduleapi.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fredismoduleapi.h&lang=en#line-92)

  Source: [redismoduleapi.h:92](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/redismoduleapi.h#L92)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_a9e5f631d07221ae).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisModuleTimeout`](../../docs/core_catalog/bindings/db.lm2#L18133)

  **Call shape [`redisModuleTimeout`](../../docs/core_catalog/bindings/db.lm2#L18133):**

  ```lm2
  db\redis\hiredis\redisModuleTimeout(input_ctx input_privdata)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [redismoduleapi.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fredismoduleapi.h&lang=en#line-84)

  Source: [redismoduleapi.h:84](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/redismoduleapi.h#L84)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_5e9bf1dc624607b2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisSetTcpUserTimeout`](../../docs/core_catalog/bindings/db.lm2#L18841)

  Set the socket option TCP_USER_TIMEOUT.

  **Call shape [`redisSetTcpUserTimeout`](../../docs/core_catalog/bindings/db.lm2#L18841):**

  ```lm2
  db\redis\hiredis\redisSetTcpUserTimeout(input_c input_timeout)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [hiredis.c:967](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=en#line-967)

  Source: [hiredis.c:966](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.c#L966) · [hiredis.h:327](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L327)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_fab36c0cf739fdb4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis: redisSetTcpUserTimeout](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L327)

- [`db\redis\redisSetTimeout`](../../docs/core_catalog/bindings/db.lm2#L18674)

  Set read/write timeout on a blocking socket.

  **Call shape [`redisSetTimeout`](../../docs/core_catalog/bindings/db.lm2#L18674):**

  ```lm2
  db\redis\hiredis\redisSetTimeout(input_c input_tv)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [hiredis.c:951](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=en#line-951)

  Source: [hiredis.c:950](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.c#L950) · [hiredis.h:324](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L324)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_88032263b64c4a77).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis: redisSetTimeout](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L324)

### Creating and configuring connections

| Arguments | Meaning and use |
| --- | --- |
| `c`, `redis_ssl_ctx` | The selected API object: synchronous/asynchronous client, RESP reader, APR Redis client/server or iterator. It retains state between calls. |
| `ip`, `port`, `source_addr`, `path`, `fd` | A server/local address or Unix-socket path. fd/sockfd supplies an open socket; addrlen specifies the address-structure size. |
| `options` | Connection/wait settings. tv/timeout uses the time representation defined by the API, interval_ms uses milliseconds and usec uses microseconds; event masks select reads/writes. |

- [`db\redis\redisCheckConnectDone`](../../docs/core_catalog/bindings/db.lm2#L18749)

  **Call shape [`redisCheckConnectDone`](../../docs/core_catalog/bindings/db.lm2#L18749):**

  ```lm2
  db\redis\hiredis\redisCheckConnectDone(input_c input_completed)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [net.c:375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fnet.c&lang=en#line-375)

  Source: [net.h:52](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/net.h#L52)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_5f8b85a8c33b2c87).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisConnect`](../../docs/core_catalog/bindings/db.lm2#L17902)

  Connect to a Redis instance. On error the field error in the returned context will be set to the return value of the error function. When no set of reply functions is given, the default set will be used.

  **Call shape [`redisConnect`](../../docs/core_catalog/bindings/db.lm2#L17902):**

  ```lm2
  db\redis\hiredis\redisConnect(input_ip input_port)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [hiredis.c:885](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=en#line-885)

  Source: [hiredis.c:882](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.c#L882) · [hiredis.h:300](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L300)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_0f369f836396b201).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis: redisConnect](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L300)

- [`db\redis\redisConnectBindNonBlock`](../../docs/core_catalog/bindings/db.lm2#L17942)

  **Call shape [`redisConnectBindNonBlock`](../../docs/core_catalog/bindings/db.lm2#L17942):**

  ```lm2
  db\redis\hiredis\redisConnectBindNonBlock(input_ip input_port input_source_addr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [hiredis.c:905](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=en#line-905)

  Source: [hiredis.h:303](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L303)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_8056b9b91dddc767).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis: redisConnectBindNonBlock](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L303)

- [`db\redis\redisConnectBindNonBlockWithReuse`](../../docs/core_catalog/bindings/db.lm2#L17949)

  **Call shape [`redisConnectBindNonBlockWithReuse`](../../docs/core_catalog/bindings/db.lm2#L17949):**

  ```lm2
  db\redis\hiredis\redisConnectBindNonBlockWithReuse(input_ip input_port input_source_addr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [hiredis.c:914](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=en#line-914)

  Source: [hiredis.h:305](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L305)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_99d77ffa2485b14b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis: redisConnectBindNonBlockWithReuse](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L305)

- [`db\redis\redisConnectFd`](../../docs/core_catalog/bindings/db.lm2#L19600)

  **Call shape [`redisConnectFd`](../../docs/core_catalog/bindings/db.lm2#L19600):**

  ```lm2
  db\redis\hiredis\redisConnectFd(input_fd)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [hiredis.c:943](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=en#line-943)

  Source: [hiredis.h:310](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L310)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_94582831454d18d9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis: redisConnectFd](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L310)

- [`db\redis\redisConnectNonBlock`](../../docs/core_catalog/bindings/db.lm2#L17908)

  **Call shape [`redisConnectNonBlock`](../../docs/core_catalog/bindings/db.lm2#L17908):**

  ```lm2
  db\redis\hiredis\redisConnectNonBlock(input_ip input_port)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [hiredis.c:898](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=en#line-898)

  Source: [hiredis.h:302](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L302)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_2df90ea392573b13).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis: redisConnectNonBlock](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L302)

- [`db\redis\redisConnectUnix`](../../docs/core_catalog/bindings/db.lm2#L17276)

  **Call shape [`redisConnectUnix`](../../docs/core_catalog/bindings/db.lm2#L17276):**

  ```lm2
  db\redis\hiredis\redisConnectUnix(input_path)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [hiredis.c:923](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=en#line-923)

  Source: [hiredis.h:307](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L307)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_7eb0d7c9a7b51076).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis: redisConnectUnix](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L307)

- [`db\redis\redisConnectUnixNonBlock`](../../docs/core_catalog/bindings/db.lm2#L17281)

  **Call shape [`redisConnectUnixNonBlock`](../../docs/core_catalog/bindings/db.lm2#L17281):**

  ```lm2
  db\redis\hiredis\redisConnectUnixNonBlock(input_path)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [hiredis.c:936](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=en#line-936)

  Source: [hiredis.h:309](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L309)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_9e08f133778f5b47).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis: redisConnectUnixNonBlock](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L309)

- [`db\redis\redisConnectWithOptions`](../../docs/core_catalog/bindings/db.lm2#L20063)

  **Upstream usage excerpt:**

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

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: BSD-3-Clause. Execution: NOT_RUN. Source prerequisites: Redis 6+ с RESP3, без обязательного TLS/auth; тестовые key:* будут изменены.

  **Call shape [`redisConnectWithOptions`](../../docs/core_catalog/bindings/db.lm2#L20063):**

  ```lm2
  db\redis\hiredis\redisConnectWithOptions(input_options)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [hiredis.c:815](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=en#line-815)

  Source: [hiredis.h:299](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L299) · [example-push.c:130](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/hiredis/examples/example-push.c#L130)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_56cc03626d7bd5c0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis: redisConnectWithOptions](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L299)

- [`db\redis\redisInitiateSSL`](../../docs/core_catalog/bindings/db.lm2#L18822)

  Initiate SSL/TLS negotiation on a provided OpenSSL SSL object.

  **Call shape [`redisInitiateSSL`](../../docs/core_catalog/bindings/db.lm2#L18822):**

  ```lm2
  db\redis\hiredis\redisInitiateSSL(input_c input_ssl)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ssl.c:499](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fssl.c&lang=en#line-499)

  Source: [hiredis_ssl.h:171](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis_ssl.h#L171) · [hiredis_ssl.h:175](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis_ssl.h#L175)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_881242c51dc4465a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisInitiateSSLWithContext`](../../docs/core_catalog/bindings/db.lm2#L18787)

  Initiate SSL on an existing redisContext.

  **Call shape [`redisInitiateSSLWithContext`](../../docs/core_catalog/bindings/db.lm2#L18787):**

  ```lm2
  db\redis\hiredis\redisInitiateSSLWithContext(input_c input_redis_ssl_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ssl.c:508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fssl.c&lang=en#line-508)

  Source: [ssl.c:503](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/ssl.c#L503) · [hiredis_ssl.h:161](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis_ssl.h#L161)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_bbf6dab8cef20c5c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisReconnect`](../../docs/core_catalog/bindings/db.lm2#L20211)

  Reconnect the given context using the saved information.

  **Call shape [`redisReconnect`](../../docs/core_catalog/bindings/db.lm2#L20211):**

  ```lm2
  db\redis\hiredis\redisReconnect(input_c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [hiredis.c:771](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=en#line-771)

  Source: [hiredis.h:312](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L312) · [hiredis.h:321](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L321)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_44152a5735857fa5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis: redisReconnect](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L321)

### Transport and event-loop integration

| Arguments | Meaning and use |
| --- | --- |
| `c`, `redis_ssl_ctx` | The selected API object: synchronous/asynchronous client, RESP reader, APR Redis client/server or iterator. It retains state between calls. |
| `addr`, `port`, `sockfd`, `addrlen`, `source_addr`, `path` | A server/local address or Unix-socket path. fd/sockfd supplies an open socket; addrlen specifies the address-structure size. |
| `timeout`, `options` | Connection/wait settings. tv/timeout uses the time representation defined by the API, interval_ms uses milliseconds and usec uses microseconds; event masks select reads/writes. |
| `error`, `cacert_filename`, `capath`, `cert_filename`, `private_key_filename`, `server_name` | Trusted-certificate files, client certificate/key and the server name to verify; error receives TLS-configuration diagnostics. |

- [`db\redis\redisContextConnectBindTcp`](../../docs/core_catalog/bindings/db.lm2#L18593)

  **Call shape [`redisContextConnectBindTcp`](../../docs/core_catalog/bindings/db.lm2#L18593):**

  ```lm2
  db\redis\hiredis\redisContextConnectBindTcp(input_c input_addr input_port input_timeout input_source_addr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [net.c:701](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fnet.c&lang=en#line-701)

  Source: [net.h:47](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/net.h#L47)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_2d3ce92b3f6ff183).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisContextConnectTcp`](../../docs/core_catalog/bindings/db.lm2#L18575)

  **Call shape [`redisContextConnectTcp`](../../docs/core_catalog/bindings/db.lm2#L18575):**

  ```lm2
  db\redis\hiredis\redisContextConnectTcp(input_c input_addr input_port input_timeout)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [net.c:696](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fnet.c&lang=en#line-696)

  Source: [net.h:46](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/net.h#L46)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_755dc136337c847d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisContextConnectUnix`](../../docs/core_catalog/bindings/db.lm2#L18607)

  **Call shape [`redisContextConnectUnix`](../../docs/core_catalog/bindings/db.lm2#L18607):**

  ```lm2
  db\redis\hiredis\redisContextConnectUnix(input_c input_path input_timeout)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [net.c:707](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fnet.c&lang=en#line-707)

  Source: [net.h:50](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/net.h#L50)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_c80eaa03ef3b2bda).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisCreateSSLContext`](../../docs/core_catalog/bindings/db.lm2#L17772)

  Helper function to initialize an OpenSSL context that can be used to initiate SSL connections.

  **Call shape [`redisCreateSSLContext`](../../docs/core_catalog/bindings/db.lm2#L17772):**

  ```lm2
  db\redis\hiredis\redisCreateSSLContext(input_cacert_filename input_capath input_cert_filename input_private_key_filename input_server_name input_error)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ssl.c:251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fssl.c&lang=en#line-251)

  Source: [ssl.c:247](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/ssl.c#L247) · [hiredis_ssl.h:117](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis_ssl.h#L117)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_128bca8e69906960).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisCreateSSLContextWithOptions`](../../docs/core_catalog/bindings/db.lm2#L18881)

  Helper function to initialize an OpenSSL context that can be used to initiate SSL connections. This is a more extensible version of redisCreateSSLContext().

  **Call shape [`redisCreateSSLContextWithOptions`](../../docs/core_catalog/bindings/db.lm2#L18881):**

  ```lm2
  db\redis\hiredis\redisCreateSSLContextWithOptions(input_options input_error)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ssl.c:312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fssl.c&lang=en#line-312)

  Source: [hiredis_ssl.h:144](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis_ssl.h#L144) · [hiredis_ssl.h:153](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis_ssl.h#L153)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_45a93c32c3d73347).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisFreeSSLContext`](../../docs/core_catalog/bindings/db.lm2#L20295)

  Free a previously created OpenSSL context.

  **Call shape [`redisFreeSSLContext`](../../docs/core_catalog/bindings/db.lm2#L20295):**

  ```lm2
  db\redis\hiredis\redisFreeSSLContext(input_redis_ssl_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ssl.c:228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fssl.c&lang=en#line-228)

  Source: [hiredis_ssl.h:156](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis_ssl.h#L156) · [hiredis_ssl.h:159](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis_ssl.h#L159)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_fbc98851836ec6dd).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisInitOpenSSL`](../../docs/core_catalog/bindings/db.lm2#L19479)

  Helper function to initialize the OpenSSL library.

  **Call shape [`redisInitOpenSSL`](../../docs/core_catalog/bindings/db.lm2#L19479):**

  ```lm2
  db\redis\hiredis\redisInitOpenSSL()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [ssl.c:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fssl.c&lang=en#line-188)

  Source: [hiredis_ssl.h:108](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis_ssl.h#L108) · [hiredis_ssl.h:115](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis_ssl.h#L115)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_5b6ff81e5e32a64c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisSSLContextGetError`](../../docs/core_catalog/bindings/db.lm2#L19681)

  Return the error message corresponding with the specified error code.

  **Call shape [`redisSSLContextGetError`](../../docs/core_catalog/bindings/db.lm2#L19681):**

  ```lm2
  db\redis\hiredis\redisSSLContextGetError(input_error)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ssl.c:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fssl.c&lang=en#line-202)

  Source: [ssl.c:198](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/ssl.c#L198) · [hiredis_ssl.h:102](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis_ssl.h#L102)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_568167b3f322b8d6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\win32_bind`](../../docs/core_catalog/bindings/db.lm2#L17730)

  **Call shape [`win32_bind`](../../docs/core_catalog/bindings/db.lm2#L17730):**

  ```lm2
  db\redis\hiredis\win32_bind(input_sockfd input_addr input_addrlen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sockcompat.c:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsockcompat.c&lang=en#line-171)

  Source: [sockcompat.h:65](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sockcompat.h#L65)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_d8ac9ee770ed0bec).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\win32_connect`](../../docs/core_catalog/bindings/db.lm2#L17737)

  **Call shape [`win32_connect`](../../docs/core_catalog/bindings/db.lm2#L17737):**

  ```lm2
  db\redis\hiredis\win32_connect(input_sockfd input_addr input_addrlen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sockcompat.c:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsockcompat.c&lang=en#line-177)

  Source: [sockcompat.h:66](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sockcompat.h#L66)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_0e6b308cc80313b5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

<a id="purpose-commands"></a>
## Commands and arguments

Supply a command as a format string or an argument array with lengths. Append queues it in the output buffer; Command sends it and receives a reply according to the selected context.

| Arguments | Meaning and use |
| --- | --- |
| `c`, `ac` | The selected API object: synchronous/asynchronous client, RESP reader, APR Redis client/server or iterator. It retains state between calls. |
| `fn`, `privdata` | A callback, its user data and the event loop. The asynchronous client invokes the handler after an event or reply. |
| `argc`, `argv`, `argvlen` | argc is the command argument count, argv contains their bytes, and argvlen gives each length. Explicit lengths allow binary values. |
| `format`, `varargs`, `ap`, `cmd`, `target`, `len` | A command format and values, or an already formatted command with its length. In format functions, target receives the allocated command string. |

- [`db\redis\redisAppendCommand`](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_17e4234e0279bd7a)

  **Call form `redisAppendCommand`:** variadic arguments require a finite typed specialization

  **C implementation:** [hiredis.c:1160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=en#line-1160)

  Source: [hiredis.h:347](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L347)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_17e4234e0279bd7a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis: redisAppendCommand](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L347)

- [`db\redis\redisAppendCommandArgv`](../../docs/core_catalog/bindings/db.lm2#L18708)

  **Call shape [`redisAppendCommandArgv`](../../docs/core_catalog/bindings/db.lm2#L18708):**

  ```lm2
  db\redis\hiredis\redisAppendCommandArgv(input_c input_argc input_argv input_argvlen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [hiredis.c:1170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=en#line-1170)

  Source: [hiredis.h:348](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L348)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_61a4b4b1d14d8b7a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis: redisAppendCommandArgv](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L348)

- [`db\redis\redisAppendFormattedCommand`](../../docs/core_catalog/bindings/db.lm2#L18623)

  Write a formatted command to the output buffer. Use these functions in blocking mode to get a pipeline of commands.

  **Call shape [`redisAppendFormattedCommand`](../../docs/core_catalog/bindings/db.lm2#L18623):**

  ```lm2
  db\redis\hiredis\redisAppendFormattedCommand(input_c input_cmd input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [hiredis.c:1129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=en#line-1129)

  Source: [hiredis.h:340](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L340) · [hiredis.h:342](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L342)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_22ad5640fbe781bb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis: redisAppendFormattedCommand](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L342)

- [`db\redis\redisAsyncCommand`](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_0b1ee0ce1c286c18)

  **Call form `redisAsyncCommand`:** variadic arguments require a finite typed specialization

  **Upstream usage excerpt:**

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

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: BSD-3-Clause. Execution: NOT_RUN. Source prerequisites: Redis на 127.0.0.1:6379; значение для SET берётся из последнего argv.

  **C implementation:** [async.c:985](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.c&lang=en#line-985)

  Source: [async.h:144](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L144) · [example-poll.c:55](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/hiredis/examples/example-poll.c#L55)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_0b1ee0ce1c286c18).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis: redisAsyncCommand](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L144)

- [`db\redis\redisAsyncCommandArgv`](../../docs/core_catalog/bindings/db.lm2#L18475)

  **Call shape [`redisAsyncCommandArgv`](../../docs/core_catalog/bindings/db.lm2#L18475):**

  ```lm2
  db\redis\hiredis\redisAsyncCommandArgv(input_ac input_fn input_privdata input_argc input_argv input_argvlen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [async.c:994](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.c&lang=en#line-994)

  Source: [async.h:145](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L145)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_a431c12dac94a1fb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis: redisAsyncCommandArgv](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L145)

- [`db\redis\redisAsyncFormattedCommand`](../../docs/core_catalog/bindings/db.lm2#L18435)

  **Call shape [`redisAsyncFormattedCommand`](../../docs/core_catalog/bindings/db.lm2#L18435):**

  ```lm2
  db\redis\hiredis\redisAsyncFormattedCommand(input_ac input_fn input_privdata input_cmd input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [async.c:1006](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.c&lang=en#line-1006)

  Source: [async.h:146](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L146)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_ebf5fb4dd47db3ec).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis: redisAsyncFormattedCommand](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L146)

- [`db\redis\redisCommand`](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_180454d543fad9c2)

  **Call form `redisCommand`:** variadic arguments require a finite typed specialization

  **Upstream usage excerpt:**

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

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: BSD-3-Clause. Execution: NOT_RUN. Source prerequisites: Redis по host/port либо Unix socket; по умолчанию 127.0.0.1:6379.

  **C implementation:** [hiredis.c:1217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=en#line-1217)

  Source: [hiredis.h:356](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L356) · [example.c:91](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/hiredis/examples/example.c#L91)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_180454d543fad9c2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis: redisCommand](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L356)

- [`db\redis\redisCommandArgv`](../../docs/core_catalog/bindings/db.lm2#L18723)

  **Upstream usage excerpt:**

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

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: BSD-3-Clause. Execution: NOT_RUN. Source prerequisites: Redis по host/port либо Unix socket; по умолчанию 127.0.0.1:6379.

  **Call shape [`redisCommandArgv`](../../docs/core_catalog/bindings/db.lm2#L18723):**

  ```lm2
  db\redis\hiredis\redisCommandArgv(input_c input_argc input_argv input_argvlen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [hiredis.c:1225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=en#line-1225)

  Source: [hiredis.h:357](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L357) · [example.c:36](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/hiredis/examples/example.c#L36)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_b917bba49abc7171).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis: redisCommandArgv](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L357)

- [`db\redis\redisFormatCommand`](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_2d3cb82f2fc80432)

  **Call form `redisFormatCommand`:** variadic arguments require a finite typed specialization

  **C implementation:** [hiredis.c:572](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=en#line-572)

  Source: [hiredis.h:141](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L141)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_2d3cb82f2fc80432).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis: redisFormatCommand](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L141)

- [`db\redis\redisFormatCommandArgv`](../../docs/core_catalog/bindings/db.lm2#L18915)

  Format a command according to the Redis protocol. This function takes the number of arguments, an array with arguments and an array with their lengths. If the latter is set to NULL, strlen will be used to compute the argument lengths.

  **Call shape [`redisFormatCommandArgv`](../../docs/core_catalog/bindings/db.lm2#L18915):**

  ```lm2
  db\redis\hiredis\redisFormatCommandArgv(input_target input_argc input_argv input_argvlen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [hiredis.c:649](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=en#line-649)

  Source: [hiredis.c:644](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.c#L644) · [hiredis.h:142](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L142)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_b605fa0d5546549d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis: redisFormatCommandArgv](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L142)

- [`db\redis\redisFormatSdsCommandArgv`](../../docs/core_catalog/bindings/db.lm2#L18991)

  Format a command according to the Redis protocol using an sds string and sdscatfmt for the processing of arguments. This function takes the number of arguments, an array with arguments and an array with their lengths. If the latter is set to NULL, strlen will be used to compute the argument lengths.

  **Call shape [`redisFormatSdsCommandArgv`](../../docs/core_catalog/bindings/db.lm2#L18991):**

  ```lm2
  db\redis\hiredis\redisFormatSdsCommandArgv(input_target input_argc input_argv input_argvlen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [hiredis.c:593](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=en#line-593)

  Source: [hiredis.c:587](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.c#L587) · [hiredis.h:143](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L143)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_4a84191e1a0e863d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis: redisFormatSdsCommandArgv](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L143)

- [`db\redis\redisFreeCommand`](../../docs/core_catalog/bindings/db.lm2#L20043)

  **Call shape [`redisFreeCommand`](../../docs/core_catalog/bindings/db.lm2#L20043):**

  ```lm2
  db\redis\hiredis\redisFreeCommand(input_cmd)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [hiredis.c:687](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=en#line-687)

  Source: [hiredis.h:144](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L144)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_2f2e9b9f58f0ccdd).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis: redisFreeCommand](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L144)

- [`db\redis\redisFreeSdsCommand`](../../docs/core_catalog/bindings/db.lm2#L20357)

  **Call shape [`redisFreeSdsCommand`](../../docs/core_catalog/bindings/db.lm2#L20357):**

  ```lm2
  db\redis\hiredis\redisFreeSdsCommand(input_cmd)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [hiredis.c:640](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=en#line-640)

  Source: [hiredis.h:145](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L145)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_4b805eb7ae50ca2a).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis: redisFreeSdsCommand](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L145)

- [`db\redis\redisvAppendCommand`](../../docs/core_catalog/bindings/db.lm2#L18638)

  Write a command to the output buffer. Use these functions in blocking mode to get a pipeline of commands.

  **Call shape [`redisvAppendCommand`](../../docs/core_catalog/bindings/db.lm2#L18638):**

  ```lm2
  db\redis\hiredis\redisvAppendCommand(input_c input_format input_ap)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [hiredis.c:1138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=en#line-1138)

  Source: [hiredis.h:344](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L344) · [hiredis.h:346](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L346)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_dbfbe2817adb86ab).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis: redisvAppendCommand](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L346)

- [`db\redis\redisvAsyncCommand`](../../docs/core_catalog/bindings/db.lm2#L18455)

  Command functions for an async context. Write the command to the output buffer and register the provided callback.

  **Call shape [`redisvAsyncCommand`](../../docs/core_catalog/bindings/db.lm2#L18455):**

  ```lm2
  db\redis\hiredis\redisvAsyncCommand(input_ac input_fn input_privdata input_format input_ap)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [async.c:970](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.c&lang=en#line-970)

  Source: [async.h:141](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L141) · [async.h:143](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L143)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_22af62533c2900ae).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis: redisvAsyncCommand](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L143)

- [`db\redis\redisvCommand`](../../docs/core_catalog/bindings/db.lm2#L18655)

  Issue a command to Redis. In a blocking context, it is identical to calling redisAppendCommand, followed by redisGetReply. The function will return NULL if there was an error in performing the request, otherwise it will return the reply. In a non-blocking context, it is identical to calling only redisAppendCommand and will always return NULL.

  **Call shape [`redisvCommand`](../../docs/core_catalog/bindings/db.lm2#L18655):**

  ```lm2
  db\redis\hiredis\redisvCommand(input_c input_format input_ap)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [hiredis.c:1211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=en#line-1211)

  Source: [hiredis.h:350](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L350) · [hiredis.h:355](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L355)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_7574b3cb7b6069d2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis: redisvCommand](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L355)

- [`db\redis\redisvFormatCommand`](../../docs/core_catalog/bindings/db.lm2#L18896)

  Functions to format a command according to the protocol.

  **Call shape [`redisvFormatCommand`](../../docs/core_catalog/bindings/db.lm2#L18896):**

  ```lm2
  db\redis\hiredis\redisvFormatCommand(input_target input_format input_ap)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [hiredis.c:323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=en#line-323)

  Source: [hiredis.h:139](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L139) · [hiredis.h:140](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L140)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_1a0bf8e8a4c09416).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis: redisvFormatCommand](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L140)

<a id="example-capi_4a84191e1a0e863d"></a>
### Call template: `db\redis\redisFormatSdsCommandArgv`

Serialize a one-argument PING command and check the exact RESP byte length.

The caller supplies the initialized DATA described below. This template uses existing native resources and buffers, kept alive for the call.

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

Native inputs of this example:

| Argument | Value and meaning |
| --- | --- |
| `target` | A writable sds output slot initialized to native null; receives an owned allocated command. |
| `argc` | `1` — Argument count. |
| `argv` | A native pointer array containing one zero-terminated string PING. |
| `argvlen` | A readable native size_t array [4] giving the exact argument byte length. |

Conditions of this example:

- Release the returned command with redisFreeSdsCommand after inspecting it. The example does not open a Redis connection.

The check expects the native result: `14`.

The check observes the result and output data:

| Observation | Expected |
| --- | --- |
| Read the bytes produced in target. Return exactly these published output bytes as a live LMX []u8 array; comparison is performed by the LMX check. | `[42, 49, 13, 10, 36, 52, 13, 10, 80, 73, 78, 71, 13, 10]` |

[LMX example](../../docs/core_catalog/bindings/databases_hiredis.help.lm2#L65) · [LMX test](../../docs/core_catalog/bindings/databases_hiredis.help.lm2#L87)

Test execution status: `NOT_RUN`.

<a id="purpose-replies"></a>
## Replies and protocol parsing

The RESP parser accepts byte chunks and builds a reply tree. Numeric helpers parse textual numbers; release a reply after reading its fields.

### Parsing textual numbers

| Arguments | Meaning and use |
| --- | --- |
| `len`, `input`, `base`, `out`, `outcome`, `s`, `start`, `end` | The text range to parse, numeric base and result storage. out/outcome report the value and conversion progress; start/end bound the range. |

- [`db\redis\ffc_parse_double`](../../docs/core_catalog/bindings/db.lm2#L19397)

  **Call shape [`ffc_parse_double`](../../docs/core_catalog/bindings/db.lm2#L19397):**

  ```lm2
  db\redis\hiredis\ffc_parse_double(input_len input_input input_out)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ffc.h:3265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=en#line-3265)

  Source: [ffc.h:211](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/ffc.h#L211)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_40b401407505a808).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\ffc_parse_double_simple`](../../docs/core_catalog/bindings/db.lm2#L19413)

  A simplified API; the result will be 0.0 on error, not uninitialized. If outcome is null, it will not be written to

  **Call shape [`ffc_parse_double_simple`](../../docs/core_catalog/bindings/db.lm2#L19413):**

  ```lm2
  db\redis\hiredis\ffc_parse_double_simple(input_len input_input input_outcome)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ffc.h:3269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=en#line-3269)

  Source: [ffc.h:206](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/ffc.h#L206) · [ffc.h:210](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/ffc.h#L210)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_1d9bc786dd3ccf3f).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\ffc_parse_float`](../../docs/core_catalog/bindings/db.lm2#L19442)

  **Call shape [`ffc_parse_float`](../../docs/core_catalog/bindings/db.lm2#L19442):**

  ```lm2
  db\redis\hiredis\ffc_parse_float(input_len input_s input_out)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ffc.h:3288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=en#line-3288)

  Source: [ffc.h:262](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/ffc.h#L262)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_1f91e9b907ca0bc7).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\ffc_parse_float_simple`](../../docs/core_catalog/bindings/db.lm2#L19428)

  A simplified API; the result will be 0.0 on error, not uninitialized. If outcome is null, it will not be written to

  **Call shape [`ffc_parse_float_simple`](../../docs/core_catalog/bindings/db.lm2#L19428):**

  ```lm2
  db\redis\hiredis\ffc_parse_float_simple(input_len input_s input_outcome)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ffc.h:3292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=en#line-3292)

  Source: [ffc.h:257](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/ffc.h#L257) · [ffc.h:261](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/ffc.h#L261)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_51d67e7a15bf968f).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\ffc_parse_i32`](../../docs/core_catalog/bindings/db.lm2#L19335)

  **Call shape [`ffc_parse_i32`](../../docs/core_catalog/bindings/db.lm2#L19335):**

  ```lm2
  db\redis\hiredis\ffc_parse_i32(input_len input_input input_base input_out)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ffc.h:3315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=en#line-3315)

  Source: [ffc.h:268](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/ffc.h#L268)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_c414a583cbf0fbd3).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\ffc_parse_i32_simple`](../../docs/core_catalog/bindings/db.lm2#L19272)

  **Call shape [`ffc_parse_i32_simple`](../../docs/core_catalog/bindings/db.lm2#L19272):**

  ```lm2
  db\redis\hiredis\ffc_parse_i32_simple(input_len input_input input_base input_outcome)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ffc.h:3346](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=en#line-3346)

  Source: [ffc.h:277](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/ffc.h#L277)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_486ca6eb613bbb8b).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\ffc_parse_i64`](../../docs/core_catalog/bindings/db.lm2#L19351)

  **Call shape [`ffc_parse_i64`](../../docs/core_catalog/bindings/db.lm2#L19351):**

  ```lm2
  db\redis\hiredis\ffc_parse_i64(input_len input_input input_base input_out)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ffc.h:3301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=en#line-3301)

  Source: [ffc.h:266](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/ffc.h#L266)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_44a0be4da138442c).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\ffc_parse_i64_simple`](../../docs/core_catalog/bindings/db.lm2#L19289)

  A simplified API; the result will be 0 on error, not uninitialized. If outcome is null, it will not be written to

  **Call shape [`ffc_parse_i64_simple`](../../docs/core_catalog/bindings/db.lm2#L19289):**

  ```lm2
  db\redis\hiredis\ffc_parse_i64_simple(input_len input_input input_base input_outcome)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ffc.h:3330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=en#line-3330)

  Source: [ffc.h:271](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/ffc.h#L271) · [ffc.h:275](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/ffc.h#L275)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_155d64650e0de4f0).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\ffc_parse_json_number`](../../docs/core_catalog/bindings/db.lm2#L17835)

  **Call shape [`ffc_parse_json_number`](../../docs/core_catalog/bindings/db.lm2#L17835):**

  ```lm2
  db\redis\hiredis\ffc_parse_json_number(input_start input_end input_out)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ffc.h:3363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=en#line-3363)

  Source: [ffc.h:304](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/ffc.h#L304)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_2ad69eaf16e0f6e6).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\ffc_parse_options_default`](../../docs/core_catalog/bindings/db.lm2#L19470)

  section: parse

  **Call shape [`ffc_parse_options_default`](../../docs/core_catalog/bindings/db.lm2#L19470):**

  ```lm2
  db\redis\hiredis\ffc_parse_options_default()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **Implementation in header:** [ffc.h:1226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=en#line-1226)

  Source: [ffc.h:1224](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/ffc.h#L1224) · [ffc.h:185](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/ffc.h#L185)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_47c6178c8c2bca40).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\ffc_parse_u32`](../../docs/core_catalog/bindings/db.lm2#L19367)

  **Call shape [`ffc_parse_u32`](../../docs/core_catalog/bindings/db.lm2#L19367):**

  ```lm2
  db\redis\hiredis\ffc_parse_u32(input_len input_input input_base input_out)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ffc.h:3322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=en#line-3322)

  Source: [ffc.h:269](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/ffc.h#L269)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_d416b928c9cdea1d).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\ffc_parse_u32_simple`](../../docs/core_catalog/bindings/db.lm2#L19304)

  **Call shape [`ffc_parse_u32_simple`](../../docs/core_catalog/bindings/db.lm2#L19304):**

  ```lm2
  db\redis\hiredis\ffc_parse_u32_simple(input_len input_input input_base input_outcome)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ffc.h:3354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=en#line-3354)

  Source: [ffc.h:278](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/ffc.h#L278)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_184dd47bcb413711).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\ffc_parse_u64`](../../docs/core_catalog/bindings/db.lm2#L19383)

  **Call shape [`ffc_parse_u64`](../../docs/core_catalog/bindings/db.lm2#L19383):**

  ```lm2
  db\redis\hiredis\ffc_parse_u64(input_len input_input input_base input_out)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ffc.h:3308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=en#line-3308)

  Source: [ffc.h:267](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/ffc.h#L267)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_014edf9043f2ce65).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\ffc_parse_u64_simple`](../../docs/core_catalog/bindings/db.lm2#L19319)

  **Call shape [`ffc_parse_u64_simple`](../../docs/core_catalog/bindings/db.lm2#L19319):**

  ```lm2
  db\redis\hiredis\ffc_parse_u64_simple(input_len input_input input_base input_outcome)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ffc.h:3338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=en#line-3338)

  Source: [ffc.h:276](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/ffc.h#L276)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_88b5858c0731f8fc).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

### Incremental RESP parsing

| Arguments | Meaning and use |
| --- | --- |
| `r` | The selected API object: synchronous/asynchronous client, RESP reader, APR Redis client/server or iterator. It retains state between calls. |
| `buf`, `len`, `reply`, `fn` | An input-byte chunk with its length; reply receives the assembled response. fn supplies reply-object factories, while bufcap bounds a provided buffer. |

- [`db\redis\redisReaderCreate`](../../docs/core_catalog/bindings/db.lm2#L19493)

  **Call shape [`redisReaderCreate`](../../docs/core_catalog/bindings/db.lm2#L19493):**

  ```lm2
  db\redis\hiredis\redisReaderCreate()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [hiredis.c:707](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=en#line-707)

  Source: [hiredis.h:134](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L134)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_24f2ad1183e3ec27).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis: redisReaderCreate](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L134)

- [`db\redis\redisReaderCreateWithFunctions`](../../docs/core_catalog/bindings/db.lm2#L20285)

  Public API for the protocol parser.

  **Call shape [`redisReaderCreateWithFunctions`](../../docs/core_catalog/bindings/db.lm2#L20285):**

  ```lm2
  db\redis\hiredis\redisReaderCreateWithFunctions(input_fn)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [read.c:736](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fread.c&lang=en#line-736)

  Source: [read.h:120](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/read.h#L120) · [read.h:121](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/read.h#L121)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_b43120338b695dd9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisReaderFeed`](../../docs/core_catalog/bindings/db.lm2#L18855)

  **Call shape [`redisReaderFeed`](../../docs/core_catalog/bindings/db.lm2#L18855):**

  ```lm2
  db\redis\hiredis\redisReaderFeed(input_r input_buf input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [read.c:789](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fread.c&lang=en#line-789)

  Source: [read.h:123](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/read.h#L123)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_c5165d3c00919540).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisReaderFree`](../../docs/core_catalog/bindings/db.lm2#L20274)

  **Call shape [`redisReaderFree`](../../docs/core_catalog/bindings/db.lm2#L20274):**

  ```lm2
  db\redis\hiredis\redisReaderFree(input_r)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [read.c:769](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fread.c&lang=en#line-769)

  Source: [read.h:122](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/read.h#L122)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_4d82c0eef00b0154).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisReaderGetReply`](../../docs/core_catalog/bindings/db.lm2#L18867)

  **Call shape [`redisReaderGetReply`](../../docs/core_catalog/bindings/db.lm2#L18867):**

  ```lm2
  db\redis\hiredis\redisReaderGetReply(input_r input_reply)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [read.c:820](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fread.c&lang=en#line-820)

  Source: [read.h:124](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/read.h#L124)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_79e1f0601dcfe170).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

### Replies and input-byte transfer

| Arguments | Meaning and use |
| --- | --- |
| `c`, `ac` | The selected API object: synchronous/asynchronous client, RESP reader, APR Redis client/server or iterator. It retains state between calls. |
| `privdata`, `data`, `userdata`, `arg`, `watcher`, `el` | A callback, its user data and the event loop. The asynchronous client invokes the handler after an event or reply. |
| `reply`, `buf`, `bufcap` | An input-byte chunk with its length; reply receives the assembled response. fn supplies reply-object factories, while bufcap bounds a provided buffer. |

- [`db\redis\freeReplyObject`](../../docs/core_catalog/bindings/db.lm2#L19968)

  Function to free the reply objects hiredis returns by default.

  **Upstream usage excerpt:**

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

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: BSD-3-Clause. Execution: NOT_RUN. Source prerequisites: Redis по host/port либо Unix socket; по умолчанию 127.0.0.1:6379.

  **Call shape [`freeReplyObject`](../../docs/core_catalog/bindings/db.lm2#L19968):**

  ```lm2
  db\redis\hiredis\freeReplyObject(input_reply)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [hiredis.c:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=en#line-91)

  Source: [hiredis.c:90](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.c#L90) · [hiredis.h:136](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L136)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_622ed1acc07f52ac).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis: freeReplyObject](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L137)

- [`db\redis\redisAeAddRead`](../../docs/core_catalog/bindings/db.lm2#L19741)

  **Call shape [`redisAeAddRead`](../../docs/core_catalog/bindings/db.lm2#L19741):**

  ```lm2
  db\redis\hiredis\redisAeAddRead(input_privdata)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ae.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fae.h&lang=en#line-59)

  Source: [ae.h:59](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/ae.h#L59)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_7662d148aeb4ac9f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisAeDelRead`](../../docs/core_catalog/bindings/db.lm2#L19756)

  **Call shape [`redisAeDelRead`](../../docs/core_catalog/bindings/db.lm2#L19756):**

  ```lm2
  db\redis\hiredis\redisAeDelRead(input_privdata)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ae.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fae.h&lang=en#line-68)

  Source: [ae.h:68](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/ae.h#L68)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_ab61925b09a6219d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisAeReadEvent`](../../docs/core_catalog/bindings/db.lm2#L18234)

  **Call shape [`redisAeReadEvent`](../../docs/core_catalog/bindings/db.lm2#L18234):**

  ```lm2
  db\redis\hiredis\redisAeReadEvent(input_el input_fd input_privdata input_mask)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ae.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fae.h&lang=en#line-45)

  Source: [ae.h:45](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/ae.h#L45)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_7475fa512fa446ec).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisAsyncHandleRead`](../../docs/core_catalog/bindings/db.lm2#L20162)

  Handle read/write events

  **Call shape [`redisAsyncHandleRead`](../../docs/core_catalog/bindings/db.lm2#L20162):**

  ```lm2
  db\redis\hiredis\redisAsyncHandleRead(input_ac)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [async.c:724](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.c&lang=en#line-724)

  Source: [async.c:721](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.c#L721) · [async.h:134](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L134)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_3ec6cf1138b5bda5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Asynchronous I/O](https://en.wikipedia.org/wiki/Asynchronous_I/O) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis: redisAsyncHandleRead](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L135)

- [`db\redis\redisAsyncRead`](../../docs/core_catalog/bindings/db.lm2#L20177)

  **Call shape [`redisAsyncRead`](../../docs/core_catalog/bindings/db.lm2#L20177):**

  ```lm2
  db\redis\hiredis\redisAsyncRead(input_ac)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [async.c:709](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.c&lang=en#line-709)

  Source: [async.h:138](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L138)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_e069a9fa84543ce1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Asynchronous I/O](https://en.wikipedia.org/wiki/Asynchronous_I/O) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis: redisAsyncRead](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L138)

- [`db\redis\redisBufferRead`](../../docs/core_catalog/bindings/db.lm2#L20194)

  Use this function to handle a read event on the descriptor. It will try and read some bytes from the socket and feed them to the reply parser.

  **Call shape [`redisBufferRead`](../../docs/core_catalog/bindings/db.lm2#L20194):**

  ```lm2
  db\redis\hiredis\redisBufferRead(input_c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [hiredis.c:983](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=en#line-983)

  Source: [hiredis.c:978](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.c#L978) · [hiredis.h:330](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L330)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_0105c75108213bcd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis: redisBufferRead](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L330)

- [`db\redis\redisGetReply`](../../docs/core_catalog/bindings/db.lm2#L18802)

  In a blocking context, this function first checks if there are unconsumed replies to return and returns one if so. Otherwise, it flushes the output buffer to the socket and reads until it has a reply. In a non-blocking context, it will return unconsumed replies until there are no more.

  **Call shape [`redisGetReply`](../../docs/core_catalog/bindings/db.lm2#L18802):**

  ```lm2
  db\redis\hiredis\redisGetReply(input_c input_reply)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [hiredis.c:1073](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=en#line-1073)

  Source: [hiredis.h:333](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L333) · [hiredis.h:337](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L337)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_f7ac7d2f306ce3e6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis: redisGetReply](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L337)

- [`db\redis\redisGetReplyFromReader`](../../docs/core_catalog/bindings/db.lm2#L18809)

  Get a reply from our reader or set an error in the context.

  **Call shape [`redisGetReplyFromReader`](../../docs/core_catalog/bindings/db.lm2#L18809):**

  ```lm2
  db\redis\hiredis\redisGetReplyFromReader(input_c input_reply)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [hiredis.c:1052](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=en#line-1052)

  Source: [hiredis.c:1051](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.c#L1051) · [hiredis.h:338](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L338)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_fa0c23fefdb1d5e7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis: redisGetReplyFromReader](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L338)

- [`db\redis\redisIvykisAddRead`](../../docs/core_catalog/bindings/db.lm2#L19766)

  **Call shape [`redisIvykisAddRead`](../../docs/core_catalog/bindings/db.lm2#L19766):**

  ```lm2
  db\redis\hiredis\redisIvykisAddRead(input_privdata)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ivykis.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fivykis.h&lang=en#line-22)

  Source: [ivykis.h:22](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/ivykis.h#L22)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_6d2b8c8fc8f22c10).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisIvykisDelRead`](../../docs/core_catalog/bindings/db.lm2#L19781)

  **Call shape [`redisIvykisDelRead`](../../docs/core_catalog/bindings/db.lm2#L19781):**

  ```lm2
  db\redis\hiredis\redisIvykisDelRead(input_privdata)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ivykis.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fivykis.h&lang=en#line-27)

  Source: [ivykis.h:27](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/ivykis.h#L27)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_f15ba7c54ba3f3dd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisIvykisReadEvent`](../../docs/core_catalog/bindings/db.lm2#L19700)

  **Call shape [`redisIvykisReadEvent`](../../docs/core_catalog/bindings/db.lm2#L19700):**

  ```lm2
  db\redis\hiredis\redisIvykisReadEvent(input_arg)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ivykis.h:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fivykis.h&lang=en#line-12)

  Source: [ivykis.h:12](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/ivykis.h#L12)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_dc3a8b21b9b1293c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisLibevAddRead`](../../docs/core_catalog/bindings/db.lm2#L19791)

  **Call shape [`redisLibevAddRead`](../../docs/core_catalog/bindings/db.lm2#L19791):**

  ```lm2
  db\redis\hiredis\redisLibevAddRead(input_privdata)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [libev.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibev.h&lang=en#line-67)

  Source: [libev.h:67](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libev.h#L67)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_02a4049c28ffb981).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisLibevDelRead`](../../docs/core_catalog/bindings/db.lm2#L19806)

  **Call shape [`redisLibevDelRead`](../../docs/core_catalog/bindings/db.lm2#L19806):**

  ```lm2
  db\redis\hiredis\redisLibevDelRead(input_privdata)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [libev.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibev.h&lang=en#line-78)

  Source: [libev.h:78](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libev.h#L78)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_fc3a4bc04700f739).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisLibevReadEvent`](../../docs/core_catalog/bindings/db.lm2#L18079)

  **Call shape [`redisLibevReadEvent`](../../docs/core_catalog/bindings/db.lm2#L18079):**

  ```lm2
  db\redis\hiredis\redisLibevReadEvent(input_watcher input_revents)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [libev.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibev.h&lang=en#line-47)

  Source: [libev.h:47](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libev.h#L47)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_8556d3d5c1bc4691).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisLibeventAddRead`](../../docs/core_catalog/bindings/db.lm2#L19821)

  **Call shape [`redisLibeventAddRead`](../../docs/core_catalog/bindings/db.lm2#L19821):**

  ```lm2
  db\redis\hiredis\redisLibeventAddRead(input_privdata)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [libevent.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibevent.h&lang=en#line-106)

  Source: [libevent.h:106](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libevent.h#L106)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_5c09ff19cea7bfc0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisLibeventDelRead`](../../docs/core_catalog/bindings/db.lm2#L19836)

  **Call shape [`redisLibeventDelRead`](../../docs/core_catalog/bindings/db.lm2#L19836):**

  ```lm2
  db\redis\hiredis\redisLibeventDelRead(input_privdata)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [libevent.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibevent.h&lang=en#line-110)

  Source: [libevent.h:110](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libevent.h#L110)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_bfd091d35727bf0c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisLibhvAddRead`](../../docs/core_catalog/bindings/db.lm2#L19846)

  **Call shape [`redisLibhvAddRead`](../../docs/core_catalog/bindings/db.lm2#L19846):**

  ```lm2
  db\redis\hiredis\redisLibhvAddRead(input_privdata)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [libhv.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibhv.h&lang=en#line-25)

  Source: [libhv.h:25](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libhv.h#L25)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_0fa11ede812434e4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisLibhvDelRead`](../../docs/core_catalog/bindings/db.lm2#L19861)

  **Call shape [`redisLibhvDelRead`](../../docs/core_catalog/bindings/db.lm2#L19861):**

  ```lm2
  db\redis\hiredis\redisLibhvDelRead(input_privdata)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [libhv.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibhv.h&lang=en#line-30)

  Source: [libhv.h:30](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libhv.h#L30)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_7422f34038b6941d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisLibsdeventAddRead`](../../docs/core_catalog/bindings/db.lm2#L19976)

  **Call shape [`redisLibsdeventAddRead`](../../docs/core_catalog/bindings/db.lm2#L19976):**

  ```lm2
  db\redis\hiredis\redisLibsdeventAddRead(input_userdata)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [libsdevent.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibsdevent.h&lang=en#line-66)

  Source: [libsdevent.h:66](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libsdevent.h#L66)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_39983d8dd78b434c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisLibsdeventDelRead`](../../docs/core_catalog/bindings/db.lm2#L19991)

  **Call shape [`redisLibsdeventDelRead`](../../docs/core_catalog/bindings/db.lm2#L19991):**

  ```lm2
  db\redis\hiredis\redisLibsdeventDelRead(input_userdata)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [libsdevent.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibsdevent.h&lang=en#line-82)

  Source: [libsdevent.h:82](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libsdevent.h#L82)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_fc13878078c43c12).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisLibuvAddRead`](../../docs/core_catalog/bindings/db.lm2#L19871)

  **Call shape [`redisLibuvAddRead`](../../docs/core_catalog/bindings/db.lm2#L19871):**

  ```lm2
  db\redis\hiredis\redisLibuvAddRead(input_privdata)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [libuv.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibuv.h&lang=en#line-30)

  Source: [libuv.h:30](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libuv.h#L30)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_11147d9c163b7a08).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisLibuvDelRead`](../../docs/core_catalog/bindings/db.lm2#L19886)

  **Call shape [`redisLibuvDelRead`](../../docs/core_catalog/bindings/db.lm2#L19886):**

  ```lm2
  db\redis\hiredis\redisLibuvDelRead(input_privdata)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [libuv.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibuv.h&lang=en#line-43)

  Source: [libuv.h:43](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libuv.h#L43)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_19d5e8b55e0611ec).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisMacOSAddRead`](../../docs/core_catalog/bindings/db.lm2#L19896)

  **Call shape [`redisMacOSAddRead`](../../docs/core_catalog/bindings/db.lm2#L19896):**

  ```lm2
  db\redis\hiredis\redisMacOSAddRead(input_privdata)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [macosx.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fmacosx.h&lang=en#line-63)

  Source: [macosx.h:63](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/macosx.h#L63)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_93e33681b3af9750).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisMacOSDelRead`](../../docs/core_catalog/bindings/db.lm2#L19911)

  **Call shape [`redisMacOSDelRead`](../../docs/core_catalog/bindings/db.lm2#L19911):**

  ```lm2
  db\redis\hiredis\redisMacOSDelRead(input_privdata)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [macosx.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fmacosx.h&lang=en#line-68)

  Source: [macosx.h:68](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/macosx.h#L68)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_c0622d992e302e6d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisModuleAddRead`](../../docs/core_catalog/bindings/db.lm2#L19921)

  **Call shape [`redisModuleAddRead`](../../docs/core_catalog/bindings/db.lm2#L19921):**

  ```lm2
  db\redis\hiredis\redisModuleAddRead(input_privdata)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [redismoduleapi.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fredismoduleapi.h&lang=en#line-36)

  Source: [redismoduleapi.h:36](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/redismoduleapi.h#L36)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_1ad03d3962b1d439).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisModuleDelRead`](../../docs/core_catalog/bindings/db.lm2#L19936)

  **Call shape [`redisModuleDelRead`](../../docs/core_catalog/bindings/db.lm2#L19936):**

  ```lm2
  db\redis\hiredis\redisModuleDelRead(input_privdata)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [redismoduleapi.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fredismoduleapi.h&lang=en#line-44)

  Source: [redismoduleapi.h:44](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/redismoduleapi.h#L44)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_058c456774b376fc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisModuleReadEvent`](../../docs/core_catalog/bindings/db.lm2#L18061)

  **Call shape [`redisModuleReadEvent`](../../docs/core_catalog/bindings/db.lm2#L18061):**

  ```lm2
  db\redis\hiredis\redisModuleReadEvent(input_fd input_privdata input_mask)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [redismoduleapi.h:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fredismoduleapi.h&lang=en#line-20)

  Source: [redismoduleapi.h:20](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/redismoduleapi.h#L20)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_6a2392adc836261a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisNetRead`](../../docs/core_catalog/bindings/db.lm2#L18737)

  **Call shape [`redisNetRead`](../../docs/core_catalog/bindings/db.lm2#L18737):**

  ```lm2
  db\redis\hiredis\redisNetRead(input_c input_buf input_bufcap)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [net.c:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fnet.c&lang=en#line-83)

  Source: [net.h:41](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/net.h#L41)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_596f8725306fd670).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisPollAddRead`](../../docs/core_catalog/bindings/db.lm2#L19713)

  **Call shape [`redisPollAddRead`](../../docs/core_catalog/bindings/db.lm2#L19713):**

  ```lm2
  db\redis\hiredis\redisPollAddRead(input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [poll.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fpoll.h&lang=en#line-129)

  Source: [poll.h:129](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/poll.h#L129)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_43dd209abb78b890).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisPollDelRead`](../../docs/core_catalog/bindings/db.lm2#L19728)

  **Call shape [`redisPollDelRead`](../../docs/core_catalog/bindings/db.lm2#L19728):**

  ```lm2
  db\redis\hiredis\redisPollDelRead(input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [poll.h:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fpoll.h&lang=en#line-134)

  Source: [poll.h:134](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/poll.h#L134)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_9a7aa526e2cc8594).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redis_source_add_read`](../../docs/core_catalog/bindings/db.lm2#L17525)

  **Call shape [`redis_source_add_read`](../../docs/core_catalog/bindings/db.lm2#L17525):**

  ```lm2
  db\redis\hiredis\redis_source_add_read(input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [glib.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fglib.h&lang=en#line-17)

  Source: [glib.h:17](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/glib.h#L17)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_e21ced71d3f77542).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redis_source_del_read`](../../docs/core_catalog/bindings/db.lm2#L17540)

  **Call shape [`redis_source_del_read`](../../docs/core_catalog/bindings/db.lm2#L17540):**

  ```lm2
  db\redis\hiredis\redis_source_del_read(input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [glib.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fglib.h&lang=en#line-26)

  Source: [glib.h:26](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/glib.h#L26)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_41b5d1a93d1a3243).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

<a id="purpose-async"></a>
## Asynchronous events and callbacks

An event-loop adapter registers reads, writes and timers for an asynchronous context. The loop invokes handlers; context cleanup must account for those registrations.

| Arguments | Meaning and use |
| --- | --- |
| `ac`, `c` | The selected API object: synchronous/asynchronous client, RESP reader, APR Redis client/server or iterator. It retains state between calls. |
| `timeout`, `tv`, `events`, `revents` | Connection/wait settings. tv/timeout uses the time representation defined by the API, interval_ms uses milliseconds and usec uses microseconds; event masks select reads/writes. |
| `privdata`, `data`, `userdata`, `fn`, `arg`, `watcher`, `el`, `base` | A callback, its user data and the event loop. The asynchronous client invokes the handler after an event or reply. |

- [`db\redis\on_handle_close`](../../docs/core_catalog/bindings/db.lm2#L20323)

  **Call shape [`on_handle_close`](../../docs/core_catalog/bindings/db.lm2#L20323):**

  ```lm2
  db\redis\hiredis\on_handle_close(input_handle)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [libuv.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibuv.h&lang=en#line-91)

  Source: [libuv.h:91](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libuv.h#L91)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_7fd1700a46455e14).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisAeWriteEvent`](../../docs/core_catalog/bindings/db.lm2#L18242)

  **Call shape [`redisAeWriteEvent`](../../docs/core_catalog/bindings/db.lm2#L18242):**

  ```lm2
  db\redis\hiredis\redisAeWriteEvent(input_el input_fd input_privdata input_mask)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ae.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fae.h&lang=en#line-52)

  Source: [ae.h:52](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/ae.h#L52)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_5638c67dfc8c135e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisAsyncFree`](../../docs/core_catalog/bindings/db.lm2#L20156)

  Free the async context. When this function is called from a callback, control needs to be returned to redisProcessCallbacks() before actual free'ing. To do so, a flag is set on the context which is picked up by redisProcessCallbacks(). Otherwise, the context is immediately free'd.

  **Call shape [`redisAsyncFree`](../../docs/core_catalog/bindings/db.lm2#L20156):**

  ```lm2
  db\redis\hiredis\redisAsyncFree(input_ac)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [async.c:415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.c&lang=en#line-415)

  Source: [async.c:411](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.c#L411) · [async.h:132](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L132)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_90ab66d82a8938c0).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Asynchronous I/O](https://en.wikipedia.org/wiki/Asynchronous_I/O) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis: redisAsyncFree](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L132)

- [`db\redis\redisAsyncHandleWrite`](../../docs/core_catalog/bindings/db.lm2#L20172)

  **Call shape [`redisAsyncHandleWrite`](../../docs/core_catalog/bindings/db.lm2#L20172):**

  ```lm2
  db\redis\hiredis\redisAsyncHandleWrite(input_ac)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [async.c:759](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.c&lang=en#line-759)

  Source: [async.h:136](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L136)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_d0b3b4254736f724).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Asynchronous I/O](https://en.wikipedia.org/wiki/Asynchronous_I/O) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis: redisAsyncHandleWrite](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L136)

- [`db\redis\redisAsyncSetPushCallback`](../../docs/core_catalog/bindings/db.lm2#L18417)

  **Call shape [`redisAsyncSetPushCallback`](../../docs/core_catalog/bindings/db.lm2#L18417):**

  ```lm2
  db\redis\hiredis\redisAsyncSetPushCallback(input_ac input_fn)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [async.c:1011](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.c&lang=en#line-1011)

  Source: [async.h:129](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L129)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_a64d0373cb5c13d2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Asynchronous I/O](https://en.wikipedia.org/wiki/Asynchronous_I/O) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis: redisAsyncSetPushCallback](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L129)

- [`db\redis\redisAsyncWrite`](../../docs/core_catalog/bindings/db.lm2#L20182)

  **Call shape [`redisAsyncWrite`](../../docs/core_catalog/bindings/db.lm2#L20182):**

  ```lm2
  db\redis\hiredis\redisAsyncWrite(input_ac)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [async.c:741](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.c&lang=en#line-741)

  Source: [async.h:139](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L139)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_a69c5aa3d3c638dc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Asynchronous I/O](https://en.wikipedia.org/wiki/Asynchronous_I/O) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis: redisAsyncWrite](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L139)

- [`db\redis\redisIvykisWriteEvent`](../../docs/core_catalog/bindings/db.lm2#L19705)

  **Call shape [`redisIvykisWriteEvent`](../../docs/core_catalog/bindings/db.lm2#L19705):**

  ```lm2
  db\redis\hiredis\redisIvykisWriteEvent(input_arg)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ivykis.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fivykis.h&lang=en#line-17)

  Source: [ivykis.h:17](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/ivykis.h#L17)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_930d0977ca12c002).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisLibevWriteEvent`](../../docs/core_catalog/bindings/db.lm2#L18085)

  **Call shape [`redisLibevWriteEvent`](../../docs/core_catalog/bindings/db.lm2#L18085):**

  ```lm2
  db\redis\hiredis\redisLibevWriteEvent(input_watcher input_revents)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [libev.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibev.h&lang=en#line-57)

  Source: [libev.h:57](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libev.h#L57)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_cd6cf4616ddb9db4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisLibeventAddWrite`](../../docs/core_catalog/bindings/db.lm2#L19826)

  **Call shape [`redisLibeventAddWrite`](../../docs/core_catalog/bindings/db.lm2#L19826):**

  ```lm2
  db\redis\hiredis\redisLibeventAddWrite(input_privdata)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [libevent.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibevent.h&lang=en#line-114)

  Source: [libevent.h:114](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libevent.h#L114)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_af62d21f7f06c418).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisLibeventAttach`](../../docs/core_catalog/bindings/db.lm2#L18523)

  **Call shape [`redisLibeventAttach`](../../docs/core_catalog/bindings/db.lm2#L18523):**

  ```lm2
  db\redis\hiredis\redisLibeventAttach(input_ac input_base)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [libevent.h:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibevent.h&lang=en#line-146)

  Source: [libevent.h:146](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libevent.h#L146)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_c6e4e6e5477893e9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisLibeventCleanup`](../../docs/core_catalog/bindings/db.lm2#L19831)

  **Call shape [`redisLibeventCleanup`](../../docs/core_catalog/bindings/db.lm2#L19831):**

  ```lm2
  db\redis\hiredis\redisLibeventCleanup(input_privdata)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [libevent.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibevent.h&lang=en#line-122)

  Source: [libevent.h:122](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libevent.h#L122)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_c42ca7051f0207bf).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisLibeventDelWrite`](../../docs/core_catalog/bindings/db.lm2#L19841)

  **Call shape [`redisLibeventDelWrite`](../../docs/core_catalog/bindings/db.lm2#L19841):**

  ```lm2
  db\redis\hiredis\redisLibeventDelWrite(input_privdata)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [libevent.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibevent.h&lang=en#line-118)

  Source: [libevent.h:118](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libevent.h#L118)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_acc6f5d049aaac6a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisLibeventDestroy`](../../docs/core_catalog/bindings/db.lm2#L20256)

  **Call shape [`redisLibeventDestroy`](../../docs/core_catalog/bindings/db.lm2#L20256):**

  ```lm2
  db\redis\hiredis\redisLibeventDestroy(input_e)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [libevent.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibevent.h&lang=en#line-49)

  Source: [libevent.h:49](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libevent.h#L49)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_7ee98ea449cf96e8).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisLibeventHandler`](../../docs/core_catalog/bindings/db.lm2#L18036)

  **Call shape [`redisLibeventHandler`](../../docs/core_catalog/bindings/db.lm2#L18036):**

  ```lm2
  db\redis\hiredis\redisLibeventHandler(input_fd input_event input_arg)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [libevent.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibevent.h&lang=en#line-53)

  Source: [libevent.h:53](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libevent.h#L53)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_6831c51d87ce20ec).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisLibeventUpdate`](../../docs/core_catalog/bindings/db.lm2#L18146)

  **Call shape [`redisLibeventUpdate`](../../docs/core_catalog/bindings/db.lm2#L18146):**

  ```lm2
  db\redis\hiredis\redisLibeventUpdate(input_privdata input_flag input_isRemove)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [libevent.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibevent.h&lang=en#line-82)

  Source: [libevent.h:82](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libevent.h#L82)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_f5c3504e33072eee).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisLibhvHandleEvents`](../../docs/core_catalog/bindings/db.lm2#L20092)

  **Call shape [`redisLibhvHandleEvents`](../../docs/core_catalog/bindings/db.lm2#L20092):**

  ```lm2
  db\redis\hiredis\redisLibhvHandleEvents(input_io)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [libhv.h:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibhv.h&lang=en#line-13)

  Source: [libhv.h:13](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libhv.h#L13)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_a68bcc66ed08af3e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisLibsdeventAddWrite`](../../docs/core_catalog/bindings/db.lm2#L19981)

  **Call shape [`redisLibsdeventAddWrite`](../../docs/core_catalog/bindings/db.lm2#L19981):**

  ```lm2
  db\redis\hiredis\redisLibsdeventAddWrite(input_userdata)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [libsdevent.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibsdevent.h&lang=en#line-94)

  Source: [libsdevent.h:94](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libsdevent.h#L94)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_757142c2eface892).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisLibsdeventAttach`](../../docs/core_catalog/bindings/db.lm2#L18535)

  **Call shape [`redisLibsdeventAttach`](../../docs/core_catalog/bindings/db.lm2#L18535):**

  ```lm2
  db\redis\hiredis\redisLibsdeventAttach(input_ac input_event)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [libsdevent.h:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibsdevent.h&lang=en#line-147)

  Source: [libsdevent.h:147](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libsdevent.h#L147)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_0213ccb5fa33199a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisLibsdeventCleanup`](../../docs/core_catalog/bindings/db.lm2#L19986)

  **Call shape [`redisLibsdeventCleanup`](../../docs/core_catalog/bindings/db.lm2#L19986):**

  ```lm2
  db\redis\hiredis\redisLibsdeventCleanup(input_userdata)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [libsdevent.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibsdevent.h&lang=en#line-122)

  Source: [libsdevent.h:122](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libsdevent.h#L122)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_a7ce0a505eccb1aa).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisLibsdeventDelWrite`](../../docs/core_catalog/bindings/db.lm2#L19996)

  **Call shape [`redisLibsdeventDelWrite`](../../docs/core_catalog/bindings/db.lm2#L19996):**

  ```lm2
  db\redis\hiredis\redisLibsdeventDelWrite(input_userdata)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [libsdevent.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibsdevent.h&lang=en#line-110)

  Source: [libsdevent.h:110](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libsdevent.h#L110)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_bf028fa7dbefae66).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisLibsdeventDestroy`](../../docs/core_catalog/bindings/db.lm2#L20265)

  **Call shape [`redisLibsdeventDestroy`](../../docs/core_catalog/bindings/db.lm2#L20265):**

  ```lm2
  db\redis\hiredis\redisLibsdeventDestroy(input_e)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [libsdevent.h:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibsdevent.h&lang=en#line-20)

  Source: [libsdevent.h:20](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libsdevent.h#L20)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_3eee01950962774b).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisLibsdeventHandler`](../../docs/core_catalog/bindings/db.lm2#L18946)

  **Call shape [`redisLibsdeventHandler`](../../docs/core_catalog/bindings/db.lm2#L18946):**

  ```lm2
  db\redis\hiredis\redisLibsdeventHandler(input_s input_fd input_event input_userdata)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [libsdevent.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibsdevent.h&lang=en#line-39)

  Source: [libsdevent.h:39](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libsdevent.h#L39)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_47223b057b754518).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisLibuvPoll`](../../docs/core_catalog/bindings/db.lm2#L19035)

  **Call shape [`redisLibuvPoll`](../../docs/core_catalog/bindings/db.lm2#L19035):**

  ```lm2
  db\redis\hiredis\redisLibuvPoll(input_handle input_status input_events)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [libuv.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibuv.h&lang=en#line-17)

  Source: [libuv.h:17](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libuv.h#L17)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_afd9b90c2c11f934).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisMacOSAsyncCallback`](../../docs/core_catalog/bindings/db.lm2#L17636)

  **Call shape [`redisMacOSAsyncCallback`](../../docs/core_catalog/bindings/db.lm2#L17636):**

  ```lm2
  db\redis\hiredis\redisMacOSAsyncCallback(input_s input_callbackType input_address input_data input_info)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [macosx.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fmacosx.h&lang=en#line-88)

  Source: [macosx.h:88](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/macosx.h#L88)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_ba029d60e4b996f1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Asynchronous I/O](https://en.wikipedia.org/wiki/Asynchronous_I/O) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisModuleWriteEvent`](../../docs/core_catalog/bindings/db.lm2#L18068)

  **Call shape [`redisModuleWriteEvent`](../../docs/core_catalog/bindings/db.lm2#L18068):**

  ```lm2
  db\redis\hiredis\redisModuleWriteEvent(input_fd input_privdata input_mask)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [redismoduleapi.h:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fredismoduleapi.h&lang=en#line-28)

  Source: [redismoduleapi.h:28](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/redismoduleapi.h#L28)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_1bceb9a0ad00e5ed).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisPollAddWrite`](../../docs/core_catalog/bindings/db.lm2#L19718)

  **Call shape [`redisPollAddWrite`](../../docs/core_catalog/bindings/db.lm2#L19718):**

  ```lm2
  db\redis\hiredis\redisPollAddWrite(input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [poll.h:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fpoll.h&lang=en#line-139)

  Source: [poll.h:139](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/poll.h#L139)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_b8ee4f1a9f53c0f8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisPollAttach`](../../docs/core_catalog/bindings/db.lm2#L20127)

  **Upstream usage excerpt:**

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

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: BSD-3-Clause. Execution: NOT_RUN. Source prerequisites: Redis на 127.0.0.1:6379; значение для SET берётся из последнего argv.

  **Call shape [`redisPollAttach`](../../docs/core_catalog/bindings/db.lm2#L20127):**

  ```lm2
  db\redis\hiredis\redisPollAttach(input_ac)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [poll.h:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fpoll.h&lang=en#line-166)

  Source: [poll.h:166](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/poll.h#L166) · [example-poll.c:52](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/hiredis/examples/example-poll.c#L52)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_da040babca26d447).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisPollCleanup`](../../docs/core_catalog/bindings/db.lm2#L19723)

  **Call shape [`redisPollCleanup`](../../docs/core_catalog/bindings/db.lm2#L19723):**

  ```lm2
  db\redis\hiredis\redisPollCleanup(input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [poll.h:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fpoll.h&lang=en#line-149)

  Source: [poll.h:149](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/poll.h#L149)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_e473b63e32f63b44).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisPollDelWrite`](../../docs/core_catalog/bindings/db.lm2#L19733)

  **Call shape [`redisPollDelWrite`](../../docs/core_catalog/bindings/db.lm2#L19733):**

  ```lm2
  db\redis\hiredis\redisPollDelWrite(input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [poll.h:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fpoll.h&lang=en#line-144)

  Source: [poll.h:144](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/poll.h#L144)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_b4470f35adac0394).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisPollGetNow`](../../docs/core_catalog/bindings/db.lm2#L19461)

  **Call shape [`redisPollGetNow`](../../docs/core_catalog/bindings/db.lm2#L19461):**

  ```lm2
  db\redis\hiredis\redisPollGetNow()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **Implementation in header:** [poll.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fpoll.h&lang=en#line-34)

  Source: [poll.h:34](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/poll.h#L34)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_747b5fe698787578).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisPollScheduleTimer`](../../docs/core_catalog/bindings/db.lm2#L18175)

  **Call shape [`redisPollScheduleTimer`](../../docs/core_catalog/bindings/db.lm2#L18175):**

  ```lm2
  db\redis\hiredis\redisPollScheduleTimer(input_data input_tv)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [poll.h:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fpoll.h&lang=en#line-159)

  Source: [poll.h:159](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/poll.h#L159)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_2bfe5df84cc577d6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisPollTick`](../../docs/core_catalog/bindings/db.lm2#L18381)

  Poll for io, handling any pending callbacks. The timeout argument can be positive to wait for a maximum given time for IO, zero to poll, or negative to wait forever

  **Upstream usage excerpt:**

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

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: BSD-3-Clause. Execution: NOT_RUN. Source prerequisites: Redis на 127.0.0.1:6379; значение для SET берётся из последнего argv.

  **Call shape [`redisPollTick`](../../docs/core_catalog/bindings/db.lm2#L18381):**

  ```lm2
  db\redis\hiredis\redisPollTick(input_ac input_timeout)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [poll.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fpoll.h&lang=en#line-52)

  Source: [poll.h:49](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/poll.h#L49) · [poll.h:52](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/poll.h#L52)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_84c7c7d74a5b2376).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisPollTimevalToDouble`](../../docs/core_catalog/bindings/db.lm2#L20314)

  **Call shape [`redisPollTimevalToDouble`](../../docs/core_catalog/bindings/db.lm2#L20314):**

  ```lm2
  db\redis\hiredis\redisPollTimevalToDouble(input_tv)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [poll.h:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fpoll.h&lang=en#line-28)

  Source: [poll.h:28](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/poll.h#L28)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_8e22746b40b4a3f1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisSetPushCallback`](../../docs/core_catalog/bindings/db.lm2#L18774)

  Set a user provided RESP3 PUSH handler and return any old one set.

  **Call shape [`redisSetPushCallback`](../../docs/core_catalog/bindings/db.lm2#L18774):**

  ```lm2
  db\redis\hiredis\redisSetPushCallback(input_c input_fn)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [hiredis.c:972](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=en#line-972)

  Source: [hiredis.c:971](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.c#L971) · [hiredis.h:323](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L323)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_689f3fd55904c3b9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis: redisSetPushCallback](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L323)

- [`db\redis\win32_poll`](../../docs/core_catalog/bindings/db.lm2#L19022)

  **Call shape [`win32_poll`](../../docs/core_catalog/bindings/db.lm2#L19022):**

  ```lm2
  db\redis\hiredis\win32_poll(input_fds input_nfds input_timeout)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sockcompat.c:258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsockcompat.c&lang=en#line-258)

  Source: [sockcompat.h:73](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sockcompat.h#L73)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_0ef10083ac492e03).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

<a id="purpose-strings"></a>
## Strings and buffers

SDS strings track length and capacity separately from content. They can grow or shrink; allocation and release must use the selected hiredis allocators.

### Strings with length and capacity

| Arguments | Meaning and use |
| --- | --- |
| `s`, `t`, `len`, `init`, `ptr`, `newlen`, `size`, `s1` | A mutable SDS string, appended data and byte lengths. Retain the returned pointer: changing capacity can relocate the buffer. |
| `argc`, `argv`, `sep`, `seplen`, `count`, `tokens`, `start`, `end` | Join arguments and a separator with its length; split returns tokens/count. start/end select a range, and from/to specify a character replacement map. |
| `fmt`, `varargs`, `ap`, `value` | A format and values for appending formatted text, or a number to convert to SDS. |

- [`db\redis\sdsAllocPtr`](../../docs/core_catalog/bindings/db.lm2#L20379)

  Return the pointer of the actual SDS allocation (normally SDS strings are referenced by the start of the string buffer).

  **Call shape [`sdsAllocPtr`](../../docs/core_catalog/bindings/db.lm2#L20379):**

  ```lm2
  db\redis\hiredis\sdsAllocPtr(input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sds.c:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-290)

  Source: [sds.c:288](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L288) · [sds.h:270](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L270)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_5ea7d1363dddcc81).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis: sdsAllocPtr](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L270)

- [`db\redis\sdsAllocSize`](../../docs/core_catalog/bindings/db.lm2#L20390)

  Return the total size of the allocation of the specifed sds string, including: 1) The sds header before the pointer. 2) The string. 3) The free buffer at the end if any. 4) The implicit null term.

  **Call shape [`sdsAllocSize`](../../docs/core_catalog/bindings/db.lm2#L20390):**

  ```lm2
  db\redis\hiredis\sdsAllocSize(input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sds.c:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-283)

  Source: [sds.c:276](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L276) · [sds.h:269](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L269)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_c372b436a49df255).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis: sdsAllocSize](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L269)

- [`db\redis\sdsIncrLen`](../../docs/core_catalog/bindings/db.lm2#L19186)

  Increment the sds length and decrements the left free space at the end of the string according to 'incr'. Also set the null term in the new end of the string.

  **Call shape [`sdsIncrLen`](../../docs/core_catalog/bindings/db.lm2#L19186):**

  ```lm2
  db\redis\hiredis\sdsIncrLen(input_s input_incr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sds.c:317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-317)

  Source: [sds.c:294](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L294) · [sds.h:267](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L267)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_d65909a53c2109f9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis: sdsIncrLen](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L267)

- [`db\redis\sdsMakeRoomFor`](../../docs/core_catalog/bindings/db.lm2#L19217)

  Low level functions exposed to the user API

  **Call shape [`sdsMakeRoomFor`](../../docs/core_catalog/bindings/db.lm2#L19217):**

  ```lm2
  db\redis\hiredis\sdsMakeRoomFor(input_s input_addlen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sds.c:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-197)

  Source: [sds.c:191](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L191) · [sds.h:265](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L265)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_625857ea8da979dd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis: sdsMakeRoomFor](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L266)

- [`db\redis\sdsRemoveFreeSpace`](../../docs/core_catalog/bindings/db.lm2#L20368)

  Reallocate the sds string so that it has no free space at the end. The contained string remains not altered, but next concatenation operations will require a reallocation.

  **Call shape [`sdsRemoveFreeSpace`](../../docs/core_catalog/bindings/db.lm2#L20368):**

  ```lm2
  db\redis\hiredis\sdsRemoveFreeSpace(input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sds.c:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-250)

  Source: [sds.c:244](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L244) · [sds.h:268](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L268)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_0e8553d2517efa63).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis: sdsRemoveFreeSpace](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L268)

- [`db\redis\sdsTest`](../../docs/core_catalog/bindings/db.lm2#L18048)

  **Call shape [`sdsTest`](../../docs/core_catalog/bindings/db.lm2#L18048):**

  ```lm2
  db\redis\hiredis\sdsTest(input_argc input_argv)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sds.h:281](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L281)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_3140008981a5ca51).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis: sdsTest](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L281)

- [`db\redis\sds_free`](../../docs/core_catalog/bindings/db.lm2#L19959)

  **Call shape [`sds_free`](../../docs/core_catalog/bindings/db.lm2#L19959):**

  ```lm2
  db\redis\hiredis\sds_free(input_ptr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sds.c:1116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-1116)

  Source: [sds.h:278](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L278)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_cff81671f128a4bf).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis: sds_free](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L278)

- [`db\redis\sds_malloc`](../../docs/core_catalog/bindings/db.lm2#L20455)

  Export the allocator used by SDS to the program using SDS. Sometimes the program SDS is linked to, may use a different set of allocators, but may want to allocate or free things that SDS will respectively free or allocate.

  **Call shape [`sds_malloc`](../../docs/core_catalog/bindings/db.lm2#L20455):**

  ```lm2
  db\redis\hiredis\sds_malloc(input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sds.c:1114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-1114)

  Source: [sds.c:1109](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L1109) · [sds.h:272](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L272)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_1195bd3f70855df0).

  **Further reading:** [DevDocs: malloc (related C operation)](https://devdocs.io/c/memory/malloc) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis: sds_malloc](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L276)

- [`db\redis\sds_realloc`](../../docs/core_catalog/bindings/db.lm2#L18164)

  **Call shape [`sds_realloc`](../../docs/core_catalog/bindings/db.lm2#L18164):**

  ```lm2
  db\redis\hiredis\sds_realloc(input_ptr input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sds.c:1115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-1115)

  Source: [sds.h:277](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L277)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_d5f2eea9b536de88).

  **Further reading:** [DevDocs: realloc (related C operation)](https://devdocs.io/c/memory/realloc) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis: sds_realloc](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L277)

- [`db\redis\sdsalloc`](../../docs/core_catalog/bindings/db.lm2#L17346)

  sdsalloc() = sdsavail() + sdslen()

  **Call shape [`sdsalloc`](../../docs/core_catalog/bindings/db.lm2#L17346):**

  ```lm2
  db\redis\hiredis\sdsalloc(input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [sds.h:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=en#line-190)

  Source: [sds.h:189](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L189) · [sds.h:190](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L190)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_a07f1f7b78e3037c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis: sdsalloc](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L190)

- [`db\redis\sdsavail`](../../docs/core_catalog/bindings/db.lm2#L17351)

  **Call shape [`sdsavail`](../../docs/core_catalog/bindings/db.lm2#L17351):**

  ```lm2
  db\redis\hiredis\sdsavail(input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [sds.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=en#line-114)

  Source: [sds.h:114](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L114)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_6f092252bab7e64b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis: sdsavail](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L114)

- [`db\redis\sdscat`](../../docs/core_catalog/bindings/db.lm2#L19072)

  Append the specified null termianted C string to the sds string 's'.

  **Call shape [`sdscat`](../../docs/core_catalog/bindings/db.lm2#L19072):**

  ```lm2
  db\redis\hiredis\sdscat(input_s input_t)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sds.c:396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-396)

  Source: [sds.c:392](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L392) · [sds.h:235](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L235)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_c663a12f3c6c3465).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis: sdscat](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L235)

- [`db\redis\sdscatfmt`](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_ea1817eabf280a90)

  **Call form `sdscatfmt`:** variadic arguments require a finite typed specialization

  **C implementation:** [sds.c:584](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-584)

  Source: [sds.h:248](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L248)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_ea1817eabf280a90).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis: sdscatfmt](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L248)

- [`db\redis\sdscatlen`](../../docs/core_catalog/bindings/db.lm2#L19173)

  Append the specified binary-safe string pointed by 't' of 'len' bytes to the end of the specified sds string 's'.

  **Call shape [`sdscatlen`](../../docs/core_catalog/bindings/db.lm2#L19173):**

  ```lm2
  db\redis\hiredis\sdscatlen(input_s input_t input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sds.c:381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-381)

  Source: [sds.c:376](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L376) · [sds.h:234](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L234)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_770021b9490020c8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis: sdscatlen](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L234)

- [`db\redis\sdscatprintf`](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_22804c7b2d8d47ab)

  **Call form `sdscatprintf`:** variadic arguments require a finite typed specialization

  **C implementation:** [sds.c:559](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-559)

  Source: [sds.h:242](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L242)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_22804c7b2d8d47ab).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis: sdscatprintf](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L242)

- [`db\redis\sdscatrepr`](../../docs/core_catalog/bindings/db.lm2#L19114)

  Append to the sds string "s" an escaped string representation where all the non-printable characters (tested with isprint()) are turned into escapes in the form "\n\r\a...." or "\x<hex-number>".

  **Call shape [`sdscatrepr`](../../docs/core_catalog/bindings/db.lm2#L19114):**

  ```lm2
  db\redis\hiredis\sdscatrepr(input_s input_p input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sds.c:875](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-875)

  Source: [sds.c:869](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L869) · [sds.h:259](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L259)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_15a8ebc275173bed).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis: sdscatrepr](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L259)

- [`db\redis\sdscatsds`](../../docs/core_catalog/bindings/db.lm2#L19157)

  Append the specified sds 't' to the existing sds 's'.

  **Call shape [`sdscatsds`](../../docs/core_catalog/bindings/db.lm2#L19157):**

  ```lm2
  db\redis\hiredis\sdscatsds(input_s input_t)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sds.c:404](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-404)

  Source: [sds.c:400](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L400) · [sds.h:236](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L236)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_1219456f18aa2970).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis: sdscatsds](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L236)

- [`db\redis\sdscatvprintf`](../../docs/core_catalog/bindings/db.lm2#L19144)

  Like sdscatprintf() but gets va_list instead of being variadic.

  **Call shape [`sdscatvprintf`](../../docs/core_catalog/bindings/db.lm2#L19144):**

  ```lm2
  db\redis\hiredis\sdscatvprintf(input_s input_fmt input_ap)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sds.c:506](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-506)

  Source: [sds.c:505](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L505) · [sds.h:240](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L240)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_36effcd5d7e6769b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis: sdscatvprintf](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L240)

- [`db\redis\sdsclear`](../../docs/core_catalog/bindings/db.lm2#L20401)

  Modify an sds string in-place to make it empty (zero length). However all the existing buffer is not discarded but set as free space so that next append operations will not require allocations up to the number of bytes previously available.

  **Call shape [`sdsclear`](../../docs/core_catalog/bindings/db.lm2#L20401):**

  ```lm2
  db\redis\hiredis\sdsclear(input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sds.c:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-186)

  Source: [sds.c:182](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L182) · [sds.h:252](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L252)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_904e39db26b10c4f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis: sdsclear](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L252)

- [`db\redis\sdscmp`](../../docs/core_catalog/bindings/db.lm2#L17326)

  Compare two sds strings s1 and s2 with memcmp().

  **Result:** positive if s1 > s2.
  negative if s1 < s2.
  0 if s1 and s2 are exactly the same binary string.

  If two strings share exactly the same prefix, but one of the two has
  additional characters, the longer string is considered to be greater than
  the smaller one.

  **Call shape [`sdscmp`](../../docs/core_catalog/bindings/db.lm2#L17326):**

  ```lm2
  db\redis\hiredis\sdscmp(input_s1 input_s2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sds.c:784](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-784)

  Source: [sds.c:773](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L773) · [sds.h:253](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L253)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_eb5f7451e448fa2e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis: sdscmp](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L253)

- [`db\redis\sdscpy`](../../docs/core_catalog/bindings/db.lm2#L19080)

  Like sdscpylen() but 't' must be a null-terminated string so that the length of the string is obtained with strlen().

  **Call shape [`sdscpy`](../../docs/core_catalog/bindings/db.lm2#L19080):**

  ```lm2
  db\redis\hiredis\sdscpy(input_s input_t)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sds.c:423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-423)

  Source: [sds.c:421](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L421) · [sds.h:238](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L238)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_b4ce178c3dd22948).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis: sdscpy](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L238)

- [`db\redis\sdscpylen`](../../docs/core_catalog/bindings/db.lm2#L19129)

  Destructively modify the sds string 's' to hold the specified binary safe string pointed by 't' of length 'len' bytes.

  **Call shape [`sdscpylen`](../../docs/core_catalog/bindings/db.lm2#L19129):**

  ```lm2
  db\redis\hiredis\sdscpylen(input_s input_t input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sds.c:410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-410)

  Source: [sds.c:408](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L408) · [sds.h:237](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L237)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_208fff52ff97d2c0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis: sdscpylen](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L237)

- [`db\redis\sdsdup`](../../docs/core_catalog/bindings/db.lm2#L17336)

  Duplicate an sds string.

  **Call shape [`sdsdup`](../../docs/core_catalog/bindings/db.lm2#L17336):**

  ```lm2
  db\redis\hiredis\sdsdup(input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sds.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-153)

  Source: [sds.c:152](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L152) · [sds.h:231](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L231)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_2573fd0ba47db05c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis: sdsdup](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L231)

- [`db\redis\sdsempty`](../../docs/core_catalog/bindings/db.lm2#L19502)

  Create an empty (zero length) sds string. Even in this case the string always has an implicit null term.

  **Call shape [`sdsempty`](../../docs/core_catalog/bindings/db.lm2#L19502):**

  ```lm2
  db\redis\hiredis\sdsempty()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [sds.c:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-142)

  Source: [sds.c:140](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L140) · [sds.h:230](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L230)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_71b9a254666d4ec2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis: sdsempty](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L230)

- [`db\redis\sdsfree`](../../docs/core_catalog/bindings/db.lm2#L20407)

  Free an sds string. No operation is performed if 's' is NULL.

  **Call shape [`sdsfree`](../../docs/core_catalog/bindings/db.lm2#L20407):**

  ```lm2
  db\redis\hiredis\sdsfree(input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sds.c:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-158)

  Source: [sds.c:157](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L157) · [sds.h:232](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L232)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_571e7a3d75625160).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis: sdsfree](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L232)

- [`db\redis\sdsfreesplitres`](../../docs/core_catalog/bindings/db.lm2#L18972)

  Free the result returned by sdssplitlen(), or do nothing if 'tokens' is NULL.

  **Call shape [`sdsfreesplitres`](../../docs/core_catalog/bindings/db.lm2#L18972):**

  ```lm2
  db\redis\hiredis\sdsfreesplitres(input_tokens input_count)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sds.c:862](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-862)

  Source: [sds.c:861](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L861) · [sds.h:255](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L255)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_6070977ddb5dcee7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis: sdsfreesplitres](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L255)

- [`db\redis\sdsfromlonglong`](../../docs/core_catalog/bindings/db.lm2#L17619)

  Create an sds string from a long long value. It is much faster than:

  **Call shape [`sdsfromlonglong`](../../docs/core_catalog/bindings/db.lm2#L17619):**

  ```lm2
  db\redis\hiredis\sdsfromlonglong(input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sds.c:498](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-498)

  Source: [sds.c:494](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L494) · [sds.h:258](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L258)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_7bc95fdc5e030697).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis: sdsfromlonglong](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L258)

- [`db\redis\sdsgrowzero`](../../docs/core_catalog/bindings/db.lm2#L19240)

  Grow the sds to have the specified length. Bytes that were not part of the original length of the sds will be set to zero.

  **Call shape [`sdsgrowzero`](../../docs/core_catalog/bindings/db.lm2#L19240):**

  ```lm2
  db\redis\hiredis\sdsgrowzero(input_s input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sds.c:363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-363)

  Source: [sds.c:358](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L358) · [sds.h:233](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L233)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_e28f98ce51d45b5a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis: sdsgrowzero](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L233)

- [`db\redis\sdsinclen`](../../docs/core_catalog/bindings/db.lm2#L19227)

  **Call shape [`sdsinclen`](../../docs/core_catalog/bindings/db.lm2#L19227):**

  ```lm2
  db\redis\hiredis\sdsinclen(input_s input_inc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [sds.h:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=en#line-164)

  Source: [sds.h:164](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L164)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_ac4646f1a3f022cb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis: sdsinclen](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L164)

- [`db\redis\sdsjoin`](../../docs/core_catalog/bindings/db.lm2#L18930)

  Join an array of C strings using the specified separator (also a C string). Returns the result as an sds string.

  **Call shape [`sdsjoin`](../../docs/core_catalog/bindings/db.lm2#L18930):**

  ```lm2
  db\redis\hiredis\sdsjoin(input_argv input_argc input_sep)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sds.c:1086](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-1086)

  Source: [sds.c:1084](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L1084) · [sds.h:262](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L262)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_62cc635fee6ac47e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis: sdsjoin](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L262)

- [`db\redis\sdsjoinsds`](../../docs/core_catalog/bindings/db.lm2#L19008)

  Like sdsjoin, but joins an array of SDS strings.

  **Call shape [`sdsjoinsds`](../../docs/core_catalog/bindings/db.lm2#L19008):**

  ```lm2
  db\redis\hiredis\sdsjoinsds(input_argv input_argc input_sep input_seplen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sds.c:1098](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-1098)

  Source: [sds.c:1097](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L1097) · [sds.h:263](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L263)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_1aeb3ac667375cb6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis: sdsjoinsds](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L263)

- [`db\redis\sdslen`](../../docs/core_catalog/bindings/db.lm2#L17356)

  **Call shape [`sdslen`](../../docs/core_catalog/bindings/db.lm2#L17356):**

  ```lm2
  db\redis\hiredis\sdslen(input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [sds.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=en#line-97)

  Source: [sds.h:97](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L97)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_7c33f7f035161c35).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis: sdslen](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L97)

- [`db\redis\sdsmapchars`](../../docs/core_catalog/bindings/db.lm2#L19098)

  Modify the string substituting all the occurrences of the set of characters specified in the 'from' string to the corresponding character in the 'to' array.

  **Call shape [`sdsmapchars`](../../docs/core_catalog/bindings/db.lm2#L19098):**

  ```lm2
  db\redis\hiredis\sdsmapchars(input_s input_from input_to input_setlen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sds.c:1070](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-1070)

  Source: [sds.c:1061](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L1061) · [sds.h:261](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L261)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_cb6a6d6763f47f98).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis: sdsmapchars](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L261)

- [`db\redis\sdsnew`](../../docs/core_catalog/bindings/db.lm2#L17258)

  Create a new sds string starting from a null terminated C string.

  **Call shape [`sdsnew`](../../docs/core_catalog/bindings/db.lm2#L17258):**

  ```lm2
  db\redis\hiredis\sdsnew(input_init)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sds.c:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-147)

  Source: [sds.c:146](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L146) · [sds.h:229](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L229)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_de12b44eb4bf15d6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis: sdsnew](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L229)

- [`db\redis\sdsnewlen`](../../docs/core_catalog/bindings/db.lm2#L18023)

  Create a new sds string with the content specified by the 'init' pointer and 'initlen'. If NULL is used for 'init' the string is initialized with zero bytes.

  **Call shape [`sdsnewlen`](../../docs/core_catalog/bindings/db.lm2#L18023):**

  ```lm2
  db\redis\hiredis\sdsnewlen(input_init input_initlen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sds.c:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-83)

  Source: [sds.c:71](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L71) · [sds.h:228](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L228)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_de7fa1cce642e54b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis: sdsnewlen](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L228)

- [`db\redis\sdsrange`](../../docs/core_catalog/bindings/db.lm2#L19204)

  Turn the string into a smaller (or equal) string containing only the substring specified by the 'start' and 'end' indexes.

  **Result:** -1 (error) if sdslen(s) is larger than maximum positive ssize_t value.
  0 on success.

  Example:

  s = sdsnew("Hello World");
  sdsrange(s,1,-1); => "ello World"

  **Call shape [`sdsrange`](../../docs/core_catalog/bindings/db.lm2#L19204):**

  ```lm2
  db\redis\hiredis\sdsrange(input_s input_start input_end)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sds.c:729](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-729)

  Source: [sds.c:709](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L709) · [sds.h:250](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L250)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_89268329fd5df91a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis: sdsrange](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L250)

- [`db\redis\sdssetalloc`](../../docs/core_catalog/bindings/db.lm2#L19250)

  **Call shape [`sdssetalloc`](../../docs/core_catalog/bindings/db.lm2#L19250):**

  ```lm2
  db\redis\hiredis\sdssetalloc(input_s input_newlen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [sds.h:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=en#line-207)

  Source: [sds.h:207](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L207)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_b8a0ebd788edd852).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis: sdssetalloc](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L207)

- [`db\redis\sdssetlen`](../../docs/core_catalog/bindings/db.lm2#L19256)

  **Call shape [`sdssetlen`](../../docs/core_catalog/bindings/db.lm2#L19256):**

  ```lm2
  db\redis\hiredis\sdssetlen(input_s input_newlen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [sds.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=en#line-140)

  Source: [sds.h:140](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L140)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_1ef63e9b3ad0032a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis: sdssetlen](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L140)

- [`db\redis\sdssplitargs`](../../docs/core_catalog/bindings/db.lm2#L17996)

  Split a line into arguments, where every argument can be in the following programming-language REPL-alike form:

  **Call shape [`sdssplitargs`](../../docs/core_catalog/bindings/db.lm2#L17996):**

  ```lm2
  db\redis\hiredis\sdssplitargs(input_line input_argc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sds.c:943](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-943)

  Source: [sds.c:924](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L924) · [sds.h:260](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L260)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_9ecdf24d0dd115d4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis: sdssplitargs](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L260)

- [`db\redis\sdssplitlen`](../../docs/core_catalog/bindings/db.lm2#L17969)

  Split 's' with separator in 'sep'. An array of sds strings is returned. *count will be set by reference to the number of tokens returned.

  **Call shape [`sdssplitlen`](../../docs/core_catalog/bindings/db.lm2#L17969):**

  ```lm2
  db\redis\hiredis\sdssplitlen(input_s input_len input_sep input_seplen input_count)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sds.c:812](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-812)

  Source: [sds.c:796](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L796) · [sds.h:254](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L254)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_0b17891cf6ecd908).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis: sdssplitlen](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L254)

- [`db\redis\sdstolower`](../../docs/core_catalog/bindings/db.lm2#L20413)

  Apply tolower() to every character of the sds string 's'.

  **Call shape [`sdstolower`](../../docs/core_catalog/bindings/db.lm2#L20413):**

  ```lm2
  db\redis\hiredis\sdstolower(input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sds.c:760](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-760)

  Source: [sds.c:759](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L759) · [sds.h:256](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L256)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_dcd2fb8040cfc31d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis: sdstolower](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L256)

- [`db\redis\sdstoupper`](../../docs/core_catalog/bindings/db.lm2#L20419)

  Apply toupper() to every character of the sds string 's'.

  **Call shape [`sdstoupper`](../../docs/core_catalog/bindings/db.lm2#L20419):**

  ```lm2
  db\redis\hiredis\sdstoupper(input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sds.c:767](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-767)

  Source: [sds.c:766](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L766) · [sds.h:257](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L257)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_6c891d56da70276e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis: sdstoupper](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L257)

- [`db\redis\sdstrim`](../../docs/core_catalog/bindings/db.lm2#L19060)

  Remove the part of the string from left and from right composed just of contiguous characters found in 'cset', that is a null terminted C string.

  **Call shape [`sdstrim`](../../docs/core_catalog/bindings/db.lm2#L19060):**

  ```lm2
  db\redis\hiredis\sdstrim(input_s input_cset)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sds.c:694](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-694)

  Source: [sds.c:680](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L680) · [sds.h:249](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L249)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_0b44087a60a6b5ad).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis: sdstrim](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L249)

- [`db\redis\sdsupdatelen`](../../docs/core_catalog/bindings/db.lm2#L20426)

  Set the sds string length to the length as obtained with strlen(), so considering as content only up to the first null term character.

  **Call shape [`sdsupdatelen`](../../docs/core_catalog/bindings/db.lm2#L20426):**

  ```lm2
  db\redis\hiredis\sdsupdatelen(input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sds.c:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-177)

  Source: [sds.c:163](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L163) · [sds.h:251](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L251)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_945373c122e9a167).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis: sdsupdatelen](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L251)

### Allocators and cleanup

| Arguments | Meaning and use |
| --- | --- |
| `c` | The selected API object: synchronous/asynchronous client, RESP reader, APR Redis client/server or iterator. It retains state between calls. |
| `size`, `ptr`, `nmemb`, `str`, `ha`, `res` | Memory to free/resize, allocation size or element count. ha provides a compatible set of hiredis allocators. |

- [`db\redis\freeRedisRunLoop`](../../docs/core_catalog/bindings/db.lm2#L20034)

  **Call shape [`freeRedisRunLoop`](../../docs/core_catalog/bindings/db.lm2#L20034):**

  ```lm2
  db\redis\hiredis\freeRedisRunLoop(input_redisRunLoop)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [macosx.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fmacosx.h&lang=en#line-48)

  Source: [macosx.h:48](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/macosx.h#L48)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_488d49dfcff1691e).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\hi_calloc`](../../docs/core_catalog/bindings/db.lm2#L20438)

  **Call shape [`hi_calloc`](../../docs/core_catalog/bindings/db.lm2#L20438):**

  ```lm2
  db\redis\hiredis\hi_calloc(input_nmemb input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [alloc.c:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Falloc.c&lang=en#line-70)

  **Implementation in header:** [alloc.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Falloc.h&lang=en#line-62)

  Source: [alloc.h:85](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/alloc.h#L85)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_bdfd54abc10f2e40).

  **Further reading:** [DevDocs: calloc (related C operation)](https://devdocs.io/c/memory/calloc) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\hi_free`](../../docs/core_catalog/bindings/db.lm2#L19954)

  **Call shape [`hi_free`](../../docs/core_catalog/bindings/db.lm2#L19954):**

  ```lm2
  db\redis\hiredis\hi_free(input_ptr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [alloc.c:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Falloc.c&lang=en#line-86)

  **Implementation in header:** [alloc.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Falloc.h&lang=en#line-78)

  Source: [alloc.h:88](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/alloc.h#L88)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_d7b9f5be111eda8f).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\hi_malloc`](../../docs/core_catalog/bindings/db.lm2#L20447)

  **Call shape [`hi_malloc`](../../docs/core_catalog/bindings/db.lm2#L20447):**

  ```lm2
  db\redis\hiredis\hi_malloc(input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [alloc.c:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Falloc.c&lang=en#line-66)

  **Implementation in header:** [alloc.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Falloc.h&lang=en#line-58)

  Source: [alloc.h:84](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/alloc.h#L84)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_db3d2228f8aae427).

  **Further reading:** [DevDocs: malloc (related C operation)](https://devdocs.io/c/memory/malloc) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\hi_realloc`](../../docs/core_catalog/bindings/db.lm2#L18158)

  **Call shape [`hi_realloc`](../../docs/core_catalog/bindings/db.lm2#L18158):**

  ```lm2
  db\redis\hiredis\hi_realloc(input_ptr input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [alloc.c:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Falloc.c&lang=en#line-78)

  **Implementation in header:** [alloc.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Falloc.h&lang=en#line-70)

  Source: [alloc.h:86](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/alloc.h#L86)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_5ee611f80c09ef31).

  **Further reading:** [DevDocs: realloc (related C operation)](https://devdocs.io/c/memory/realloc) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\hi_strdup`](../../docs/core_catalog/bindings/db.lm2#L17290)

  **Call shape [`hi_strdup`](../../docs/core_catalog/bindings/db.lm2#L17290):**

  ```lm2
  db\redis\hiredis\hi_strdup(input_str)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [alloc.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Falloc.c&lang=en#line-82)

  **Implementation in header:** [alloc.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Falloc.h&lang=en#line-74)

  Source: [alloc.h:87](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/alloc.h#L87)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_561f2934b320712c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\hiredisResetAllocators`](../../docs/core_catalog/bindings/db.lm2#L19510)

  Reset allocators to use libc defaults

  **Call shape [`hiredisResetAllocators`](../../docs/core_catalog/bindings/db.lm2#L19510):**

  ```lm2
  db\redis\hiredis\hiredisResetAllocators()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [alloc.c:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Falloc.c&lang=en#line-54)

  Source: [alloc.c:53](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/alloc.c#L53) · [alloc.h:51](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/alloc.h#L51)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_5f2e7f93f9abcdca).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\hiredisSetAllocators`](../../docs/core_catalog/bindings/db.lm2#L20103)

  Override hiredis' allocators with ones supplied by the user

  **Call shape [`hiredisSetAllocators`](../../docs/core_catalog/bindings/db.lm2#L20103):**

  ```lm2
  db\redis\hiredis\hiredisSetAllocators(input_ha)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [alloc.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Falloc.c&lang=en#line-45)

  Source: [alloc.c:44](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/alloc.c#L44) · [alloc.h:50](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/alloc.h#L50)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_1deb0c51eaec7ca4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisFree`](../../docs/core_catalog/bindings/db.lm2#L20242)

  **Upstream usage excerpt:**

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

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: BSD-3-Clause. Execution: NOT_RUN. Source prerequisites: Redis по host/port либо Unix socket; по умолчанию 127.0.0.1:6379.

  **Call shape [`redisFree`](../../docs/core_catalog/bindings/db.lm2#L20242):**

  ```lm2
  db\redis\hiredis\redisFree(input_c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [hiredis.c:737](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=en#line-737)

  Source: [hiredis.h:328](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L328) · [example.c:83](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/hiredis/examples/example.c#L83)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_14aab942ef923835).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis: redisFree](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L328)

- [`db\redis\redisFreeKeepFd`](../../docs/core_catalog/bindings/db.lm2#L20234)

  **Call shape [`redisFreeKeepFd`](../../docs/core_catalog/bindings/db.lm2#L20234):**

  ```lm2
  db\redis\hiredis\redisFreeKeepFd(input_c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [hiredis.c:764](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=en#line-764)

  Source: [hiredis.h:329](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L329)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_a5f503659de112ca).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis: redisFreeKeepFd](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L329)

- [`db\redis\win32_freeaddrinfo`](../../docs/core_catalog/bindings/db.lm2#L20304)

  **Call shape [`win32_freeaddrinfo`](../../docs/core_catalog/bindings/db.lm2#L20304):**

  ```lm2
  db\redis\hiredis\win32_freeaddrinfo(input_res)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sockcompat.c:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsockcompat.c&lang=en#line-149)

  Source: [sockcompat.h:62](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sockcompat.h#L62)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_5720252c7608f449).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

### Connection buffers

| Arguments | Meaning and use |
| --- | --- |
| `c` | The selected API object: synchronous/asynchronous client, RESP reader, APR Redis client/server or iterator. It retains state between calls. |
| `done` | Receives the completion flag from redisBufferWrite, indicating whether the output buffer has been fully sent. |

- [`db\redis\redisBufferWrite`](../../docs/core_catalog/bindings/db.lm2#L18761)

  Write the output buffer to the socket.

  **Call shape [`redisBufferWrite`](../../docs/core_catalog/bindings/db.lm2#L18761):**

  ```lm2
  db\redis\hiredis\redisBufferWrite(input_c input_done)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [hiredis.c:1011](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=en#line-1011)

  Source: [hiredis.c:1002](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.c#L1002) · [hiredis.h:331](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L331)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_a52bcefafbc2c14e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis: redisBufferWrite](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L331)

<a id="purpose-resources"></a>
## Support operations

Support interfaces select servers, manage timers, read statistics and connect clients to external event loops. APR Redis and hiredis retain their own contexts and cleanup rules.

### Servers, keys and counters

| Arguments | Meaning and use |
| --- | --- |
| `rc`, `rs` | The selected API object: synchronous/asynchronous client, RESP reader, APR Redis client/server or iterator. It retains state between calls. |
| `host`, `port` | A server/local address or Unix-socket path. fd/sockfd supplies an open socket; addrlen specifies the address-structure size. |
| `flags`, `timeout` | Connection/wait settings. tv/timeout uses the time representation defined by the API, interval_ms uses milliseconds and usec uses microseconds; event masks select reads/writes. |
| `key`, `data`, `data_len`, `data_size`, `inc`, `new_value`, `values`, `stats` | Key, data and its length; inc adjusts a numeric counter, and new_value receives the updated value. values/stats receives reply collections or statistics. |
| `baton`, `p`, `data_pool`, `temp_pool`, `min`, `smax`, `max`, `ttl` | Memory pools and user state; min/smax/max and ttl bound the connection pool, while rwto sets the read/write timeout. |

- [`db\redis\redis_add_server`](../../docs/core_catalog/bindings/db.lm2#L17055)

  Adds a server to a client object Adding servers is not thread safe, and should be done once at startup.

  **Call shape [`apr_redis_add_server`](../../docs/core_catalog/bindings/db.lm2#L17055):**

  ```lm2
  db\redis\apr_util\redis_add_server(input_rc input_server)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_redis.c:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fredis%2Fapr_redis.c&lang=en#line-143)

  Source: [apr_redis.h:176](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L176) · [apr_redis.h:184](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L184)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_02111ffbc879e844).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\redis\redis_create`](../../docs/core_catalog/bindings/db.lm2#L16792)

  Creates a new redisd client object

  **Call shape [`apr_redis_create`](../../docs/core_catalog/bindings/db.lm2#L16792):**

  ```lm2
  db\redis\apr_util\redis_create(input_p input_max_servers input_flags input_rc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_redis.c:483](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fredis%2Fapr_redis.c&lang=en#line-483)

  Source: [apr_redis.h:239](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L239) · [apr_redis.h:246](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L246)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_d0e1566f5fa06fc1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\redis\redis_decr`](../../docs/core_catalog/bindings/db.lm2#L16888)

  Decrements a value

  **Call shape [`apr_redis_decr`](../../docs/core_catalog/bindings/db.lm2#L16888):**

  ```lm2
  db\redis\apr_util\redis_decr(input_rc input_key input_inc input_new_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_redis.c:1403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fredis%2Fapr_redis.c&lang=en#line-1403)

  Source: [apr_redis.h:339](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L339) · [apr_redis.h:346](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L346)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_eaa565f194e81e59).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\redis\redis_delete`](../../docs/core_catalog/bindings/db.lm2#L16928)

  Deletes a key from a server

  **Call shape [`apr_redis_delete`](../../docs/core_catalog/bindings/db.lm2#L16928):**

  ```lm2
  db\redis\apr_util\redis_delete(input_rc input_key input_timeout)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_redis.c:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fredis%2Fapr_redis.c&lang=en#line-1030)

  Source: [apr_redis.h:298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L298) · [apr_redis.h:304](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L304)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_58d75b1a88e7f02f).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\redis\redis_disable_server`](../../docs/core_catalog/bindings/db.lm2#L17036)

  Disable a Server

  **Call shape [`apr_redis_disable_server`](../../docs/core_catalog/bindings/db.lm2#L17036):**

  ```lm2
  db\redis\apr_util\redis_disable_server(input_rc input_rs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_redis.c:297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fredis%2Fapr_redis.c&lang=en#line-297)

  Source: [apr_redis.h:208](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L208) · [apr_redis.h:213](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L213)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_0a3d190135de4c7e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\redis\redis_enable_server`](../../docs/core_catalog/bindings/db.lm2#L17043)

  Enables a Server for use again

  **Call shape [`apr_redis_enable_server`](../../docs/core_catalog/bindings/db.lm2#L17043):**

  ```lm2
  db\redis\apr_util\redis_enable_server(input_rc input_rs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_redis.c:285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fredis%2Fapr_redis.c&lang=en#line-285)

  Source: [apr_redis.h:199](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L199) · [apr_redis.h:204](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L204)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_adb2913a005881ce).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\redis\redis_find_server`](../../docs/core_catalog/bindings/db.lm2#L16913)

  Finds a Server object based on a hostname/port pair

  **Result:** Server with matching Hostname and Port, or NULL if none was found.

  **Call shape [`apr_redis_find_server`](../../docs/core_catalog/bindings/db.lm2#L16913):**

  ```lm2
  db\redis\apr_util\redis_find_server(input_rc input_host input_port)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_redis.c:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fredis%2Fapr_redis.c&lang=en#line-219)

  Source: [apr_redis.h:188](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L188) · [apr_redis.h:195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L195)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_6c9ccb4c518c0e89).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\redis\redis_find_server_hash`](../../docs/core_catalog/bindings/db.lm2#L16871)

  Picks a server based on a hash

  **Result:** server that controls specified hash

  **Call shape [`apr_redis_find_server_hash`](../../docs/core_catalog/bindings/db.lm2#L16871):**

  ```lm2
  db\redis\apr_util\redis_find_server_hash(input_rc input_hash)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_redis.c:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fredis%2Fapr_redis.c&lang=en#line-158)

  Source: [apr_redis.h:159](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L159) · [apr_redis.h:166](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L166)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_0ea96f1bf90f2e84).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hash table](https://en.wikipedia.org/wiki/Hash_table) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\redis\redis_find_server_hash_default`](../../docs/core_catalog/bindings/db.lm2#L16775)

  server selection compatible with the standard Perl Client.

  **Call shape [`apr_redis_find_server_hash_default`](../../docs/core_catalog/bindings/db.lm2#L16775):**

  ```lm2
  db\redis\apr_util\redis_find_server_hash_default(input_baton input_rc input_hash)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_redis.c:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fredis%2Fapr_redis.c&lang=en#line-169)

  Source: [apr_redis.h:169](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L169) · [apr_redis.h:172](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L172)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_a13472fb8435ba91).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hash table](https://en.wikipedia.org/wiki/Hash_table) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\redis\redis_getp`](../../docs/core_catalog/bindings/db.lm2#L17006)

  Gets a value from the server, allocating the value out of p

  **Call shape [`apr_redis_getp`](../../docs/core_catalog/bindings/db.lm2#L17006):**

  ```lm2
  db\redis\apr_util\redis_getp(input_rc input_p input_key input_baton input_len input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_redis.c:938](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fredis%2Fapr_redis.c&lang=en#line-938)

  Source: [apr_redis.h:251](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L251) · [apr_redis.h:261](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L261)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_f21095fc223f0872).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\redis\redis_hash`](../../docs/core_catalog/bindings/db.lm2#L16945)

  Creates a crc32 hash used to split keys between servers The crc32 hash is not compatible with old redisd clients.

  **Result:** crc32 hash of data

  **Call shape [`apr_redis_hash`](../../docs/core_catalog/bindings/db.lm2#L16945):**

  ```lm2
  db\redis\apr_util\redis_hash(input_rc input_data input_data_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_redis.c:603](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fredis%2Fapr_redis.c&lang=en#line-603)

  Source: [apr_redis.h:133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L133) · [apr_redis.h:141](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L141)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_b24fb25c54aac5c7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hash table](https://en.wikipedia.org/wiki/Hash_table) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\redis\redis_hash_crc32`](../../docs/core_catalog/bindings/db.lm2#L16752)

  Pure CRC32 Hash. Used by some clients.

  **Call shape [`apr_redis_hash_crc32`](../../docs/core_catalog/bindings/db.lm2#L16752):**

  ```lm2
  db\redis\apr_util\redis_hash_crc32(input_baton input_data input_data_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_redis.c:579](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fredis%2Fapr_redis.c&lang=en#line-579)

  Source: [apr_redis.h:145](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L145) · [apr_redis.h:148](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L148)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_4505ddcc0ec4daa8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hash table](https://en.wikipedia.org/wiki/Hash_table) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\redis\redis_hash_default`](../../docs/core_catalog/bindings/db.lm2#L16760)

  hash compatible with the standard Perl Client.

  **Call shape [`apr_redis_hash_default`](../../docs/core_catalog/bindings/db.lm2#L16760):**

  ```lm2
  db\redis\apr_util\redis_hash_default(input_baton input_data input_data_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_redis.c:593](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fredis%2Fapr_redis.c&lang=en#line-593)

  Source: [apr_redis.h:152](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L152) · [apr_redis.h:155](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L155)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_960531d96badc468).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hash table](https://en.wikipedia.org/wiki/Hash_table) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\redis\redis_incr`](../../docs/core_catalog/bindings/db.lm2#L16897)

  Increments a value

  **Call shape [`apr_redis_incr`](../../docs/core_catalog/bindings/db.lm2#L16897):**

  ```lm2
  db\redis\apr_util\redis_incr(input_rc input_key input_inc input_new_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_redis.c:1397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fredis%2Fapr_redis.c&lang=en#line-1397)

  Source: [apr_redis.h:328](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L328) · [apr_redis.h:335](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L335)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_ef8ec22de442f1ba).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\redis\redis_info`](../../docs/core_catalog/bindings/db.lm2#L16849)

  Query a server's INFO

  **Call shape [`apr_redis_info`](../../docs/core_catalog/bindings/db.lm2#L16849):**

  ```lm2
  db\redis\apr_util\redis_info(input_rs input_p input_baton)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_redis.c:1159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fredis%2Fapr_redis.c&lang=en#line-1159)

  Source: [apr_redis.h:318](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L318) · [apr_redis.h:324](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L324)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_38172d803dec10d1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\redis\redis_multgetp`](../../docs/core_catalog/bindings/db.lm2#L17023)

  Gets multiple values from the server, allocating the values out of p

  **Call shape [`apr_redis_multgetp`](../../docs/core_catalog/bindings/db.lm2#L17023):**

  ```lm2
  db\redis\apr_util\redis_multgetp(input_rc input_temp_pool input_data_pool input_values)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_redis.c:1409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fredis%2Fapr_redis.c&lang=en#line-1409)

  Source: [apr_redis.h:358](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L358) · [apr_redis.h:368](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L368)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_b6263fa623c9a745).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\redis\redis_ping`](../../docs/core_catalog/bindings/db.lm2#L17066)

  Pings the server

  **Call shape [`apr_redis_ping`](../../docs/core_catalog/bindings/db.lm2#L17066):**

  ```lm2
  db\redis\apr_util\redis_ping(input_rs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_redis.c:1112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fredis%2Fapr_redis.c&lang=en#line-1112)

  Source: [apr_redis.h:352](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L352) · [apr_redis.h:356](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L356)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_11ab2d4c063bdbd4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\redis\redis_server_create`](../../docs/core_catalog/bindings/db.lm2#L16819)

  Creates a new Server Object min, smax, and max are only used when APR_HAS_THREADS

  **Call shape [`apr_redis_server_create`](../../docs/core_catalog/bindings/db.lm2#L16819):**

  ```lm2
  db\redis\apr_util\redis_server_create(input_p input_host input_port input_min input_smax input_max input_ttl input_rwto input_ns)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_redis.c:425](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fredis%2Fapr_redis.c&lang=en#line-425)

  Source: [apr_redis.h:216](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L216) · [apr_redis.h:230](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L230)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_412f78c8ad3acb3e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\redis\redis_set`](../../docs/core_catalog/bindings/db.lm2#L16964)

  Sets a value by key on the server

  **Call shape [`apr_redis_set`](../../docs/core_catalog/bindings/db.lm2#L16964):**

  ```lm2
  db\redis\apr_util\redis_set(input_rc input_key input_baton input_data_size input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_redis.c:639](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fredis%2Fapr_redis.c&lang=en#line-639)

  Source: [apr_redis.h:268](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L268) · [apr_redis.h:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L276)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_80c8ecce28d0e018).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\redis\redis_setex`](../../docs/core_catalog/bindings/db.lm2#L16985)

  Sets a value by key on the server

  **Call shape [`apr_redis_setex`](../../docs/core_catalog/bindings/db.lm2#L16985):**

  ```lm2
  db\redis\apr_util\redis_setex(input_rc input_key input_baton input_data_size input_timeout input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_redis.c:740](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fredis%2Fapr_redis.c&lang=en#line-740)

  Source: [apr_redis.h:282](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L282) · [apr_redis.h:291](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L291)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_0a2ec092cfb05510).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\redis\redis_stats`](../../docs/core_catalog/bindings/db.lm2#L16834)

  Query a server for statistics

  **Call shape [`apr_redis_stats`](../../docs/core_catalog/bindings/db.lm2#L16834):**

  ```lm2
  db\redis\apr_util\redis_stats(input_rs input_p input_stats)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_redis.c:1520](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fredis%2Fapr_redis.c&lang=en#line-1520)

  Source: [apr_redis.h:443](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L443) · [apr_redis.h:449](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L449)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_583fa44a8e49f382).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\redis\redis_version`](../../docs/core_catalog/bindings/db.lm2#L16857)

  Query a server's version

  **Call shape [`apr_redis_version`](../../docs/core_catalog/bindings/db.lm2#L16857):**

  ```lm2
  db\redis\apr_util\redis_version(input_rs input_p input_baton)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_redis.c:1221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fredis%2Fapr_redis.c&lang=en#line-1221)

  Source: [apr_redis.h:308](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L308) · [apr_redis.h:314](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L314)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_1dba297c8f4325cd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

### Parsing numbers from a range

| Arguments | Meaning and use |
| --- | --- |
| `start`, `end`, `out`, `options` | Start/end bounds the character range to parse; out receives the resulting float/double. Options controls numeric syntax recognition. |

- [`db\redis\ffc_from_chars_double`](../../docs/core_catalog/bindings/db.lm2#L17805)

  When included from a FFC_IMPL translation unit, the critical-path API functions are declared always_inline so GCC inlines them at call sites in the same TU. In non-FFC_IMPL TUs the declarations are plain extern.

  **Call shape [`ffc_from_chars_double`](../../docs/core_catalog/bindings/db.lm2#L17805):**

  ```lm2
  db\redis\hiredis\ffc_from_chars_double(input_start input_end input_out)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ffc.h:239](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/ffc.h#L239) · [ffc.h:254](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/ffc.h#L254)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_c20f64d947d812e6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\ffc_from_chars_double_options`](../../docs/core_catalog/bindings/db.lm2#L17821)

  **Call shape [`ffc_from_chars_double_options`](../../docs/core_catalog/bindings/db.lm2#L17821):**

  ```lm2
  db\redis\hiredis\ffc_from_chars_double_options(input_start input_end input_out input_options)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ffc.h:3252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=en#line-3252)

  Source: [ffc.h:255](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/ffc.h#L255)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_9f6bb8556ee14c00).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\ffc_from_chars_float`](../../docs/core_catalog/bindings/db.lm2#L17849)

  **Call shape [`ffc_from_chars_float`](../../docs/core_catalog/bindings/db.lm2#L17849):**

  ```lm2
  db\redis\hiredis\ffc_from_chars_float(input_start input_end input_out)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ffc.h:263](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/ffc.h#L263)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_84adb41ef766db8e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\ffc_from_chars_float_options`](../../docs/core_catalog/bindings/db.lm2#L17865)

  **Call shape [`ffc_from_chars_float_options`](../../docs/core_catalog/bindings/db.lm2#L17865):**

  ```lm2
  db\redis\hiredis\ffc_from_chars_float_options(input_start input_end input_out input_options)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ffc.h:3278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=en#line-3278)

  Source: [ffc.h:264](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/ffc.h#L264)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_f85d584416170f96).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

### Event-loop integration

| Arguments | Meaning and use |
| --- | --- |
| `ac` | The selected API object: synchronous/asynchronous client, RESP reader, APR Redis client/server or iterator. It retains state between calls. |
| `privdata`, `loop` | A callback, its user data and the event loop. The asynchronous client invokes the handler after an event or reply. |

- [`db\redis\redisAeAddWrite`](../../docs/core_catalog/bindings/db.lm2#L19746)

  **Call shape [`redisAeAddWrite`](../../docs/core_catalog/bindings/db.lm2#L19746):**

  ```lm2
  db\redis\hiredis\redisAeAddWrite(input_privdata)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ae.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fae.h&lang=en#line-77)

  Source: [ae.h:77](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/ae.h#L77)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_a729ce022c8e7f65).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisAeAttach`](../../docs/core_catalog/bindings/db.lm2#L18254)

  **Call shape [`redisAeAttach`](../../docs/core_catalog/bindings/db.lm2#L18254):**

  ```lm2
  db\redis\hiredis\redisAeAttach(input_loop input_ac)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ae.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fae.h&lang=en#line-102)

  Source: [ae.h:102](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/ae.h#L102)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_52bd84af92e0f68e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisAeCleanup`](../../docs/core_catalog/bindings/db.lm2#L19751)

  **Call shape [`redisAeCleanup`](../../docs/core_catalog/bindings/db.lm2#L19751):**

  ```lm2
  db\redis\hiredis\redisAeCleanup(input_privdata)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ae.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fae.h&lang=en#line-95)

  Source: [ae.h:95](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/ae.h#L95)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_061c000d7963d72d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisAeDelWrite`](../../docs/core_catalog/bindings/db.lm2#L19761)

  **Call shape [`redisAeDelWrite`](../../docs/core_catalog/bindings/db.lm2#L19761):**

  ```lm2
  db\redis\hiredis\redisAeDelWrite(input_privdata)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ae.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fae.h&lang=en#line-86)

  Source: [ae.h:86](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/ae.h#L86)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_bae0f1fffd9ea52f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisIvykisAddWrite`](../../docs/core_catalog/bindings/db.lm2#L19771)

  **Call shape [`redisIvykisAddWrite`](../../docs/core_catalog/bindings/db.lm2#L19771):**

  ```lm2
  db\redis\hiredis\redisIvykisAddWrite(input_privdata)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ivykis.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fivykis.h&lang=en#line-32)

  Source: [ivykis.h:32](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/ivykis.h#L32)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_5344a5e34dddbe7a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisIvykisAttach`](../../docs/core_catalog/bindings/db.lm2#L20122)

  **Call shape [`redisIvykisAttach`](../../docs/core_catalog/bindings/db.lm2#L20122):**

  ```lm2
  db\redis\hiredis\redisIvykisAttach(input_ac)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ivykis.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fivykis.h&lang=en#line-49)

  Source: [ivykis.h:49](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/ivykis.h#L49)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_803804b828958406).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisIvykisCleanup`](../../docs/core_catalog/bindings/db.lm2#L19776)

  **Call shape [`redisIvykisCleanup`](../../docs/core_catalog/bindings/db.lm2#L19776):**

  ```lm2
  db\redis\hiredis\redisIvykisCleanup(input_privdata)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ivykis.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fivykis.h&lang=en#line-42)

  Source: [ivykis.h:42](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/ivykis.h#L42)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_ad04ea2705820db9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisIvykisDelWrite`](../../docs/core_catalog/bindings/db.lm2#L19786)

  **Call shape [`redisIvykisDelWrite`](../../docs/core_catalog/bindings/db.lm2#L19786):**

  ```lm2
  db\redis\hiredis\redisIvykisDelWrite(input_privdata)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ivykis.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fivykis.h&lang=en#line-37)

  Source: [ivykis.h:37](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/ivykis.h#L37)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_2a420727fbda1435).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisLibevAddWrite`](../../docs/core_catalog/bindings/db.lm2#L19796)

  **Call shape [`redisLibevAddWrite`](../../docs/core_catalog/bindings/db.lm2#L19796):**

  ```lm2
  db\redis\hiredis\redisLibevAddWrite(input_privdata)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [libev.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibev.h&lang=en#line-89)

  Source: [libev.h:89](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libev.h#L89)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_0f5f29223203528c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisLibevAttach`](../../docs/core_catalog/bindings/db.lm2#L20006)

  **Call shape [`redisLibevAttach`](../../docs/core_catalog/bindings/db.lm2#L20006):**

  ```lm2
  db\redis\hiredis\redisLibevAttach(input_ac)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [libev.h:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibev.h&lang=en#line-151)

  Source: [libev.h:151](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libev.h#L151)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_d697c81ed25abb1d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisLibevCleanup`](../../docs/core_catalog/bindings/db.lm2#L19801)

  **Call shape [`redisLibevCleanup`](../../docs/core_catalog/bindings/db.lm2#L19801):**

  ```lm2
  db\redis\hiredis\redisLibevCleanup(input_privdata)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [libev.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibev.h&lang=en#line-119)

  Source: [libev.h:119](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libev.h#L119)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_9d87d56092f09fcd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisLibevDelWrite`](../../docs/core_catalog/bindings/db.lm2#L19811)

  **Call shape [`redisLibevDelWrite`](../../docs/core_catalog/bindings/db.lm2#L19811):**

  ```lm2
  db\redis\hiredis\redisLibevDelWrite(input_privdata)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [libev.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibev.h&lang=en#line-100)

  Source: [libev.h:100](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libev.h#L100)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_fa768db5a9553699).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisLibevStopTimer`](../../docs/core_catalog/bindings/db.lm2#L19816)

  **Call shape [`redisLibevStopTimer`](../../docs/core_catalog/bindings/db.lm2#L19816):**

  ```lm2
  db\redis\hiredis\redisLibevStopTimer(input_privdata)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [libev.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibev.h&lang=en#line-111)

  Source: [libev.h:111](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libev.h#L111)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_d7e12583337ca943).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisLibhvAddWrite`](../../docs/core_catalog/bindings/db.lm2#L19851)

  **Call shape [`redisLibhvAddWrite`](../../docs/core_catalog/bindings/db.lm2#L19851):**

  ```lm2
  db\redis\hiredis\redisLibhvAddWrite(input_privdata)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [libhv.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibhv.h&lang=en#line-35)

  Source: [libhv.h:35](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libhv.h#L35)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_6964d195f2d3ff73).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisLibhvAttach`](../../docs/core_catalog/bindings/db.lm2#L18405)

  **Call shape [`redisLibhvAttach`](../../docs/core_catalog/bindings/db.lm2#L18405):**

  ```lm2
  db\redis\hiredis\redisLibhvAttach(input_ac input_loop)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [libhv.h:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibhv.h&lang=en#line-87)

  Source: [libhv.h:87](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libhv.h#L87)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_512c7fb10db7b3e9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisLibhvCleanup`](../../docs/core_catalog/bindings/db.lm2#L19856)

  **Call shape [`redisLibhvCleanup`](../../docs/core_catalog/bindings/db.lm2#L19856):**

  ```lm2
  db\redis\hiredis\redisLibhvCleanup(input_privdata)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [libhv.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibhv.h&lang=en#line-45)

  Source: [libhv.h:45](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libhv.h#L45)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_182d170259738625).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisLibhvDelWrite`](../../docs/core_catalog/bindings/db.lm2#L19866)

  **Call shape [`redisLibhvDelWrite`](../../docs/core_catalog/bindings/db.lm2#L19866):**

  ```lm2
  db\redis\hiredis\redisLibhvDelWrite(input_privdata)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [libhv.h:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibhv.h&lang=en#line-40)

  Source: [libhv.h:40](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libhv.h#L40)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_a83fa4edba7662e2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisLibuvAddWrite`](../../docs/core_catalog/bindings/db.lm2#L19876)

  **Call shape [`redisLibuvAddWrite`](../../docs/core_catalog/bindings/db.lm2#L19876):**

  ```lm2
  db\redis\hiredis\redisLibuvAddWrite(input_privdata)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [libuv.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibuv.h&lang=en#line-56)

  Source: [libuv.h:56](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libuv.h#L56)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_9ee686d3535eca00).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisLibuvAttach`](../../docs/core_catalog/bindings/db.lm2#L18547)

  **Call shape [`redisLibuvAttach`](../../docs/core_catalog/bindings/db.lm2#L18547):**

  ```lm2
  db\redis\hiredis\redisLibuvAttach(input_ac input_loop)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [libuv.h:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibuv.h&lang=en#line-141)

  Source: [libuv.h:141](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libuv.h#L141)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_0903a6bfd11a53df).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisLibuvCleanup`](../../docs/core_catalog/bindings/db.lm2#L19881)

  **Call shape [`redisLibuvCleanup`](../../docs/core_catalog/bindings/db.lm2#L19881):**

  ```lm2
  db\redis\hiredis\redisLibuvCleanup(input_privdata)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [libuv.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibuv.h&lang=en#line-130)

  Source: [libuv.h:130](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libuv.h#L130)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_876b7bc4111d9397).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisLibuvDelWrite`](../../docs/core_catalog/bindings/db.lm2#L19891)

  **Call shape [`redisLibuvDelWrite`](../../docs/core_catalog/bindings/db.lm2#L19891):**

  ```lm2
  db\redis\hiredis\redisLibuvDelWrite(input_privdata)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [libuv.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibuv.h&lang=en#line-69)

  Source: [libuv.h:69](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libuv.h#L69)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_fc56578a3e0ac071).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

### Context, settings and support operations

| Arguments | Meaning and use |
| --- | --- |
| `c`, `ht`, `ac`, `iter`, `redisAsyncCtx` | The selected API object: synchronous/asynchronous client, RESP reader, APR Redis client/server or iterator. It retains state between calls. |
| `sockfd`, `fd`, `node`, `service` | A server/local address or Unix-socket path. fd/sockfd supplies an open socket; addrlen specifies the address-structure size. |
| `interval`, `flags`, `interval_ms`, `timeout_` | Connection/wait settings. tv/timeout uses the time representation defined by the API, interval_ms uses milliseconds and usec uses microseconds; event masks select reads/writes. |
| `privdata`, `data`, `callback`, `privDataPtr`, `user_data`, `runLoop` | A callback, its user data and the event loop. The asynchronous client invokes the handler after an event or reply. |
| `key`, `source`, `buf`, `size`, `len`, `str`, `val`, `type` | A table key/value, byte range or socket option. Socket options use a level, name, value and value size. |

- [`db\redis\c99_snprintf`](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_cafc2c3b84540eff)

  **Call form `c99_snprintf`:** variadic arguments require a finite typed specialization

  **Implementation in header:** [win32.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fwin32.h&lang=en#line-38)

  Source: [win32.h:38](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/win32.h#L38)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_cafc2c3b84540eff).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\c99_vsnprintf`](../../docs/core_catalog/bindings/db.lm2#L18270)

  **Call shape [`c99_vsnprintf`](../../docs/core_catalog/bindings/db.lm2#L18270):**

  ```lm2
  db\redis\hiredis\c99_vsnprintf(input_str input_size input_format input_ap)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [win32.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fwin32.h&lang=en#line-26)

  Source: [win32.h:26](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/win32.h#L26)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_45d67b73f59a1b65).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\dictAdd`](../../docs/core_catalog/bindings/db.lm2#L18333)

  Add an element to the target hash table

  **Call shape [`dictAdd`](../../docs/core_catalog/bindings/db.lm2#L18333):**

  ```lm2
  db\redis\hiredis\dictAdd(input_ht input_key input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dict.c:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fdict.c&lang=en#line-141)

  Source: [dict.c:140](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/dict.c#L140) · [dict.h:117](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/dict.h#L117)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_6c985de3d60a1217).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\dictCreate`](../../docs/core_catalog/bindings/db.lm2#L18294)

  Create a new hash table

  **Call shape [`dictCreate`](../../docs/core_catalog/bindings/db.lm2#L18294):**

  ```lm2
  db\redis\hiredis\dictCreate(input_type input_privDataPtr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dict.c:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fdict.c&lang=en#line-74)

  Source: [dict.c:73](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/dict.c#L73) · [dict.h:115](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/dict.h#L115)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_b88b58751d0c0b8d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\dictDelete`](../../docs/core_catalog/bindings/db.lm2#L18307)

  Search and remove an element

  **Call shape [`dictDelete`](../../docs/core_catalog/bindings/db.lm2#L18307):**

  ```lm2
  db\redis\hiredis\dictDelete(input_ht input_key)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dict.c:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fdict.c&lang=en#line-194)

  Source: [dict.c:193](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/dict.c#L193) · [dict.h:119](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/dict.h#L119)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_84f36d21d82a24e4).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\dictExpand`](../../docs/core_catalog/bindings/db.lm2#L18355)

  Expand or create the hashtable

  **Call shape [`dictExpand`](../../docs/core_catalog/bindings/db.lm2#L18355):**

  ```lm2
  db\redis\hiredis\dictExpand(input_ht input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dict.c:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fdict.c&lang=en#line-92)

  Source: [dict.c:91](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/dict.c#L91) · [dict.h:116](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/dict.h#L116)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_eab6179b517c14eb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\dictFind`](../../docs/core_catalog/bindings/db.lm2#L18318)

  **Call shape [`dictFind`](../../docs/core_catalog/bindings/db.lm2#L18318):**

  ```lm2
  db\redis\hiredis\dictFind(input_ht input_key)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dict.c:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fdict.c&lang=en#line-255)

  Source: [dict.h:121](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/dict.h#L121)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_44143ce98ef4e967).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\dictGenHashFunction`](../../docs/core_catalog/bindings/db.lm2#L18009)

  API

  **Call shape [`dictGenHashFunction`](../../docs/core_catalog/bindings/db.lm2#L18009):**

  ```lm2
  db\redis\hiredis\dictGenHashFunction(input_buf input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dict.c:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fdict.c&lang=en#line-54)

  Source: [dict.c:52](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/dict.c#L52) · [dict.h:113](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/dict.h#L113)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_b61fc4bffd70b419).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\dictInitIterator`](../../docs/core_catalog/bindings/db.lm2#L18281)

  **Call shape [`dictInitIterator`](../../docs/core_catalog/bindings/db.lm2#L18281):**

  ```lm2
  db\redis\hiredis\dictInitIterator(input_iter input_ht)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dict.c:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fdict.c&lang=en#line-270)

  Source: [dict.h:122](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/dict.h#L122)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_8674c7657b82480d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\dictNext`](../../docs/core_catalog/bindings/db.lm2#L20083)

  **Call shape [`dictNext`](../../docs/core_catalog/bindings/db.lm2#L20083):**

  ```lm2
  db\redis\hiredis\dictNext(input_iter)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dict.c:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fdict.c&lang=en#line-277)

  Source: [dict.h:123](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/dict.h#L123)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_1222f651ba47fe69).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\dictRelease`](../../docs/core_catalog/bindings/db.lm2#L20073)

  Clear & Release the hash table

  **Call shape [`dictRelease`](../../docs/core_catalog/bindings/db.lm2#L20073):**

  ```lm2
  db\redis\hiredis\dictRelease(input_ht)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dict.c:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fdict.c&lang=en#line-250)

  Source: [dict.c:249](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/dict.c#L249) · [dict.h:120](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/dict.h#L120)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_eec8535436eb8863).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\dictReplace`](../../docs/core_catalog/bindings/db.lm2#L18342)

  Add an element, discarding the old if the key already exists. Return 1 if the key was added from scratch, 0 if there was already an element with such key and dictReplace() just performed a value update operation.

  **Call shape [`dictReplace`](../../docs/core_catalog/bindings/db.lm2#L18342):**

  ```lm2
  db\redis\hiredis\dictReplace(input_ht input_key input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dict.c:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fdict.c&lang=en#line-169)

  Source: [dict.c:165](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/dict.c#L165) · [dict.h:118](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/dict.h#L118)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_e0afef6809a7fa0e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\on_timer_close`](../../docs/core_catalog/bindings/db.lm2#L20328)

  **Call shape [`on_timer_close`](../../docs/core_catalog/bindings/db.lm2#L20328):**

  ```lm2
  db\redis\hiredis\on_timer_close(input_handle)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [libuv.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibuv.h&lang=en#line-81)

  Source: [libuv.h:81](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libuv.h#L81)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_e0726c60d4af8a88).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisCheckSocketError`](../../docs/core_catalog/bindings/db.lm2#L20199)

  **Call shape [`redisCheckSocketError`](../../docs/core_catalog/bindings/db.lm2#L20199):**

  ```lm2
  db\redis\hiredis\redisCheckSocketError(input_c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [net.c:433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fnet.c&lang=en#line-433)

  Source: [net.h:44](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/net.h#L44)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_559ad4b4f88b4b10).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisEnableKeepAlive`](../../docs/core_catalog/bindings/db.lm2#L20205)

  Enable connection KeepAlive.

  **Call shape [`redisEnableKeepAlive`](../../docs/core_catalog/bindings/db.lm2#L20205):**

  ```lm2
  db\redis\hiredis\redisEnableKeepAlive(input_c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [hiredis.c:962](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=en#line-962)

  Source: [hiredis.c:961](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.c#L961) · [hiredis.h:325](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L325)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_955be16b68d646f4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis: redisEnableKeepAlive](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L325)

- [`db\redis\redisEnableKeepAliveWithInterval`](../../docs/core_catalog/bindings/db.lm2#L18686)

  **Call shape [`redisEnableKeepAliveWithInterval`](../../docs/core_catalog/bindings/db.lm2#L18686):**

  ```lm2
  db\redis\hiredis\redisEnableKeepAliveWithInterval(input_c input_interval)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [hiredis.c:957](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=en#line-957)

  Source: [hiredis.h:326](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L326)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_7f76854790dd2ded).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis: redisEnableKeepAliveWithInterval](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L326)

- [`db\redis\redisKeepAlive`](../../docs/core_catalog/bindings/db.lm2#L18692)

  **Call shape [`redisKeepAlive`](../../docs/core_catalog/bindings/db.lm2#L18692):**

  ```lm2
  db\redis\hiredis\redisKeepAlive(input_c input_interval)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [net.c:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fnet.c&lang=en#line-201)

  Source: [net.h:51](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/net.h#L51)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_1a890f2e8ae171a5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisMacOSAddWrite`](../../docs/core_catalog/bindings/db.lm2#L19901)

  **Call shape [`redisMacOSAddWrite`](../../docs/core_catalog/bindings/db.lm2#L19901):**

  ```lm2
  db\redis\hiredis\redisMacOSAddWrite(input_privdata)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [macosx.h:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fmacosx.h&lang=en#line-73)

  Source: [macosx.h:73](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/macosx.h#L73)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_2695bb2b37d2fcd6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisMacOSAttach`](../../docs/core_catalog/bindings/db.lm2#L18367)

  **Call shape [`redisMacOSAttach`](../../docs/core_catalog/bindings/db.lm2#L18367):**

  ```lm2
  db\redis\hiredis\redisMacOSAttach(input_redisAsyncCtx input_runLoop)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [macosx.h:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fmacosx.h&lang=en#line-105)

  Source: [macosx.h:105](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/macosx.h#L105)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_16f3d21c09ed15a4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisMacOSCleanup`](../../docs/core_catalog/bindings/db.lm2#L19906)

  **Call shape [`redisMacOSCleanup`](../../docs/core_catalog/bindings/db.lm2#L19906):**

  ```lm2
  db\redis\hiredis\redisMacOSCleanup(input_privdata)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [macosx.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fmacosx.h&lang=en#line-83)

  Source: [macosx.h:83](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/macosx.h#L83)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_2a6f21834bd8d1de).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisMacOSDelWrite`](../../docs/core_catalog/bindings/db.lm2#L19916)

  **Call shape [`redisMacOSDelWrite`](../../docs/core_catalog/bindings/db.lm2#L19916):**

  ```lm2
  db\redis\hiredis\redisMacOSDelWrite(input_privdata)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [macosx.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fmacosx.h&lang=en#line-78)

  Source: [macosx.h:78](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/macosx.h#L78)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_cf81fd622f32f667).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisModuleAddWrite`](../../docs/core_catalog/bindings/db.lm2#L19926)

  **Call shape [`redisModuleAddWrite`](../../docs/core_catalog/bindings/db.lm2#L19926):**

  ```lm2
  db\redis\hiredis\redisModuleAddWrite(input_privdata)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [redismoduleapi.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fredismoduleapi.h&lang=en#line-52)

  Source: [redismoduleapi.h:52](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/redismoduleapi.h#L52)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_9eb677e93dfe3e5e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisModuleAttach`](../../docs/core_catalog/bindings/db.lm2#L18393)

  **Call shape [`redisModuleAttach`](../../docs/core_catalog/bindings/db.lm2#L18393):**

  ```lm2
  db\redis\hiredis\redisModuleAttach(input_ac input_module_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [redismoduleapi.h:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fredismoduleapi.h&lang=en#line-113)

  Source: [redismoduleapi.h:113](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/redismoduleapi.h#L113)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_e0f05508d838d2e2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisModuleCleanup`](../../docs/core_catalog/bindings/db.lm2#L19931)

  **Call shape [`redisModuleCleanup`](../../docs/core_catalog/bindings/db.lm2#L19931):**

  ```lm2
  db\redis\hiredis\redisModuleCleanup(input_privdata)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [redismoduleapi.h:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fredismoduleapi.h&lang=en#line-76)

  Source: [redismoduleapi.h:76](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/redismoduleapi.h#L76)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_57cf7dc4da8adab9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisModuleCompatibilityCheck`](../../docs/core_catalog/bindings/db.lm2#L19485)

  Check if Redis version is compatible with the adapter.

  **Call shape [`redisModuleCompatibilityCheck`](../../docs/core_catalog/bindings/db.lm2#L19485):**

  ```lm2
  db\redis\hiredis\redisModuleCompatibilityCheck()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **Implementation in header:** [redismoduleapi.h:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fredismoduleapi.h&lang=en#line-103)

  Source: [redismoduleapi.h:102](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/redismoduleapi.h#L102) · [redismoduleapi.h:103](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/redismoduleapi.h#L103)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_512bbb171abeae85).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisModuleDelWrite`](../../docs/core_catalog/bindings/db.lm2#L19941)

  **Call shape [`redisModuleDelWrite`](../../docs/core_catalog/bindings/db.lm2#L19941):**

  ```lm2
  db\redis\hiredis\redisModuleDelWrite(input_privdata)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [redismoduleapi.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fredismoduleapi.h&lang=en#line-60)

  Source: [redismoduleapi.h:60](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/redismoduleapi.h#L60)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_e1f7947ecaa73fd3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisModuleStopTimer`](../../docs/core_catalog/bindings/db.lm2#L19946)

  **Call shape [`redisModuleStopTimer`](../../docs/core_catalog/bindings/db.lm2#L19946):**

  ```lm2
  db\redis\hiredis\redisModuleStopTimer(input_privdata)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [redismoduleapi.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fredismoduleapi.h&lang=en#line-68)

  Source: [redismoduleapi.h:68](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/redismoduleapi.h#L68)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_b45cf12e162eb917).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisNetClose`](../../docs/core_catalog/bindings/db.lm2#L20247)

  **Call shape [`redisNetClose`](../../docs/core_catalog/bindings/db.lm2#L20247):**

  ```lm2
  db\redis\hiredis\redisNetClose(input_c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [net.c:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fnet.c&lang=en#line-76)

  Source: [net.h:40](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/net.h#L40)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_c8c1f4162486ba59).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisNetWrite`](../../docs/core_catalog/bindings/db.lm2#L20225)

  **Call shape [`redisNetWrite`](../../docs/core_catalog/bindings/db.lm2#L20225):**

  ```lm2
  db\redis\hiredis\redisNetWrite(input_c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [net.c:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fnet.c&lang=en#line-105)

  Source: [net.h:42](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/net.h#L42)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_34fec9fb989d494c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisSetTcpNoDelay`](../../docs/core_catalog/bindings/db.lm2#L20216)

  **Call shape [`redisSetTcpNoDelay`](../../docs/core_catalog/bindings/db.lm2#L20216):**

  ```lm2
  db\redis\hiredis\redisSetTcpNoDelay(input_c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [net.c:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fnet.c&lang=en#line-255)

  Source: [net.h:54](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/net.h#L54)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_45f0944409996f9b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redis_source_add_write`](../../docs/core_catalog/bindings/db.lm2#L17530)

  **Call shape [`redis_source_add_write`](../../docs/core_catalog/bindings/db.lm2#L17530):**

  ```lm2
  db\redis\hiredis\redis_source_add_write(input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [glib.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fglib.h&lang=en#line-35)

  Source: [glib.h:35](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/glib.h#L35)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_4add2314b4811bfb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redis_source_check`](../../docs/core_catalog/bindings/db.lm2#L20016)

  **Call shape [`redis_source_check`](../../docs/core_catalog/bindings/db.lm2#L20016):**

  ```lm2
  db\redis\hiredis\redis_source_check(input_source)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [glib.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fglib.h&lang=en#line-81)

  Source: [glib.h:81](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/glib.h#L81)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_d79dc39de175364d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redis_source_cleanup`](../../docs/core_catalog/bindings/db.lm2#L17535)

  **Call shape [`redis_source_cleanup`](../../docs/core_catalog/bindings/db.lm2#L17535):**

  ```lm2
  db\redis\hiredis\redis_source_cleanup(input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [glib.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fglib.h&lang=en#line-53)

  Source: [glib.h:53](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/glib.h#L53)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_34b877c2c0ab18a9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redis_source_del_write`](../../docs/core_catalog/bindings/db.lm2#L17545)

  **Call shape [`redis_source_del_write`](../../docs/core_catalog/bindings/db.lm2#L17545):**

  ```lm2
  db\redis\hiredis\redis_source_del_write(input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [glib.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fglib.h&lang=en#line-44)

  Source: [glib.h:44](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/glib.h#L44)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_c447784ef3bbdf40).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redis_source_dispatch`](../../docs/core_catalog/bindings/db.lm2#L18110)

  **Call shape [`redis_source_dispatch`](../../docs/core_catalog/bindings/db.lm2#L18110):**

  ```lm2
  db\redis\hiredis\redis_source_dispatch(input_source input_callback input_user_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [glib.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fglib.h&lang=en#line-88)

  Source: [glib.h:88](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/glib.h#L88)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_d6ba2717bf01f030).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redis_source_finalize`](../../docs/core_catalog/bindings/db.lm2#L20024)

  **Call shape [`redis_source_finalize`](../../docs/core_catalog/bindings/db.lm2#L20024):**

  ```lm2
  db\redis\hiredis\redis_source_finalize(input_source)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [glib.h:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fglib.h&lang=en#line-112)

  Source: [glib.h:112](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/glib.h#L112)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_058192825da3ede6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redis_source_new`](../../docs/core_catalog/bindings/db.lm2#L20136)

  **Call shape [`redis_source_new`](../../docs/core_catalog/bindings/db.lm2#L20136):**

  ```lm2
  db\redis\hiredis\redis_source_new(input_ac)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [glib.h:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fglib.h&lang=en#line-123)

  Source: [glib.h:123](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/glib.h#L123)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_ff9f3f142ed2ba79).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redis_source_prepare`](../../docs/core_catalog/bindings/db.lm2#L18122)

  **Call shape [`redis_source_prepare`](../../docs/core_catalog/bindings/db.lm2#L18122):**

  ```lm2
  db\redis\hiredis\redis_source_prepare(input_source input_timeout_)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [glib.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fglib.h&lang=en#line-72)

  Source: [glib.h:72](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/glib.h#L72)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_93d55d746da9d125).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\win32_close`](../../docs/core_catalog/bindings/db.lm2#L17237)

  **Call shape [`win32_close`](../../docs/core_catalog/bindings/db.lm2#L17237):**

  ```lm2
  db\redis\hiredis\win32_close(input_fd)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sockcompat.c:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsockcompat.c&lang=en#line-240)

  Source: [sockcompat.h:69](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sockcompat.h#L69)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_a7762eb72fa5f09e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\win32_gai_strerror`](../../docs/core_catalog/bindings/db.lm2#L17608)

  **Call shape [`win32_gai_strerror`](../../docs/core_catalog/bindings/db.lm2#L17608):**

  ```lm2
  db\redis\hiredis\win32_gai_strerror(input_errcode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sockcompat.c:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsockcompat.c&lang=en#line-134)

  Source: [sockcompat.h:61](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sockcompat.h#L61)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_6a67ff95e916f58c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\win32_getaddrinfo`](../../docs/core_catalog/bindings/db.lm2#L17789)

  Emulate the parts of the BSD socket API that we need (override the winsock signatures).

  **Call shape [`win32_getaddrinfo`](../../docs/core_catalog/bindings/db.lm2#L17789):**

  ```lm2
  db\redis\hiredis\win32_getaddrinfo(input_node input_service input_hints input_res)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sockcompat.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsockcompat.c&lang=en#line-115)

  Source: [sockcompat.h:59](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sockcompat.h#L59) · [sockcompat.h:60](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sockcompat.h#L60)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_5101ecdadc8fa69f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\win32_getsockopt`](../../docs/core_catalog/bindings/db.lm2#L17700)

  **Call shape [`win32_getsockopt`](../../docs/core_catalog/bindings/db.lm2#L17700):**

  ```lm2
  db\redis\hiredis\win32_getsockopt(input_sockfd input_level input_optname input_optval input_optlen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sockcompat.c:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsockcompat.c&lang=en#line-198)

  Source: [sockcompat.h:67](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sockcompat.h#L67)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_3b181a98bef1d52c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\win32_ioctl`](../../docs/core_catalog/bindings/db.lm2#L17751)

  **Call shape [`win32_ioctl`](../../docs/core_catalog/bindings/db.lm2#L17751):**

  ```lm2
  db\redis\hiredis\win32_ioctl(input_fd input_request input_argp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sockcompat.c:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsockcompat.c&lang=en#line-165)

  Source: [sockcompat.h:64](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sockcompat.h#L64)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_c7627eb20901d8dc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\win32_recv`](../../docs/core_catalog/bindings/db.lm2#L17716)

  **Call shape [`win32_recv`](../../docs/core_catalog/bindings/db.lm2#L17716):**

  ```lm2
  db\redis\hiredis\win32_recv(input_sockfd input_buf input_len input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sockcompat.c:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsockcompat.c&lang=en#line-246)

  Source: [sockcompat.h:70](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sockcompat.h#L70)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_fec60fdb93692e5e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\win32_redisKeepAlive`](../../docs/core_catalog/bindings/db.lm2#L17664)

  **Call shape [`win32_redisKeepAlive`](../../docs/core_catalog/bindings/db.lm2#L17664):**

  ```lm2
  db\redis\hiredis\win32_redisKeepAlive(input_sockfd input_interval_ms)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sockcompat.c:264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsockcompat.c&lang=en#line-264)

  Source: [sockcompat.h:75](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sockcompat.h#L75)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_6cafc390fc89a60a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\win32_send`](../../docs/core_catalog/bindings/db.lm2#L17652)

  **Call shape [`win32_send`](../../docs/core_catalog/bindings/db.lm2#L17652):**

  ```lm2
  db\redis\hiredis\win32_send(input_sockfd input_buf input_len input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sockcompat.c:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsockcompat.c&lang=en#line-252)

  Source: [sockcompat.h:71](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sockcompat.h#L71)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_3494eb43032b7283).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\win32_setsockopt`](../../docs/core_catalog/bindings/db.lm2#L17682)

  **Call shape [`win32_setsockopt`](../../docs/core_catalog/bindings/db.lm2#L17682):**

  ```lm2
  db\redis\hiredis\win32_setsockopt(input_sockfd input_level input_optname input_optval input_optlen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sockcompat.c:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsockcompat.c&lang=en#line-227)

  Source: [sockcompat.h:68](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sockcompat.h#L68)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_397aa8afc2818807).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\win32_socket`](../../docs/core_catalog/bindings/db.lm2#L17599)

  **Call shape [`win32_socket`](../../docs/core_catalog/bindings/db.lm2#L17599):**

  ```lm2
  db\redis\hiredis\win32_socket(input_domain input_type input_protocol)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sockcompat.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsockcompat.c&lang=en#line-153)

  Source: [sockcompat.h:63](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sockcompat.h#L63)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_65f8b3864284898b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

[All operator groups](../operators.en.md)
