# Redis access

Redis access — the Apache APR-util and hiredis libraries.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `db\redis`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| hiredis | [Help](../../docs/core_catalog/bindings/databases_hiredis.help.lm2) | [Adapters](../../docs/core_catalog/bindings/db.lm2#L14005) | Redis/RESP formatting, incremental parsing and connection helpers. |
| Apache APR-util | [Help](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lm2) | [Adapters](../../docs/core_catalog/bindings/db.lm2#L13635) | Additional APR services: encoding, containers, XML and data access. |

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

- [`db\redis\redisAsyncConnect`](../../docs/core_catalog/bindings/db.lm2#L14624)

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

  **Call shape [`redisAsyncConnect`](../../docs/core_catalog/bindings/db.lm2#L14624):**

  ```lm2
  db\redis\hiredis\redisAsyncConnect(input_ip input_port)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [async.h:120](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L120) · [example-poll.c:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/hiredis/examples/example-poll.c#L45)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_0c4e7861afb94ae4).

- [`db\redis\redisAsyncConnectBind`](../../docs/core_catalog/bindings/db.lm2#L14657)

  **Call shape [`redisAsyncConnectBind`](../../docs/core_catalog/bindings/db.lm2#L14657):**

  ```lm2
  db\redis\hiredis\redisAsyncConnectBind(input_ip input_port input_source_addr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [async.h:121](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L121)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_83edad76e9bec3a1).

- [`db\redis\redisAsyncConnectBindWithReuse`](../../docs/core_catalog/bindings/db.lm2#L14664)

  **Call shape [`redisAsyncConnectBindWithReuse`](../../docs/core_catalog/bindings/db.lm2#L14664):**

  ```lm2
  db\redis\hiredis\redisAsyncConnectBindWithReuse(input_ip input_port input_source_addr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [async.h:122](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L122)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_09de4a221fa36d19).

- [`db\redis\redisAsyncConnectUnix`](../../docs/core_catalog/bindings/db.lm2#L14083)

  **Call shape [`redisAsyncConnectUnix`](../../docs/core_catalog/bindings/db.lm2#L14083):**

  ```lm2
  db\redis\hiredis\redisAsyncConnectUnix(input_path)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [async.h:124](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L124)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_1ecfffa584a16868).

- [`db\redis\redisAsyncConnectWithOptions`](../../docs/core_catalog/bindings/db.lm2#L14117)

  Functions that proxy to hiredis

  **Call shape [`redisAsyncConnectWithOptions`](../../docs/core_catalog/bindings/db.lm2#L14117):**

  ```lm2
  db\redis\hiredis\redisAsyncConnectWithOptions(input_options)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [async.h:118](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L118) · [async.h:119](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L119)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_6ec48896532c5ceb).

- [`db\redis\redisAsyncDisconnect`](../../docs/core_catalog/bindings/db.lm2#L16612)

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

  **Call shape [`redisAsyncDisconnect`](../../docs/core_catalog/bindings/db.lm2#L16612):**

  ```lm2
  db\redis\hiredis\redisAsyncDisconnect(input_ac)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [async.c:454](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.c#L454) · [async.h:131](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L131)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_58e2fd3c29629174).

- [`db\redis\redisAsyncHandleTimeout`](../../docs/core_catalog/bindings/db.lm2#L16631)

  **Call shape [`redisAsyncHandleTimeout`](../../docs/core_catalog/bindings/db.lm2#L16631):**

  ```lm2
  db\redis\hiredis\redisAsyncHandleTimeout(input_ac)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [async.h:137](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L137)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_4c8f658626d0a607).

- [`db\redis\redisAsyncSetConnectCallback`](../../docs/core_catalog/bindings/db.lm2#L15425)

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

  **Call shape [`redisAsyncSetConnectCallback`](../../docs/core_catalog/bindings/db.lm2#L15425):**

  ```lm2
  db\redis\hiredis\redisAsyncSetConnectCallback(input_ac input_fn)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [async.h:125](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L125) · [example-poll.c:53](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/hiredis/examples/example-poll.c#L53)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_ef18b315062a682b).

- [`db\redis\redisAsyncSetConnectCallbackNC`](../../docs/core_catalog/bindings/db.lm2#L15437)

  **Call shape [`redisAsyncSetConnectCallbackNC`](../../docs/core_catalog/bindings/db.lm2#L15437):**

  ```lm2
  db\redis\hiredis\redisAsyncSetConnectCallbackNC(input_ac input_fn)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [async.h:126](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L126)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_dd0ed4396cfc86f6).

- [`db\redis\redisAsyncSetDisconnectCallback`](../../docs/core_catalog/bindings/db.lm2#L15449)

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

  **Call shape [`redisAsyncSetDisconnectCallback`](../../docs/core_catalog/bindings/db.lm2#L15449):**

  ```lm2
  db\redis\hiredis\redisAsyncSetDisconnectCallback(input_ac input_fn)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [async.h:127](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L127) · [example-poll.c:54](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/hiredis/examples/example-poll.c#L54)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_06aaf1ab1be2401e).

- [`db\redis\redisAsyncSetTimeout`](../../docs/core_catalog/bindings/db.lm2#L15305)

  **Call shape [`redisAsyncSetTimeout`](../../docs/core_catalog/bindings/db.lm2#L15305):**

  ```lm2
  db\redis\hiredis\redisAsyncSetTimeout(input_ac input_tv)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [async.h:130](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L130)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_2e09b5ef036246fd).

- [`db\redis\redisConnectUnixWithTimeout`](../../docs/core_catalog/bindings/db.lm2#L14612)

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

  **Call shape [`redisConnectUnixWithTimeout`](../../docs/core_catalog/bindings/db.lm2#L14612):**

  ```lm2
  db\redis\hiredis\redisConnectUnixWithTimeout(input_path input_tv)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [hiredis.h:308](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L308) · [example.c:76](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/hiredis/examples/example.c#L76)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_3b8a2746a2ea4b2f).

- [`db\redis\redisConnectWithTimeout`](../../docs/core_catalog/bindings/db.lm2#L14698)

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

  **Call shape [`redisConnectWithTimeout`](../../docs/core_catalog/bindings/db.lm2#L14698):**

  ```lm2
  db\redis\hiredis\redisConnectWithTimeout(input_ip input_port input_tv)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [hiredis.h:301](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L301) · [example.c:78](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/hiredis/examples/example.c#L78)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_13bae3d6d987b06a).

- [`db\redis\redisContextSetTcpUserTimeout`](../../docs/core_catalog/bindings/db.lm2#L15736)

  **Call shape [`redisContextSetTcpUserTimeout`](../../docs/core_catalog/bindings/db.lm2#L15736):**

  ```lm2
  db\redis\hiredis\redisContextSetTcpUserTimeout(input_c input_timeout)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [net.h:55](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/net.h#L55)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_b9af3248c2275f09).

- [`db\redis\redisContextSetTimeout`](../../docs/core_catalog/bindings/db.lm2#L15569)

  **Call shape [`redisContextSetTimeout`](../../docs/core_catalog/bindings/db.lm2#L15569):**

  ```lm2
  db\redis\hiredis\redisContextSetTimeout(input_c input_tv)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [net.h:45](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/net.h#L45)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_08d3713f7c867bd6).

- [`db\redis\redisLibevSetTimeout`](../../docs/core_catalog/bindings/db.lm2#L15035)

  **Call shape [`redisLibevSetTimeout`](../../docs/core_catalog/bindings/db.lm2#L15035):**

  ```lm2
  db\redis\hiredis\redisLibevSetTimeout(input_privdata input_tv)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [libev.h:136](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libev.h#L136)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_54cea881b9a358c0).

- [`db\redis\redisLibevTimeout`](../../docs/core_catalog/bindings/db.lm2#L14486)

  **Call shape [`redisLibevTimeout`](../../docs/core_catalog/bindings/db.lm2#L14486):**

  ```lm2
  db\redis\hiredis\redisLibevTimeout(input_timer input_revents)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [libev.h:127](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libev.h#L127)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_b3e309904b2c4613).

- [`db\redis\redisLibeventSetTimeout`](../../docs/core_catalog/bindings/db.lm2#L15041)

  **Call shape [`redisLibeventSetTimeout`](../../docs/core_catalog/bindings/db.lm2#L15041):**

  ```lm2
  db\redis\hiredis\redisLibeventSetTimeout(input_privdata input_tv)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [libevent.h:138](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libevent.h#L138)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_11c24d239d2f500f).

- [`db\redis\redisLibhvSetTimeout`](../../docs/core_catalog/bindings/db.lm2#L15047)

  **Call shape [`redisLibhvSetTimeout`](../../docs/core_catalog/bindings/db.lm2#L15047):**

  ```lm2
  db\redis\hiredis\redisLibhvSetTimeout(input_privdata input_tv)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [libhv.h:62](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libhv.h#L62)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_078c112a5b96652b).

- [`db\redis\redisLibhvTimeout`](../../docs/core_catalog/bindings/db.lm2#L16576)

  **Call shape [`redisLibhvTimeout`](../../docs/core_catalog/bindings/db.lm2#L16576):**

  ```lm2
  db\redis\hiredis\redisLibhvTimeout(input_timer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [libhv.h:57](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libhv.h#L57)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_f74289522acbe4c3).

- [`db\redis\redisLibsdeventSetTimeout`](../../docs/core_catalog/bindings/db.lm2#L15069)

  **Call shape [`redisLibsdeventSetTimeout`](../../docs/core_catalog/bindings/db.lm2#L15069):**

  ```lm2
  db\redis\hiredis\redisLibsdeventSetTimeout(input_userdata input_tv)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [libsdevent.h:136](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libsdevent.h#L136)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_9ed609415ae2b81f).

- [`db\redis\redisLibsdeventTimeoutHandler`](../../docs/core_catalog/bindings/db.lm2#L15797)

  **Call shape [`redisLibsdeventTimeoutHandler`](../../docs/core_catalog/bindings/db.lm2#L15797):**

  ```lm2
  db\redis\hiredis\redisLibsdeventTimeoutHandler(input_s input_usec input_userdata)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [libsdevent.h:31](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libsdevent.h#L31)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_02bca6d5c05d6513).

- [`db\redis\redisLibuvSetTimeout`](../../docs/core_catalog/bindings/db.lm2#L15053)

  **Call shape [`redisLibuvSetTimeout`](../../docs/core_catalog/bindings/db.lm2#L15053):**

  ```lm2
  db\redis\hiredis\redisLibuvSetTimeout(input_privdata input_tv)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [libuv.h:114](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libuv.h#L114)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_2525806e8b941f68).

- [`db\redis\redisLibuvTimeout`](../../docs/core_catalog/bindings/db.lm2#L15885)

  **Call shape [`redisLibuvTimeout`](../../docs/core_catalog/bindings/db.lm2#L15885):**

  ```lm2
  db\redis\hiredis\redisLibuvTimeout(input_timer input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [libuv.h:105](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libuv.h#L105)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_51f37cf36ff3fa1f).

- [`db\redis\redisModuleSetTimeout`](../../docs/core_catalog/bindings/db.lm2#L15059)

  **Call shape [`redisModuleSetTimeout`](../../docs/core_catalog/bindings/db.lm2#L15059):**

  ```lm2
  db\redis\hiredis\redisModuleSetTimeout(input_privdata input_tv)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [redismoduleapi.h:92](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/redismoduleapi.h#L92)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_a9e5f631d07221ae).

- [`db\redis\redisModuleTimeout`](../../docs/core_catalog/bindings/db.lm2#L15137)

  **Call shape [`redisModuleTimeout`](../../docs/core_catalog/bindings/db.lm2#L15137):**

  ```lm2
  db\redis\hiredis\redisModuleTimeout(input_ctx input_privdata)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [redismoduleapi.h:84](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/redismoduleapi.h#L84)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_5e9bf1dc624607b2).

- [`db\redis\redisSetTcpUserTimeout`](../../docs/core_catalog/bindings/db.lm2#L15743)

  Set the socket option TCP_USER_TIMEOUT.

  **Call shape [`redisSetTcpUserTimeout`](../../docs/core_catalog/bindings/db.lm2#L15743):**

  ```lm2
  db\redis\hiredis\redisSetTcpUserTimeout(input_c input_timeout)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [hiredis.c:966](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.c#L966) · [hiredis.h:327](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L327)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_fab36c0cf739fdb4).

- [`db\redis\redisSetTimeout`](../../docs/core_catalog/bindings/db.lm2#L15576)

  Set read/write timeout on a blocking socket.

  **Call shape [`redisSetTimeout`](../../docs/core_catalog/bindings/db.lm2#L15576):**

  ```lm2
  db\redis\hiredis\redisSetTimeout(input_c input_tv)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [hiredis.c:950](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.c#L950) · [hiredis.h:324](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L324)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_88032263b64c4a77).

### Creating and configuring connections

| Arguments | Meaning and use |
| --- | --- |
| `c`, `redis_ssl_ctx` | The selected API object: synchronous/asynchronous client, RESP reader, APR Redis client/server or iterator. It retains state between calls. |
| `ip`, `port`, `source_addr`, `path`, `fd` | A server/local address or Unix-socket path. fd/sockfd supplies an open socket; addrlen specifies the address-structure size. |
| `options` | Connection/wait settings. tv/timeout uses the time representation defined by the API, interval_ms uses milliseconds and usec uses microseconds; event masks select reads/writes. |

- [`db\redis\redisCheckConnectDone`](../../docs/core_catalog/bindings/db.lm2#L15690)

  **Call shape [`redisCheckConnectDone`](../../docs/core_catalog/bindings/db.lm2#L15690):**

  ```lm2
  db\redis\hiredis\redisCheckConnectDone(input_c input_completed)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [net.h:52](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/net.h#L52)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_5f8b85a8c33b2c87).

- [`db\redis\redisConnect`](../../docs/core_catalog/bindings/db.lm2#L14637)

  Connect to a Redis instance. On error the field error in the returned context will be set to the return value of the error function. When no set of reply functions is given, the default set will be used.

  **Call shape [`redisConnect`](../../docs/core_catalog/bindings/db.lm2#L14637):**

  ```lm2
  db\redis\hiredis\redisConnect(input_ip input_port)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [hiredis.c:882](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.c#L882) · [hiredis.h:300](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L300)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_0f369f836396b201).

- [`db\redis\redisConnectBindNonBlock`](../../docs/core_catalog/bindings/db.lm2#L14677)

  **Call shape [`redisConnectBindNonBlock`](../../docs/core_catalog/bindings/db.lm2#L14677):**

  ```lm2
  db\redis\hiredis\redisConnectBindNonBlock(input_ip input_port input_source_addr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [hiredis.h:303](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L303)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_8056b9b91dddc767).

- [`db\redis\redisConnectBindNonBlockWithReuse`](../../docs/core_catalog/bindings/db.lm2#L14684)

  **Call shape [`redisConnectBindNonBlockWithReuse`](../../docs/core_catalog/bindings/db.lm2#L14684):**

  ```lm2
  db\redis\hiredis\redisConnectBindNonBlockWithReuse(input_ip input_port input_source_addr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [hiredis.h:305](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L305)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_99d77ffa2485b14b).

- [`db\redis\redisConnectFd`](../../docs/core_catalog/bindings/db.lm2#L14201)

  **Call shape [`redisConnectFd`](../../docs/core_catalog/bindings/db.lm2#L14201):**

  ```lm2
  db\redis\hiredis\redisConnectFd(input_fd)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [hiredis.h:310](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L310)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_94582831454d18d9).

- [`db\redis\redisConnectNonBlock`](../../docs/core_catalog/bindings/db.lm2#L14643)

  **Call shape [`redisConnectNonBlock`](../../docs/core_catalog/bindings/db.lm2#L14643):**

  ```lm2
  db\redis\hiredis\redisConnectNonBlock(input_ip input_port)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [hiredis.h:302](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L302)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_2df90ea392573b13).

- [`db\redis\redisConnectUnix`](../../docs/core_catalog/bindings/db.lm2#L14092)

  **Call shape [`redisConnectUnix`](../../docs/core_catalog/bindings/db.lm2#L14092):**

  ```lm2
  db\redis\hiredis\redisConnectUnix(input_path)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [hiredis.h:307](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L307)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_7eb0d7c9a7b51076).

- [`db\redis\redisConnectUnixNonBlock`](../../docs/core_catalog/bindings/db.lm2#L14097)

  **Call shape [`redisConnectUnixNonBlock`](../../docs/core_catalog/bindings/db.lm2#L14097):**

  ```lm2
  db\redis\hiredis\redisConnectUnixNonBlock(input_path)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [hiredis.h:309](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L309)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_9e08f133778f5b47).

- [`db\redis\redisConnectWithOptions`](../../docs/core_catalog/bindings/db.lm2#L14126)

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

  **Call shape [`redisConnectWithOptions`](../../docs/core_catalog/bindings/db.lm2#L14126):**

  ```lm2
  db\redis\hiredis\redisConnectWithOptions(input_options)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [hiredis.h:299](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L299) · [example-push.c:130](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/hiredis/examples/example-push.c#L130)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_56cc03626d7bd5c0).

- [`db\redis\redisInitiateSSL`](../../docs/core_catalog/bindings/db.lm2#L15589)

  Initiate SSL/TLS negotiation on a provided OpenSSL SSL object.

  **Call shape [`redisInitiateSSL`](../../docs/core_catalog/bindings/db.lm2#L15589):**

  ```lm2
  db\redis\hiredis\redisInitiateSSL(input_c input_ssl)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [hiredis_ssl.h:171](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis_ssl.h#L171) · [hiredis_ssl.h:175](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis_ssl.h#L175)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_881242c51dc4465a).

- [`db\redis\redisInitiateSSLWithContext`](../../docs/core_catalog/bindings/db.lm2#L15664)

  Initiate SSL on an existing redisContext.

  **Call shape [`redisInitiateSSLWithContext`](../../docs/core_catalog/bindings/db.lm2#L15664):**

  ```lm2
  db\redis\hiredis\redisInitiateSSLWithContext(input_c input_redis_ssl_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ssl.c:503](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/ssl.c#L503) · [hiredis_ssl.h:161](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis_ssl.h#L161)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_bbf6dab8cef20c5c).

- [`db\redis\redisReconnect`](../../docs/core_catalog/bindings/db.lm2#L16693)

  Reconnect the given context using the saved information.

  **Call shape [`redisReconnect`](../../docs/core_catalog/bindings/db.lm2#L16693):**

  ```lm2
  db\redis\hiredis\redisReconnect(input_c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [hiredis.h:312](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L312) · [hiredis.h:321](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L321)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_44152a5735857fa5).

### Transport and event-loop integration

| Arguments | Meaning and use |
| --- | --- |
| `c`, `redis_ssl_ctx` | The selected API object: synchronous/asynchronous client, RESP reader, APR Redis client/server or iterator. It retains state between calls. |
| `addr`, `port`, `sockfd`, `addrlen`, `source_addr`, `path` | A server/local address or Unix-socket path. fd/sockfd supplies an open socket; addrlen specifies the address-structure size. |
| `timeout`, `options` | Connection/wait settings. tv/timeout uses the time representation defined by the API, interval_ms uses milliseconds and usec uses microseconds; event masks select reads/writes. |
| `error`, `cacert_filename`, `capath`, `cert_filename`, `private_key_filename`, `server_name` | Trusted-certificate files, client certificate/key and the server name to verify; error receives TLS-configuration diagnostics. |

- [`db\redis\redisContextConnectBindTcp`](../../docs/core_catalog/bindings/db.lm2#L15543)

  **Call shape [`redisContextConnectBindTcp`](../../docs/core_catalog/bindings/db.lm2#L15543):**

  ```lm2
  db\redis\hiredis\redisContextConnectBindTcp(input_c input_addr input_port input_timeout input_source_addr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [net.h:47](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/net.h#L47)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_2d3ce92b3f6ff183).

- [`db\redis\redisContextConnectTcp`](../../docs/core_catalog/bindings/db.lm2#L15525)

  **Call shape [`redisContextConnectTcp`](../../docs/core_catalog/bindings/db.lm2#L15525):**

  ```lm2
  db\redis\hiredis\redisContextConnectTcp(input_c input_addr input_port input_timeout)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [net.h:46](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/net.h#L46)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_755dc136337c847d).

- [`db\redis\redisContextConnectUnix`](../../docs/core_catalog/bindings/db.lm2#L15557)

  **Call shape [`redisContextConnectUnix`](../../docs/core_catalog/bindings/db.lm2#L15557):**

  ```lm2
  db\redis\hiredis\redisContextConnectUnix(input_c input_path input_timeout)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [net.h:50](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/net.h#L50)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_c80eaa03ef3b2bda).

- [`db\redis\redisCreateSSLContext`](../../docs/core_catalog/bindings/db.lm2#L14570)

  Helper function to initialize an OpenSSL context that can be used to initiate SSL connections.

  **Call shape [`redisCreateSSLContext`](../../docs/core_catalog/bindings/db.lm2#L14570):**

  ```lm2
  db\redis\hiredis\redisCreateSSLContext(input_cacert_filename input_capath input_cert_filename input_private_key_filename input_server_name input_error)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ssl.c:247](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/ssl.c#L247) · [hiredis_ssl.h:117](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis_ssl.h#L117)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_128bca8e69906960).

- [`db\redis\redisCreateSSLContextWithOptions`](../../docs/core_catalog/bindings/db.lm2#L15783)

  Helper function to initialize an OpenSSL context that can be used to initiate SSL connections. This is a more extensible version of redisCreateSSLContext().

  **Call shape [`redisCreateSSLContextWithOptions`](../../docs/core_catalog/bindings/db.lm2#L15783):**

  ```lm2
  db\redis\hiredis\redisCreateSSLContextWithOptions(input_options input_error)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [hiredis_ssl.h:144](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis_ssl.h#L144) · [hiredis_ssl.h:153](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis_ssl.h#L153)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_45a93c32c3d73347).

- [`db\redis\redisFreeSSLContext`](../../docs/core_catalog/bindings/db.lm2#L16759)

  Free a previously created OpenSSL context.

  **Call shape [`redisFreeSSLContext`](../../docs/core_catalog/bindings/db.lm2#L16759):**

  ```lm2
  db\redis\hiredis\redisFreeSSLContext(input_redis_ssl_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [hiredis_ssl.h:156](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis_ssl.h#L156) · [hiredis_ssl.h:159](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis_ssl.h#L159)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_fbc98851836ec6dd).

- [`db\redis\redisInitOpenSSL`](../../docs/core_catalog/bindings/db.lm2#L16172)

  Helper function to initialize the OpenSSL library.

  **Call shape [`redisInitOpenSSL`](../../docs/core_catalog/bindings/db.lm2#L16172):**

  ```lm2
  db\redis\hiredis\redisInitOpenSSL()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [hiredis_ssl.h:108](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis_ssl.h#L108) · [hiredis_ssl.h:115](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis_ssl.h#L115)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_5b6ff81e5e32a64c).

- [`db\redis\redisSSLContextGetError`](../../docs/core_catalog/bindings/db.lm2#L14212)

  Return the error message corresponding with the specified error code.

  **Call shape [`redisSSLContextGetError`](../../docs/core_catalog/bindings/db.lm2#L14212):**

  ```lm2
  db\redis\hiredis\redisSSLContextGetError(input_error)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ssl.c:198](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/ssl.c#L198) · [hiredis_ssl.h:102](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis_ssl.h#L102)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_568167b3f322b8d6).

- [`db\redis\win32_bind`](../../docs/core_catalog/bindings/db.lm2#L14327)

  **Call shape [`win32_bind`](../../docs/core_catalog/bindings/db.lm2#L14327):**

  ```lm2
  db\redis\hiredis\win32_bind(input_sockfd input_addr input_addrlen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sockcompat.h:65](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sockcompat.h#L65)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_d8ac9ee770ed0bec).

- [`db\redis\win32_connect`](../../docs/core_catalog/bindings/db.lm2#L14334)

  **Call shape [`win32_connect`](../../docs/core_catalog/bindings/db.lm2#L14334):**

  ```lm2
  db\redis\hiredis\win32_connect(input_sockfd input_addr input_addrlen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sockcompat.h:66](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sockcompat.h#L66)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_0e6b308cc80313b5).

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

  Source: [hiredis.h:347](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L347)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_17e4234e0279bd7a).

- [`db\redis\redisAppendCommandArgv`](../../docs/core_catalog/bindings/db.lm2#L15623)

  **Call shape [`redisAppendCommandArgv`](../../docs/core_catalog/bindings/db.lm2#L15623):**

  ```lm2
  db\redis\hiredis\redisAppendCommandArgv(input_c input_argc input_argv input_argvlen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [hiredis.h:348](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L348)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_61a4b4b1d14d8b7a).

- [`db\redis\redisAppendFormattedCommand`](../../docs/core_catalog/bindings/db.lm2#L15509)

  Write a formatted command to the output buffer. Use these functions in blocking mode to get a pipeline of commands.

  **Call shape [`redisAppendFormattedCommand`](../../docs/core_catalog/bindings/db.lm2#L15509):**

  ```lm2
  db\redis\hiredis\redisAppendFormattedCommand(input_c input_cmd input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [hiredis.h:340](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L340) · [hiredis.h:342](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L342)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_22ad5640fbe781bb).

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

  Source: [async.h:144](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L144) · [example-poll.c:55](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/hiredis/examples/example-poll.c#L55)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_0b1ee0ce1c286c18).

- [`db\redis\redisAsyncCommandArgv`](../../docs/core_catalog/bindings/db.lm2#L15413)

  **Call shape [`redisAsyncCommandArgv`](../../docs/core_catalog/bindings/db.lm2#L15413):**

  ```lm2
  db\redis\hiredis\redisAsyncCommandArgv(input_ac input_fn input_privdata input_argc input_argv input_argvlen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [async.h:145](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L145)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_a431c12dac94a1fb).

- [`db\redis\redisAsyncFormattedCommand`](../../docs/core_catalog/bindings/db.lm2#L15373)

  **Call shape [`redisAsyncFormattedCommand`](../../docs/core_catalog/bindings/db.lm2#L15373):**

  ```lm2
  db\redis\hiredis\redisAsyncFormattedCommand(input_ac input_fn input_privdata input_cmd input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [async.h:146](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L146)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_ebf5fb4dd47db3ec).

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

  Source: [hiredis.h:356](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L356) · [example.c:91](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/hiredis/examples/example.c#L91)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_180454d543fad9c2).

- [`db\redis\redisCommandArgv`](../../docs/core_catalog/bindings/db.lm2#L15638)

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

  **Call shape [`redisCommandArgv`](../../docs/core_catalog/bindings/db.lm2#L15638):**

  ```lm2
  db\redis\hiredis\redisCommandArgv(input_c input_argc input_argv input_argvlen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [hiredis.h:357](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L357) · [example.c:36](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/hiredis/examples/example.c#L36)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_b917bba49abc7171).

- [`db\redis\redisFormatCommand`](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_2d3cb82f2fc80432)

  **Call form `redisFormatCommand`:** variadic arguments require a finite typed specialization

  Source: [hiredis.h:141](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L141)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_2d3cb82f2fc80432).

- [`db\redis\redisFormatCommandArgv`](../../docs/core_catalog/bindings/db.lm2#L15935)

  Format a command according to the Redis protocol. This function takes the number of arguments, an array with arguments and an array with their lengths. If the latter is set to NULL, strlen will be used to compute the argument lengths.

  **Call shape [`redisFormatCommandArgv`](../../docs/core_catalog/bindings/db.lm2#L15935):**

  ```lm2
  db\redis\hiredis\redisFormatCommandArgv(input_target input_argc input_argv input_argvlen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [hiredis.c:644](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.c#L644) · [hiredis.h:142](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L142)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_b605fa0d5546549d).

- [`db\redis\redisFormatSdsCommandArgv`](../../docs/core_catalog/bindings/db.lm2#L15844)

  Format a command according to the Redis protocol using an sds string and sdscatfmt for the processing of arguments. This function takes the number of arguments, an array with arguments and an array with their lengths. If the latter is set to NULL, strlen will be used to compute the argument lengths.

  **Call shape [`redisFormatSdsCommandArgv`](../../docs/core_catalog/bindings/db.lm2#L15844):**

  ```lm2
  db\redis\hiredis\redisFormatSdsCommandArgv(input_target input_argc input_argv input_argvlen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [hiredis.c:587](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.c#L587) · [hiredis.h:143](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L143)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_4a84191e1a0e863d).

- [`db\redis\redisFreeCommand`](../../docs/core_catalog/bindings/db.lm2#L16782)

  **Call shape [`redisFreeCommand`](../../docs/core_catalog/bindings/db.lm2#L16782):**

  ```lm2
  db\redis\hiredis\redisFreeCommand(input_cmd)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [hiredis.h:144](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L144)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_2f2e9b9f58f0ccdd).

- [`db\redis\redisFreeSdsCommand`](../../docs/core_catalog/bindings/db.lm2#L14221)

  **Call shape [`redisFreeSdsCommand`](../../docs/core_catalog/bindings/db.lm2#L14221):**

  ```lm2
  db\redis\hiredis\redisFreeSdsCommand(input_cmd)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [hiredis.h:145](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L145)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_4b805eb7ae50ca2a).

- [`db\redis\redisvAppendCommand`](../../docs/core_catalog/bindings/db.lm2#L15476)

  Write a command to the output buffer. Use these functions in blocking mode to get a pipeline of commands.

  **Call shape [`redisvAppendCommand`](../../docs/core_catalog/bindings/db.lm2#L15476):**

  ```lm2
  db\redis\hiredis\redisvAppendCommand(input_c input_format input_ap)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [hiredis.h:344](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L344) · [hiredis.h:346](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L346)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_dbfbe2817adb86ab).

- [`db\redis\redisvAsyncCommand`](../../docs/core_catalog/bindings/db.lm2#L15393)

  Command functions for an async context. Write the command to the output buffer and register the provided callback.

  **Call shape [`redisvAsyncCommand`](../../docs/core_catalog/bindings/db.lm2#L15393):**

  ```lm2
  db\redis\hiredis\redisvAsyncCommand(input_ac input_fn input_privdata input_format input_ap)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [async.h:141](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L141) · [async.h:143](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L143)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_22af62533c2900ae).

- [`db\redis\redisvCommand`](../../docs/core_catalog/bindings/db.lm2#L15493)

  Issue a command to Redis. In a blocking context, it is identical to calling redisAppendCommand, followed by redisGetReply. The function will return NULL if there was an error in performing the request, otherwise it will return the reply. In a non-blocking context, it is identical to calling only redisAppendCommand and will always return NULL.

  **Call shape [`redisvCommand`](../../docs/core_catalog/bindings/db.lm2#L15493):**

  ```lm2
  db\redis\hiredis\redisvCommand(input_c input_format input_ap)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [hiredis.h:350](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L350) · [hiredis.h:355](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L355)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_7574b3cb7b6069d2).

- [`db\redis\redisvFormatCommand`](../../docs/core_catalog/bindings/db.lm2#L15916)

  Functions to format a command according to the protocol.

  **Call shape [`redisvFormatCommand`](../../docs/core_catalog/bindings/db.lm2#L15916):**

  ```lm2
  db\redis\hiredis\redisvFormatCommand(input_target input_format input_ap)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [hiredis.h:139](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L139) · [hiredis.h:140](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L140)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_1a0bf8e8a4c09416).

<a id="example-capi_4a84191e1a0e863d"></a>
### Call template: `db\redis\redisFormatSdsCommandArgv`

Serialize a one-argument PING command and check the exact RESP byte length.

The caller supplies the initialized DATA described below. This template uses existing native resources and buffers, kept alive for the call.

```lm2
Examples:
    usage:
        @c.sds: target
        int: argc
        c.lmx_databases_hiredis_readonly_char_5cf187b9a7: argv
        c.lmx_databases_hiredis_readonly_size_t_13549e12b0: argvlen
        return: c.lmx_databases_hiredis_long_long_ab8c7467e7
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

[LMX example](../../docs/core_catalog/bindings/databases_hiredis.help.lm2#L64) · [LMX test](../../docs/core_catalog/bindings/databases_hiredis.help.lm2#L86)

Test execution status: `NOT_RUN`.

<a id="purpose-replies"></a>
## Replies and protocol parsing

The RESP parser accepts byte chunks and builds a reply tree. Numeric helpers parse textual numbers; release a reply after reading its fields.

### Parsing textual numbers

| Arguments | Meaning and use |
| --- | --- |
| `len`, `input`, `base`, `out`, `outcome`, `s`, `start`, `end` | The text range to parse, numeric base and result storage. out/outcome report the value and conversion progress; start/end bound the range. |

- [`db\redis\ffc_parse_double`](../../docs/core_catalog/bindings/db.lm2#L16122)

  **Call shape [`ffc_parse_double`](../../docs/core_catalog/bindings/db.lm2#L16122):**

  ```lm2
  db\redis\hiredis\ffc_parse_double(input_len input_input input_out)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ffc.h:211](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/ffc.h#L211)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_40b401407505a808).

- [`db\redis\ffc_parse_double_simple`](../../docs/core_catalog/bindings/db.lm2#L16093)

  A simplified API; the result will be 0.0 on error, not uninitialized. If outcome is null, it will not be written to

  **Call shape [`ffc_parse_double_simple`](../../docs/core_catalog/bindings/db.lm2#L16093):**

  ```lm2
  db\redis\hiredis\ffc_parse_double_simple(input_len input_input input_outcome)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ffc.h:206](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/ffc.h#L206) · [ffc.h:210](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/ffc.h#L210)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_1d9bc786dd3ccf3f).

- [`db\redis\ffc_parse_float`](../../docs/core_catalog/bindings/db.lm2#L16136)

  **Call shape [`ffc_parse_float`](../../docs/core_catalog/bindings/db.lm2#L16136):**

  ```lm2
  db\redis\hiredis\ffc_parse_float(input_len input_s input_out)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ffc.h:262](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/ffc.h#L262)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_1f91e9b907ca0bc7).

- [`db\redis\ffc_parse_float_simple`](../../docs/core_catalog/bindings/db.lm2#L16108)

  A simplified API; the result will be 0.0 on error, not uninitialized. If outcome is null, it will not be written to

  **Call shape [`ffc_parse_float_simple`](../../docs/core_catalog/bindings/db.lm2#L16108):**

  ```lm2
  db\redis\hiredis\ffc_parse_float_simple(input_len input_s input_outcome)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ffc.h:257](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/ffc.h#L257) · [ffc.h:261](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/ffc.h#L261)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_51d67e7a15bf968f).

- [`db\redis\ffc_parse_i32`](../../docs/core_catalog/bindings/db.lm2#L16029)

  **Call shape [`ffc_parse_i32`](../../docs/core_catalog/bindings/db.lm2#L16029):**

  ```lm2
  db\redis\hiredis\ffc_parse_i32(input_len input_input input_base input_out)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ffc.h:268](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/ffc.h#L268)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_c414a583cbf0fbd3).

- [`db\redis\ffc_parse_i32_simple`](../../docs/core_catalog/bindings/db.lm2#L15966)

  **Call shape [`ffc_parse_i32_simple`](../../docs/core_catalog/bindings/db.lm2#L15966):**

  ```lm2
  db\redis\hiredis\ffc_parse_i32_simple(input_len input_input input_base input_outcome)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ffc.h:277](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/ffc.h#L277)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_486ca6eb613bbb8b).

- [`db\redis\ffc_parse_i64`](../../docs/core_catalog/bindings/db.lm2#L16045)

  **Call shape [`ffc_parse_i64`](../../docs/core_catalog/bindings/db.lm2#L16045):**

  ```lm2
  db\redis\hiredis\ffc_parse_i64(input_len input_input input_base input_out)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ffc.h:266](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/ffc.h#L266)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_44a0be4da138442c).

- [`db\redis\ffc_parse_i64_simple`](../../docs/core_catalog/bindings/db.lm2#L15983)

  A simplified API; the result will be 0 on error, not uninitialized. If outcome is null, it will not be written to

  **Call shape [`ffc_parse_i64_simple`](../../docs/core_catalog/bindings/db.lm2#L15983):**

  ```lm2
  db\redis\hiredis\ffc_parse_i64_simple(input_len input_input input_base input_outcome)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ffc.h:271](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/ffc.h#L271) · [ffc.h:275](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/ffc.h#L275)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_155d64650e0de4f0).

- [`db\redis\ffc_parse_json_number`](../../docs/core_catalog/bindings/db.lm2#L14584)

  **Call shape [`ffc_parse_json_number`](../../docs/core_catalog/bindings/db.lm2#L14584):**

  ```lm2
  db\redis\hiredis\ffc_parse_json_number(input_start input_end input_out)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ffc.h:304](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/ffc.h#L304)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_2ad69eaf16e0f6e6).

- [`db\redis\ffc_parse_options_default`](../../docs/core_catalog/bindings/db.lm2#L16146)

  section: parse

  **Call shape [`ffc_parse_options_default`](../../docs/core_catalog/bindings/db.lm2#L16146):**

  ```lm2
  db\redis\hiredis\ffc_parse_options_default()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [ffc.h:1224](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/ffc.h#L1224) · [ffc.h:185](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/ffc.h#L185)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_47c6178c8c2bca40).

- [`db\redis\ffc_parse_u32`](../../docs/core_catalog/bindings/db.lm2#L16061)

  **Call shape [`ffc_parse_u32`](../../docs/core_catalog/bindings/db.lm2#L16061):**

  ```lm2
  db\redis\hiredis\ffc_parse_u32(input_len input_input input_base input_out)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ffc.h:269](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/ffc.h#L269)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_d416b928c9cdea1d).

- [`db\redis\ffc_parse_u32_simple`](../../docs/core_catalog/bindings/db.lm2#L15998)

  **Call shape [`ffc_parse_u32_simple`](../../docs/core_catalog/bindings/db.lm2#L15998):**

  ```lm2
  db\redis\hiredis\ffc_parse_u32_simple(input_len input_input input_base input_outcome)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ffc.h:278](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/ffc.h#L278)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_184dd47bcb413711).

- [`db\redis\ffc_parse_u64`](../../docs/core_catalog/bindings/db.lm2#L16077)

  **Call shape [`ffc_parse_u64`](../../docs/core_catalog/bindings/db.lm2#L16077):**

  ```lm2
  db\redis\hiredis\ffc_parse_u64(input_len input_input input_base input_out)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ffc.h:267](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/ffc.h#L267)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_014edf9043f2ce65).

- [`db\redis\ffc_parse_u64_simple`](../../docs/core_catalog/bindings/db.lm2#L16013)

  **Call shape [`ffc_parse_u64_simple`](../../docs/core_catalog/bindings/db.lm2#L16013):**

  ```lm2
  db\redis\hiredis\ffc_parse_u64_simple(input_len input_input input_base input_outcome)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ffc.h:276](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/ffc.h#L276)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_88b5858c0731f8fc).

### Incremental RESP parsing

| Arguments | Meaning and use |
| --- | --- |
| `r` | The selected API object: synchronous/asynchronous client, RESP reader, APR Redis client/server or iterator. It retains state between calls. |
| `buf`, `len`, `reply`, `fn` | An input-byte chunk with its length; reply receives the assembled response. fn supplies reply-object factories, while bufcap bounds a provided buffer. |

- [`db\redis\redisReaderCreate`](../../docs/core_catalog/bindings/db.lm2#L16186)

  **Call shape [`redisReaderCreate`](../../docs/core_catalog/bindings/db.lm2#L16186):**

  ```lm2
  db\redis\hiredis\redisReaderCreate()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [hiredis.h:134](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L134)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_24f2ad1183e3ec27).

- [`db\redis\redisReaderCreateWithFunctions`](../../docs/core_catalog/bindings/db.lm2#L16749)

  Public API for the protocol parser.

  **Call shape [`redisReaderCreateWithFunctions`](../../docs/core_catalog/bindings/db.lm2#L16749):**

  ```lm2
  db\redis\hiredis\redisReaderCreateWithFunctions(input_fn)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [read.h:120](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/read.h#L120) · [read.h:121](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/read.h#L121)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_b43120338b695dd9).

- [`db\redis\redisReaderFeed`](../../docs/core_catalog/bindings/db.lm2#L15757)

  **Call shape [`redisReaderFeed`](../../docs/core_catalog/bindings/db.lm2#L15757):**

  ```lm2
  db\redis\hiredis\redisReaderFeed(input_r input_buf input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [read.h:123](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/read.h#L123)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_c5165d3c00919540).

- [`db\redis\redisReaderFree`](../../docs/core_catalog/bindings/db.lm2#L16738)

  **Call shape [`redisReaderFree`](../../docs/core_catalog/bindings/db.lm2#L16738):**

  ```lm2
  db\redis\hiredis\redisReaderFree(input_r)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [read.h:122](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/read.h#L122)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_4d82c0eef00b0154).

- [`db\redis\redisReaderGetReply`](../../docs/core_catalog/bindings/db.lm2#L15769)

  **Call shape [`redisReaderGetReply`](../../docs/core_catalog/bindings/db.lm2#L15769):**

  ```lm2
  db\redis\hiredis\redisReaderGetReply(input_r input_reply)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [read.h:124](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/read.h#L124)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_79e1f0601dcfe170).

### Replies and input-byte transfer

| Arguments | Meaning and use |
| --- | --- |
| `c`, `ac` | The selected API object: synchronous/asynchronous client, RESP reader, APR Redis client/server or iterator. It retains state between calls. |
| `privdata`, `data`, `userdata`, `arg`, `watcher`, `el` | A callback, its user data and the event loop. The asynchronous client invokes the handler after an event or reply. |
| `reply`, `buf`, `bufcap` | An input-byte chunk with its length; reply receives the assembled response. fn supplies reply-object factories, while bufcap bounds a provided buffer. |

- [`db\redis\freeReplyObject`](../../docs/core_catalog/bindings/db.lm2#L16471)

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

  **Call shape [`freeReplyObject`](../../docs/core_catalog/bindings/db.lm2#L16471):**

  ```lm2
  db\redis\hiredis\freeReplyObject(input_reply)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [hiredis.c:90](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.c#L90) · [hiredis.h:136](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L136)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_622ed1acc07f52ac).

- [`db\redis\redisAeAddRead`](../../docs/core_catalog/bindings/db.lm2#L16244)

  **Call shape [`redisAeAddRead`](../../docs/core_catalog/bindings/db.lm2#L16244):**

  ```lm2
  db\redis\hiredis\redisAeAddRead(input_privdata)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ae.h:59](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/ae.h#L59)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_7662d148aeb4ac9f).

- [`db\redis\redisAeDelRead`](../../docs/core_catalog/bindings/db.lm2#L16259)

  **Call shape [`redisAeDelRead`](../../docs/core_catalog/bindings/db.lm2#L16259):**

  ```lm2
  db\redis\hiredis\redisAeDelRead(input_privdata)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ae.h:68](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/ae.h#L68)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_ab61925b09a6219d).

- [`db\redis\redisAeReadEvent`](../../docs/core_catalog/bindings/db.lm2#L15152)

  **Call shape [`redisAeReadEvent`](../../docs/core_catalog/bindings/db.lm2#L15152):**

  ```lm2
  db\redis\hiredis\redisAeReadEvent(input_el input_fd input_privdata input_mask)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ae.h:45](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/ae.h#L45)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_7475fa512fa446ec).

- [`db\redis\redisAsyncHandleRead`](../../docs/core_catalog/bindings/db.lm2#L16626)

  Handle read/write events

  **Call shape [`redisAsyncHandleRead`](../../docs/core_catalog/bindings/db.lm2#L16626):**

  ```lm2
  db\redis\hiredis\redisAsyncHandleRead(input_ac)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [async.c:721](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.c#L721) · [async.h:134](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L134)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_3ec6cf1138b5bda5).

- [`db\redis\redisAsyncRead`](../../docs/core_catalog/bindings/db.lm2#L16641)

  **Call shape [`redisAsyncRead`](../../docs/core_catalog/bindings/db.lm2#L16641):**

  ```lm2
  db\redis\hiredis\redisAsyncRead(input_ac)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [async.h:138](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L138)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_e069a9fa84543ce1).

- [`db\redis\redisBufferRead`](../../docs/core_catalog/bindings/db.lm2#L16676)

  Use this function to handle a read event on the descriptor. It will try and read some bytes from the socket and feed them to the reply parser.

  **Call shape [`redisBufferRead`](../../docs/core_catalog/bindings/db.lm2#L16676):**

  ```lm2
  db\redis\hiredis\redisBufferRead(input_c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [hiredis.c:978](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.c#L978) · [hiredis.h:330](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L330)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_0105c75108213bcd).

- [`db\redis\redisGetReply`](../../docs/core_catalog/bindings/db.lm2#L15717)

  In a blocking context, this function first checks if there are unconsumed replies to return and returns one if so. Otherwise, it flushes the output buffer to the socket and reads until it has a reply. In a non-blocking context, it will return unconsumed replies until there are no more.

  **Call shape [`redisGetReply`](../../docs/core_catalog/bindings/db.lm2#L15717):**

  ```lm2
  db\redis\hiredis\redisGetReply(input_c input_reply)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [hiredis.h:333](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L333) · [hiredis.h:337](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L337)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_f7ac7d2f306ce3e6).

- [`db\redis\redisGetReplyFromReader`](../../docs/core_catalog/bindings/db.lm2#L15724)

  Get a reply from our reader or set an error in the context.

  **Call shape [`redisGetReplyFromReader`](../../docs/core_catalog/bindings/db.lm2#L15724):**

  ```lm2
  db\redis\hiredis\redisGetReplyFromReader(input_c input_reply)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [hiredis.c:1051](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.c#L1051) · [hiredis.h:338](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L338)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_fa0c23fefdb1d5e7).

- [`db\redis\redisIvykisAddRead`](../../docs/core_catalog/bindings/db.lm2#L16269)

  **Call shape [`redisIvykisAddRead`](../../docs/core_catalog/bindings/db.lm2#L16269):**

  ```lm2
  db\redis\hiredis\redisIvykisAddRead(input_privdata)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivykis.h:22](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/ivykis.h#L22)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_6d2b8c8fc8f22c10).

- [`db\redis\redisIvykisDelRead`](../../docs/core_catalog/bindings/db.lm2#L16284)

  **Call shape [`redisIvykisDelRead`](../../docs/core_catalog/bindings/db.lm2#L16284):**

  ```lm2
  db\redis\hiredis\redisIvykisDelRead(input_privdata)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivykis.h:27](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/ivykis.h#L27)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_f15ba7c54ba3f3dd).

- [`db\redis\redisIvykisReadEvent`](../../docs/core_catalog/bindings/db.lm2#L16203)

  **Call shape [`redisIvykisReadEvent`](../../docs/core_catalog/bindings/db.lm2#L16203):**

  ```lm2
  db\redis\hiredis\redisIvykisReadEvent(input_arg)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivykis.h:12](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/ivykis.h#L12)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_dc3a8b21b9b1293c).

- [`db\redis\redisLibevAddRead`](../../docs/core_catalog/bindings/db.lm2#L16294)

  **Call shape [`redisLibevAddRead`](../../docs/core_catalog/bindings/db.lm2#L16294):**

  ```lm2
  db\redis\hiredis\redisLibevAddRead(input_privdata)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [libev.h:67](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libev.h#L67)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_02a4049c28ffb981).

- [`db\redis\redisLibevDelRead`](../../docs/core_catalog/bindings/db.lm2#L16309)

  **Call shape [`redisLibevDelRead`](../../docs/core_catalog/bindings/db.lm2#L16309):**

  ```lm2
  db\redis\hiredis\redisLibevDelRead(input_privdata)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [libev.h:78](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libev.h#L78)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_fc3a4bc04700f739).

- [`db\redis\redisLibevReadEvent`](../../docs/core_catalog/bindings/db.lm2#L14469)

  **Call shape [`redisLibevReadEvent`](../../docs/core_catalog/bindings/db.lm2#L14469):**

  ```lm2
  db\redis\hiredis\redisLibevReadEvent(input_watcher input_revents)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [libev.h:47](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libev.h#L47)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_8556d3d5c1bc4691).

- [`db\redis\redisLibeventAddRead`](../../docs/core_catalog/bindings/db.lm2#L16324)

  **Call shape [`redisLibeventAddRead`](../../docs/core_catalog/bindings/db.lm2#L16324):**

  ```lm2
  db\redis\hiredis\redisLibeventAddRead(input_privdata)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [libevent.h:106](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libevent.h#L106)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_5c09ff19cea7bfc0).

- [`db\redis\redisLibeventDelRead`](../../docs/core_catalog/bindings/db.lm2#L16339)

  **Call shape [`redisLibeventDelRead`](../../docs/core_catalog/bindings/db.lm2#L16339):**

  ```lm2
  db\redis\hiredis\redisLibeventDelRead(input_privdata)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [libevent.h:110](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libevent.h#L110)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_bfd091d35727bf0c).

- [`db\redis\redisLibhvAddRead`](../../docs/core_catalog/bindings/db.lm2#L16349)

  **Call shape [`redisLibhvAddRead`](../../docs/core_catalog/bindings/db.lm2#L16349):**

  ```lm2
  db\redis\hiredis\redisLibhvAddRead(input_privdata)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [libhv.h:25](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libhv.h#L25)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_0fa11ede812434e4).

- [`db\redis\redisLibhvDelRead`](../../docs/core_catalog/bindings/db.lm2#L16364)

  **Call shape [`redisLibhvDelRead`](../../docs/core_catalog/bindings/db.lm2#L16364):**

  ```lm2
  db\redis\hiredis\redisLibhvDelRead(input_privdata)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [libhv.h:30](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libhv.h#L30)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_7422f34038b6941d).

- [`db\redis\redisLibsdeventAddRead`](../../docs/core_catalog/bindings/db.lm2#L16479)

  **Call shape [`redisLibsdeventAddRead`](../../docs/core_catalog/bindings/db.lm2#L16479):**

  ```lm2
  db\redis\hiredis\redisLibsdeventAddRead(input_userdata)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [libsdevent.h:66](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libsdevent.h#L66)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_39983d8dd78b434c).

- [`db\redis\redisLibsdeventDelRead`](../../docs/core_catalog/bindings/db.lm2#L16494)

  **Call shape [`redisLibsdeventDelRead`](../../docs/core_catalog/bindings/db.lm2#L16494):**

  ```lm2
  db\redis\hiredis\redisLibsdeventDelRead(input_userdata)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [libsdevent.h:82](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libsdevent.h#L82)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_fc13878078c43c12).

- [`db\redis\redisLibuvAddRead`](../../docs/core_catalog/bindings/db.lm2#L16374)

  **Call shape [`redisLibuvAddRead`](../../docs/core_catalog/bindings/db.lm2#L16374):**

  ```lm2
  db\redis\hiredis\redisLibuvAddRead(input_privdata)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [libuv.h:30](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libuv.h#L30)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_11147d9c163b7a08).

- [`db\redis\redisLibuvDelRead`](../../docs/core_catalog/bindings/db.lm2#L16389)

  **Call shape [`redisLibuvDelRead`](../../docs/core_catalog/bindings/db.lm2#L16389):**

  ```lm2
  db\redis\hiredis\redisLibuvDelRead(input_privdata)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [libuv.h:43](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libuv.h#L43)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_19d5e8b55e0611ec).

- [`db\redis\redisMacOSAddRead`](../../docs/core_catalog/bindings/db.lm2#L16399)

  **Call shape [`redisMacOSAddRead`](../../docs/core_catalog/bindings/db.lm2#L16399):**

  ```lm2
  db\redis\hiredis\redisMacOSAddRead(input_privdata)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [macosx.h:63](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/macosx.h#L63)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_93e33681b3af9750).

- [`db\redis\redisMacOSDelRead`](../../docs/core_catalog/bindings/db.lm2#L16414)

  **Call shape [`redisMacOSDelRead`](../../docs/core_catalog/bindings/db.lm2#L16414):**

  ```lm2
  db\redis\hiredis\redisMacOSDelRead(input_privdata)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [macosx.h:68](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/macosx.h#L68)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_c0622d992e302e6d).

- [`db\redis\redisModuleAddRead`](../../docs/core_catalog/bindings/db.lm2#L16424)

  **Call shape [`redisModuleAddRead`](../../docs/core_catalog/bindings/db.lm2#L16424):**

  ```lm2
  db\redis\hiredis\redisModuleAddRead(input_privdata)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [redismoduleapi.h:36](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/redismoduleapi.h#L36)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_1ad03d3962b1d439).

- [`db\redis\redisModuleDelRead`](../../docs/core_catalog/bindings/db.lm2#L16439)

  **Call shape [`redisModuleDelRead`](../../docs/core_catalog/bindings/db.lm2#L16439):**

  ```lm2
  db\redis\hiredis\redisModuleDelRead(input_privdata)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [redismoduleapi.h:44](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/redismoduleapi.h#L44)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_058c456774b376fc).

- [`db\redis\redisModuleReadEvent`](../../docs/core_catalog/bindings/db.lm2#L15007)

  **Call shape [`redisModuleReadEvent`](../../docs/core_catalog/bindings/db.lm2#L15007):**

  ```lm2
  db\redis\hiredis\redisModuleReadEvent(input_fd input_privdata input_mask)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [redismoduleapi.h:20](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/redismoduleapi.h#L20)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_6a2392adc836261a).

- [`db\redis\redisNetRead`](../../docs/core_catalog/bindings/db.lm2#L15678)

  **Call shape [`redisNetRead`](../../docs/core_catalog/bindings/db.lm2#L15678):**

  ```lm2
  db\redis\hiredis\redisNetRead(input_c input_buf input_bufcap)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [net.h:41](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/net.h#L41)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_596f8725306fd670).

- [`db\redis\redisPollAddRead`](../../docs/core_catalog/bindings/db.lm2#L16216)

  **Call shape [`redisPollAddRead`](../../docs/core_catalog/bindings/db.lm2#L16216):**

  ```lm2
  db\redis\hiredis\redisPollAddRead(input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [poll.h:129](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/poll.h#L129)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_43dd209abb78b890).

- [`db\redis\redisPollDelRead`](../../docs/core_catalog/bindings/db.lm2#L16231)

  **Call shape [`redisPollDelRead`](../../docs/core_catalog/bindings/db.lm2#L16231):**

  ```lm2
  db\redis\hiredis\redisPollDelRead(input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [poll.h:134](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/poll.h#L134)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_9a7aa526e2cc8594).

- [`db\redis\redis_source_add_read`](../../docs/core_catalog/bindings/db.lm2#L14022)

  **Call shape [`redis_source_add_read`](../../docs/core_catalog/bindings/db.lm2#L14022):**

  ```lm2
  db\redis\hiredis\redis_source_add_read(input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [glib.h:17](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/glib.h#L17)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_e21ced71d3f77542).

- [`db\redis\redis_source_del_read`](../../docs/core_catalog/bindings/db.lm2#L14037)

  **Call shape [`redis_source_del_read`](../../docs/core_catalog/bindings/db.lm2#L14037):**

  ```lm2
  db\redis\hiredis\redis_source_del_read(input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [glib.h:26](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/glib.h#L26)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_41b5d1a93d1a3243).

<a id="purpose-async"></a>
## Asynchronous events and callbacks

An event-loop adapter registers reads, writes and timers for an asynchronous context. The loop invokes handlers; context cleanup must account for those registrations.

| Arguments | Meaning and use |
| --- | --- |
| `ac`, `c` | The selected API object: synchronous/asynchronous client, RESP reader, APR Redis client/server or iterator. It retains state between calls. |
| `timeout`, `tv`, `events`, `revents` | Connection/wait settings. tv/timeout uses the time representation defined by the API, interval_ms uses milliseconds and usec uses microseconds; event masks select reads/writes. |
| `privdata`, `data`, `userdata`, `fn`, `arg`, `watcher`, `el`, `base` | A callback, its user data and the event loop. The asynchronous client invokes the handler after an event or reply. |

- [`db\redis\on_handle_close`](../../docs/core_catalog/bindings/db.lm2#L16768)

  **Call shape [`on_handle_close`](../../docs/core_catalog/bindings/db.lm2#L16768):**

  ```lm2
  db\redis\hiredis\on_handle_close(input_handle)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [libuv.h:91](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libuv.h#L91)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_7fd1700a46455e14).

- [`db\redis\redisAeWriteEvent`](../../docs/core_catalog/bindings/db.lm2#L15160)

  **Call shape [`redisAeWriteEvent`](../../docs/core_catalog/bindings/db.lm2#L15160):**

  ```lm2
  db\redis\hiredis\redisAeWriteEvent(input_el input_fd input_privdata input_mask)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ae.h:52](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/ae.h#L52)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_5638c67dfc8c135e).

- [`db\redis\redisAsyncFree`](../../docs/core_catalog/bindings/db.lm2#L16620)

  Free the async context. When this function is called from a callback, control needs to be returned to redisProcessCallbacks() before actual free'ing. To do so, a flag is set on the context which is picked up by redisProcessCallbacks(). Otherwise, the context is immediately free'd.

  **Call shape [`redisAsyncFree`](../../docs/core_catalog/bindings/db.lm2#L16620):**

  ```lm2
  db\redis\hiredis\redisAsyncFree(input_ac)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [async.c:411](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.c#L411) · [async.h:132](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L132)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_90ab66d82a8938c0).

- [`db\redis\redisAsyncHandleWrite`](../../docs/core_catalog/bindings/db.lm2#L16636)

  **Call shape [`redisAsyncHandleWrite`](../../docs/core_catalog/bindings/db.lm2#L16636):**

  ```lm2
  db\redis\hiredis\redisAsyncHandleWrite(input_ac)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [async.h:136](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L136)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_d0b3b4254736f724).

- [`db\redis\redisAsyncSetPushCallback`](../../docs/core_catalog/bindings/db.lm2#L15355)

  **Call shape [`redisAsyncSetPushCallback`](../../docs/core_catalog/bindings/db.lm2#L15355):**

  ```lm2
  db\redis\hiredis\redisAsyncSetPushCallback(input_ac input_fn)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [async.h:129](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L129)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_a64d0373cb5c13d2).

- [`db\redis\redisAsyncWrite`](../../docs/core_catalog/bindings/db.lm2#L16646)

  **Call shape [`redisAsyncWrite`](../../docs/core_catalog/bindings/db.lm2#L16646):**

  ```lm2
  db\redis\hiredis\redisAsyncWrite(input_ac)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [async.h:139](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L139)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_a69c5aa3d3c638dc).

- [`db\redis\redisIvykisWriteEvent`](../../docs/core_catalog/bindings/db.lm2#L16208)

  **Call shape [`redisIvykisWriteEvent`](../../docs/core_catalog/bindings/db.lm2#L16208):**

  ```lm2
  db\redis\hiredis\redisIvykisWriteEvent(input_arg)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivykis.h:17](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/ivykis.h#L17)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_930d0977ca12c002).

- [`db\redis\redisLibevWriteEvent`](../../docs/core_catalog/bindings/db.lm2#L14475)

  **Call shape [`redisLibevWriteEvent`](../../docs/core_catalog/bindings/db.lm2#L14475):**

  ```lm2
  db\redis\hiredis\redisLibevWriteEvent(input_watcher input_revents)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [libev.h:57](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libev.h#L57)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_cd6cf4616ddb9db4).

- [`db\redis\redisLibeventAddWrite`](../../docs/core_catalog/bindings/db.lm2#L16329)

  **Call shape [`redisLibeventAddWrite`](../../docs/core_catalog/bindings/db.lm2#L16329):**

  ```lm2
  db\redis\hiredis\redisLibeventAddWrite(input_privdata)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [libevent.h:114](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libevent.h#L114)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_af62d21f7f06c418).

- [`db\redis\redisLibeventAttach`](../../docs/core_catalog/bindings/db.lm2#L15281)

  **Call shape [`redisLibeventAttach`](../../docs/core_catalog/bindings/db.lm2#L15281):**

  ```lm2
  db\redis\hiredis\redisLibeventAttach(input_ac input_base)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [libevent.h:146](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libevent.h#L146)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_c6e4e6e5477893e9).

- [`db\redis\redisLibeventCleanup`](../../docs/core_catalog/bindings/db.lm2#L16334)

  **Call shape [`redisLibeventCleanup`](../../docs/core_catalog/bindings/db.lm2#L16334):**

  ```lm2
  db\redis\hiredis\redisLibeventCleanup(input_privdata)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [libevent.h:122](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libevent.h#L122)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_c42ca7051f0207bf).

- [`db\redis\redisLibeventDelWrite`](../../docs/core_catalog/bindings/db.lm2#L16344)

  **Call shape [`redisLibeventDelWrite`](../../docs/core_catalog/bindings/db.lm2#L16344):**

  ```lm2
  db\redis\hiredis\redisLibeventDelWrite(input_privdata)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [libevent.h:118](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libevent.h#L118)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_acc6f5d049aaac6a).

- [`db\redis\redisLibeventDestroy`](../../docs/core_catalog/bindings/db.lm2#L16720)

  **Call shape [`redisLibeventDestroy`](../../docs/core_catalog/bindings/db.lm2#L16720):**

  ```lm2
  db\redis\hiredis\redisLibeventDestroy(input_e)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [libevent.h:49](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libevent.h#L49)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_7ee98ea449cf96e8).

- [`db\redis\redisLibeventHandler`](../../docs/core_catalog/bindings/db.lm2#L14441)

  **Call shape [`redisLibeventHandler`](../../docs/core_catalog/bindings/db.lm2#L14441):**

  ```lm2
  db\redis\hiredis\redisLibeventHandler(input_fd input_event input_arg)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [libevent.h:53](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libevent.h#L53)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_6831c51d87ce20ec).

- [`db\redis\redisLibeventUpdate`](../../docs/core_catalog/bindings/db.lm2#L15082)

  **Call shape [`redisLibeventUpdate`](../../docs/core_catalog/bindings/db.lm2#L15082):**

  ```lm2
  db\redis\hiredis\redisLibeventUpdate(input_privdata input_flag input_isRemove)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [libevent.h:82](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libevent.h#L82)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_f5c3504e33072eee).

- [`db\redis\redisLibhvHandleEvents`](../../docs/core_catalog/bindings/db.lm2#L16556)

  **Call shape [`redisLibhvHandleEvents`](../../docs/core_catalog/bindings/db.lm2#L16556):**

  ```lm2
  db\redis\hiredis\redisLibhvHandleEvents(input_io)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [libhv.h:13](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libhv.h#L13)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_a68bcc66ed08af3e).

- [`db\redis\redisLibsdeventAddWrite`](../../docs/core_catalog/bindings/db.lm2#L16484)

  **Call shape [`redisLibsdeventAddWrite`](../../docs/core_catalog/bindings/db.lm2#L16484):**

  ```lm2
  db\redis\hiredis\redisLibsdeventAddWrite(input_userdata)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [libsdevent.h:94](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libsdevent.h#L94)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_757142c2eface892).

- [`db\redis\redisLibsdeventAttach`](../../docs/core_catalog/bindings/db.lm2#L15293)

  **Call shape [`redisLibsdeventAttach`](../../docs/core_catalog/bindings/db.lm2#L15293):**

  ```lm2
  db\redis\hiredis\redisLibsdeventAttach(input_ac input_event)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [libsdevent.h:147](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libsdevent.h#L147)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_0213ccb5fa33199a).

- [`db\redis\redisLibsdeventCleanup`](../../docs/core_catalog/bindings/db.lm2#L16489)

  **Call shape [`redisLibsdeventCleanup`](../../docs/core_catalog/bindings/db.lm2#L16489):**

  ```lm2
  db\redis\hiredis\redisLibsdeventCleanup(input_userdata)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [libsdevent.h:122](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libsdevent.h#L122)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_a7ce0a505eccb1aa).

- [`db\redis\redisLibsdeventDelWrite`](../../docs/core_catalog/bindings/db.lm2#L16499)

  **Call shape [`redisLibsdeventDelWrite`](../../docs/core_catalog/bindings/db.lm2#L16499):**

  ```lm2
  db\redis\hiredis\redisLibsdeventDelWrite(input_userdata)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [libsdevent.h:110](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libsdevent.h#L110)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_bf028fa7dbefae66).

- [`db\redis\redisLibsdeventDestroy`](../../docs/core_catalog/bindings/db.lm2#L16729)

  **Call shape [`redisLibsdeventDestroy`](../../docs/core_catalog/bindings/db.lm2#L16729):**

  ```lm2
  db\redis\hiredis\redisLibsdeventDestroy(input_e)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [libsdevent.h:20](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libsdevent.h#L20)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_3eee01950962774b).

- [`db\redis\redisLibsdeventHandler`](../../docs/core_catalog/bindings/db.lm2#L15813)

  **Call shape [`redisLibsdeventHandler`](../../docs/core_catalog/bindings/db.lm2#L15813):**

  ```lm2
  db\redis\hiredis\redisLibsdeventHandler(input_s input_fd input_event input_userdata)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [libsdevent.h:39](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libsdevent.h#L39)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_47223b057b754518).

- [`db\redis\redisLibuvPoll`](../../docs/core_catalog/bindings/db.lm2#L15874)

  **Call shape [`redisLibuvPoll`](../../docs/core_catalog/bindings/db.lm2#L15874):**

  ```lm2
  db\redis\hiredis\redisLibuvPoll(input_handle input_status input_events)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [libuv.h:17](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libuv.h#L17)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_afd9b90c2c11f934).

- [`db\redis\redisMacOSAsyncCallback`](../../docs/core_catalog/bindings/db.lm2#L14458)

  **Call shape [`redisMacOSAsyncCallback`](../../docs/core_catalog/bindings/db.lm2#L14458):**

  ```lm2
  db\redis\hiredis\redisMacOSAsyncCallback(input_s input_callbackType input_address input_data input_info)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [macosx.h:88](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/macosx.h#L88)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_ba029d60e4b996f1).

- [`db\redis\redisModuleWriteEvent`](../../docs/core_catalog/bindings/db.lm2#L15014)

  **Call shape [`redisModuleWriteEvent`](../../docs/core_catalog/bindings/db.lm2#L15014):**

  ```lm2
  db\redis\hiredis\redisModuleWriteEvent(input_fd input_privdata input_mask)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [redismoduleapi.h:28](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/redismoduleapi.h#L28)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_1bceb9a0ad00e5ed).

- [`db\redis\redisPollAddWrite`](../../docs/core_catalog/bindings/db.lm2#L16221)

  **Call shape [`redisPollAddWrite`](../../docs/core_catalog/bindings/db.lm2#L16221):**

  ```lm2
  db\redis\hiredis\redisPollAddWrite(input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [poll.h:139](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/poll.h#L139)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_b8ee4f1a9f53c0f8).

- [`db\redis\redisPollAttach`](../../docs/core_catalog/bindings/db.lm2#L16591)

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

  **Call shape [`redisPollAttach`](../../docs/core_catalog/bindings/db.lm2#L16591):**

  ```lm2
  db\redis\hiredis\redisPollAttach(input_ac)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [poll.h:166](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/poll.h#L166) · [example-poll.c:52](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/hiredis/examples/example-poll.c#L52)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_da040babca26d447).

- [`db\redis\redisPollCleanup`](../../docs/core_catalog/bindings/db.lm2#L16226)

  **Call shape [`redisPollCleanup`](../../docs/core_catalog/bindings/db.lm2#L16226):**

  ```lm2
  db\redis\hiredis\redisPollCleanup(input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [poll.h:149](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/poll.h#L149)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_e473b63e32f63b44).

- [`db\redis\redisPollDelWrite`](../../docs/core_catalog/bindings/db.lm2#L16236)

  **Call shape [`redisPollDelWrite`](../../docs/core_catalog/bindings/db.lm2#L16236):**

  ```lm2
  db\redis\hiredis\redisPollDelWrite(input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [poll.h:144](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/poll.h#L144)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_b4470f35adac0394).

- [`db\redis\redisPollGetNow`](../../docs/core_catalog/bindings/db.lm2#L16163)

  **Call shape [`redisPollGetNow`](../../docs/core_catalog/bindings/db.lm2#L16163):**

  ```lm2
  db\redis\hiredis\redisPollGetNow()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [poll.h:34](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/poll.h#L34)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_747b5fe698787578).

- [`db\redis\redisPollScheduleTimer`](../../docs/core_catalog/bindings/db.lm2#L15025)

  **Call shape [`redisPollScheduleTimer`](../../docs/core_catalog/bindings/db.lm2#L15025):**

  ```lm2
  db\redis\hiredis\redisPollScheduleTimer(input_data input_tv)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [poll.h:159](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/poll.h#L159)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_2bfe5df84cc577d6).

- [`db\redis\redisPollTick`](../../docs/core_catalog/bindings/db.lm2#L15319)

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

  **Call shape [`redisPollTick`](../../docs/core_catalog/bindings/db.lm2#L15319):**

  ```lm2
  db\redis\hiredis\redisPollTick(input_ac input_timeout)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [poll.h:49](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/poll.h#L49) · [poll.h:52](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/poll.h#L52)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_84c7c7d74a5b2376).

- [`db\redis\redisPollTimevalToDouble`](../../docs/core_catalog/bindings/db.lm2#L14191)

  **Call shape [`redisPollTimevalToDouble`](../../docs/core_catalog/bindings/db.lm2#L14191):**

  ```lm2
  db\redis\hiredis\redisPollTimevalToDouble(input_tv)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [poll.h:28](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/poll.h#L28)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_8e22746b40b4a3f1).

- [`db\redis\redisSetPushCallback`](../../docs/core_catalog/bindings/db.lm2#L15651)

  Set a user provided RESP3 PUSH handler and return any old one set.

  **Call shape [`redisSetPushCallback`](../../docs/core_catalog/bindings/db.lm2#L15651):**

  ```lm2
  db\redis\hiredis\redisSetPushCallback(input_c input_fn)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [hiredis.c:971](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.c#L971) · [hiredis.h:323](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L323)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_689f3fd55904c3b9).

- [`db\redis\win32_poll`](../../docs/core_catalog/bindings/db.lm2#L14772)

  **Call shape [`win32_poll`](../../docs/core_catalog/bindings/db.lm2#L14772):**

  ```lm2
  db\redis\hiredis\win32_poll(input_fds input_nfds input_timeout)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sockcompat.h:73](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sockcompat.h#L73)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_0ef10083ac492e03).

<a id="purpose-strings"></a>
## Strings and buffers

SDS strings track length and capacity separately from content. They can grow or shrink; allocation and release must use the selected hiredis allocators.

### Strings with length and capacity

| Arguments | Meaning and use |
| --- | --- |
| `s`, `t`, `len`, `init`, `ptr`, `newlen`, `size`, `s1` | A mutable SDS string, appended data and byte lengths. Retain the returned pointer: changing capacity can relocate the buffer. |
| `argc`, `argv`, `sep`, `seplen`, `count`, `tokens`, `start`, `end` | Join arguments and a separator with its length; split returns tokens/count. start/end select a range, and from/to specify a character replacement map. |
| `fmt`, `varargs`, `ap`, `value` | A format and values for appending formatted text, or a number to convert to SDS. |

- [`db\redis\sdsAllocPtr`](../../docs/core_catalog/bindings/db.lm2#L14243)

  Return the pointer of the actual SDS allocation (normally SDS strings are referenced by the start of the string buffer).

  **Call shape [`sdsAllocPtr`](../../docs/core_catalog/bindings/db.lm2#L14243):**

  ```lm2
  db\redis\hiredis\sdsAllocPtr(input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sds.c:288](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L288) · [sds.h:270](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L270)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_5ea7d1363dddcc81).

- [`db\redis\sdsAllocSize`](../../docs/core_catalog/bindings/db.lm2#L14254)

  Return the total size of the allocation of the specifed sds string, including: 1) The sds header before the pointer. 2) The string. 3) The free buffer at the end if any. 4) The implicit null term.

  **Call shape [`sdsAllocSize`](../../docs/core_catalog/bindings/db.lm2#L14254):**

  ```lm2
  db\redis\hiredis\sdsAllocSize(input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sds.c:276](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L276) · [sds.h:269](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L269)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_c372b436a49df255).

- [`db\redis\sdsIncrLen`](../../docs/core_catalog/bindings/db.lm2#L14930)

  Increment the sds length and decrements the left free space at the end of the string according to 'incr'. Also set the null term in the new end of the string.

  **Call shape [`sdsIncrLen`](../../docs/core_catalog/bindings/db.lm2#L14930):**

  ```lm2
  db\redis\hiredis\sdsIncrLen(input_s input_incr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sds.c:294](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L294) · [sds.h:267](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L267)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_d65909a53c2109f9).

- [`db\redis\sdsMakeRoomFor`](../../docs/core_catalog/bindings/db.lm2#L14943)

  Low level functions exposed to the user API

  **Call shape [`sdsMakeRoomFor`](../../docs/core_catalog/bindings/db.lm2#L14943):**

  ```lm2
  db\redis\hiredis\sdsMakeRoomFor(input_s input_addlen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sds.c:191](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L191) · [sds.h:265](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L265)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_625857ea8da979dd).

- [`db\redis\sdsRemoveFreeSpace`](../../docs/core_catalog/bindings/db.lm2#L14232)

  Reallocate the sds string so that it has no free space at the end. The contained string remains not altered, but next concatenation operations will require a reallocation.

  **Call shape [`sdsRemoveFreeSpace`](../../docs/core_catalog/bindings/db.lm2#L14232):**

  ```lm2
  db\redis\hiredis\sdsRemoveFreeSpace(input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sds.c:244](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L244) · [sds.h:268](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L268)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_0e8553d2517efa63).

- [`db\redis\sdsTest`](../../docs/core_catalog/bindings/db.lm2#L14994)

  **Call shape [`sdsTest`](../../docs/core_catalog/bindings/db.lm2#L14994):**

  ```lm2
  db\redis\hiredis\sdsTest(input_argc input_argv)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sds.h:281](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L281)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_3140008981a5ca51).

- [`db\redis\sds_free`](../../docs/core_catalog/bindings/db.lm2#L16462)

  **Call shape [`sds_free`](../../docs/core_catalog/bindings/db.lm2#L16462):**

  ```lm2
  db\redis\hiredis\sds_free(input_ptr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sds.h:278](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L278)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_cff81671f128a4bf).

- [`db\redis\sds_malloc`](../../docs/core_catalog/bindings/db.lm2#L16811)

  Export the allocator used by SDS to the program using SDS. Sometimes the program SDS is linked to, may use a different set of allocators, but may want to allocate or free things that SDS will respectively free or allocate.

  **Call shape [`sds_malloc`](../../docs/core_catalog/bindings/db.lm2#L16811):**

  ```lm2
  db\redis\hiredis\sds_malloc(input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sds.c:1109](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L1109) · [sds.h:272](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L272)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_1195bd3f70855df0).

- [`db\redis\sds_realloc`](../../docs/core_catalog/bindings/db.lm2#L15100)

  **Call shape [`sds_realloc`](../../docs/core_catalog/bindings/db.lm2#L15100):**

  ```lm2
  db\redis\hiredis\sds_realloc(input_ptr input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sds.h:277](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L277)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_d5f2eea9b536de88).

- [`db\redis\sdsalloc`](../../docs/core_catalog/bindings/db.lm2#L14162)

  sdsalloc() = sdsavail() + sdslen()

  **Call shape [`sdsalloc`](../../docs/core_catalog/bindings/db.lm2#L14162):**

  ```lm2
  db\redis\hiredis\sdsalloc(input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sds.h:189](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L189) · [sds.h:190](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L190)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_a07f1f7b78e3037c).

- [`db\redis\sdsavail`](../../docs/core_catalog/bindings/db.lm2#L14167)

  **Call shape [`sdsavail`](../../docs/core_catalog/bindings/db.lm2#L14167):**

  ```lm2
  db\redis\hiredis\sdsavail(input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sds.h:114](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L114)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_6f092252bab7e64b).

- [`db\redis\sdscat`](../../docs/core_catalog/bindings/db.lm2#L14798)

  Append the specified null termianted C string to the sds string 's'.

  **Call shape [`sdscat`](../../docs/core_catalog/bindings/db.lm2#L14798):**

  ```lm2
  db\redis\hiredis\sdscat(input_s input_t)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sds.c:392](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L392) · [sds.h:235](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L235)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_c663a12f3c6c3465).

- [`db\redis\sdscatfmt`](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_ea1817eabf280a90)

  **Call form `sdscatfmt`:** variadic arguments require a finite typed specialization

  Source: [sds.h:248](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L248)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_ea1817eabf280a90).

- [`db\redis\sdscatlen`](../../docs/core_catalog/bindings/db.lm2#L14899)

  Append the specified binary-safe string pointed by 't' of 'len' bytes to the end of the specified sds string 's'.

  **Call shape [`sdscatlen`](../../docs/core_catalog/bindings/db.lm2#L14899):**

  ```lm2
  db\redis\hiredis\sdscatlen(input_s input_t input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sds.c:376](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L376) · [sds.h:234](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L234)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_770021b9490020c8).

- [`db\redis\sdscatprintf`](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_22804c7b2d8d47ab)

  **Call form `sdscatprintf`:** variadic arguments require a finite typed specialization

  Source: [sds.h:242](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L242)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_22804c7b2d8d47ab).

- [`db\redis\sdscatrepr`](../../docs/core_catalog/bindings/db.lm2#L14855)

  Append to the sds string "s" an escaped string representation where all the non-printable characters (tested with isprint()) are turned into escapes in the form "\n\r\a...." or "\x<hex-number>".

  **Call shape [`sdscatrepr`](../../docs/core_catalog/bindings/db.lm2#L14855):**

  ```lm2
  db\redis\hiredis\sdscatrepr(input_s input_p input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sds.c:869](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L869) · [sds.h:259](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L259)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_15a8ebc275173bed).

- [`db\redis\sdscatsds`](../../docs/core_catalog/bindings/db.lm2#L14883)

  Append the specified sds 't' to the existing sds 's'.

  **Call shape [`sdscatsds`](../../docs/core_catalog/bindings/db.lm2#L14883):**

  ```lm2
  db\redis\hiredis\sdscatsds(input_s input_t)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sds.c:400](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L400) · [sds.h:236](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L236)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_1219456f18aa2970).

- [`db\redis\sdscatvprintf`](../../docs/core_catalog/bindings/db.lm2#L14839)

  Like sdscatprintf() but gets va_list instead of being variadic.

  **Call shape [`sdscatvprintf`](../../docs/core_catalog/bindings/db.lm2#L14839):**

  ```lm2
  db\redis\hiredis\sdscatvprintf(input_s input_fmt input_ap)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sds.c:505](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L505) · [sds.h:240](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L240)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_36effcd5d7e6769b).

- [`db\redis\sdsclear`](../../docs/core_catalog/bindings/db.lm2#L14265)

  Modify an sds string in-place to make it empty (zero length). However all the existing buffer is not discarded but set as free space so that next append operations will not require allocations up to the number of bytes previously available.

  **Call shape [`sdsclear`](../../docs/core_catalog/bindings/db.lm2#L14265):**

  ```lm2
  db\redis\hiredis\sdsclear(input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sds.c:182](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L182) · [sds.h:252](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L252)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_904e39db26b10c4f).

- [`db\redis\sdscmp`](../../docs/core_catalog/bindings/db.lm2#L14142)

  Compare two sds strings s1 and s2 with memcmp().

  **Result:** positive if s1 > s2.
  negative if s1 < s2.
  0 if s1 and s2 are exactly the same binary string.

  If two strings share exactly the same prefix, but one of the two has
  additional characters, the longer string is considered to be greater than
  the smaller one.

  **Call shape [`sdscmp`](../../docs/core_catalog/bindings/db.lm2#L14142):**

  ```lm2
  db\redis\hiredis\sdscmp(input_s1 input_s2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sds.c:773](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L773) · [sds.h:253](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L253)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_eb5f7451e448fa2e).

- [`db\redis\sdscpy`](../../docs/core_catalog/bindings/db.lm2#L14806)

  Like sdscpylen() but 't' must be a null-terminated string so that the length of the string is obtained with strlen().

  **Call shape [`sdscpy`](../../docs/core_catalog/bindings/db.lm2#L14806):**

  ```lm2
  db\redis\hiredis\sdscpy(input_s input_t)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sds.c:421](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L421) · [sds.h:238](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L238)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_b4ce178c3dd22948).

- [`db\redis\sdscpylen`](../../docs/core_catalog/bindings/db.lm2#L14870)

  Destructively modify the sds string 's' to hold the specified binary safe string pointed by 't' of length 'len' bytes.

  **Call shape [`sdscpylen`](../../docs/core_catalog/bindings/db.lm2#L14870):**

  ```lm2
  db\redis\hiredis\sdscpylen(input_s input_t input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sds.c:408](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L408) · [sds.h:237](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L237)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_208fff52ff97d2c0).

- [`db\redis\sdsdup`](../../docs/core_catalog/bindings/db.lm2#L14152)

  Duplicate an sds string.

  **Call shape [`sdsdup`](../../docs/core_catalog/bindings/db.lm2#L14152):**

  ```lm2
  db\redis\hiredis\sdsdup(input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sds.c:152](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L152) · [sds.h:231](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L231)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_2573fd0ba47db05c).

- [`db\redis\sdsempty`](../../docs/core_catalog/bindings/db.lm2#L16155)

  Create an empty (zero length) sds string. Even in this case the string always has an implicit null term.

  **Call shape [`sdsempty`](../../docs/core_catalog/bindings/db.lm2#L16155):**

  ```lm2
  db\redis\hiredis\sdsempty()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [sds.c:140](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L140) · [sds.h:230](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L230)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_71b9a254666d4ec2).

- [`db\redis\sdsfree`](../../docs/core_catalog/bindings/db.lm2#L14271)

  Free an sds string. No operation is performed if 's' is NULL.

  **Call shape [`sdsfree`](../../docs/core_catalog/bindings/db.lm2#L14271):**

  ```lm2
  db\redis\hiredis\sdsfree(input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sds.c:157](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L157) · [sds.h:232](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L232)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_571e7a3d75625160).

- [`db\redis\sdsfreesplitres`](../../docs/core_catalog/bindings/db.lm2#L15825)

  Free the result returned by sdssplitlen(), or do nothing if 'tokens' is NULL.

  **Call shape [`sdsfreesplitres`](../../docs/core_catalog/bindings/db.lm2#L15825):**

  ```lm2
  db\redis\hiredis\sdsfreesplitres(input_tokens input_count)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sds.c:861](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L861) · [sds.h:255](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L255)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_6070977ddb5dcee7).

- [`db\redis\sdsfromlonglong`](../../docs/core_catalog/bindings/db.lm2#L14063)

  Create an sds string from a long long value. It is much faster than:

  **Call shape [`sdsfromlonglong`](../../docs/core_catalog/bindings/db.lm2#L14063):**

  ```lm2
  db\redis\hiredis\sdsfromlonglong(input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sds.c:494](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L494) · [sds.h:258](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L258)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_7bc95fdc5e030697).

- [`db\redis\sdsgrowzero`](../../docs/core_catalog/bindings/db.lm2#L14966)

  Grow the sds to have the specified length. Bytes that were not part of the original length of the sds will be set to zero.

  **Call shape [`sdsgrowzero`](../../docs/core_catalog/bindings/db.lm2#L14966):**

  ```lm2
  db\redis\hiredis\sdsgrowzero(input_s input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sds.c:358](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L358) · [sds.h:233](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L233)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_e28f98ce51d45b5a).

- [`db\redis\sdsinclen`](../../docs/core_catalog/bindings/db.lm2#L14953)

  **Call shape [`sdsinclen`](../../docs/core_catalog/bindings/db.lm2#L14953):**

  ```lm2
  db\redis\hiredis\sdsinclen(input_s input_inc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sds.h:164](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L164)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_ac4646f1a3f022cb).

- [`db\redis\sdsjoin`](../../docs/core_catalog/bindings/db.lm2#L15950)

  Join an array of C strings using the specified separator (also a C string). Returns the result as an sds string.

  **Call shape [`sdsjoin`](../../docs/core_catalog/bindings/db.lm2#L15950):**

  ```lm2
  db\redis\hiredis\sdsjoin(input_argv input_argc input_sep)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sds.c:1084](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L1084) · [sds.h:262](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L262)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_62cc635fee6ac47e).

- [`db\redis\sdsjoinsds`](../../docs/core_catalog/bindings/db.lm2#L15861)

  Like sdsjoin, but joins an array of SDS strings.

  **Call shape [`sdsjoinsds`](../../docs/core_catalog/bindings/db.lm2#L15861):**

  ```lm2
  db\redis\hiredis\sdsjoinsds(input_argv input_argc input_sep input_seplen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sds.c:1097](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L1097) · [sds.h:263](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L263)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_1aeb3ac667375cb6).

- [`db\redis\sdslen`](../../docs/core_catalog/bindings/db.lm2#L14172)

  **Call shape [`sdslen`](../../docs/core_catalog/bindings/db.lm2#L14172):**

  ```lm2
  db\redis\hiredis\sdslen(input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sds.h:97](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L97)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_7c33f7f035161c35).

- [`db\redis\sdsmapchars`](../../docs/core_catalog/bindings/db.lm2#L14824)

  Modify the string substituting all the occurrences of the set of characters specified in the 'from' string to the corresponding character in the 'to' array.

  **Call shape [`sdsmapchars`](../../docs/core_catalog/bindings/db.lm2#L14824):**

  ```lm2
  db\redis\hiredis\sdsmapchars(input_s input_from input_to input_setlen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sds.c:1061](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L1061) · [sds.h:261](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L261)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_cb6a6d6763f47f98).

- [`db\redis\sdsnew`](../../docs/core_catalog/bindings/db.lm2#L14074)

  Create a new sds string starting from a null terminated C string.

  **Call shape [`sdsnew`](../../docs/core_catalog/bindings/db.lm2#L14074):**

  ```lm2
  db\redis\hiredis\sdsnew(input_init)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sds.c:146](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L146) · [sds.h:229](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L229)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_de12b44eb4bf15d6).

- [`db\redis\sdsnewlen`](../../docs/core_catalog/bindings/db.lm2#L14758)

  Create a new sds string with the content specified by the 'init' pointer and 'initlen'. If NULL is used for 'init' the string is initialized with zero bytes.

  **Call shape [`sdsnewlen`](../../docs/core_catalog/bindings/db.lm2#L14758):**

  ```lm2
  db\redis\hiredis\sdsnewlen(input_init input_initlen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sds.c:71](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L71) · [sds.h:228](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L228)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_de7fa1cce642e54b).

- [`db\redis\sdsrange`](../../docs/core_catalog/bindings/db.lm2#L14917)

  Turn the string into a smaller (or equal) string containing only the substring specified by the 'start' and 'end' indexes.

  **Result:** -1 (error) if sdslen(s) is larger than maximum positive ssize_t value.
  0 on success.

  Example:

  s = sdsnew("Hello World");
  sdsrange(s,1,-1); => "ello World"

  **Call shape [`sdsrange`](../../docs/core_catalog/bindings/db.lm2#L14917):**

  ```lm2
  db\redis\hiredis\sdsrange(input_s input_start input_end)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sds.c:709](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L709) · [sds.h:250](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L250)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_89268329fd5df91a).

- [`db\redis\sdssetalloc`](../../docs/core_catalog/bindings/db.lm2#L14976)

  **Call shape [`sdssetalloc`](../../docs/core_catalog/bindings/db.lm2#L14976):**

  ```lm2
  db\redis\hiredis\sdssetalloc(input_s input_newlen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sds.h:207](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L207)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_b8a0ebd788edd852).

- [`db\redis\sdssetlen`](../../docs/core_catalog/bindings/db.lm2#L14982)

  **Call shape [`sdssetlen`](../../docs/core_catalog/bindings/db.lm2#L14982):**

  ```lm2
  db\redis\hiredis\sdssetlen(input_s input_newlen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sds.h:140](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L140)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_1ef63e9b3ad0032a).

- [`db\redis\sdssplitargs`](../../docs/core_catalog/bindings/db.lm2#L14731)

  Split a line into arguments, where every argument can be in the following programming-language REPL-alike form:

  **Call shape [`sdssplitargs`](../../docs/core_catalog/bindings/db.lm2#L14731):**

  ```lm2
  db\redis\hiredis\sdssplitargs(input_line input_argc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sds.c:924](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L924) · [sds.h:260](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L260)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_9ecdf24d0dd115d4).

- [`db\redis\sdssplitlen`](../../docs/core_catalog/bindings/db.lm2#L14718)

  Split 's' with separator in 'sep'. An array of sds strings is returned. *count will be set by reference to the number of tokens returned.

  **Call shape [`sdssplitlen`](../../docs/core_catalog/bindings/db.lm2#L14718):**

  ```lm2
  db\redis\hiredis\sdssplitlen(input_s input_len input_sep input_seplen input_count)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sds.c:796](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L796) · [sds.h:254](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L254)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_0b17891cf6ecd908).

- [`db\redis\sdstolower`](../../docs/core_catalog/bindings/db.lm2#L14277)

  Apply tolower() to every character of the sds string 's'.

  **Call shape [`sdstolower`](../../docs/core_catalog/bindings/db.lm2#L14277):**

  ```lm2
  db\redis\hiredis\sdstolower(input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sds.c:759](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L759) · [sds.h:256](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L256)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_dcd2fb8040cfc31d).

- [`db\redis\sdstoupper`](../../docs/core_catalog/bindings/db.lm2#L14283)

  Apply toupper() to every character of the sds string 's'.

  **Call shape [`sdstoupper`](../../docs/core_catalog/bindings/db.lm2#L14283):**

  ```lm2
  db\redis\hiredis\sdstoupper(input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sds.c:766](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L766) · [sds.h:257](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L257)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_6c891d56da70276e).

- [`db\redis\sdstrim`](../../docs/core_catalog/bindings/db.lm2#L14786)

  Remove the part of the string from left and from right composed just of contiguous characters found in 'cset', that is a null terminted C string.

  **Call shape [`sdstrim`](../../docs/core_catalog/bindings/db.lm2#L14786):**

  ```lm2
  db\redis\hiredis\sdstrim(input_s input_cset)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sds.c:680](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L680) · [sds.h:249](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L249)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_0b44087a60a6b5ad).

- [`db\redis\sdsupdatelen`](../../docs/core_catalog/bindings/db.lm2#L14290)

  Set the sds string length to the length as obtained with strlen(), so considering as content only up to the first null term character.

  **Call shape [`sdsupdatelen`](../../docs/core_catalog/bindings/db.lm2#L14290):**

  ```lm2
  db\redis\hiredis\sdsupdatelen(input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sds.c:163](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L163) · [sds.h:251](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L251)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_945373c122e9a167).

### Allocators and cleanup

| Arguments | Meaning and use |
| --- | --- |
| `c` | The selected API object: synchronous/asynchronous client, RESP reader, APR Redis client/server or iterator. It retains state between calls. |
| `size`, `ptr`, `nmemb`, `str`, `ha`, `res` | Memory to free/resize, allocation size or element count. ha provides a compatible set of hiredis allocators. |

- [`db\redis\freeRedisRunLoop`](../../docs/core_catalog/bindings/db.lm2#L16527)

  **Call shape [`freeRedisRunLoop`](../../docs/core_catalog/bindings/db.lm2#L16527):**

  ```lm2
  db\redis\hiredis\freeRedisRunLoop(input_redisRunLoop)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [macosx.h:48](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/macosx.h#L48)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_488d49dfcff1691e).

- [`db\redis\hi_calloc`](../../docs/core_catalog/bindings/db.lm2#L16794)

  **Call shape [`hi_calloc`](../../docs/core_catalog/bindings/db.lm2#L16794):**

  ```lm2
  db\redis\hiredis\hi_calloc(input_nmemb input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [alloc.h:85](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/alloc.h#L85)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_bdfd54abc10f2e40).

- [`db\redis\hi_free`](../../docs/core_catalog/bindings/db.lm2#L16457)

  **Call shape [`hi_free`](../../docs/core_catalog/bindings/db.lm2#L16457):**

  ```lm2
  db\redis\hiredis\hi_free(input_ptr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [alloc.h:88](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/alloc.h#L88)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_d7b9f5be111eda8f).

- [`db\redis\hi_malloc`](../../docs/core_catalog/bindings/db.lm2#L16803)

  **Call shape [`hi_malloc`](../../docs/core_catalog/bindings/db.lm2#L16803):**

  ```lm2
  db\redis\hiredis\hi_malloc(input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [alloc.h:84](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/alloc.h#L84)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_db3d2228f8aae427).

- [`db\redis\hi_realloc`](../../docs/core_catalog/bindings/db.lm2#L15094)

  **Call shape [`hi_realloc`](../../docs/core_catalog/bindings/db.lm2#L15094):**

  ```lm2
  db\redis\hiredis\hi_realloc(input_ptr input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [alloc.h:86](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/alloc.h#L86)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_5ee611f80c09ef31).

- [`db\redis\hi_strdup`](../../docs/core_catalog/bindings/db.lm2#L14106)

  **Call shape [`hi_strdup`](../../docs/core_catalog/bindings/db.lm2#L14106):**

  ```lm2
  db\redis\hiredis\hi_strdup(input_str)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [alloc.h:87](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/alloc.h#L87)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_561f2934b320712c).

- [`db\redis\hiredisResetAllocators`](../../docs/core_catalog/bindings/db.lm2#L16194)

  Reset allocators to use libc defaults

  **Call shape [`hiredisResetAllocators`](../../docs/core_catalog/bindings/db.lm2#L16194):**

  ```lm2
  db\redis\hiredis\hiredisResetAllocators()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [alloc.c:53](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/alloc.c#L53) · [alloc.h:51](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/alloc.h#L51)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_5f2e7f93f9abcdca).

- [`db\redis\hiredisSetAllocators`](../../docs/core_catalog/bindings/db.lm2#L16567)

  Override hiredis' allocators with ones supplied by the user

  **Call shape [`hiredisSetAllocators`](../../docs/core_catalog/bindings/db.lm2#L16567):**

  ```lm2
  db\redis\hiredis\hiredisSetAllocators(input_ha)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [alloc.c:44](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/alloc.c#L44) · [alloc.h:50](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/alloc.h#L50)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_1deb0c51eaec7ca4).

- [`db\redis\redisFree`](../../docs/core_catalog/bindings/db.lm2#L16706)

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

  **Call shape [`redisFree`](../../docs/core_catalog/bindings/db.lm2#L16706):**

  ```lm2
  db\redis\hiredis\redisFree(input_c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [hiredis.h:328](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L328) · [example.c:83](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/hiredis/examples/example.c#L83)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_14aab942ef923835).

- [`db\redis\redisFreeKeepFd`](../../docs/core_catalog/bindings/db.lm2#L16656)

  **Call shape [`redisFreeKeepFd`](../../docs/core_catalog/bindings/db.lm2#L16656):**

  ```lm2
  db\redis\hiredis\redisFreeKeepFd(input_c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [hiredis.h:329](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L329)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_a5f503659de112ca).

- [`db\redis\win32_freeaddrinfo`](../../docs/core_catalog/bindings/db.lm2#L14181)

  **Call shape [`win32_freeaddrinfo`](../../docs/core_catalog/bindings/db.lm2#L14181):**

  ```lm2
  db\redis\hiredis\win32_freeaddrinfo(input_res)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sockcompat.h:62](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sockcompat.h#L62)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_5720252c7608f449).

### Connection buffers

| Arguments | Meaning and use |
| --- | --- |
| `c` | The selected API object: synchronous/asynchronous client, RESP reader, APR Redis client/server or iterator. It retains state between calls. |
| `done` | Receives the completion flag from redisBufferWrite, indicating whether the output buffer has been fully sent. |

- [`db\redis\redisBufferWrite`](../../docs/core_catalog/bindings/db.lm2#L15702)

  Write the output buffer to the socket.

  **Call shape [`redisBufferWrite`](../../docs/core_catalog/bindings/db.lm2#L15702):**

  ```lm2
  db\redis\hiredis\redisBufferWrite(input_c input_done)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [hiredis.c:1002](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.c#L1002) · [hiredis.h:331](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L331)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_a52bcefafbc2c14e).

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

- [`db\redis\redis_add_server`](../../docs/core_catalog/bindings/db.lm2#L13951)

  Adds a server to a client object Adding servers is not thread safe, and should be done once at startup.

  **Call shape [`apr_redis_add_server`](../../docs/core_catalog/bindings/db.lm2#L13951):**

  ```lm2
  db\redis\apr_util\redis_add_server(input_rc input_server)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_redis.h:176](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L176) · [apr_redis.h:184](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L184)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_02111ffbc879e844).

- [`db\redis\redis_create`](../../docs/core_catalog/bindings/db.lm2#L13688)

  Creates a new redisd client object

  **Call shape [`apr_redis_create`](../../docs/core_catalog/bindings/db.lm2#L13688):**

  ```lm2
  db\redis\apr_util\redis_create(input_p input_max_servers input_flags input_rc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_redis.h:239](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L239) · [apr_redis.h:246](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L246)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_d0e1566f5fa06fc1).

- [`db\redis\redis_decr`](../../docs/core_catalog/bindings/db.lm2#L13819)

  Decrements a value

  **Call shape [`apr_redis_decr`](../../docs/core_catalog/bindings/db.lm2#L13819):**

  ```lm2
  db\redis\apr_util\redis_decr(input_rc input_key input_inc input_new_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_redis.h:339](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L339) · [apr_redis.h:346](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L346)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_eaa565f194e81e59).

- [`db\redis\redis_delete`](../../docs/core_catalog/bindings/db.lm2#L13860)

  Deletes a key from a server

  **Call shape [`apr_redis_delete`](../../docs/core_catalog/bindings/db.lm2#L13860):**

  ```lm2
  db\redis\apr_util\redis_delete(input_rc input_key input_timeout)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_redis.h:298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L298) · [apr_redis.h:304](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L304)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_58d75b1a88e7f02f).

- [`db\redis\redis_disable_server`](../../docs/core_catalog/bindings/db.lm2#L13932)

  Disable a Server

  **Call shape [`apr_redis_disable_server`](../../docs/core_catalog/bindings/db.lm2#L13932):**

  ```lm2
  db\redis\apr_util\redis_disable_server(input_rc input_rs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_redis.h:208](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L208) · [apr_redis.h:213](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L213)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_0a3d190135de4c7e).

- [`db\redis\redis_enable_server`](../../docs/core_catalog/bindings/db.lm2#L13939)

  Enables a Server for use again

  **Call shape [`apr_redis_enable_server`](../../docs/core_catalog/bindings/db.lm2#L13939):**

  ```lm2
  db\redis\apr_util\redis_enable_server(input_rc input_rs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_redis.h:199](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L199) · [apr_redis.h:204](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L204)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_adb2913a005881ce).

- [`db\redis\redis_find_server`](../../docs/core_catalog/bindings/db.lm2#L13783)

  Finds a Server object based on a hostname/port pair

  **Result:** Server with matching Hostname and Port, or NULL if none was found.

  **Call shape [`apr_redis_find_server`](../../docs/core_catalog/bindings/db.lm2#L13783):**

  ```lm2
  db\redis\apr_util\redis_find_server(input_rc input_host input_port)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_redis.h:188](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L188) · [apr_redis.h:195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L195)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_6c9ccb4c518c0e89).

- [`db\redis\redis_find_server_hash`](../../docs/core_catalog/bindings/db.lm2#L13767)

  Picks a server based on a hash

  **Result:** server that controls specified hash

  **Call shape [`apr_redis_find_server_hash`](../../docs/core_catalog/bindings/db.lm2#L13767):**

  ```lm2
  db\redis\apr_util\redis_find_server_hash(input_rc input_hash)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_redis.h:159](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L159) · [apr_redis.h:166](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L166)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_0ea96f1bf90f2e84).

- [`db\redis\redis_find_server_hash_default`](../../docs/core_catalog/bindings/db.lm2#L13671)

  server selection compatible with the standard Perl Client.

  **Call shape [`apr_redis_find_server_hash_default`](../../docs/core_catalog/bindings/db.lm2#L13671):**

  ```lm2
  db\redis\apr_util\redis_find_server_hash_default(input_baton input_rc input_hash)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_redis.h:169](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L169) · [apr_redis.h:172](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L172)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_a13472fb8435ba91).

- [`db\redis\redis_getp`](../../docs/core_catalog/bindings/db.lm2#L13902)

  Gets a value from the server, allocating the value out of p

  **Call shape [`apr_redis_getp`](../../docs/core_catalog/bindings/db.lm2#L13902):**

  ```lm2
  db\redis\apr_util\redis_getp(input_rc input_p input_key input_baton input_len input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_redis.h:251](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L251) · [apr_redis.h:261](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L261)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_f21095fc223f0872).

- [`db\redis\redis_hash`](../../docs/core_catalog/bindings/db.lm2#L13845)

  Creates a crc32 hash used to split keys between servers The crc32 hash is not compatible with old redisd clients.

  **Result:** crc32 hash of data

  **Call shape [`apr_redis_hash`](../../docs/core_catalog/bindings/db.lm2#L13845):**

  ```lm2
  db\redis\apr_util\redis_hash(input_rc input_data input_data_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_redis.h:133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L133) · [apr_redis.h:141](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L141)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_b24fb25c54aac5c7).

- [`db\redis\redis_hash_crc32`](../../docs/core_catalog/bindings/db.lm2#L13648)

  Pure CRC32 Hash. Used by some clients.

  **Call shape [`apr_redis_hash_crc32`](../../docs/core_catalog/bindings/db.lm2#L13648):**

  ```lm2
  db\redis\apr_util\redis_hash_crc32(input_baton input_data input_data_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_redis.h:145](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L145) · [apr_redis.h:148](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L148)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_4505ddcc0ec4daa8).

- [`db\redis\redis_hash_default`](../../docs/core_catalog/bindings/db.lm2#L13656)

  hash compatible with the standard Perl Client.

  **Call shape [`apr_redis_hash_default`](../../docs/core_catalog/bindings/db.lm2#L13656):**

  ```lm2
  db\redis\apr_util\redis_hash_default(input_baton input_data input_data_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_redis.h:152](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L152) · [apr_redis.h:155](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L155)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_960531d96badc468).

- [`db\redis\redis_incr`](../../docs/core_catalog/bindings/db.lm2#L13828)

  Increments a value

  **Call shape [`apr_redis_incr`](../../docs/core_catalog/bindings/db.lm2#L13828):**

  ```lm2
  db\redis\apr_util\redis_incr(input_rc input_key input_inc input_new_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_redis.h:328](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L328) · [apr_redis.h:335](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L335)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_ef8ec22de442f1ba).

- [`db\redis\redis_info`](../../docs/core_catalog/bindings/db.lm2#L13745)

  Query a server's INFO

  **Call shape [`apr_redis_info`](../../docs/core_catalog/bindings/db.lm2#L13745):**

  ```lm2
  db\redis\apr_util\redis_info(input_rs input_p input_baton)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_redis.h:318](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L318) · [apr_redis.h:324](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L324)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_38172d803dec10d1).

- [`db\redis\redis_multgetp`](../../docs/core_catalog/bindings/db.lm2#L13919)

  Gets multiple values from the server, allocating the values out of p

  **Call shape [`apr_redis_multgetp`](../../docs/core_catalog/bindings/db.lm2#L13919):**

  ```lm2
  db\redis\apr_util\redis_multgetp(input_rc input_temp_pool input_data_pool input_values)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_redis.h:358](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L358) · [apr_redis.h:368](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L368)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_b6263fa623c9a745).

- [`db\redis\redis_ping`](../../docs/core_catalog/bindings/db.lm2#L13962)

  Pings the server

  **Call shape [`apr_redis_ping`](../../docs/core_catalog/bindings/db.lm2#L13962):**

  ```lm2
  db\redis\apr_util\redis_ping(input_rs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_redis.h:352](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L352) · [apr_redis.h:356](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L356)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_11ab2d4c063bdbd4).

- [`db\redis\redis_server_create`](../../docs/core_catalog/bindings/db.lm2#L13715)

  Creates a new Server Object min, smax, and max are only used when APR_HAS_THREADS

  **Call shape [`apr_redis_server_create`](../../docs/core_catalog/bindings/db.lm2#L13715):**

  ```lm2
  db\redis\apr_util\redis_server_create(input_p input_host input_port input_min input_smax input_max input_ttl input_rwto input_ns)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_redis.h:216](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L216) · [apr_redis.h:230](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L230)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_412f78c8ad3acb3e).

- [`db\redis\redis_set`](../../docs/core_catalog/bindings/db.lm2#L13802)

  Sets a value by key on the server

  **Call shape [`apr_redis_set`](../../docs/core_catalog/bindings/db.lm2#L13802):**

  ```lm2
  db\redis\apr_util\redis_set(input_rc input_key input_baton input_data_size input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_redis.h:268](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L268) · [apr_redis.h:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L276)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_80c8ecce28d0e018).

- [`db\redis\redis_setex`](../../docs/core_catalog/bindings/db.lm2#L13881)

  Sets a value by key on the server

  **Call shape [`apr_redis_setex`](../../docs/core_catalog/bindings/db.lm2#L13881):**

  ```lm2
  db\redis\apr_util\redis_setex(input_rc input_key input_baton input_data_size input_timeout input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_redis.h:282](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L282) · [apr_redis.h:291](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L291)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_0a2ec092cfb05510).

- [`db\redis\redis_stats`](../../docs/core_catalog/bindings/db.lm2#L13730)

  Query a server for statistics

  **Call shape [`apr_redis_stats`](../../docs/core_catalog/bindings/db.lm2#L13730):**

  ```lm2
  db\redis\apr_util\redis_stats(input_rs input_p input_stats)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_redis.h:443](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L443) · [apr_redis.h:449](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L449)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_583fa44a8e49f382).

- [`db\redis\redis_version`](../../docs/core_catalog/bindings/db.lm2#L13753)

  Query a server's version

  **Call shape [`apr_redis_version`](../../docs/core_catalog/bindings/db.lm2#L13753):**

  ```lm2
  db\redis\apr_util\redis_version(input_rs input_p input_baton)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_redis.h:308](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L308) · [apr_redis.h:314](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L314)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_1dba297c8f4325cd).

### Parsing numbers from a range

| Arguments | Meaning and use |
| --- | --- |
| `start`, `end`, `out`, `options` | Start/end bounds the character range to parse; out receives the resulting float/double. Options controls numeric syntax recognition. |

- [`db\redis\ffc_from_chars_double`](../../docs/core_catalog/bindings/db.lm2#L14549)

  When included from a FFC_IMPL translation unit, the critical-path API functions are declared always_inline so GCC inlines them at call sites in the same TU. In non-FFC_IMPL TUs the declarations are plain extern.

  **Call shape [`ffc_from_chars_double`](../../docs/core_catalog/bindings/db.lm2#L14549):**

  ```lm2
  db\redis\hiredis\ffc_from_chars_double(input_start input_end input_out)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ffc.h:239](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/ffc.h#L239) · [ffc.h:254](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/ffc.h#L254)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_c20f64d947d812e6).

- [`db\redis\ffc_from_chars_double_options`](../../docs/core_catalog/bindings/db.lm2#L14519)

  **Call shape [`ffc_from_chars_double_options`](../../docs/core_catalog/bindings/db.lm2#L14519):**

  ```lm2
  db\redis\hiredis\ffc_from_chars_double_options(input_start input_end input_out input_options)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ffc.h:255](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/ffc.h#L255)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_9f6bb8556ee14c00).

- [`db\redis\ffc_from_chars_float`](../../docs/core_catalog/bindings/db.lm2#L14533)

  **Call shape [`ffc_from_chars_float`](../../docs/core_catalog/bindings/db.lm2#L14533):**

  ```lm2
  db\redis\hiredis\ffc_from_chars_float(input_start input_end input_out)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ffc.h:263](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/ffc.h#L263)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_84adb41ef766db8e).

- [`db\redis\ffc_from_chars_float_options`](../../docs/core_catalog/bindings/db.lm2#L14600)

  **Call shape [`ffc_from_chars_float_options`](../../docs/core_catalog/bindings/db.lm2#L14600):**

  ```lm2
  db\redis\hiredis\ffc_from_chars_float_options(input_start input_end input_out input_options)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ffc.h:264](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/ffc.h#L264)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_f85d584416170f96).

### Event-loop integration

| Arguments | Meaning and use |
| --- | --- |
| `ac` | The selected API object: synchronous/asynchronous client, RESP reader, APR Redis client/server or iterator. It retains state between calls. |
| `privdata`, `loop` | A callback, its user data and the event loop. The asynchronous client invokes the handler after an event or reply. |

- [`db\redis\redisAeAddWrite`](../../docs/core_catalog/bindings/db.lm2#L16249)

  **Call shape [`redisAeAddWrite`](../../docs/core_catalog/bindings/db.lm2#L16249):**

  ```lm2
  db\redis\hiredis\redisAeAddWrite(input_privdata)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ae.h:77](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/ae.h#L77)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_a729ce022c8e7f65).

- [`db\redis\redisAeAttach`](../../docs/core_catalog/bindings/db.lm2#L15172)

  **Call shape [`redisAeAttach`](../../docs/core_catalog/bindings/db.lm2#L15172):**

  ```lm2
  db\redis\hiredis\redisAeAttach(input_loop input_ac)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ae.h:102](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/ae.h#L102)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_52bd84af92e0f68e).

- [`db\redis\redisAeCleanup`](../../docs/core_catalog/bindings/db.lm2#L16254)

  **Call shape [`redisAeCleanup`](../../docs/core_catalog/bindings/db.lm2#L16254):**

  ```lm2
  db\redis\hiredis\redisAeCleanup(input_privdata)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ae.h:95](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/ae.h#L95)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_061c000d7963d72d).

- [`db\redis\redisAeDelWrite`](../../docs/core_catalog/bindings/db.lm2#L16264)

  **Call shape [`redisAeDelWrite`](../../docs/core_catalog/bindings/db.lm2#L16264):**

  ```lm2
  db\redis\hiredis\redisAeDelWrite(input_privdata)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ae.h:86](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/ae.h#L86)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_bae0f1fffd9ea52f).

- [`db\redis\redisIvykisAddWrite`](../../docs/core_catalog/bindings/db.lm2#L16274)

  **Call shape [`redisIvykisAddWrite`](../../docs/core_catalog/bindings/db.lm2#L16274):**

  ```lm2
  db\redis\hiredis\redisIvykisAddWrite(input_privdata)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivykis.h:32](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/ivykis.h#L32)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_5344a5e34dddbe7a).

- [`db\redis\redisIvykisAttach`](../../docs/core_catalog/bindings/db.lm2#L16586)

  **Call shape [`redisIvykisAttach`](../../docs/core_catalog/bindings/db.lm2#L16586):**

  ```lm2
  db\redis\hiredis\redisIvykisAttach(input_ac)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivykis.h:49](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/ivykis.h#L49)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_803804b828958406).

- [`db\redis\redisIvykisCleanup`](../../docs/core_catalog/bindings/db.lm2#L16279)

  **Call shape [`redisIvykisCleanup`](../../docs/core_catalog/bindings/db.lm2#L16279):**

  ```lm2
  db\redis\hiredis\redisIvykisCleanup(input_privdata)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivykis.h:42](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/ivykis.h#L42)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_ad04ea2705820db9).

- [`db\redis\redisIvykisDelWrite`](../../docs/core_catalog/bindings/db.lm2#L16289)

  **Call shape [`redisIvykisDelWrite`](../../docs/core_catalog/bindings/db.lm2#L16289):**

  ```lm2
  db\redis\hiredis\redisIvykisDelWrite(input_privdata)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivykis.h:37](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/ivykis.h#L37)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_2a420727fbda1435).

- [`db\redis\redisLibevAddWrite`](../../docs/core_catalog/bindings/db.lm2#L16299)

  **Call shape [`redisLibevAddWrite`](../../docs/core_catalog/bindings/db.lm2#L16299):**

  ```lm2
  db\redis\hiredis\redisLibevAddWrite(input_privdata)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [libev.h:89](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libev.h#L89)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_0f5f29223203528c).

- [`db\redis\redisLibevAttach`](../../docs/core_catalog/bindings/db.lm2#L14052)

  **Call shape [`redisLibevAttach`](../../docs/core_catalog/bindings/db.lm2#L14052):**

  ```lm2
  db\redis\hiredis\redisLibevAttach(input_ac)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [libev.h:151](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libev.h#L151)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_d697c81ed25abb1d).

- [`db\redis\redisLibevCleanup`](../../docs/core_catalog/bindings/db.lm2#L16304)

  **Call shape [`redisLibevCleanup`](../../docs/core_catalog/bindings/db.lm2#L16304):**

  ```lm2
  db\redis\hiredis\redisLibevCleanup(input_privdata)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [libev.h:119](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libev.h#L119)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_9d87d56092f09fcd).

- [`db\redis\redisLibevDelWrite`](../../docs/core_catalog/bindings/db.lm2#L16314)

  **Call shape [`redisLibevDelWrite`](../../docs/core_catalog/bindings/db.lm2#L16314):**

  ```lm2
  db\redis\hiredis\redisLibevDelWrite(input_privdata)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [libev.h:100](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libev.h#L100)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_fa768db5a9553699).

- [`db\redis\redisLibevStopTimer`](../../docs/core_catalog/bindings/db.lm2#L16319)

  **Call shape [`redisLibevStopTimer`](../../docs/core_catalog/bindings/db.lm2#L16319):**

  ```lm2
  db\redis\hiredis\redisLibevStopTimer(input_privdata)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [libev.h:111](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libev.h#L111)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_d7e12583337ca943).

- [`db\redis\redisLibhvAddWrite`](../../docs/core_catalog/bindings/db.lm2#L16354)

  **Call shape [`redisLibhvAddWrite`](../../docs/core_catalog/bindings/db.lm2#L16354):**

  ```lm2
  db\redis\hiredis\redisLibhvAddWrite(input_privdata)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [libhv.h:35](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libhv.h#L35)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_6964d195f2d3ff73).

- [`db\redis\redisLibhvAttach`](../../docs/core_catalog/bindings/db.lm2#L15343)

  **Call shape [`redisLibhvAttach`](../../docs/core_catalog/bindings/db.lm2#L15343):**

  ```lm2
  db\redis\hiredis\redisLibhvAttach(input_ac input_loop)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [libhv.h:87](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libhv.h#L87)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_512c7fb10db7b3e9).

- [`db\redis\redisLibhvCleanup`](../../docs/core_catalog/bindings/db.lm2#L16359)

  **Call shape [`redisLibhvCleanup`](../../docs/core_catalog/bindings/db.lm2#L16359):**

  ```lm2
  db\redis\hiredis\redisLibhvCleanup(input_privdata)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [libhv.h:45](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libhv.h#L45)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_182d170259738625).

- [`db\redis\redisLibhvDelWrite`](../../docs/core_catalog/bindings/db.lm2#L16369)

  **Call shape [`redisLibhvDelWrite`](../../docs/core_catalog/bindings/db.lm2#L16369):**

  ```lm2
  db\redis\hiredis\redisLibhvDelWrite(input_privdata)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [libhv.h:40](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libhv.h#L40)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_a83fa4edba7662e2).

- [`db\redis\redisLibuvAddWrite`](../../docs/core_catalog/bindings/db.lm2#L16379)

  **Call shape [`redisLibuvAddWrite`](../../docs/core_catalog/bindings/db.lm2#L16379):**

  ```lm2
  db\redis\hiredis\redisLibuvAddWrite(input_privdata)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [libuv.h:56](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libuv.h#L56)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_9ee686d3535eca00).

- [`db\redis\redisLibuvAttach`](../../docs/core_catalog/bindings/db.lm2#L15461)

  **Call shape [`redisLibuvAttach`](../../docs/core_catalog/bindings/db.lm2#L15461):**

  ```lm2
  db\redis\hiredis\redisLibuvAttach(input_ac input_loop)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [libuv.h:141](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libuv.h#L141)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_0903a6bfd11a53df).

- [`db\redis\redisLibuvCleanup`](../../docs/core_catalog/bindings/db.lm2#L16384)

  **Call shape [`redisLibuvCleanup`](../../docs/core_catalog/bindings/db.lm2#L16384):**

  ```lm2
  db\redis\hiredis\redisLibuvCleanup(input_privdata)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [libuv.h:130](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libuv.h#L130)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_876b7bc4111d9397).

- [`db\redis\redisLibuvDelWrite`](../../docs/core_catalog/bindings/db.lm2#L16394)

  **Call shape [`redisLibuvDelWrite`](../../docs/core_catalog/bindings/db.lm2#L16394):**

  ```lm2
  db\redis\hiredis\redisLibuvDelWrite(input_privdata)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [libuv.h:69](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libuv.h#L69)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_fc56578a3e0ac071).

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

  Source: [win32.h:38](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/win32.h#L38)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_cafc2c3b84540eff).

- [`db\redis\c99_vsnprintf`](../../docs/core_catalog/bindings/db.lm2#L15901)

  **Call shape [`c99_vsnprintf`](../../docs/core_catalog/bindings/db.lm2#L15901):**

  ```lm2
  db\redis\hiredis\c99_vsnprintf(input_str input_size input_format input_ap)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [win32.h:26](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/win32.h#L26)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_45d67b73f59a1b65).

- [`db\redis\dictAdd`](../../docs/core_catalog/bindings/db.lm2#L15248)

  Add an element to the target hash table

  **Call shape [`dictAdd`](../../docs/core_catalog/bindings/db.lm2#L15248):**

  ```lm2
  db\redis\hiredis\dictAdd(input_ht input_key input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [dict.c:140](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/dict.c#L140) · [dict.h:117](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/dict.h#L117)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_6c985de3d60a1217).

- [`db\redis\dictCreate`](../../docs/core_catalog/bindings/db.lm2#L15196)

  Create a new hash table

  **Call shape [`dictCreate`](../../docs/core_catalog/bindings/db.lm2#L15196):**

  ```lm2
  db\redis\hiredis\dictCreate(input_type input_privDataPtr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [dict.c:73](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/dict.c#L73) · [dict.h:115](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/dict.h#L115)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_b88b58751d0c0b8d).

- [`db\redis\dictDelete`](../../docs/core_catalog/bindings/db.lm2#L15209)

  Search and remove an element

  **Call shape [`dictDelete`](../../docs/core_catalog/bindings/db.lm2#L15209):**

  ```lm2
  db\redis\hiredis\dictDelete(input_ht input_key)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [dict.c:193](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/dict.c#L193) · [dict.h:119](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/dict.h#L119)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_84f36d21d82a24e4).

- [`db\redis\dictExpand`](../../docs/core_catalog/bindings/db.lm2#L15233)

  Expand or create the hashtable

  **Call shape [`dictExpand`](../../docs/core_catalog/bindings/db.lm2#L15233):**

  ```lm2
  db\redis\hiredis\dictExpand(input_ht input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [dict.c:91](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/dict.c#L91) · [dict.h:116](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/dict.h#L116)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_eab6179b517c14eb).

- [`db\redis\dictFind`](../../docs/core_catalog/bindings/db.lm2#L15220)

  **Call shape [`dictFind`](../../docs/core_catalog/bindings/db.lm2#L15220):**

  ```lm2
  db\redis\hiredis\dictFind(input_ht input_key)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [dict.h:121](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/dict.h#L121)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_44143ce98ef4e967).

- [`db\redis\dictGenHashFunction`](../../docs/core_catalog/bindings/db.lm2#L14744)

  API

  **Call shape [`dictGenHashFunction`](../../docs/core_catalog/bindings/db.lm2#L14744):**

  ```lm2
  db\redis\hiredis\dictGenHashFunction(input_buf input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [dict.c:52](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/dict.c#L52) · [dict.h:113](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/dict.h#L113)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_b61fc4bffd70b419).

- [`db\redis\dictInitIterator`](../../docs/core_catalog/bindings/db.lm2#L15183)

  **Call shape [`dictInitIterator`](../../docs/core_catalog/bindings/db.lm2#L15183):**

  ```lm2
  db\redis\hiredis\dictInitIterator(input_iter input_ht)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [dict.h:122](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/dict.h#L122)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_8674c7657b82480d).

- [`db\redis\dictNext`](../../docs/core_catalog/bindings/db.lm2#L16547)

  **Call shape [`dictNext`](../../docs/core_catalog/bindings/db.lm2#L16547):**

  ```lm2
  db\redis\hiredis\dictNext(input_iter)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [dict.h:123](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/dict.h#L123)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_1222f651ba47fe69).

- [`db\redis\dictRelease`](../../docs/core_catalog/bindings/db.lm2#L16537)

  Clear & Release the hash table

  **Call shape [`dictRelease`](../../docs/core_catalog/bindings/db.lm2#L16537):**

  ```lm2
  db\redis\hiredis\dictRelease(input_ht)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [dict.c:249](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/dict.c#L249) · [dict.h:120](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/dict.h#L120)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_eec8535436eb8863).

- [`db\redis\dictReplace`](../../docs/core_catalog/bindings/db.lm2#L15257)

  Add an element, discarding the old if the key already exists. Return 1 if the key was added from scratch, 0 if there was already an element with such key and dictReplace() just performed a value update operation.

  **Call shape [`dictReplace`](../../docs/core_catalog/bindings/db.lm2#L15257):**

  ```lm2
  db\redis\hiredis\dictReplace(input_ht input_key input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [dict.c:165](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/dict.c#L165) · [dict.h:118](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/dict.h#L118)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_e0afef6809a7fa0e).

- [`db\redis\on_timer_close`](../../docs/core_catalog/bindings/db.lm2#L16773)

  **Call shape [`on_timer_close`](../../docs/core_catalog/bindings/db.lm2#L16773):**

  ```lm2
  db\redis\hiredis\on_timer_close(input_handle)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [libuv.h:81](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libuv.h#L81)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_e0726c60d4af8a88).

- [`db\redis\redisCheckSocketError`](../../docs/core_catalog/bindings/db.lm2#L16681)

  **Call shape [`redisCheckSocketError`](../../docs/core_catalog/bindings/db.lm2#L16681):**

  ```lm2
  db\redis\hiredis\redisCheckSocketError(input_c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [net.h:44](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/net.h#L44)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_559ad4b4f88b4b10).

- [`db\redis\redisEnableKeepAlive`](../../docs/core_catalog/bindings/db.lm2#L16687)

  Enable connection KeepAlive.

  **Call shape [`redisEnableKeepAlive`](../../docs/core_catalog/bindings/db.lm2#L16687):**

  ```lm2
  db\redis\hiredis\redisEnableKeepAlive(input_c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [hiredis.c:961](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.c#L961) · [hiredis.h:325](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L325)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_955be16b68d646f4).

- [`db\redis\redisEnableKeepAliveWithInterval`](../../docs/core_catalog/bindings/db.lm2#L15601)

  **Call shape [`redisEnableKeepAliveWithInterval`](../../docs/core_catalog/bindings/db.lm2#L15601):**

  ```lm2
  db\redis\hiredis\redisEnableKeepAliveWithInterval(input_c input_interval)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [hiredis.h:326](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L326)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_7f76854790dd2ded).

- [`db\redis\redisKeepAlive`](../../docs/core_catalog/bindings/db.lm2#L15607)

  **Call shape [`redisKeepAlive`](../../docs/core_catalog/bindings/db.lm2#L15607):**

  ```lm2
  db\redis\hiredis\redisKeepAlive(input_c input_interval)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [net.h:51](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/net.h#L51)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_1a890f2e8ae171a5).

- [`db\redis\redisMacOSAddWrite`](../../docs/core_catalog/bindings/db.lm2#L16404)

  **Call shape [`redisMacOSAddWrite`](../../docs/core_catalog/bindings/db.lm2#L16404):**

  ```lm2
  db\redis\hiredis\redisMacOSAddWrite(input_privdata)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [macosx.h:73](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/macosx.h#L73)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_2695bb2b37d2fcd6).

- [`db\redis\redisMacOSAttach`](../../docs/core_catalog/bindings/db.lm2#L15269)

  **Call shape [`redisMacOSAttach`](../../docs/core_catalog/bindings/db.lm2#L15269):**

  ```lm2
  db\redis\hiredis\redisMacOSAttach(input_redisAsyncCtx input_runLoop)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [macosx.h:105](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/macosx.h#L105)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_16f3d21c09ed15a4).

- [`db\redis\redisMacOSCleanup`](../../docs/core_catalog/bindings/db.lm2#L16409)

  **Call shape [`redisMacOSCleanup`](../../docs/core_catalog/bindings/db.lm2#L16409):**

  ```lm2
  db\redis\hiredis\redisMacOSCleanup(input_privdata)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [macosx.h:83](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/macosx.h#L83)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_2a6f21834bd8d1de).

- [`db\redis\redisMacOSDelWrite`](../../docs/core_catalog/bindings/db.lm2#L16419)

  **Call shape [`redisMacOSDelWrite`](../../docs/core_catalog/bindings/db.lm2#L16419):**

  ```lm2
  db\redis\hiredis\redisMacOSDelWrite(input_privdata)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [macosx.h:78](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/macosx.h#L78)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_cf81fd622f32f667).

- [`db\redis\redisModuleAddWrite`](../../docs/core_catalog/bindings/db.lm2#L16429)

  **Call shape [`redisModuleAddWrite`](../../docs/core_catalog/bindings/db.lm2#L16429):**

  ```lm2
  db\redis\hiredis\redisModuleAddWrite(input_privdata)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [redismoduleapi.h:52](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/redismoduleapi.h#L52)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_9eb677e93dfe3e5e).

- [`db\redis\redisModuleAttach`](../../docs/core_catalog/bindings/db.lm2#L15331)

  **Call shape [`redisModuleAttach`](../../docs/core_catalog/bindings/db.lm2#L15331):**

  ```lm2
  db\redis\hiredis\redisModuleAttach(input_ac input_module_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [redismoduleapi.h:113](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/redismoduleapi.h#L113)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_e0f05508d838d2e2).

- [`db\redis\redisModuleCleanup`](../../docs/core_catalog/bindings/db.lm2#L16434)

  **Call shape [`redisModuleCleanup`](../../docs/core_catalog/bindings/db.lm2#L16434):**

  ```lm2
  db\redis\hiredis\redisModuleCleanup(input_privdata)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [redismoduleapi.h:76](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/redismoduleapi.h#L76)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_57cf7dc4da8adab9).

- [`db\redis\redisModuleCompatibilityCheck`](../../docs/core_catalog/bindings/db.lm2#L16178)

  Check if Redis version is compatible with the adapter.

  **Call shape [`redisModuleCompatibilityCheck`](../../docs/core_catalog/bindings/db.lm2#L16178):**

  ```lm2
  db\redis\hiredis\redisModuleCompatibilityCheck()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [redismoduleapi.h:102](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/redismoduleapi.h#L102) · [redismoduleapi.h:103](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/redismoduleapi.h#L103)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_512bbb171abeae85).

- [`db\redis\redisModuleDelWrite`](../../docs/core_catalog/bindings/db.lm2#L16444)

  **Call shape [`redisModuleDelWrite`](../../docs/core_catalog/bindings/db.lm2#L16444):**

  ```lm2
  db\redis\hiredis\redisModuleDelWrite(input_privdata)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [redismoduleapi.h:60](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/redismoduleapi.h#L60)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_e1f7947ecaa73fd3).

- [`db\redis\redisModuleStopTimer`](../../docs/core_catalog/bindings/db.lm2#L16449)

  **Call shape [`redisModuleStopTimer`](../../docs/core_catalog/bindings/db.lm2#L16449):**

  ```lm2
  db\redis\hiredis\redisModuleStopTimer(input_privdata)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [redismoduleapi.h:68](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/redismoduleapi.h#L68)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_b45cf12e162eb917).

- [`db\redis\redisNetClose`](../../docs/core_catalog/bindings/db.lm2#L16711)

  **Call shape [`redisNetClose`](../../docs/core_catalog/bindings/db.lm2#L16711):**

  ```lm2
  db\redis\hiredis\redisNetClose(input_c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [net.h:40](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/net.h#L40)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_c8c1f4162486ba59).

- [`db\redis\redisNetWrite`](../../docs/core_catalog/bindings/db.lm2#L16665)

  **Call shape [`redisNetWrite`](../../docs/core_catalog/bindings/db.lm2#L16665):**

  ```lm2
  db\redis\hiredis\redisNetWrite(input_c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [net.h:42](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/net.h#L42)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_34fec9fb989d494c).

- [`db\redis\redisSetTcpNoDelay`](../../docs/core_catalog/bindings/db.lm2#L16698)

  **Call shape [`redisSetTcpNoDelay`](../../docs/core_catalog/bindings/db.lm2#L16698):**

  ```lm2
  db\redis\hiredis\redisSetTcpNoDelay(input_c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [net.h:54](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/net.h#L54)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_45f0944409996f9b).

- [`db\redis\redis_source_add_write`](../../docs/core_catalog/bindings/db.lm2#L14027)

  **Call shape [`redis_source_add_write`](../../docs/core_catalog/bindings/db.lm2#L14027):**

  ```lm2
  db\redis\hiredis\redis_source_add_write(input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [glib.h:35](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/glib.h#L35)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_4add2314b4811bfb).

- [`db\redis\redis_source_check`](../../docs/core_catalog/bindings/db.lm2#L16509)

  **Call shape [`redis_source_check`](../../docs/core_catalog/bindings/db.lm2#L16509):**

  ```lm2
  db\redis\hiredis\redis_source_check(input_source)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [glib.h:81](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/glib.h#L81)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_d79dc39de175364d).

- [`db\redis\redis_source_cleanup`](../../docs/core_catalog/bindings/db.lm2#L14032)

  **Call shape [`redis_source_cleanup`](../../docs/core_catalog/bindings/db.lm2#L14032):**

  ```lm2
  db\redis\hiredis\redis_source_cleanup(input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [glib.h:53](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/glib.h#L53)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_34b877c2c0ab18a9).

- [`db\redis\redis_source_del_write`](../../docs/core_catalog/bindings/db.lm2#L14042)

  **Call shape [`redis_source_del_write`](../../docs/core_catalog/bindings/db.lm2#L14042):**

  ```lm2
  db\redis\hiredis\redis_source_del_write(input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [glib.h:44](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/glib.h#L44)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_c447784ef3bbdf40).

- [`db\redis\redis_source_dispatch`](../../docs/core_catalog/bindings/db.lm2#L15114)

  **Call shape [`redis_source_dispatch`](../../docs/core_catalog/bindings/db.lm2#L15114):**

  ```lm2
  db\redis\hiredis\redis_source_dispatch(input_source input_callback input_user_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [glib.h:88](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/glib.h#L88)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_d6ba2717bf01f030).

- [`db\redis\redis_source_finalize`](../../docs/core_catalog/bindings/db.lm2#L16517)

  **Call shape [`redis_source_finalize`](../../docs/core_catalog/bindings/db.lm2#L16517):**

  ```lm2
  db\redis\hiredis\redis_source_finalize(input_source)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [glib.h:112](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/glib.h#L112)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_058192825da3ede6).

- [`db\redis\redis_source_new`](../../docs/core_catalog/bindings/db.lm2#L16600)

  **Call shape [`redis_source_new`](../../docs/core_catalog/bindings/db.lm2#L16600):**

  ```lm2
  db\redis\hiredis\redis_source_new(input_ac)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [glib.h:123](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/glib.h#L123)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_ff9f3f142ed2ba79).

- [`db\redis\redis_source_prepare`](../../docs/core_catalog/bindings/db.lm2#L15126)

  **Call shape [`redis_source_prepare`](../../docs/core_catalog/bindings/db.lm2#L15126):**

  ```lm2
  db\redis\hiredis\redis_source_prepare(input_source input_timeout_)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [glib.h:72](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/glib.h#L72)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_93d55d746da9d125).

- [`db\redis\win32_close`](../../docs/core_catalog/bindings/db.lm2#L14013)

  **Call shape [`win32_close`](../../docs/core_catalog/bindings/db.lm2#L14013):**

  ```lm2
  db\redis\hiredis\win32_close(input_fd)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sockcompat.h:69](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sockcompat.h#L69)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_a7762eb72fa5f09e).

- [`db\redis\win32_gai_strerror`](../../docs/core_catalog/bindings/db.lm2#L14313)

  **Call shape [`win32_gai_strerror`](../../docs/core_catalog/bindings/db.lm2#L14313):**

  ```lm2
  db\redis\hiredis\win32_gai_strerror(input_errcode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sockcompat.h:61](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sockcompat.h#L61)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_6a67ff95e916f58c).

- [`db\redis\win32_getaddrinfo`](../../docs/core_catalog/bindings/db.lm2#L14503)

  Emulate the parts of the BSD socket API that we need (override the winsock signatures).

  **Call shape [`win32_getaddrinfo`](../../docs/core_catalog/bindings/db.lm2#L14503):**

  ```lm2
  db\redis\hiredis\win32_getaddrinfo(input_node input_service input_hints input_res)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sockcompat.h:59](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sockcompat.h#L59) · [sockcompat.h:60](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sockcompat.h#L60)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_5101ecdadc8fa69f).

- [`db\redis\win32_getsockopt`](../../docs/core_catalog/bindings/db.lm2#L14412)

  **Call shape [`win32_getsockopt`](../../docs/core_catalog/bindings/db.lm2#L14412):**

  ```lm2
  db\redis\hiredis\win32_getsockopt(input_sockfd input_level input_optname input_optval input_optlen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sockcompat.h:67](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sockcompat.h#L67)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_3b181a98bef1d52c).

- [`db\redis\win32_ioctl`](../../docs/core_catalog/bindings/db.lm2#L14364)

  **Call shape [`win32_ioctl`](../../docs/core_catalog/bindings/db.lm2#L14364):**

  ```lm2
  db\redis\hiredis\win32_ioctl(input_fd input_request input_argp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sockcompat.h:64](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sockcompat.h#L64)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_c7627eb20901d8dc).

- [`db\redis\win32_recv`](../../docs/core_catalog/bindings/db.lm2#L14428)

  **Call shape [`win32_recv`](../../docs/core_catalog/bindings/db.lm2#L14428):**

  ```lm2
  db\redis\hiredis\win32_recv(input_sockfd input_buf input_len input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sockcompat.h:70](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sockcompat.h#L70)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_fec60fdb93692e5e).

- [`db\redis\win32_redisKeepAlive`](../../docs/core_catalog/bindings/db.lm2#L14376)

  **Call shape [`win32_redisKeepAlive`](../../docs/core_catalog/bindings/db.lm2#L14376):**

  ```lm2
  db\redis\hiredis\win32_redisKeepAlive(input_sockfd input_interval_ms)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sockcompat.h:75](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sockcompat.h#L75)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_6cafc390fc89a60a).

- [`db\redis\win32_send`](../../docs/core_catalog/bindings/db.lm2#L14350)

  **Call shape [`win32_send`](../../docs/core_catalog/bindings/db.lm2#L14350):**

  ```lm2
  db\redis\hiredis\win32_send(input_sockfd input_buf input_len input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sockcompat.h:71](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sockcompat.h#L71)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_3494eb43032b7283).

- [`db\redis\win32_setsockopt`](../../docs/core_catalog/bindings/db.lm2#L14394)

  **Call shape [`win32_setsockopt`](../../docs/core_catalog/bindings/db.lm2#L14394):**

  ```lm2
  db\redis\hiredis\win32_setsockopt(input_sockfd input_level input_optname input_optval input_optlen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sockcompat.h:68](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sockcompat.h#L68)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_397aa8afc2818807).

- [`db\redis\win32_socket`](../../docs/core_catalog/bindings/db.lm2#L14304)

  **Call shape [`win32_socket`](../../docs/core_catalog/bindings/db.lm2#L14304):**

  ```lm2
  db\redis\hiredis\win32_socket(input_domain input_type input_protocol)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sockcompat.h:63](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sockcompat.h#L63)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_65f8b3864284898b).

[All operator groups](../operators.en.md)
