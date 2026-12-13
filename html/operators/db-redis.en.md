# Redis access

Redis access — the Apache APR-util and hiredis libraries.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `db\redis`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| hiredis | [Help](../../docs/core_catalog/bindings/databases_hiredis.help.lm2) · [Example](../../docs/core_catalog/bindings/help/databases_hiredis.md#example) | [Adapters](../../docs/core_catalog/bindings/db.lm2#L17152) | Redis/RESP formatting, incremental parsing and connection helpers. |
| Apache APR-util | [Help](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lm2) · [Example](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#example) | [Adapters](../../docs/core_catalog/bindings/db.lm2#L16650) | Additional APR services: encoding, containers, XML and data access. |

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

- [`db\redis\redisAsyncConnect`](../../docs/core_catalog/bindings/db.lm2#L17933)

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

  This example uses Redis at 127.0.0.1:6379. The last argument supplies the value for SET. Example license — BSD-3-Clause.

  **Call shape [`redisAsyncConnect`](../../docs/core_catalog/bindings/db.lm2#L17933):**

  ```lm2
  db\redis\hiredis\redisAsyncConnect(input_ip input_port)
  ```

  **C implementation:** [async.c:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.c&lang=en#line-201)

  Source: [async.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.h&lang=en#line-120) · [LMX adapter: db.lm2:17926](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17926) · [example-poll.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fhiredis%2Fexamples%2Fexample-poll.c&lang=en#line-45)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_0c4e7861afb94ae4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Asynchronous I/O](https://en.wikipedia.org/wiki/Asynchronous_I/O) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [C source: async.h:120 (hiredis: redisAsyncConnect)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.h&lang=en#line-120) · [LMX adapter: db.lm2:17926](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17926)

- [`db\redis\redisAsyncConnectBind`](../../docs/core_catalog/bindings/db.lm2#L17966)

  **Call shape [`redisAsyncConnectBind`](../../docs/core_catalog/bindings/db.lm2#L17966):**

  ```lm2
  db\redis\hiredis\redisAsyncConnectBind(input_ip input_port input_source_addr)
  ```

  **C implementation:** [async.c:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.c&lang=en#line-207)

  Source: [async.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.h&lang=en#line-121) · [LMX adapter: db.lm2:17957](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17957)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_83edad76e9bec3a1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Asynchronous I/O](https://en.wikipedia.org/wiki/Asynchronous_I/O) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [C source: async.h:121 (hiredis: redisAsyncConnectBind)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.h&lang=en#line-121) · [LMX adapter: db.lm2:17957](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17957)

- [`db\redis\redisAsyncConnectBindWithReuse`](../../docs/core_catalog/bindings/db.lm2#L17973)

  **Call shape [`redisAsyncConnectBindWithReuse`](../../docs/core_catalog/bindings/db.lm2#L17973):**

  ```lm2
  db\redis\hiredis\redisAsyncConnectBindWithReuse(input_ip input_port input_source_addr)
  ```

  **C implementation:** [async.c:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.c&lang=en#line-215)

  Source: [async.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.h&lang=en#line-122) · [LMX adapter: db.lm2:17957](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17957)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_09de4a221fa36d19).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Asynchronous I/O](https://en.wikipedia.org/wiki/Asynchronous_I/O) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [C source: async.h:122 (hiredis: redisAsyncConnectBindWithReuse)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.h&lang=en#line-122) · [LMX adapter: db.lm2:17957](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17957)

- [`db\redis\redisAsyncConnectUnix`](../../docs/core_catalog/bindings/db.lm2#L17336)

  **Call shape [`redisAsyncConnectUnix`](../../docs/core_catalog/bindings/db.lm2#L17336):**

  ```lm2
  db\redis\hiredis\redisAsyncConnectUnix(input_path)
  ```

  **C implementation:** [async.c:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.c&lang=en#line-224)

  Source: [async.h:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.h&lang=en#line-124) · [LMX adapter: db.lm2:17331](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17331)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_1ecfffa584a16868).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Asynchronous I/O](https://en.wikipedia.org/wiki/Asynchronous_I/O) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [C source: async.h:124 (hiredis: redisAsyncConnectUnix)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.h&lang=en#line-124) · [LMX adapter: db.lm2:17331](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17331)

- [`db\redis\redisAsyncConnectWithOptions`](../../docs/core_catalog/bindings/db.lm2#L20162)

  Functions that proxy to hiredis

  **Call shape [`redisAsyncConnectWithOptions`](../../docs/core_catalog/bindings/db.lm2#L20162):**

  ```lm2
  db\redis\hiredis\redisAsyncConnectWithOptions(input_options)
  ```

  <a id="worked-capi_6ec48896532c5ceb"></a>
  **LMX example · `redisAsyncConnectWithOptions`**

  Save the address returned by `redisAsyncConnectWithOptions` and check it before accessing the data.

  ```lm2
  @db\redis\hiredis\redisAsyncContext: address := db\redis\hiredis\redisAsyncConnectWithOptions(options)
  int: hasAddress := address != 0
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  **C implementation:** [async.c:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.c&lang=en#line-172)

  Source: [async.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.h&lang=en#line-118) · [LMX adapter: db.lm2:20155](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-20155) · [async.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.h&lang=en#line-119) · [LMX adapter: db.lm2:20155](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-20155)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_6ec48896532c5ceb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Asynchronous I/O](https://en.wikipedia.org/wiki/Asynchronous_I/O) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [C source: async.h:119 (hiredis: redisAsyncConnectWithOptions)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.h&lang=en#line-119) · [LMX adapter: db.lm2:20155](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-20155)

- [`db\redis\redisAsyncDisconnect`](../../docs/core_catalog/bindings/db.lm2#L20257)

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

  This example uses Redis at 127.0.0.1:6379. The last argument supplies the value for SET. Example license — BSD-3-Clause.

  **Call shape [`redisAsyncDisconnect`](../../docs/core_catalog/bindings/db.lm2#L20257):**

  ```lm2
  db\redis\hiredis\redisAsyncDisconnect(input_ac)
  ```

  **C implementation:** [async.c:460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.c&lang=en#line-460)

  Source: [async.c:454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.c&lang=en#line-454) · [async.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.h&lang=en#line-131) · [LMX adapter: db.lm2:20249](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-20249)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_58e2fd3c29629174).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Asynchronous I/O](https://en.wikipedia.org/wiki/Asynchronous_I/O) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [C source: async.h:131 (hiredis: redisAsyncDisconnect)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.h&lang=en#line-131) · [LMX adapter: db.lm2:20249](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-20249)

- [`db\redis\redisAsyncHandleTimeout`](../../docs/core_catalog/bindings/db.lm2#L20276)

  **Call shape [`redisAsyncHandleTimeout`](../../docs/core_catalog/bindings/db.lm2#L20276):**

  ```lm2
  db\redis\hiredis\redisAsyncHandleTimeout(input_ac)
  ```

  **C implementation:** [async.c:776](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.c&lang=en#line-776)

  Source: [async.h:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.h&lang=en#line-137) · [LMX adapter: db.lm2:20249](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-20249)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_4c8f658626d0a607).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Asynchronous I/O](https://en.wikipedia.org/wiki/Asynchronous_I/O) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [C source: async.h:137 (hiredis: redisAsyncHandleTimeout)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.h&lang=en#line-137) · [LMX adapter: db.lm2:20249](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-20249)

- [`db\redis\redisAsyncSetConnectCallback`](../../docs/core_catalog/bindings/db.lm2#L18543)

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

  This example uses Redis at 127.0.0.1:6379. The last argument supplies the value for SET. Example license — BSD-3-Clause.

  **Call shape [`redisAsyncSetConnectCallback`](../../docs/core_catalog/bindings/db.lm2#L18543):**

  ```lm2
  db\redis\hiredis\redisAsyncSetConnectCallback(input_ac input_fn)
  ```

  **C implementation:** [async.c:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.c&lang=en#line-252)

  Source: [async.h:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.h&lang=en#line-125) · [LMX adapter: db.lm2:18536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18536) · [example-poll.c:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fhiredis%2Fexamples%2Fexample-poll.c&lang=en#line-53)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_ef18b315062a682b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Asynchronous I/O](https://en.wikipedia.org/wiki/Asynchronous_I/O) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [C source: async.h:125 (hiredis: redisAsyncSetConnectCallback)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.h&lang=en#line-125) · [LMX adapter: db.lm2:18536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18536)

- [`db\redis\redisAsyncSetConnectCallbackNC`](../../docs/core_catalog/bindings/db.lm2#L18555)

  **Call shape [`redisAsyncSetConnectCallbackNC`](../../docs/core_catalog/bindings/db.lm2#L18555):**

  ```lm2
  db\redis\hiredis\redisAsyncSetConnectCallbackNC(input_ac input_fn)
  ```

  **C implementation:** [async.c:256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.c&lang=en#line-256)

  Source: [async.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.h&lang=en#line-126) · [LMX adapter: db.lm2:18548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18548)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_dd0ed4396cfc86f6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Asynchronous I/O](https://en.wikipedia.org/wiki/Asynchronous_I/O) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [C source: async.h:126 (hiredis: redisAsyncSetConnectCallbackNC)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.h&lang=en#line-126) · [LMX adapter: db.lm2:18548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18548)

- [`db\redis\redisAsyncSetDisconnectCallback`](../../docs/core_catalog/bindings/db.lm2#L18567)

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

  This example uses Redis at 127.0.0.1:6379. The last argument supplies the value for SET. Example license — BSD-3-Clause.

  **Call shape [`redisAsyncSetDisconnectCallback`](../../docs/core_catalog/bindings/db.lm2#L18567):**

  ```lm2
  db\redis\hiredis\redisAsyncSetDisconnectCallback(input_ac input_fn)
  ```

  **C implementation:** [async.c:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.c&lang=en#line-260)

  Source: [async.h:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.h&lang=en#line-127) · [LMX adapter: db.lm2:18560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18560) · [example-poll.c:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fhiredis%2Fexamples%2Fexample-poll.c&lang=en#line-54)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_06aaf1ab1be2401e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Asynchronous I/O](https://en.wikipedia.org/wiki/Asynchronous_I/O) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [C source: async.h:127 (hiredis: redisAsyncSetDisconnectCallback)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.h&lang=en#line-127) · [LMX adapter: db.lm2:18560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18560)

- [`db\redis\redisAsyncSetTimeout`](../../docs/core_catalog/bindings/db.lm2#L18616)

  **Call shape [`redisAsyncSetTimeout`](../../docs/core_catalog/bindings/db.lm2#L18616):**

  ```lm2
  db\redis\hiredis\redisAsyncSetTimeout(input_ac input_tv)
  ```

  **C implementation:** [async.c:1017](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.c&lang=en#line-1017)

  Source: [async.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.h&lang=en#line-130) · [LMX adapter: db.lm2:18608](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18608)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_2e09b5ef036246fd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Asynchronous I/O](https://en.wikipedia.org/wiki/Asynchronous_I/O) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [C source: async.h:130 (hiredis: redisAsyncSetTimeout)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.h&lang=en#line-130) · [LMX adapter: db.lm2:18608](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18608)

- [`db\redis\redisConnectUnixWithTimeout`](../../docs/core_catalog/bindings/db.lm2#L17921)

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

  Supply a Redis host and port or a Unix socket. The default address is 127.0.0.1:6379. Example license — BSD-3-Clause.

  **Call shape [`redisConnectUnixWithTimeout`](../../docs/core_catalog/bindings/db.lm2#L17921):**

  ```lm2
  db\redis\hiredis\redisConnectUnixWithTimeout(input_path input_tv)
  ```

  **C implementation:** [hiredis.c:929](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=en#line-929)

  Source: [hiredis.h:308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=en#line-308) · [LMX adapter: db.lm2:17913](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17913) · [example.c:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fhiredis%2Fexamples%2Fexample.c&lang=en#line-76)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_3b8a2746a2ea4b2f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [C source: hiredis.h:308 (hiredis: redisConnectUnixWithTimeout)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=en#line-308) · [LMX adapter: db.lm2:17913](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17913)

- [`db\redis\redisConnectWithTimeout`](../../docs/core_catalog/bindings/db.lm2#L18028)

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

  Supply a Redis host and port or a Unix socket. The default address is 127.0.0.1:6379. Example license — BSD-3-Clause.

  **Call shape [`redisConnectWithTimeout`](../../docs/core_catalog/bindings/db.lm2#L18028):**

  ```lm2
  db\redis\hiredis\redisConnectWithTimeout(input_ip input_port input_tv)
  ```

  **C implementation:** [hiredis.c:891](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=en#line-891)

  Source: [hiredis.h:301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=en#line-301) · [LMX adapter: db.lm2:18018](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18018) · [example.c:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fhiredis%2Fexamples%2Fexample.c&lang=en#line-78)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_13bae3d6d987b06a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [C source: hiredis.h:301 (hiredis: redisConnectWithTimeout)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=en#line-301) · [LMX adapter: db.lm2:18018](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18018)

- [`db\redis\redisContextSetTcpUserTimeout`](../../docs/core_catalog/bindings/db.lm2#L18894)

  **Call shape [`redisContextSetTcpUserTimeout`](../../docs/core_catalog/bindings/db.lm2#L18894):**

  ```lm2
  db\redis\hiredis\redisContextSetTcpUserTimeout(input_c input_timeout)
  ```

  **C implementation:** [net.c:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fnet.c&lang=en#line-265)

  Source: [net.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fnet.h&lang=en#line-55) · [LMX adapter: db.lm2:18887](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18887)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_b9af3248c2275f09).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisContextSetTimeout`](../../docs/core_catalog/bindings/db.lm2#L18725)

  **Call shape [`redisContextSetTimeout`](../../docs/core_catalog/bindings/db.lm2#L18725):**

  ```lm2
  db\redis\hiredis\redisContextSetTimeout(input_c input_tv)
  ```

  **C implementation:** [net.c:455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fnet.c&lang=en#line-455)

  Source: [net.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fnet.h&lang=en#line-45) · [LMX adapter: db.lm2:18717](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18717)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_08d3713f7c867bd6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisLibevSetTimeout`](../../docs/core_catalog/bindings/db.lm2#L18235)

  **Call shape [`redisLibevSetTimeout`](../../docs/core_catalog/bindings/db.lm2#L18235):**

  ```lm2
  db\redis\hiredis\redisLibevSetTimeout(input_privdata input_tv)
  ```

  **Implementation in header:** [libev.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibev.h&lang=en#line-136) · [LMX adapter: db.lm2:18228](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18228)

  Source: [libev.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibev.h&lang=en#line-136) · [LMX adapter: db.lm2:18228](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18228)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_54cea881b9a358c0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisLibevTimeout`](../../docs/core_catalog/bindings/db.lm2#L18141)

  **Call shape [`redisLibevTimeout`](../../docs/core_catalog/bindings/db.lm2#L18141):**

  ```lm2
  db\redis\hiredis\redisLibevTimeout(input_timer input_revents)
  ```

  **Implementation in header:** [libev.h:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibev.h&lang=en#line-127) · [LMX adapter: db.lm2:18135](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18135)

  Source: [libev.h:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibev.h&lang=en#line-127) · [LMX adapter: db.lm2:18135](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18135)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_b3e309904b2c4613).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisLibeventSetTimeout`](../../docs/core_catalog/bindings/db.lm2#L18242)

  **Call shape [`redisLibeventSetTimeout`](../../docs/core_catalog/bindings/db.lm2#L18242):**

  ```lm2
  db\redis\hiredis\redisLibeventSetTimeout(input_privdata input_tv)
  ```

  **Implementation in header:** [libevent.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibevent.h&lang=en#line-138) · [LMX adapter: db.lm2:18228](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18228)

  Source: [libevent.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibevent.h&lang=en#line-138) · [LMX adapter: db.lm2:18228](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18228)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_11c24d239d2f500f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisLibhvSetTimeout`](../../docs/core_catalog/bindings/db.lm2#L18249)

  **Call shape [`redisLibhvSetTimeout`](../../docs/core_catalog/bindings/db.lm2#L18249):**

  ```lm2
  db\redis\hiredis\redisLibhvSetTimeout(input_privdata input_tv)
  ```

  **Implementation in header:** [libhv.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibhv.h&lang=en#line-62) · [LMX adapter: db.lm2:18228](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18228)

  Source: [libhv.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibhv.h&lang=en#line-62) · [LMX adapter: db.lm2:18228](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18228)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_078c112a5b96652b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisLibhvTimeout`](../../docs/core_catalog/bindings/db.lm2#L20221)

  **Call shape [`redisLibhvTimeout`](../../docs/core_catalog/bindings/db.lm2#L20221):**

  ```lm2
  db\redis\hiredis\redisLibhvTimeout(input_timer)
  ```

  **Implementation in header:** [libhv.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibhv.h&lang=en#line-57) · [LMX adapter: db.lm2:20217](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-20217)

  Source: [libhv.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibhv.h&lang=en#line-57) · [LMX adapter: db.lm2:20217](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-20217)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_f74289522acbe4c3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisLibsdeventSetTimeout`](../../docs/core_catalog/bindings/db.lm2#L18274)

  **Call shape [`redisLibsdeventSetTimeout`](../../docs/core_catalog/bindings/db.lm2#L18274):**

  ```lm2
  db\redis\hiredis\redisLibsdeventSetTimeout(input_userdata input_tv)
  ```

  **Implementation in header:** [libsdevent.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibsdevent.h&lang=en#line-136) · [LMX adapter: db.lm2:18267](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18267)

  Source: [libsdevent.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibsdevent.h&lang=en#line-136) · [LMX adapter: db.lm2:18267](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18267)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_9ed609415ae2b81f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisLibsdeventTimeoutHandler`](../../docs/core_catalog/bindings/db.lm2#L19021)

  **Call shape [`redisLibsdeventTimeoutHandler`](../../docs/core_catalog/bindings/db.lm2#L19021):**

  ```lm2
  db\redis\hiredis\redisLibsdeventTimeoutHandler(input_s input_usec input_userdata)
  ```

  **Implementation in header:** [libsdevent.h:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibsdevent.h&lang=en#line-31) · [LMX adapter: db.lm2:19012](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19012)

  Source: [libsdevent.h:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibsdevent.h&lang=en#line-31) · [LMX adapter: db.lm2:19012](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19012)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_02bca6d5c05d6513).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisLibuvSetTimeout`](../../docs/core_catalog/bindings/db.lm2#L18256)

  **Call shape [`redisLibuvSetTimeout`](../../docs/core_catalog/bindings/db.lm2#L18256):**

  ```lm2
  db\redis\hiredis\redisLibuvSetTimeout(input_privdata input_tv)
  ```

  **Implementation in header:** [libuv.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibuv.h&lang=en#line-114) · [LMX adapter: db.lm2:18228](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18228)

  Source: [libuv.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibuv.h&lang=en#line-114) · [LMX adapter: db.lm2:18228](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18228)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_2525806e8b941f68).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisLibuvTimeout`](../../docs/core_catalog/bindings/db.lm2#L19106)

  **Call shape [`redisLibuvTimeout`](../../docs/core_catalog/bindings/db.lm2#L19106):**

  ```lm2
  db\redis\hiredis\redisLibuvTimeout(input_timer input_status)
  ```

  **Implementation in header:** [libuv.h:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibuv.h&lang=en#line-105) · [LMX adapter: db.lm2:19100](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19100)

  Source: [libuv.h:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibuv.h&lang=en#line-105) · [LMX adapter: db.lm2:19100](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19100)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_51f37cf36ff3fa1f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisModuleSetTimeout`](../../docs/core_catalog/bindings/db.lm2#L18263)

  **Call shape [`redisModuleSetTimeout`](../../docs/core_catalog/bindings/db.lm2#L18263):**

  ```lm2
  db\redis\hiredis\redisModuleSetTimeout(input_privdata input_tv)
  ```

  **Implementation in header:** [redismoduleapi.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fredismoduleapi.h&lang=en#line-92) · [LMX adapter: db.lm2:18228](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18228)

  Source: [redismoduleapi.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fredismoduleapi.h&lang=en#line-92) · [LMX adapter: db.lm2:18228](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18228)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_a9e5f631d07221ae).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisModuleTimeout`](../../docs/core_catalog/bindings/db.lm2#L18181)

  **Call shape [`redisModuleTimeout`](../../docs/core_catalog/bindings/db.lm2#L18181):**

  ```lm2
  db\redis\hiredis\redisModuleTimeout(input_ctx input_privdata)
  ```

  **Implementation in header:** [redismoduleapi.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fredismoduleapi.h&lang=en#line-84) · [LMX adapter: db.lm2:18175](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18175)

  Source: [redismoduleapi.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fredismoduleapi.h&lang=en#line-84) · [LMX adapter: db.lm2:18175](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18175)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_5e9bf1dc624607b2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisSetTcpUserTimeout`](../../docs/core_catalog/bindings/db.lm2#L18901)

  Set the socket option TCP_USER_TIMEOUT.

  **Call shape [`redisSetTcpUserTimeout`](../../docs/core_catalog/bindings/db.lm2#L18901):**

  ```lm2
  db\redis\hiredis\redisSetTcpUserTimeout(input_c input_timeout)
  ```

  **C implementation:** [hiredis.c:967](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=en#line-967)

  Source: [hiredis.c:966](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=en#line-966) · [hiredis.h:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=en#line-327) · [LMX adapter: db.lm2:18887](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18887)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_fab36c0cf739fdb4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [C source: hiredis.h:327 (hiredis: redisSetTcpUserTimeout)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=en#line-327) · [LMX adapter: db.lm2:18887](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18887)

- [`db\redis\redisSetTimeout`](../../docs/core_catalog/bindings/db.lm2#L18733)

  Set read/write timeout on a blocking socket.

  **Call shape [`redisSetTimeout`](../../docs/core_catalog/bindings/db.lm2#L18733):**

  ```lm2
  db\redis\hiredis\redisSetTimeout(input_c input_tv)
  ```

  **C implementation:** [hiredis.c:951](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=en#line-951)

  Source: [hiredis.c:950](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=en#line-950) · [hiredis.h:324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=en#line-324) · [LMX adapter: db.lm2:18717](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18717)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_88032263b64c4a77).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [C source: hiredis.h:324 (hiredis: redisSetTimeout)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=en#line-324) · [LMX adapter: db.lm2:18717](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18717)

### Creating and configuring connections

| Arguments | Meaning and use |
| --- | --- |
| `c`, `redis_ssl_ctx` | The selected API object: synchronous/asynchronous client, RESP reader, APR Redis client/server or iterator. It retains state between calls. |
| `ip`, `port`, `source_addr`, `path`, `fd` | A server/local address or Unix-socket path. fd/sockfd supplies an open socket; addrlen specifies the address-structure size. |
| `options` | Connection/wait settings. tv/timeout uses the time representation defined by the API, interval_ms uses milliseconds and usec uses microseconds; event masks select reads/writes. |

- [`db\redis\redisCheckConnectDone`](../../docs/core_catalog/bindings/db.lm2#L18808)

  **Call shape [`redisCheckConnectDone`](../../docs/core_catalog/bindings/db.lm2#L18808):**

  ```lm2
  db\redis\hiredis\redisCheckConnectDone(input_c input_completed)
  ```

  **C implementation:** [net.c:375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fnet.c&lang=en#line-375)

  Source: [net.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fnet.h&lang=en#line-52) · [LMX adapter: db.lm2:18801](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18801)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_5f8b85a8c33b2c87).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisConnect`](../../docs/core_catalog/bindings/db.lm2#L17946)

  Connect to a Redis instance. On error the field error in the returned context will be set to the return value of the error function. When no set of reply functions is given, the default set will be used.

  **Call shape [`redisConnect`](../../docs/core_catalog/bindings/db.lm2#L17946):**

  ```lm2
  db\redis\hiredis\redisConnect(input_ip input_port)
  ```

  **C implementation:** [hiredis.c:885](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=en#line-885)

  Source: [hiredis.c:882](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=en#line-882) · [hiredis.h:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=en#line-300) · [LMX adapter: db.lm2:17937](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17937)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_0f369f836396b201).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [C source: hiredis.h:300 (hiredis: redisConnect)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=en#line-300) · [LMX adapter: db.lm2:17937](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17937)

- [`db\redis\redisConnectBindNonBlock`](../../docs/core_catalog/bindings/db.lm2#L17986)

  **Call shape [`redisConnectBindNonBlock`](../../docs/core_catalog/bindings/db.lm2#L17986):**

  ```lm2
  db\redis\hiredis\redisConnectBindNonBlock(input_ip input_port input_source_addr)
  ```

  **C implementation:** [hiredis.c:905](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=en#line-905)

  Source: [hiredis.h:303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=en#line-303) · [LMX adapter: db.lm2:17977](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17977)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_8056b9b91dddc767).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [C source: hiredis.h:303 (hiredis: redisConnectBindNonBlock)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=en#line-303) · [LMX adapter: db.lm2:17977](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17977)

- [`db\redis\redisConnectBindNonBlockWithReuse`](../../docs/core_catalog/bindings/db.lm2#L17993)

  **Call shape [`redisConnectBindNonBlockWithReuse`](../../docs/core_catalog/bindings/db.lm2#L17993):**

  ```lm2
  db\redis\hiredis\redisConnectBindNonBlockWithReuse(input_ip input_port input_source_addr)
  ```

  **C implementation:** [hiredis.c:914](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=en#line-914)

  Source: [hiredis.h:305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=en#line-305) · [LMX adapter: db.lm2:17977](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17977)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_99d77ffa2485b14b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [C source: hiredis.h:305 (hiredis: redisConnectBindNonBlockWithReuse)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=en#line-305) · [LMX adapter: db.lm2:17977](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17977)

- [`db\redis\redisConnectFd`](../../docs/core_catalog/bindings/db.lm2#L19676)

  **Call shape [`redisConnectFd`](../../docs/core_catalog/bindings/db.lm2#L19676):**

  ```lm2
  db\redis\hiredis\redisConnectFd(input_fd)
  ```

  **C implementation:** [hiredis.c:943](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=en#line-943)

  Source: [hiredis.h:310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=en#line-310) · [LMX adapter: db.lm2:19671](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19671)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_94582831454d18d9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [C source: hiredis.h:310 (hiredis: redisConnectFd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=en#line-310) · [LMX adapter: db.lm2:19671](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19671)

- [`db\redis\redisConnectNonBlock`](../../docs/core_catalog/bindings/db.lm2#L17952)

  **Call shape [`redisConnectNonBlock`](../../docs/core_catalog/bindings/db.lm2#L17952):**

  ```lm2
  db\redis\hiredis\redisConnectNonBlock(input_ip input_port)
  ```

  **C implementation:** [hiredis.c:898](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=en#line-898)

  Source: [hiredis.h:302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=en#line-302) · [LMX adapter: db.lm2:17937](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17937)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_2df90ea392573b13).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [C source: hiredis.h:302 (hiredis: redisConnectNonBlock)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=en#line-302) · [LMX adapter: db.lm2:17937](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17937)

- [`db\redis\redisConnectUnix`](../../docs/core_catalog/bindings/db.lm2#L17345)

  **Call shape [`redisConnectUnix`](../../docs/core_catalog/bindings/db.lm2#L17345):**

  ```lm2
  db\redis\hiredis\redisConnectUnix(input_path)
  ```

  **C implementation:** [hiredis.c:923](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=en#line-923)

  Source: [hiredis.h:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=en#line-307) · [LMX adapter: db.lm2:17340](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17340)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_7eb0d7c9a7b51076).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [C source: hiredis.h:307 (hiredis: redisConnectUnix)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=en#line-307) · [LMX adapter: db.lm2:17340](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17340)

- [`db\redis\redisConnectUnixNonBlock`](../../docs/core_catalog/bindings/db.lm2#L17350)

  **Call shape [`redisConnectUnixNonBlock`](../../docs/core_catalog/bindings/db.lm2#L17350):**

  ```lm2
  db\redis\hiredis\redisConnectUnixNonBlock(input_path)
  ```

  **C implementation:** [hiredis.c:936](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=en#line-936)

  Source: [hiredis.h:309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=en#line-309) · [LMX adapter: db.lm2:17340](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17340)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_9e08f133778f5b47).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [C source: hiredis.h:309 (hiredis: redisConnectUnixNonBlock)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=en#line-309) · [LMX adapter: db.lm2:17340](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17340)

- [`db\redis\redisConnectWithOptions`](../../docs/core_catalog/bindings/db.lm2#L20172)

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

  Use an isolated Redis 6 or later instance with RESP3 and no required TLS or authentication. This example changes `key:*` entries. Example license — BSD-3-Clause.

  **Call shape [`redisConnectWithOptions`](../../docs/core_catalog/bindings/db.lm2#L20172):**

  ```lm2
  db\redis\hiredis\redisConnectWithOptions(input_options)
  ```

  **C implementation:** [hiredis.c:815](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=en#line-815)

  Source: [hiredis.h:299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=en#line-299) · [LMX adapter: db.lm2:20166](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-20166) · [example-push.c:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fhiredis%2Fexamples%2Fexample-push.c&lang=en#line-130)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_56cc03626d7bd5c0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [C source: hiredis.h:299 (hiredis: redisConnectWithOptions)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=en#line-299) · [LMX adapter: db.lm2:20166](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-20166)

- [`db\redis\redisInitiateSSL`](../../docs/core_catalog/bindings/db.lm2#L18882)

  Initiate SSL/TLS negotiation on a provided OpenSSL SSL object.

  **Call shape [`redisInitiateSSL`](../../docs/core_catalog/bindings/db.lm2#L18882):**

  ```lm2
  db\redis\hiredis\redisInitiateSSL(input_c input_ssl)
  ```

  **C implementation:** [ssl.c:499](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fssl.c&lang=en#line-499)

  Source: [hiredis_ssl.h:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis_ssl.h&lang=en#line-171) · [LMX adapter: db.lm2:18874](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18874) · [hiredis_ssl.h:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis_ssl.h&lang=en#line-175) · [LMX adapter: db.lm2:18874](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18874)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_881242c51dc4465a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisInitiateSSLWithContext`](../../docs/core_catalog/bindings/db.lm2#L18847)

  Initiate SSL on an existing redisContext.

  **Call shape [`redisInitiateSSLWithContext`](../../docs/core_catalog/bindings/db.lm2#L18847):**

  ```lm2
  db\redis\hiredis\redisInitiateSSLWithContext(input_c input_redis_ssl_ctx)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This is similar to redisInitiateSSL() but does not require the caller
  to directly interact with OpenSSL, and instead uses a redisSSLContext
  previously created using redisCreateSSLContext().

  A wrapper around redisSSLConnect() for users who use redisSSLContext and don't
  manage their own SSL objects.

  </details>

  **C implementation:** [ssl.c:508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fssl.c&lang=en#line-508)

  Source: [ssl.c:503](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fssl.c&lang=en#line-503) · [hiredis_ssl.h:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis_ssl.h&lang=en#line-161) · [LMX adapter: db.lm2:18838](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18838)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_bbf6dab8cef20c5c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisReconnect`](../../docs/core_catalog/bindings/db.lm2#L20320)

  Reconnect the given context using the saved information.

  **Call shape [`redisReconnect`](../../docs/core_catalog/bindings/db.lm2#L20320):**

  ```lm2
  db\redis\hiredis\redisReconnect(input_c)
  ```

  <a id="worked-capi_44152a5735857fa5"></a>
  **LMX example · `redisReconnect`**

  Compare the result of `redisReconnect` with a reference value `expected` of the same type.

  ```lm2
  int: observed := db\redis\hiredis\redisReconnect(c), matches := observed = expected
  ```

  The call runs once. On a mismatch both the actual and expected values remain available.

  <details>
  <summary>Details from the library documentation</summary>

  This re-uses the exact same connect options as in the initial connection.
  host, ip (or path), timeout and bind address are reused,
  flags are used unmodified from the existing context.

  Returns REDIS_OK on successful connect or REDIS_ERR otherwise.

  </details>

  **C implementation:** [hiredis.c:771](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=en#line-771)

  Source: [hiredis.h:312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=en#line-312) · [LMX adapter: db.lm2:20296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-20296) · [hiredis.h:321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=en#line-321) · [LMX adapter: db.lm2:20296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-20296)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_44152a5735857fa5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [C source: hiredis.h:321 (hiredis: redisReconnect)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=en#line-321) · [LMX adapter: db.lm2:20296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-20296)

### Transport and event-loop integration

| Arguments | Meaning and use |
| --- | --- |
| `c`, `redis_ssl_ctx` | The selected API object: synchronous/asynchronous client, RESP reader, APR Redis client/server or iterator. It retains state between calls. |
| `addr`, `port`, `sockfd`, `addrlen`, `source_addr`, `path` | A server/local address or Unix-socket path. fd/sockfd supplies an open socket; addrlen specifies the address-structure size. |
| `timeout`, `options` | Connection/wait settings. tv/timeout uses the time representation defined by the API, interval_ms uses milliseconds and usec uses microseconds; event masks select reads/writes. |
| `error`, `cacert_filename`, `capath`, `cert_filename`, `private_key_filename`, `server_name` | Trusted-certificate files, client certificate/key and the server name to verify; error receives TLS-configuration diagnostics. |

- [`db\redis\redisContextConnectBindTcp`](../../docs/core_catalog/bindings/db.lm2#L18650)

  **Call shape [`redisContextConnectBindTcp`](../../docs/core_catalog/bindings/db.lm2#L18650):**

  ```lm2
  db\redis\hiredis\redisContextConnectBindTcp(input_c input_addr input_port input_timeout input_source_addr)
  ```

  **C implementation:** [net.c:701](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fnet.c&lang=en#line-701)

  Source: [net.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fnet.h&lang=en#line-47) · [LMX adapter: db.lm2:18637](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18637)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_2d3ce92b3f6ff183).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisContextConnectTcp`](../../docs/core_catalog/bindings/db.lm2#L18632)

  **Call shape [`redisContextConnectTcp`](../../docs/core_catalog/bindings/db.lm2#L18632):**

  ```lm2
  db\redis\hiredis\redisContextConnectTcp(input_c input_addr input_port input_timeout)
  ```

  **C implementation:** [net.c:696](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fnet.c&lang=en#line-696)

  Source: [net.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fnet.h&lang=en#line-46) · [LMX adapter: db.lm2:18621](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18621)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_755dc136337c847d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisContextConnectUnix`](../../docs/core_catalog/bindings/db.lm2#L18664)

  **Call shape [`redisContextConnectUnix`](../../docs/core_catalog/bindings/db.lm2#L18664):**

  ```lm2
  db\redis\hiredis\redisContextConnectUnix(input_c input_path input_timeout)
  ```

  **C implementation:** [net.c:707](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fnet.c&lang=en#line-707)

  Source: [net.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fnet.h&lang=en#line-50) · [LMX adapter: db.lm2:18655](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18655)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_c80eaa03ef3b2bda).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisCreateSSLContext`](../../docs/core_catalog/bindings/db.lm2#L17820)

  Helper function to initialize an OpenSSL context that can be used to initiate SSL connections.

  **Call shape [`redisCreateSSLContext`](../../docs/core_catalog/bindings/db.lm2#L17820):**

  ```lm2
  db\redis\hiredis\redisCreateSSLContext(input_cacert_filename input_capath input_cert_filename input_private_key_filename input_server_name input_error)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  cacert_filename is an optional name of a CA certificate/bundle file to load
  and use for validation.

  capath is an optional directory path where trusted CA certificate files are
  stored in an OpenSSL-compatible structure.

  cert_filename and private_key_filename are optional names of a client side
  certificate and private key files to use for authentication. They need to
  be both specified or omitted.

  server_name is an optional and will be used as a server name indication
  (SNI) TLS extension. Note that it is NOT matched against the certificate
  the peer presents: to bind the connection to a specific peer identity, use
  redisCreateSSLContextWithOptions() with the verify_name option.

  If error is non-null, it will be populated in case the context creation fails
  (returning a NULL).

  redisSSLContext helper context initialization.

  </details>

  **C implementation:** [ssl.c:251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fssl.c&lang=en#line-251)

  Source: [ssl.c:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fssl.c&lang=en#line-247) · [hiredis_ssl.h:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis_ssl.h&lang=en#line-117) · [LMX adapter: db.lm2:17808](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17808)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_128bca8e69906960).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisCreateSSLContextWithOptions`](../../docs/core_catalog/bindings/db.lm2#L18942)

  Helper function to initialize an OpenSSL context that can be used to initiate SSL connections. This is a more extensible version of redisCreateSSLContext().

  **Call shape [`redisCreateSSLContextWithOptions`](../../docs/core_catalog/bindings/db.lm2#L18942):**

  ```lm2
  db\redis\hiredis\redisCreateSSLContextWithOptions(input_options input_error)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  options contains a structure of SSL options to use.

  If error is non-null, it will be populated in case the context creation fails
  (returning a NULL).

  </details>

  **C implementation:** [ssl.c:312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fssl.c&lang=en#line-312)

  Source: [hiredis_ssl.h:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis_ssl.h&lang=en#line-144) · [LMX adapter: db.lm2:18932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18932) · [hiredis_ssl.h:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis_ssl.h&lang=en#line-153) · [LMX adapter: db.lm2:18932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18932)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_45a93c32c3d73347).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisFreeSSLContext`](../../docs/core_catalog/bindings/db.lm2#L20407)

  Free a previously created OpenSSL context.

  **Call shape [`redisFreeSSLContext`](../../docs/core_catalog/bindings/db.lm2#L20407):**

  ```lm2
  db\redis\hiredis\redisFreeSSLContext(input_redis_ssl_ctx)
  ```

  **C implementation:** [ssl.c:228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fssl.c&lang=en#line-228)

  Source: [hiredis_ssl.h:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis_ssl.h&lang=en#line-156) · [LMX adapter: db.lm2:20401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-20401) · [hiredis_ssl.h:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis_ssl.h&lang=en#line-159) · [LMX adapter: db.lm2:20401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-20401)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_fbc98851836ec6dd).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisInitOpenSSL`](../../docs/core_catalog/bindings/db.lm2#L19539)

  Helper function to initialize the OpenSSL library.

  **Call shape [`redisInitOpenSSL`](../../docs/core_catalog/bindings/db.lm2#L19539):**

  ```lm2
  db\redis\hiredis\redisInitOpenSSL()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  OpenSSL requires one-time initialization before it can be used. Callers should
  call this function only once, and only if OpenSSL is not directly initialized
  elsewhere.

  </details>

  **C implementation:** [ssl.c:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fssl.c&lang=en#line-188)

  Source: [hiredis_ssl.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis_ssl.h&lang=en#line-108) · [LMX adapter: db.lm2:19533](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19533) · [hiredis_ssl.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis_ssl.h&lang=en#line-115) · [LMX adapter: db.lm2:19533](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19533)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_5b6ff81e5e32a64c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisSSLContextGetError`](../../docs/core_catalog/bindings/db.lm2#L19783)

  Return the error message corresponding with the specified error code.

  **Call shape [`redisSSLContextGetError`](../../docs/core_catalog/bindings/db.lm2#L19783):**

  ```lm2
  db\redis\hiredis\redisSSLContextGetError(input_error)
  ```

  <a id="worked-capi_568167b3f322b8d6"></a>
  **LMX example · `redisSSLContextGetError`**

  Save the address returned by `redisSSLContextGetError` and check it before accessing the data.

  ```lm2
  const: @char: address := db\redis\hiredis\redisSSLContextGetError(givenError)
  int: hasAddress := address != 0
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  <details>
  <summary>Details from the library documentation</summary>

  redisSSLContext helper context destruction.

  </details>

  **C implementation:** [ssl.c:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fssl.c&lang=en#line-202)

  Source: [ssl.c:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fssl.c&lang=en#line-198) · [hiredis_ssl.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis_ssl.h&lang=en#line-102) · [LMX adapter: db.lm2:19777](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19777)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_568167b3f322b8d6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\win32_bind`](../../docs/core_catalog/bindings/db.lm2#L17782)

  **Call shape [`win32_bind`](../../docs/core_catalog/bindings/db.lm2#L17782):**

  ```lm2
  db\redis\hiredis\win32_bind(input_sockfd input_addr input_addrlen)
  ```

  **C implementation:** [sockcompat.c:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsockcompat.c&lang=en#line-171)

  Source: [sockcompat.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsockcompat.h&lang=en#line-65) · [LMX adapter: db.lm2:17773](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17773)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_d8ac9ee770ed0bec).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\win32_connect`](../../docs/core_catalog/bindings/db.lm2#L17789)

  **Call shape [`win32_connect`](../../docs/core_catalog/bindings/db.lm2#L17789):**

  ```lm2
  db\redis\hiredis\win32_connect(input_sockfd input_addr input_addrlen)
  ```

  **C implementation:** [sockcompat.c:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsockcompat.c&lang=en#line-177)

  Source: [sockcompat.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsockcompat.h&lang=en#line-66) · [LMX adapter: db.lm2:17773](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17773)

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

  Source: [hiredis.h:347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=en#line-347) · [LMX description: databases_hiredis.lmx:314](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_hiredis.lmx&lang=en#line-314)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_17e4234e0279bd7a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [C source: hiredis.h:347 (hiredis: redisAppendCommand)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=en#line-347) · [LMX description: databases_hiredis.lmx:314](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_hiredis.lmx&lang=en#line-314)

- [`db\redis\redisAppendCommandArgv`](../../docs/core_catalog/bindings/db.lm2#L18767)

  **Call shape [`redisAppendCommandArgv`](../../docs/core_catalog/bindings/db.lm2#L18767):**

  ```lm2
  db\redis\hiredis\redisAppendCommandArgv(input_c input_argc input_argv input_argvlen)
  ```

  **C implementation:** [hiredis.c:1170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=en#line-1170)

  Source: [hiredis.h:348](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=en#line-348) · [LMX adapter: db.lm2:18756](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18756)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_61a4b4b1d14d8b7a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [C source: hiredis.h:348 (hiredis: redisAppendCommandArgv)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=en#line-348) · [LMX adapter: db.lm2:18756](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18756)

- [`db\redis\redisAppendFormattedCommand`](../../docs/core_catalog/bindings/db.lm2#L18680)

  Write a formatted command to the output buffer. Use these functions in blocking mode to get a pipeline of commands.

  **Call shape [`redisAppendFormattedCommand`](../../docs/core_catalog/bindings/db.lm2#L18680):**

  ```lm2
  db\redis\hiredis\redisAppendFormattedCommand(input_c input_cmd input_len)
  ```

  **C implementation:** [hiredis.c:1129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=en#line-1129)

  Source: [hiredis.h:340](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=en#line-340) · [LMX adapter: db.lm2:18669](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18669) · [hiredis.h:342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=en#line-342) · [LMX adapter: db.lm2:18669](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18669)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_22ad5640fbe781bb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [C source: hiredis.h:342 (hiredis: redisAppendFormattedCommand)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=en#line-342) · [LMX adapter: db.lm2:18669](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18669)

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

  This example uses Redis at 127.0.0.1:6379. The last argument supplies the value for SET. Example license — BSD-3-Clause.

  **C implementation:** [async.c:985](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.c&lang=en#line-985)

  Source: [async.h:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.h&lang=en#line-144) · [LMX description: databases_hiredis.lmx:317](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_hiredis.lmx&lang=en#line-317) · [example-poll.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fhiredis%2Fexamples%2Fexample-poll.c&lang=en#line-55)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_0b1ee0ce1c286c18).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [C source: async.h:144 (hiredis: redisAsyncCommand)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.h&lang=en#line-144) · [LMX description: databases_hiredis.lmx:317](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_hiredis.lmx&lang=en#line-317)

- [`db\redis\redisAsyncCommandArgv`](../../docs/core_catalog/bindings/db.lm2#L18531)

  **Call shape [`redisAsyncCommandArgv`](../../docs/core_catalog/bindings/db.lm2#L18531):**

  ```lm2
  db\redis\hiredis\redisAsyncCommandArgv(input_ac input_fn input_privdata input_argc input_argv input_argvlen)
  ```

  **C implementation:** [async.c:994](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.c&lang=en#line-994)

  Source: [async.h:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.h&lang=en#line-145) · [LMX adapter: db.lm2:18516](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18516)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_a431c12dac94a1fb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [C source: async.h:145 (hiredis: redisAsyncCommandArgv)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.h&lang=en#line-145) · [LMX adapter: db.lm2:18516](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18516)

- [`db\redis\redisAsyncFormattedCommand`](../../docs/core_catalog/bindings/db.lm2#L18491)

  **Call shape [`redisAsyncFormattedCommand`](../../docs/core_catalog/bindings/db.lm2#L18491):**

  ```lm2
  db\redis\hiredis\redisAsyncFormattedCommand(input_ac input_fn input_privdata input_cmd input_len)
  ```

  **C implementation:** [async.c:1006](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.c&lang=en#line-1006)

  Source: [async.h:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.h&lang=en#line-146) · [LMX adapter: db.lm2:18478](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18478)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_ebf5fb4dd47db3ec).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [C source: async.h:146 (hiredis: redisAsyncFormattedCommand)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.h&lang=en#line-146) · [LMX adapter: db.lm2:18478](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18478)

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

  Supply a Redis host and port or a Unix socket. The default address is 127.0.0.1:6379. Example license — BSD-3-Clause.

  **C implementation:** [hiredis.c:1217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=en#line-1217)

  Source: [hiredis.h:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=en#line-356) · [LMX description: databases_hiredis.lmx:343](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_hiredis.lmx&lang=en#line-343) · [example.c:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fhiredis%2Fexamples%2Fexample.c&lang=en#line-91)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_180454d543fad9c2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [C source: hiredis.h:356 (hiredis: redisCommand)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=en#line-356) · [LMX description: databases_hiredis.lmx:343](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_hiredis.lmx&lang=en#line-343)

- [`db\redis\redisCommandArgv`](../../docs/core_catalog/bindings/db.lm2#L18782)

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

  Supply a Redis host and port or a Unix socket. The default address is 127.0.0.1:6379. Example license — BSD-3-Clause.

  **Call shape [`redisCommandArgv`](../../docs/core_catalog/bindings/db.lm2#L18782):**

  ```lm2
  db\redis\hiredis\redisCommandArgv(input_c input_argc input_argv input_argvlen)
  ```

  **C implementation:** [hiredis.c:1225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=en#line-1225)

  Source: [hiredis.h:357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=en#line-357) · [LMX adapter: db.lm2:18771](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18771) · [example.c:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fhiredis%2Fexamples%2Fexample.c&lang=en#line-36)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_b917bba49abc7171).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [C source: hiredis.h:357 (hiredis: redisCommandArgv)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=en#line-357) · [LMX adapter: db.lm2:18771](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18771)

- [`db\redis\redisFormatCommand`](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_2d3cb82f2fc80432)

  **Call form `redisFormatCommand`:** variadic arguments require a finite typed specialization

  **C implementation:** [hiredis.c:572](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=en#line-572)

  Source: [hiredis.h:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=en#line-141) · [LMX description: databases_hiredis.lmx:367](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_hiredis.lmx&lang=en#line-367)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_2d3cb82f2fc80432).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [C source: hiredis.h:141 (hiredis: redisFormatCommand)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=en#line-141) · [LMX description: databases_hiredis.lmx:367](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_hiredis.lmx&lang=en#line-367)

- [`db\redis\redisFormatCommandArgv`](../../docs/core_catalog/bindings/db.lm2#L18976)

  Format a command according to the Redis protocol. This function takes the number of arguments, an array with arguments and an array with their lengths. If the latter is set to NULL, strlen will be used to compute the argument lengths.

  **Call shape [`redisFormatCommandArgv`](../../docs/core_catalog/bindings/db.lm2#L18976):**

  ```lm2
  db\redis\hiredis\redisFormatCommandArgv(input_target input_argc input_argv input_argvlen)
  ```

  **C implementation:** [hiredis.c:649](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=en#line-649)

  Source: [hiredis.c:644](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=en#line-644) · [hiredis.h:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=en#line-142) · [LMX adapter: db.lm2:18962](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18962)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_b605fa0d5546549d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [C source: hiredis.h:142 (hiredis: redisFormatCommandArgv)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=en#line-142) · [LMX adapter: db.lm2:18962](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18962)

- [`db\redis\redisFormatSdsCommandArgv`](../../docs/core_catalog/bindings/db.lm2#L19052)

  Format a command according to the Redis protocol using an sds string and sdscatfmt for the processing of arguments. This function takes the number of arguments, an array with arguments and an array with their lengths. If the latter is set to NULL, strlen will be used to compute the argument lengths.

  **Call shape [`redisFormatSdsCommandArgv`](../../docs/core_catalog/bindings/db.lm2#L19052):**

  ```lm2
  db\redis\hiredis\redisFormatSdsCommandArgv(input_target input_argc input_argv input_argvlen)
  ```

  **C implementation:** [hiredis.c:593](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=en#line-593)

  Source: [hiredis.c:587](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=en#line-587) · [hiredis.h:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=en#line-143) · [LMX adapter: db.lm2:19038](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19038)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_4a84191e1a0e863d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [C source: hiredis.h:143 (hiredis: redisFormatSdsCommandArgv)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=en#line-143) · [LMX adapter: db.lm2:19038](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19038)

- [`db\redis\redisFreeCommand`](../../docs/core_catalog/bindings/db.lm2#L20150)

  **Call shape [`redisFreeCommand`](../../docs/core_catalog/bindings/db.lm2#L20150):**

  ```lm2
  db\redis\hiredis\redisFreeCommand(input_cmd)
  ```

  **C implementation:** [hiredis.c:687](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=en#line-687)

  Source: [hiredis.h:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=en#line-144) · [LMX adapter: db.lm2:20146](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-20146)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_2f2e9b9f58f0ccdd).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [C source: hiredis.h:144 (hiredis: redisFreeCommand)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=en#line-144) · [LMX adapter: db.lm2:20146](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-20146)

- [`db\redis\redisFreeSdsCommand`](../../docs/core_catalog/bindings/db.lm2#L20474)

  **Call shape [`redisFreeSdsCommand`](../../docs/core_catalog/bindings/db.lm2#L20474):**

  ```lm2
  db\redis\hiredis\redisFreeSdsCommand(input_cmd)
  ```

  <a id="worked-capi_4b805eb7ae50ca2a"></a>
  **LMX example · `redisFreeSdsCommand`**

  Finish using the resource once, even when control reaches this code repeatedly.

  ```lm2
  if: releasePending
      db\redis\hiredis\redisFreeSdsCommand(cmd)
      releasePending := 0
  ```

  The owner sets `releasePending` after acquiring the resource. A second pass with the flag cleared skips `redisFreeSdsCommand`.

  **C implementation:** [hiredis.c:640](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=en#line-640)

  Source: [hiredis.h:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=en#line-145) · [LMX adapter: db.lm2:20470](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-20470)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_4b805eb7ae50ca2a).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [C source: hiredis.h:145 (hiredis: redisFreeSdsCommand)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=en#line-145) · [LMX adapter: db.lm2:20470](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-20470)

- [`db\redis\redisvAppendCommand`](../../docs/core_catalog/bindings/db.lm2#L18695)

  Write a command to the output buffer. Use these functions in blocking mode to get a pipeline of commands.

  **Call shape [`redisvAppendCommand`](../../docs/core_catalog/bindings/db.lm2#L18695):**

  ```lm2
  db\redis\hiredis\redisvAppendCommand(input_c input_format input_ap)
  ```

  **C implementation:** [hiredis.c:1138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=en#line-1138)

  Source: [hiredis.h:344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=en#line-344) · [LMX adapter: db.lm2:18685](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18685) · [hiredis.h:346](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=en#line-346) · [LMX adapter: db.lm2:18685](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18685)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_dbfbe2817adb86ab).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [C source: hiredis.h:346 (hiredis: redisvAppendCommand)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=en#line-346) · [LMX adapter: db.lm2:18685](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18685)

- [`db\redis\redisvAsyncCommand`](../../docs/core_catalog/bindings/db.lm2#L18511)

  Command functions for an async context. Write the command to the output buffer and register the provided callback.

  **Call shape [`redisvAsyncCommand`](../../docs/core_catalog/bindings/db.lm2#L18511):**

  ```lm2
  db\redis\hiredis\redisvAsyncCommand(input_ac input_fn input_privdata input_format input_ap)
  ```

  **C implementation:** [async.c:970](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.c&lang=en#line-970)

  Source: [async.h:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.h&lang=en#line-141) · [LMX adapter: db.lm2:18496](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18496) · [async.h:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.h&lang=en#line-143) · [LMX adapter: db.lm2:18496](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18496)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_22af62533c2900ae).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [C source: async.h:143 (hiredis: redisvAsyncCommand)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.h&lang=en#line-143) · [LMX adapter: db.lm2:18496](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18496)

- [`db\redis\redisvCommand`](../../docs/core_catalog/bindings/db.lm2#L18712)

  Issue a command to Redis. In a blocking context, it is identical to calling redisAppendCommand, followed by redisGetReply. The function will return NULL if there was an error in performing the request, otherwise it will return the reply. In a non-blocking context, it is identical to calling only redisAppendCommand and will always return NULL.

  **Call shape [`redisvCommand`](../../docs/core_catalog/bindings/db.lm2#L18712):**

  ```lm2
  db\redis\hiredis\redisvCommand(input_c input_format input_ap)
  ```

  **C implementation:** [hiredis.c:1211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=en#line-1211)

  Source: [hiredis.h:350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=en#line-350) · [LMX adapter: db.lm2:18699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18699) · [hiredis.h:355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=en#line-355) · [LMX adapter: db.lm2:18699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18699)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_7574b3cb7b6069d2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [C source: hiredis.h:355 (hiredis: redisvCommand)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=en#line-355) · [LMX adapter: db.lm2:18699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18699)

- [`db\redis\redisvFormatCommand`](../../docs/core_catalog/bindings/db.lm2#L18957)

  Functions to format a command according to the protocol.

  **Call shape [`redisvFormatCommand`](../../docs/core_catalog/bindings/db.lm2#L18957):**

  ```lm2
  db\redis\hiredis\redisvFormatCommand(input_target input_format input_ap)
  ```

  **C implementation:** [hiredis.c:323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=en#line-323)

  Source: [hiredis.h:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=en#line-139) · [LMX adapter: db.lm2:18947](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18947) · [hiredis.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=en#line-140) · [LMX adapter: db.lm2:18947](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18947)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_1a0bf8e8a4c09416).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [C source: hiredis.h:140 (hiredis: redisvFormatCommand)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=en#line-140) · [LMX adapter: db.lm2:18947](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18947)

<a id="example-capi_4a84191e1a0e863d"></a>
### LMX example · `redisFormatSdsCommandArgv`

Prepare a Redis command consisting of the single word `PING`. Supply one string pointer in `words`, the value 4 in `lengths` and a null pointer slot for the output.

```lm2
PingLength:
    @db\redis\hiredis\sds: command
    const: @@char: words
    const: @size_t: lengths
    return: longlong
    run:
        int: count := 1
        return: db\redis\hiredis\redisFormatSdsCommandArgv(command count words lengths)
```

The length fields and line breaks bring the command to 14 bytes. Release the string with `redisFreeSdsCommand` when finished.

[`redisFormatSdsCommandArgv`](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_4a84191e1a0e863d) · [Reference inputs](../../docs/core_catalog/bindings/databases_hiredis.help.lm2#L74) · [Call check](../../docs/core_catalog/bindings/databases_hiredis.help.lm2#L98)

**Practical examples**

- [Parse a Redis reply in chunks](../../docs/core_catalog/bindings/help/databases_hiredis.md#scenario-more_data_hiredis_resp)

<a id="purpose-replies"></a>
## Replies and protocol parsing

The RESP parser accepts byte chunks and builds a reply tree. Numeric helpers parse textual numbers; release a reply after reading its fields.

### Parsing textual numbers

| Arguments | Meaning and use |
| --- | --- |
| `len`, `input`, `base`, `out`, `outcome`, `s`, `start`, `end` | The text range to parse, numeric base and result storage. out/outcome report the value and conversion progress; start/end bound the range. |

- [`db\redis\ffc_parse_double`](../../docs/core_catalog/bindings/db.lm2#L19455)

  **Call shape [`ffc_parse_double`](../../docs/core_catalog/bindings/db.lm2#L19455):**

  ```lm2
  db\redis\hiredis\ffc_parse_double(input_len input_input input_out)
  ```

  **Implementation in header:** [ffc.h:3265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=en#line-3265) · [LMX adapter: db.lm2:19446](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19446)

  Source: [ffc.h:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=en#line-211) · [LMX adapter: db.lm2:19446](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19446)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_40b401407505a808).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\ffc_parse_double_simple`](../../docs/core_catalog/bindings/db.lm2#L19471)

  A simplified API; the result will be 0.0 on error, not uninitialized. If outcome is null, it will not be written to

  **Call shape [`ffc_parse_double_simple`](../../docs/core_catalog/bindings/db.lm2#L19471):**

  ```lm2
  db\redis\hiredis\ffc_parse_double_simple(input_len input_input input_outcome)
  ```

  **Implementation in header:** [ffc.h:3269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=en#line-3269) · [LMX adapter: db.lm2:19460](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19460)

  Source: [ffc.h:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=en#line-206) · [LMX adapter: db.lm2:19460](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19460) · [ffc.h:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=en#line-210) · [LMX adapter: db.lm2:19460](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19460)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_1d9bc786dd3ccf3f).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\ffc_parse_float`](../../docs/core_catalog/bindings/db.lm2#L19500)

  **Call shape [`ffc_parse_float`](../../docs/core_catalog/bindings/db.lm2#L19500):**

  ```lm2
  db\redis\hiredis\ffc_parse_float(input_len input_s input_out)
  ```

  **Implementation in header:** [ffc.h:3288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=en#line-3288) · [LMX adapter: db.lm2:19491](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19491)

  Source: [ffc.h:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=en#line-262) · [LMX adapter: db.lm2:19491](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19491)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_1f91e9b907ca0bc7).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\ffc_parse_float_simple`](../../docs/core_catalog/bindings/db.lm2#L19486)

  A simplified API; the result will be 0.0 on error, not uninitialized. If outcome is null, it will not be written to

  **Call shape [`ffc_parse_float_simple`](../../docs/core_catalog/bindings/db.lm2#L19486):**

  ```lm2
  db\redis\hiredis\ffc_parse_float_simple(input_len input_s input_outcome)
  ```

  **Implementation in header:** [ffc.h:3292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=en#line-3292) · [LMX adapter: db.lm2:19475](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19475)

  Source: [ffc.h:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=en#line-257) · [LMX adapter: db.lm2:19475](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19475) · [ffc.h:261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=en#line-261) · [LMX adapter: db.lm2:19475](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19475)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_51d67e7a15bf968f).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\ffc_parse_i32`](../../docs/core_catalog/bindings/db.lm2#L19393)

  **Call shape [`ffc_parse_i32`](../../docs/core_catalog/bindings/db.lm2#L19393):**

  ```lm2
  db\redis\hiredis\ffc_parse_i32(input_len input_input input_base input_out)
  ```

  **Implementation in header:** [ffc.h:3315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=en#line-3315) · [LMX adapter: db.lm2:19382](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19382)

  Source: [ffc.h:268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=en#line-268) · [LMX adapter: db.lm2:19382](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19382)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_c414a583cbf0fbd3).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\ffc_parse_i32_simple`](../../docs/core_catalog/bindings/db.lm2#L19330)

  **Call shape [`ffc_parse_i32_simple`](../../docs/core_catalog/bindings/db.lm2#L19330):**

  ```lm2
  db\redis\hiredis\ffc_parse_i32_simple(input_len input_input input_base input_outcome)
  ```

  **Implementation in header:** [ffc.h:3346](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=en#line-3346) · [LMX adapter: db.lm2:19319](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19319)

  Source: [ffc.h:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=en#line-277) · [LMX adapter: db.lm2:19319](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19319)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_486ca6eb613bbb8b).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\ffc_parse_i64`](../../docs/core_catalog/bindings/db.lm2#L19409)

  **Call shape [`ffc_parse_i64`](../../docs/core_catalog/bindings/db.lm2#L19409):**

  ```lm2
  db\redis\hiredis\ffc_parse_i64(input_len input_input input_base input_out)
  ```

  **Implementation in header:** [ffc.h:3301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=en#line-3301) · [LMX adapter: db.lm2:19398](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19398)

  Source: [ffc.h:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=en#line-266) · [LMX adapter: db.lm2:19398](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19398)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_44a0be4da138442c).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\ffc_parse_i64_simple`](../../docs/core_catalog/bindings/db.lm2#L19347)

  A simplified API; the result will be 0 on error, not uninitialized. If outcome is null, it will not be written to

  **Call shape [`ffc_parse_i64_simple`](../../docs/core_catalog/bindings/db.lm2#L19347):**

  ```lm2
  db\redis\hiredis\ffc_parse_i64_simple(input_len input_input input_base input_outcome)
  ```

  **Implementation in header:** [ffc.h:3330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=en#line-3330) · [LMX adapter: db.lm2:19334](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19334)

  Source: [ffc.h:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=en#line-271) · [LMX adapter: db.lm2:19334](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19334) · [ffc.h:275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=en#line-275) · [LMX adapter: db.lm2:19334](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19334)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_155d64650e0de4f0).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\ffc_parse_json_number`](../../docs/core_catalog/bindings/db.lm2#L17880)

  **Call shape [`ffc_parse_json_number`](../../docs/core_catalog/bindings/db.lm2#L17880):**

  ```lm2
  db\redis\hiredis\ffc_parse_json_number(input_start input_end input_out)
  ```

  <a id="worked-capi_2ad69eaf16e0f6e6"></a>
  **LMX example · `ffc_parse_json_number`**

  Collect the inputs of `ffc_parse_json_number` in one method description.

  ```lm2
  ReadFfcParseJsonNumber:
      const: @char: start
      const: @char: end
      @db\redis\hiredis\ffc_json_number: givenOut
      return: db\redis\hiredis\ffc_result
      run:
          return: db\redis\hiredis\ffc_parse_json_number(start end givenOut)
  ```

  Calling `run` yields a `ffc_result` value that another method of the same input type can receive.

  **Implementation in header:** [ffc.h:3363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=en#line-3363) · [LMX adapter: db.lm2:17872](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17872)

  Source: [ffc.h:304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=en#line-304) · [LMX adapter: db.lm2:17872](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17872)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_2ad69eaf16e0f6e6).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\ffc_parse_options_default`](../../docs/core_catalog/bindings/db.lm2#L19530)

  section: parse

  **Call shape [`ffc_parse_options_default`](../../docs/core_catalog/bindings/db.lm2#L19530):**

  ```lm2
  db\redis\hiredis\ffc_parse_options_default()
  ```

  **Implementation in header:** [ffc.h:1226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=en#line-1226) · [LMX adapter: db.lm2:19524](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19524)

  Source: [ffc.h:1224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=en#line-1224) · [LMX adapter: db.lm2:19524](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19524) · [ffc.h:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=en#line-185) · [LMX adapter: db.lm2:19524](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19524)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_47c6178c8c2bca40).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\ffc_parse_u32`](../../docs/core_catalog/bindings/db.lm2#L19425)

  **Call shape [`ffc_parse_u32`](../../docs/core_catalog/bindings/db.lm2#L19425):**

  ```lm2
  db\redis\hiredis\ffc_parse_u32(input_len input_input input_base input_out)
  ```

  **Implementation in header:** [ffc.h:3322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=en#line-3322) · [LMX adapter: db.lm2:19414](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19414)

  Source: [ffc.h:269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=en#line-269) · [LMX adapter: db.lm2:19414](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19414)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_d416b928c9cdea1d).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\ffc_parse_u32_simple`](../../docs/core_catalog/bindings/db.lm2#L19362)

  **Call shape [`ffc_parse_u32_simple`](../../docs/core_catalog/bindings/db.lm2#L19362):**

  ```lm2
  db\redis\hiredis\ffc_parse_u32_simple(input_len input_input input_base input_outcome)
  ```

  **Implementation in header:** [ffc.h:3354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=en#line-3354) · [LMX adapter: db.lm2:19351](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19351)

  Source: [ffc.h:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=en#line-278) · [LMX adapter: db.lm2:19351](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19351)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_184dd47bcb413711).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\ffc_parse_u64`](../../docs/core_catalog/bindings/db.lm2#L19441)

  **Call shape [`ffc_parse_u64`](../../docs/core_catalog/bindings/db.lm2#L19441):**

  ```lm2
  db\redis\hiredis\ffc_parse_u64(input_len input_input input_base input_out)
  ```

  **Implementation in header:** [ffc.h:3308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=en#line-3308) · [LMX adapter: db.lm2:19430](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19430)

  Source: [ffc.h:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=en#line-267) · [LMX adapter: db.lm2:19430](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19430)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_014edf9043f2ce65).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\ffc_parse_u64_simple`](../../docs/core_catalog/bindings/db.lm2#L19377)

  **Call shape [`ffc_parse_u64_simple`](../../docs/core_catalog/bindings/db.lm2#L19377):**

  ```lm2
  db\redis\hiredis\ffc_parse_u64_simple(input_len input_input input_base input_outcome)
  ```

  **Implementation in header:** [ffc.h:3338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=en#line-3338) · [LMX adapter: db.lm2:19366](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19366)

  Source: [ffc.h:276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=en#line-276) · [LMX adapter: db.lm2:19366](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19366)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_88b5858c0731f8fc).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

### Incremental RESP parsing

| Arguments | Meaning and use |
| --- | --- |
| `r` | The selected API object: synchronous/asynchronous client, RESP reader, APR Redis client/server or iterator. It retains state between calls. |
| `buf`, `len`, `reply`, `fn` | An input-byte chunk with its length; reply receives the assembled response. fn supplies reply-object factories, while bufcap bounds a provided buffer. |

- [`db\redis\redisReaderCreate`](../../docs/core_catalog/bindings/db.lm2#L19553)

  **Call shape [`redisReaderCreate`](../../docs/core_catalog/bindings/db.lm2#L19553):**

  ```lm2
  db\redis\hiredis\redisReaderCreate()
  ```

  **C implementation:** [hiredis.c:707](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=en#line-707)

  Source: [hiredis.h:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=en#line-134) · [LMX adapter: db.lm2:19548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19548)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_24f2ad1183e3ec27).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [C source: hiredis.h:134 (hiredis: redisReaderCreate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=en#line-134) · [LMX adapter: db.lm2:19548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19548)

- [`db\redis\redisReaderCreateWithFunctions`](../../docs/core_catalog/bindings/db.lm2#L20396)

  Public API for the protocol parser.

  **Call shape [`redisReaderCreateWithFunctions`](../../docs/core_catalog/bindings/db.lm2#L20396):**

  ```lm2
  db\redis\hiredis\redisReaderCreateWithFunctions(input_fn)
  ```

  <a id="worked-capi_b43120338b695dd9"></a>
  **LMX example · `redisReaderCreateWithFunctions`**

  Save the address returned by `redisReaderCreateWithFunctions` and check it before accessing the data.

  ```lm2
  @db\redis\hiredis\redisReader: address := db\redis\hiredis\redisReaderCreateWithFunctions(fn)
  int: hasAddress := address != 0
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  **C implementation:** [read.c:736](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fread.c&lang=en#line-736)

  Source: [read.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fread.h&lang=en#line-120) · [LMX adapter: db.lm2:20390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-20390) · [read.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fread.h&lang=en#line-121) · [LMX adapter: db.lm2:20390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-20390)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_b43120338b695dd9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisReaderFeed`](../../docs/core_catalog/bindings/db.lm2#L18915)

  **Call shape [`redisReaderFeed`](../../docs/core_catalog/bindings/db.lm2#L18915):**

  ```lm2
  db\redis\hiredis\redisReaderFeed(input_r input_buf input_len)
  ```

  **C implementation:** [read.c:789](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fread.c&lang=en#line-789)

  Source: [read.h:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fread.h&lang=en#line-123) · [LMX adapter: db.lm2:18906](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18906)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_c5165d3c00919540).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

  <a id="scenario-more_data_hiredis_resp"></a>
  **Parse a Redis reply in chunks**

  Feed the Redis RESP parser an array containing the string name and integer 42. Split the input inside the final number; no complete reply exists until the remaining bytes arrive.

  ```lm3
  include: "../bindings/db.lm2"
  include: "../bindings/standard.lm2"
  include: "../bindings/extensions/databases_hiredis.lm2"

  HiredisResp:
      return: int
      run:
          @db\redis\hiredis\redisReader: reader := db\redis\redisReaderCreate()
          @: decoded := 0
          Standard\assert(reader != 0)
          Standard\assert(db\redis\redisReaderFeed(reader, "*2\r\n$4\r\nname\r\n:4", 16) = HiredisNative\REDIS_OK())
          Standard\assert(db\redis\redisReaderGetReply(reader, @decoded) = HiredisNative\REDIS_OK() && decoded = 0)
          Standard\assert(db\redis\redisReaderFeed(reader, "2\r\n", 3) = HiredisNative\REDIS_OK())
          Standard\assert(db\redis\redisReaderGetReply(reader, @decoded) = HiredisNative\REDIS_OK() && decoded != 0)
          @HiredisNative\Reply: reply := (cast: (@HiredisNative\Reply) decoded)
          Standard\assert(reply\type = HiredisNative\REDIS_REPLY_ARRAY() && reply\elements = 2)
          Standard\assert(reply\element[0]\type = HiredisNative\REDIS_REPLY_STRING() && Standard\strcmp(reply\element[0]\str, "name") = 0)
          Standard\assert(reply\element[1]\type = HiredisNative\REDIS_REPLY_INTEGER() && reply\element[1]\integer = 42)
          db\redis\freeReplyObject(reply)
          db\redis\redisReaderFree(reader)
          Standard\puts("RESP reply: name, 42")
          return: 0
  ```

  The second chunk completes a two-element array with the expected types and values. Freeing the reply recursively releases its elements, then release the parser.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_hiredis_resp.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_hiredis_resp.lm3&lang=en&ref=main#line-1)

- [`db\redis\redisReaderFree`](../../docs/core_catalog/bindings/db.lm2#L20385)

  **Call shape [`redisReaderFree`](../../docs/core_catalog/bindings/db.lm2#L20385):**

  ```lm2
  db\redis\hiredis\redisReaderFree(input_r)
  ```

  **C implementation:** [read.c:769](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fread.c&lang=en#line-769)

  Source: [read.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fread.h&lang=en#line-122) · [LMX adapter: db.lm2:20381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-20381)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_4d82c0eef00b0154).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisReaderGetReply`](../../docs/core_catalog/bindings/db.lm2#L18927)

  **Call shape [`redisReaderGetReply`](../../docs/core_catalog/bindings/db.lm2#L18927):**

  ```lm2
  db\redis\hiredis\redisReaderGetReply(input_r input_reply)
  ```

  **C implementation:** [read.c:820](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fread.c&lang=en#line-820)

  Source: [read.h:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fread.h&lang=en#line-124) · [LMX adapter: db.lm2:18920](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18920)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_79e1f0601dcfe170).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

### Replies and input-byte transfer

| Arguments | Meaning and use |
| --- | --- |
| `c`, `ac` | The selected API object: synchronous/asynchronous client, RESP reader, APR Redis client/server or iterator. It retains state between calls. |
| `privdata`, `data`, `userdata`, `arg`, `watcher`, `el` | A callback, its user data and the event loop. The asynchronous client invokes the handler after an event or reply. |
| `reply`, `buf`, `bufcap` | An input-byte chunk with its length; reply receives the assembled response. fn supplies reply-object factories, while bufcap bounds a provided buffer. |

- [`db\redis\freeReplyObject`](../../docs/core_catalog/bindings/db.lm2#L20072)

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

  Supply a Redis host and port or a Unix socket. The default address is 127.0.0.1:6379. Example license — BSD-3-Clause.

  **Call shape [`freeReplyObject`](../../docs/core_catalog/bindings/db.lm2#L20072):**

  ```lm2
  db\redis\hiredis\freeReplyObject(input_reply)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Free a reply object

  </details>

  **C implementation:** [hiredis.c:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=en#line-91)

  Source: [hiredis.c:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=en#line-90) · [hiredis.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=en#line-136) · [LMX adapter: db.lm2:20067](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-20067)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_622ed1acc07f52ac).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [C source: hiredis.h:137 (hiredis: freeReplyObject)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=en#line-137) · [LMX adapter: db.lm2:20067](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-20067)

- [`db\redis\redisAeAddRead`](../../docs/core_catalog/bindings/db.lm2#L19845)

  **Call shape [`redisAeAddRead`](../../docs/core_catalog/bindings/db.lm2#L19845):**

  ```lm2
  db\redis\hiredis\redisAeAddRead(input_privdata)
  ```

  **Implementation in header:** [ae.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fae.h&lang=en#line-59) · [LMX adapter: db.lm2:19841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19841)

  Source: [ae.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fae.h&lang=en#line-59) · [LMX adapter: db.lm2:19841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19841)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_7662d148aeb4ac9f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisAeDelRead`](../../docs/core_catalog/bindings/db.lm2#L19860)

  **Call shape [`redisAeDelRead`](../../docs/core_catalog/bindings/db.lm2#L19860):**

  ```lm2
  db\redis\hiredis\redisAeDelRead(input_privdata)
  ```

  **Implementation in header:** [ae.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fae.h&lang=en#line-68) · [LMX adapter: db.lm2:19841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19841)

  Source: [ae.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fae.h&lang=en#line-68) · [LMX adapter: db.lm2:19841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19841)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_ab61925b09a6219d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisAeReadEvent`](../../docs/core_catalog/bindings/db.lm2#L18289)

  **Call shape [`redisAeReadEvent`](../../docs/core_catalog/bindings/db.lm2#L18289):**

  ```lm2
  db\redis\hiredis\redisAeReadEvent(input_el input_fd input_privdata input_mask)
  ```

  **Implementation in header:** [ae.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fae.h&lang=en#line-45) · [LMX adapter: db.lm2:18279](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18279)

  Source: [ae.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fae.h&lang=en#line-45) · [LMX adapter: db.lm2:18279](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18279)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_7475fa512fa446ec).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisAsyncHandleRead`](../../docs/core_catalog/bindings/db.lm2#L20271)

  Handle read/write events

  **Call shape [`redisAsyncHandleRead`](../../docs/core_catalog/bindings/db.lm2#L20271):**

  ```lm2
  db\redis\hiredis\redisAsyncHandleRead(input_ac)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function should be called when the socket is readable.
  It processes all replies that can be read and executes their callbacks.

  </details>

  **C implementation:** [async.c:724](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.c&lang=en#line-724)

  Source: [async.c:721](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.c&lang=en#line-721) · [async.h:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.h&lang=en#line-134) · [LMX adapter: db.lm2:20249](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-20249)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_3ec6cf1138b5bda5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Asynchronous I/O](https://en.wikipedia.org/wiki/Asynchronous_I/O) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [C source: async.h:135 (hiredis: redisAsyncHandleRead)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.h&lang=en#line-135) · [LMX adapter: db.lm2:20249](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-20249)

- [`db\redis\redisAsyncRead`](../../docs/core_catalog/bindings/db.lm2#L20286)

  **Call shape [`redisAsyncRead`](../../docs/core_catalog/bindings/db.lm2#L20286):**

  ```lm2
  db\redis\hiredis\redisAsyncRead(input_ac)
  ```

  **C implementation:** [async.c:709](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.c&lang=en#line-709)

  Source: [async.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.h&lang=en#line-138) · [LMX adapter: db.lm2:20249](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-20249)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_e069a9fa84543ce1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Asynchronous I/O](https://en.wikipedia.org/wiki/Asynchronous_I/O) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [C source: async.h:138 (hiredis: redisAsyncRead)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.h&lang=en#line-138) · [LMX adapter: db.lm2:20249](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-20249)

- [`db\redis\redisBufferRead`](../../docs/core_catalog/bindings/db.lm2#L20303)

  Use this function to handle a read event on the descriptor. It will try and read some bytes from the socket and feed them to the reply parser.

  **Call shape [`redisBufferRead`](../../docs/core_catalog/bindings/db.lm2#L20303):**

  ```lm2
  db\redis\hiredis\redisBufferRead(input_c)
  ```

  <a id="worked-capi_0105c75108213bcd"></a>
  **LMX example · `redisBufferRead`**

  Compare the result of `redisBufferRead` with a reference value `expected` of the same type.

  ```lm2
  int: observed := db\redis\hiredis\redisBufferRead(c), matches := observed = expected
  ```

  The call runs once. On a mismatch both the actual and expected values remain available.

  <details>
  <summary>Details from the library documentation</summary>

  After this function is called, you may use redisGetReplyFromReader to
  see if there is a reply available.

  </details>

  **C implementation:** [hiredis.c:983](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=en#line-983)

  Source: [hiredis.c:978](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=en#line-978) · [hiredis.h:330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=en#line-330) · [LMX adapter: db.lm2:20296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-20296)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_0105c75108213bcd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [C source: hiredis.h:330 (hiredis: redisBufferRead)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=en#line-330) · [LMX adapter: db.lm2:20296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-20296)

- [`db\redis\redisGetReply`](../../docs/core_catalog/bindings/db.lm2#L18862)

  In a blocking context, this function first checks if there are unconsumed replies to return and returns one if so. Otherwise, it flushes the output buffer to the socket and reads until it has a reply. In a non-blocking context, it will return unconsumed replies until there are no more.

  **Call shape [`redisGetReply`](../../docs/core_catalog/bindings/db.lm2#L18862):**

  ```lm2
  db\redis\hiredis\redisGetReply(input_c input_reply)
  ```

  **C implementation:** [hiredis.c:1073](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=en#line-1073)

  Source: [hiredis.h:333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=en#line-333) · [LMX adapter: db.lm2:18852](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18852) · [hiredis.h:337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=en#line-337) · [LMX adapter: db.lm2:18852](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18852)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_f7ac7d2f306ce3e6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [C source: hiredis.h:337 (hiredis: redisGetReply)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=en#line-337) · [LMX adapter: db.lm2:18852](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18852)

- [`db\redis\redisGetReplyFromReader`](../../docs/core_catalog/bindings/db.lm2#L18869)

  Get a reply from our reader or set an error in the context.

  **Call shape [`redisGetReplyFromReader`](../../docs/core_catalog/bindings/db.lm2#L18869):**

  ```lm2
  db\redis\hiredis\redisGetReplyFromReader(input_c input_reply)
  ```

  **C implementation:** [hiredis.c:1052](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=en#line-1052)

  Source: [hiredis.c:1051](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=en#line-1051) · [hiredis.h:338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=en#line-338) · [LMX adapter: db.lm2:18852](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18852)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_fa0c23fefdb1d5e7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [C source: hiredis.h:338 (hiredis: redisGetReplyFromReader)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=en#line-338) · [LMX adapter: db.lm2:18852](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18852)

- [`db\redis\redisIvykisAddRead`](../../docs/core_catalog/bindings/db.lm2#L19870)

  **Call shape [`redisIvykisAddRead`](../../docs/core_catalog/bindings/db.lm2#L19870):**

  ```lm2
  db\redis\hiredis\redisIvykisAddRead(input_privdata)
  ```

  **Implementation in header:** [ivykis.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fivykis.h&lang=en#line-22) · [LMX adapter: db.lm2:19841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19841)

  Source: [ivykis.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fivykis.h&lang=en#line-22) · [LMX adapter: db.lm2:19841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19841)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_6d2b8c8fc8f22c10).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisIvykisDelRead`](../../docs/core_catalog/bindings/db.lm2#L19885)

  **Call shape [`redisIvykisDelRead`](../../docs/core_catalog/bindings/db.lm2#L19885):**

  ```lm2
  db\redis\hiredis\redisIvykisDelRead(input_privdata)
  ```

  **Implementation in header:** [ivykis.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fivykis.h&lang=en#line-27) · [LMX adapter: db.lm2:19841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19841)

  Source: [ivykis.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fivykis.h&lang=en#line-27) · [LMX adapter: db.lm2:19841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19841)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_f15ba7c54ba3f3dd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisIvykisReadEvent`](../../docs/core_catalog/bindings/db.lm2#L19804)

  **Call shape [`redisIvykisReadEvent`](../../docs/core_catalog/bindings/db.lm2#L19804):**

  ```lm2
  db\redis\hiredis\redisIvykisReadEvent(input_arg)
  ```

  **Implementation in header:** [ivykis.h:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fivykis.h&lang=en#line-12) · [LMX adapter: db.lm2:19800](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19800)

  Source: [ivykis.h:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fivykis.h&lang=en#line-12) · [LMX adapter: db.lm2:19800](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19800)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_dc3a8b21b9b1293c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisLibevAddRead`](../../docs/core_catalog/bindings/db.lm2#L19895)

  **Call shape [`redisLibevAddRead`](../../docs/core_catalog/bindings/db.lm2#L19895):**

  ```lm2
  db\redis\hiredis\redisLibevAddRead(input_privdata)
  ```

  **Implementation in header:** [libev.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibev.h&lang=en#line-67) · [LMX adapter: db.lm2:19841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19841)

  Source: [libev.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibev.h&lang=en#line-67) · [LMX adapter: db.lm2:19841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19841)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_02a4049c28ffb981).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisLibevDelRead`](../../docs/core_catalog/bindings/db.lm2#L19910)

  **Call shape [`redisLibevDelRead`](../../docs/core_catalog/bindings/db.lm2#L19910):**

  ```lm2
  db\redis\hiredis\redisLibevDelRead(input_privdata)
  ```

  **Implementation in header:** [libev.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibev.h&lang=en#line-78) · [LMX adapter: db.lm2:19841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19841)

  Source: [libev.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibev.h&lang=en#line-78) · [LMX adapter: db.lm2:19841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19841)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_fc3a4bc04700f739).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisLibevReadEvent`](../../docs/core_catalog/bindings/db.lm2#L18124)

  **Call shape [`redisLibevReadEvent`](../../docs/core_catalog/bindings/db.lm2#L18124):**

  ```lm2
  db\redis\hiredis\redisLibevReadEvent(input_watcher input_revents)
  ```

  **Implementation in header:** [libev.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibev.h&lang=en#line-47) · [LMX adapter: db.lm2:18118](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18118)

  Source: [libev.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibev.h&lang=en#line-47) · [LMX adapter: db.lm2:18118](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18118)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_8556d3d5c1bc4691).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisLibeventAddRead`](../../docs/core_catalog/bindings/db.lm2#L19925)

  **Call shape [`redisLibeventAddRead`](../../docs/core_catalog/bindings/db.lm2#L19925):**

  ```lm2
  db\redis\hiredis\redisLibeventAddRead(input_privdata)
  ```

  **Implementation in header:** [libevent.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibevent.h&lang=en#line-106) · [LMX adapter: db.lm2:19841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19841)

  Source: [libevent.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibevent.h&lang=en#line-106) · [LMX adapter: db.lm2:19841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19841)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_5c09ff19cea7bfc0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisLibeventDelRead`](../../docs/core_catalog/bindings/db.lm2#L19940)

  **Call shape [`redisLibeventDelRead`](../../docs/core_catalog/bindings/db.lm2#L19940):**

  ```lm2
  db\redis\hiredis\redisLibeventDelRead(input_privdata)
  ```

  **Implementation in header:** [libevent.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibevent.h&lang=en#line-110) · [LMX adapter: db.lm2:19841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19841)

  Source: [libevent.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibevent.h&lang=en#line-110) · [LMX adapter: db.lm2:19841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19841)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_bfd091d35727bf0c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisLibhvAddRead`](../../docs/core_catalog/bindings/db.lm2#L19950)

  **Call shape [`redisLibhvAddRead`](../../docs/core_catalog/bindings/db.lm2#L19950):**

  ```lm2
  db\redis\hiredis\redisLibhvAddRead(input_privdata)
  ```

  **Implementation in header:** [libhv.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibhv.h&lang=en#line-25) · [LMX adapter: db.lm2:19841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19841)

  Source: [libhv.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibhv.h&lang=en#line-25) · [LMX adapter: db.lm2:19841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19841)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_0fa11ede812434e4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisLibhvDelRead`](../../docs/core_catalog/bindings/db.lm2#L19965)

  **Call shape [`redisLibhvDelRead`](../../docs/core_catalog/bindings/db.lm2#L19965):**

  ```lm2
  db\redis\hiredis\redisLibhvDelRead(input_privdata)
  ```

  **Implementation in header:** [libhv.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibhv.h&lang=en#line-30) · [LMX adapter: db.lm2:19841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19841)

  Source: [libhv.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibhv.h&lang=en#line-30) · [LMX adapter: db.lm2:19841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19841)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_7422f34038b6941d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisLibsdeventAddRead`](../../docs/core_catalog/bindings/db.lm2#L20080)

  **Call shape [`redisLibsdeventAddRead`](../../docs/core_catalog/bindings/db.lm2#L20080):**

  ```lm2
  db\redis\hiredis\redisLibsdeventAddRead(input_userdata)
  ```

  **Implementation in header:** [libsdevent.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibsdevent.h&lang=en#line-66) · [LMX adapter: db.lm2:20076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-20076)

  Source: [libsdevent.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibsdevent.h&lang=en#line-66) · [LMX adapter: db.lm2:20076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-20076)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_39983d8dd78b434c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisLibsdeventDelRead`](../../docs/core_catalog/bindings/db.lm2#L20095)

  **Call shape [`redisLibsdeventDelRead`](../../docs/core_catalog/bindings/db.lm2#L20095):**

  ```lm2
  db\redis\hiredis\redisLibsdeventDelRead(input_userdata)
  ```

  **Implementation in header:** [libsdevent.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibsdevent.h&lang=en#line-82) · [LMX adapter: db.lm2:20076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-20076)

  Source: [libsdevent.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibsdevent.h&lang=en#line-82) · [LMX adapter: db.lm2:20076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-20076)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_fc13878078c43c12).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisLibuvAddRead`](../../docs/core_catalog/bindings/db.lm2#L19975)

  **Call shape [`redisLibuvAddRead`](../../docs/core_catalog/bindings/db.lm2#L19975):**

  ```lm2
  db\redis\hiredis\redisLibuvAddRead(input_privdata)
  ```

  **Implementation in header:** [libuv.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibuv.h&lang=en#line-30) · [LMX adapter: db.lm2:19841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19841)

  Source: [libuv.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibuv.h&lang=en#line-30) · [LMX adapter: db.lm2:19841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19841)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_11147d9c163b7a08).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisLibuvDelRead`](../../docs/core_catalog/bindings/db.lm2#L19990)

  **Call shape [`redisLibuvDelRead`](../../docs/core_catalog/bindings/db.lm2#L19990):**

  ```lm2
  db\redis\hiredis\redisLibuvDelRead(input_privdata)
  ```

  **Implementation in header:** [libuv.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibuv.h&lang=en#line-43) · [LMX adapter: db.lm2:19841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19841)

  Source: [libuv.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibuv.h&lang=en#line-43) · [LMX adapter: db.lm2:19841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19841)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_19d5e8b55e0611ec).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisMacOSAddRead`](../../docs/core_catalog/bindings/db.lm2#L20000)

  **Call shape [`redisMacOSAddRead`](../../docs/core_catalog/bindings/db.lm2#L20000):**

  ```lm2
  db\redis\hiredis\redisMacOSAddRead(input_privdata)
  ```

  **Implementation in header:** [macosx.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fmacosx.h&lang=en#line-63) · [LMX adapter: db.lm2:19841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19841)

  Source: [macosx.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fmacosx.h&lang=en#line-63) · [LMX adapter: db.lm2:19841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19841)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_93e33681b3af9750).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisMacOSDelRead`](../../docs/core_catalog/bindings/db.lm2#L20015)

  **Call shape [`redisMacOSDelRead`](../../docs/core_catalog/bindings/db.lm2#L20015):**

  ```lm2
  db\redis\hiredis\redisMacOSDelRead(input_privdata)
  ```

  **Implementation in header:** [macosx.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fmacosx.h&lang=en#line-68) · [LMX adapter: db.lm2:19841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19841)

  Source: [macosx.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fmacosx.h&lang=en#line-68) · [LMX adapter: db.lm2:19841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19841)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_c0622d992e302e6d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisModuleAddRead`](../../docs/core_catalog/bindings/db.lm2#L20025)

  **Call shape [`redisModuleAddRead`](../../docs/core_catalog/bindings/db.lm2#L20025):**

  ```lm2
  db\redis\hiredis\redisModuleAddRead(input_privdata)
  ```

  **Implementation in header:** [redismoduleapi.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fredismoduleapi.h&lang=en#line-36) · [LMX adapter: db.lm2:19841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19841)

  Source: [redismoduleapi.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fredismoduleapi.h&lang=en#line-36) · [LMX adapter: db.lm2:19841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19841)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_1ad03d3962b1d439).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisModuleDelRead`](../../docs/core_catalog/bindings/db.lm2#L20040)

  **Call shape [`redisModuleDelRead`](../../docs/core_catalog/bindings/db.lm2#L20040):**

  ```lm2
  db\redis\hiredis\redisModuleDelRead(input_privdata)
  ```

  **Implementation in header:** [redismoduleapi.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fredismoduleapi.h&lang=en#line-44) · [LMX adapter: db.lm2:19841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19841)

  Source: [redismoduleapi.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fredismoduleapi.h&lang=en#line-44) · [LMX adapter: db.lm2:19841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19841)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_058c456774b376fc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisModuleReadEvent`](../../docs/core_catalog/bindings/db.lm2#L18106)

  **Call shape [`redisModuleReadEvent`](../../docs/core_catalog/bindings/db.lm2#L18106):**

  ```lm2
  db\redis\hiredis\redisModuleReadEvent(input_fd input_privdata input_mask)
  ```

  **Implementation in header:** [redismoduleapi.h:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fredismoduleapi.h&lang=en#line-20) · [LMX adapter: db.lm2:18098](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18098)

  Source: [redismoduleapi.h:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fredismoduleapi.h&lang=en#line-20) · [LMX adapter: db.lm2:18098](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18098)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_6a2392adc836261a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisNetRead`](../../docs/core_catalog/bindings/db.lm2#L18796)

  **Call shape [`redisNetRead`](../../docs/core_catalog/bindings/db.lm2#L18796):**

  ```lm2
  db\redis\hiredis\redisNetRead(input_c input_buf input_bufcap)
  ```

  **C implementation:** [net.c:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fnet.c&lang=en#line-83)

  Source: [net.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fnet.h&lang=en#line-41) · [LMX adapter: db.lm2:18787](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18787)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_596f8725306fd670).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisPollAddRead`](../../docs/core_catalog/bindings/db.lm2#L19817)

  **Call shape [`redisPollAddRead`](../../docs/core_catalog/bindings/db.lm2#L19817):**

  ```lm2
  db\redis\hiredis\redisPollAddRead(input_data)
  ```

  **Implementation in header:** [poll.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fpoll.h&lang=en#line-129) · [LMX adapter: db.lm2:19813](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19813)

  Source: [poll.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fpoll.h&lang=en#line-129) · [LMX adapter: db.lm2:19813](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19813)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_43dd209abb78b890).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisPollDelRead`](../../docs/core_catalog/bindings/db.lm2#L19832)

  **Call shape [`redisPollDelRead`](../../docs/core_catalog/bindings/db.lm2#L19832):**

  ```lm2
  db\redis\hiredis\redisPollDelRead(input_data)
  ```

  **Implementation in header:** [poll.h:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fpoll.h&lang=en#line-134) · [LMX adapter: db.lm2:19813](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19813)

  Source: [poll.h:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fpoll.h&lang=en#line-134) · [LMX adapter: db.lm2:19813](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19813)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_9a7aa526e2cc8594).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redis_source_add_read`](../../docs/core_catalog/bindings/db.lm2#L17569)

  **Call shape [`redis_source_add_read`](../../docs/core_catalog/bindings/db.lm2#L17569):**

  ```lm2
  db\redis\hiredis\redis_source_add_read(input_data)
  ```

  **Implementation in header:** [glib.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fglib.h&lang=en#line-17) · [LMX adapter: db.lm2:17565](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17565)

  Source: [glib.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fglib.h&lang=en#line-17) · [LMX adapter: db.lm2:17565](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17565)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_e21ced71d3f77542).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redis_source_del_read`](../../docs/core_catalog/bindings/db.lm2#L17584)

  **Call shape [`redis_source_del_read`](../../docs/core_catalog/bindings/db.lm2#L17584):**

  ```lm2
  db\redis\hiredis\redis_source_del_read(input_data)
  ```

  **Implementation in header:** [glib.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fglib.h&lang=en#line-26) · [LMX adapter: db.lm2:17565](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17565)

  Source: [glib.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fglib.h&lang=en#line-26) · [LMX adapter: db.lm2:17565](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17565)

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

- [`db\redis\on_handle_close`](../../docs/core_catalog/bindings/db.lm2#L20436)

  **Call shape [`on_handle_close`](../../docs/core_catalog/bindings/db.lm2#L20436):**

  ```lm2
  db\redis\hiredis\on_handle_close(input_handle)
  ```

  **Implementation in header:** [libuv.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibuv.h&lang=en#line-91) · [LMX adapter: db.lm2:20432](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-20432)

  Source: [libuv.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibuv.h&lang=en#line-91) · [LMX adapter: db.lm2:20432](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-20432)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_7fd1700a46455e14).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisAeWriteEvent`](../../docs/core_catalog/bindings/db.lm2#L18297)

  **Call shape [`redisAeWriteEvent`](../../docs/core_catalog/bindings/db.lm2#L18297):**

  ```lm2
  db\redis\hiredis\redisAeWriteEvent(input_el input_fd input_privdata input_mask)
  ```

  **Implementation in header:** [ae.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fae.h&lang=en#line-52) · [LMX adapter: db.lm2:18279](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18279)

  Source: [ae.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fae.h&lang=en#line-52) · [LMX adapter: db.lm2:18279](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18279)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_5638c67dfc8c135e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisAsyncFree`](../../docs/core_catalog/bindings/db.lm2#L20265)

  Free the async context. When this function is called from a callback, control needs to be returned to redisProcessCallbacks() before actual free'ing. To do so, a flag is set on the context which is picked up by redisProcessCallbacks(). Otherwise, the context is immediately free'd.

  **Call shape [`redisAsyncFree`](../../docs/core_catalog/bindings/db.lm2#L20265):**

  ```lm2
  db\redis\hiredis\redisAsyncFree(input_ac)
  ```

  **C implementation:** [async.c:415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.c&lang=en#line-415)

  Source: [async.c:411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.c&lang=en#line-411) · [async.h:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.h&lang=en#line-132) · [LMX adapter: db.lm2:20249](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-20249)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_90ab66d82a8938c0).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Asynchronous I/O](https://en.wikipedia.org/wiki/Asynchronous_I/O) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [C source: async.h:132 (hiredis: redisAsyncFree)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.h&lang=en#line-132) · [LMX adapter: db.lm2:20249](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-20249)

- [`db\redis\redisAsyncHandleWrite`](../../docs/core_catalog/bindings/db.lm2#L20281)

  **Call shape [`redisAsyncHandleWrite`](../../docs/core_catalog/bindings/db.lm2#L20281):**

  ```lm2
  db\redis\hiredis\redisAsyncHandleWrite(input_ac)
  ```

  **C implementation:** [async.c:759](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.c&lang=en#line-759)

  Source: [async.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.h&lang=en#line-136) · [LMX adapter: db.lm2:20249](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-20249)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_d0b3b4254736f724).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Asynchronous I/O](https://en.wikipedia.org/wiki/Asynchronous_I/O) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [C source: async.h:136 (hiredis: redisAsyncHandleWrite)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.h&lang=en#line-136) · [LMX adapter: db.lm2:20249](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-20249)

- [`db\redis\redisAsyncSetPushCallback`](../../docs/core_catalog/bindings/db.lm2#L18473)

  **Call shape [`redisAsyncSetPushCallback`](../../docs/core_catalog/bindings/db.lm2#L18473):**

  ```lm2
  db\redis\hiredis\redisAsyncSetPushCallback(input_ac input_fn)
  ```

  **C implementation:** [async.c:1011](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.c&lang=en#line-1011)

  Source: [async.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.h&lang=en#line-129) · [LMX adapter: db.lm2:18466](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18466)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_a64d0373cb5c13d2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Asynchronous I/O](https://en.wikipedia.org/wiki/Asynchronous_I/O) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [C source: async.h:129 (hiredis: redisAsyncSetPushCallback)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.h&lang=en#line-129) · [LMX adapter: db.lm2:18466](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18466)

- [`db\redis\redisAsyncWrite`](../../docs/core_catalog/bindings/db.lm2#L20291)

  **Call shape [`redisAsyncWrite`](../../docs/core_catalog/bindings/db.lm2#L20291):**

  ```lm2
  db\redis\hiredis\redisAsyncWrite(input_ac)
  ```

  **C implementation:** [async.c:741](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.c&lang=en#line-741)

  Source: [async.h:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.h&lang=en#line-139) · [LMX adapter: db.lm2:20249](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-20249)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_a69c5aa3d3c638dc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Asynchronous I/O](https://en.wikipedia.org/wiki/Asynchronous_I/O) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [C source: async.h:139 (hiredis: redisAsyncWrite)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.h&lang=en#line-139) · [LMX adapter: db.lm2:20249](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-20249)

- [`db\redis\redisIvykisWriteEvent`](../../docs/core_catalog/bindings/db.lm2#L19809)

  **Call shape [`redisIvykisWriteEvent`](../../docs/core_catalog/bindings/db.lm2#L19809):**

  ```lm2
  db\redis\hiredis\redisIvykisWriteEvent(input_arg)
  ```

  **Implementation in header:** [ivykis.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fivykis.h&lang=en#line-17) · [LMX adapter: db.lm2:19800](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19800)

  Source: [ivykis.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fivykis.h&lang=en#line-17) · [LMX adapter: db.lm2:19800](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19800)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_930d0977ca12c002).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisLibevWriteEvent`](../../docs/core_catalog/bindings/db.lm2#L18130)

  **Call shape [`redisLibevWriteEvent`](../../docs/core_catalog/bindings/db.lm2#L18130):**

  ```lm2
  db\redis\hiredis\redisLibevWriteEvent(input_watcher input_revents)
  ```

  **Implementation in header:** [libev.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibev.h&lang=en#line-57) · [LMX adapter: db.lm2:18118](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18118)

  Source: [libev.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibev.h&lang=en#line-57) · [LMX adapter: db.lm2:18118](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18118)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_cd6cf4616ddb9db4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisLibeventAddWrite`](../../docs/core_catalog/bindings/db.lm2#L19930)

  **Call shape [`redisLibeventAddWrite`](../../docs/core_catalog/bindings/db.lm2#L19930):**

  ```lm2
  db\redis\hiredis\redisLibeventAddWrite(input_privdata)
  ```

  **Implementation in header:** [libevent.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibevent.h&lang=en#line-114) · [LMX adapter: db.lm2:19841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19841)

  Source: [libevent.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibevent.h&lang=en#line-114) · [LMX adapter: db.lm2:19841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19841)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_af62d21f7f06c418).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisLibeventAttach`](../../docs/core_catalog/bindings/db.lm2#L18579)

  **Call shape [`redisLibeventAttach`](../../docs/core_catalog/bindings/db.lm2#L18579):**

  ```lm2
  db\redis\hiredis\redisLibeventAttach(input_ac input_base)
  ```

  **Implementation in header:** [libevent.h:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibevent.h&lang=en#line-146) · [LMX adapter: db.lm2:18572](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18572)

  Source: [libevent.h:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibevent.h&lang=en#line-146) · [LMX adapter: db.lm2:18572](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18572)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_c6e4e6e5477893e9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisLibeventCleanup`](../../docs/core_catalog/bindings/db.lm2#L19935)

  **Call shape [`redisLibeventCleanup`](../../docs/core_catalog/bindings/db.lm2#L19935):**

  ```lm2
  db\redis\hiredis\redisLibeventCleanup(input_privdata)
  ```

  **Implementation in header:** [libevent.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibevent.h&lang=en#line-122) · [LMX adapter: db.lm2:19841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19841)

  Source: [libevent.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibevent.h&lang=en#line-122) · [LMX adapter: db.lm2:19841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19841)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_c42ca7051f0207bf).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisLibeventDelWrite`](../../docs/core_catalog/bindings/db.lm2#L19945)

  **Call shape [`redisLibeventDelWrite`](../../docs/core_catalog/bindings/db.lm2#L19945):**

  ```lm2
  db\redis\hiredis\redisLibeventDelWrite(input_privdata)
  ```

  **Implementation in header:** [libevent.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibevent.h&lang=en#line-118) · [LMX adapter: db.lm2:19841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19841)

  Source: [libevent.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibevent.h&lang=en#line-118) · [LMX adapter: db.lm2:19841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19841)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_acc6f5d049aaac6a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisLibeventDestroy`](../../docs/core_catalog/bindings/db.lm2#L20366)

  **Call shape [`redisLibeventDestroy`](../../docs/core_catalog/bindings/db.lm2#L20366):**

  ```lm2
  db\redis\hiredis\redisLibeventDestroy(input_e)
  ```

  **Implementation in header:** [libevent.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibevent.h&lang=en#line-49) · [LMX adapter: db.lm2:20361](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-20361)

  Source: [libevent.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibevent.h&lang=en#line-49) · [LMX adapter: db.lm2:20361](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-20361)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_7ee98ea449cf96e8).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisLibeventHandler`](../../docs/core_catalog/bindings/db.lm2#L18081)

  **Call shape [`redisLibeventHandler`](../../docs/core_catalog/bindings/db.lm2#L18081):**

  ```lm2
  db\redis\hiredis\redisLibeventHandler(input_fd input_event input_arg)
  ```

  **Implementation in header:** [libevent.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibevent.h&lang=en#line-53) · [LMX adapter: db.lm2:18073](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18073)

  Source: [libevent.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibevent.h&lang=en#line-53) · [LMX adapter: db.lm2:18073](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18073)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_6831c51d87ce20ec).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisLibeventUpdate`](../../docs/core_catalog/bindings/db.lm2#L18194)

  **Call shape [`redisLibeventUpdate`](../../docs/core_catalog/bindings/db.lm2#L18194):**

  ```lm2
  db\redis\hiredis\redisLibeventUpdate(input_privdata input_flag input_isRemove)
  ```

  **Implementation in header:** [libevent.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibevent.h&lang=en#line-82) · [LMX adapter: db.lm2:18186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18186)

  Source: [libevent.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibevent.h&lang=en#line-82) · [LMX adapter: db.lm2:18186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18186)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_f5c3504e33072eee).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisLibhvHandleEvents`](../../docs/core_catalog/bindings/db.lm2#L20201)

  **Call shape [`redisLibhvHandleEvents`](../../docs/core_catalog/bindings/db.lm2#L20201):**

  ```lm2
  db\redis\hiredis\redisLibhvHandleEvents(input_io)
  ```

  **Implementation in header:** [libhv.h:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibhv.h&lang=en#line-13) · [LMX adapter: db.lm2:20197](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-20197)

  Source: [libhv.h:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibhv.h&lang=en#line-13) · [LMX adapter: db.lm2:20197](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-20197)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_a68bcc66ed08af3e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisLibsdeventAddWrite`](../../docs/core_catalog/bindings/db.lm2#L20085)

  **Call shape [`redisLibsdeventAddWrite`](../../docs/core_catalog/bindings/db.lm2#L20085):**

  ```lm2
  db\redis\hiredis\redisLibsdeventAddWrite(input_userdata)
  ```

  **Implementation in header:** [libsdevent.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibsdevent.h&lang=en#line-94) · [LMX adapter: db.lm2:20076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-20076)

  Source: [libsdevent.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibsdevent.h&lang=en#line-94) · [LMX adapter: db.lm2:20076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-20076)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_757142c2eface892).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisLibsdeventAttach`](../../docs/core_catalog/bindings/db.lm2#L18591)

  **Call shape [`redisLibsdeventAttach`](../../docs/core_catalog/bindings/db.lm2#L18591):**

  ```lm2
  db\redis\hiredis\redisLibsdeventAttach(input_ac input_event)
  ```

  **Implementation in header:** [libsdevent.h:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibsdevent.h&lang=en#line-147) · [LMX adapter: db.lm2:18584](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18584)

  Source: [libsdevent.h:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibsdevent.h&lang=en#line-147) · [LMX adapter: db.lm2:18584](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18584)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_0213ccb5fa33199a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisLibsdeventCleanup`](../../docs/core_catalog/bindings/db.lm2#L20090)

  **Call shape [`redisLibsdeventCleanup`](../../docs/core_catalog/bindings/db.lm2#L20090):**

  ```lm2
  db\redis\hiredis\redisLibsdeventCleanup(input_userdata)
  ```

  **Implementation in header:** [libsdevent.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibsdevent.h&lang=en#line-122) · [LMX adapter: db.lm2:20076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-20076)

  Source: [libsdevent.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibsdevent.h&lang=en#line-122) · [LMX adapter: db.lm2:20076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-20076)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_a7ce0a505eccb1aa).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisLibsdeventDelWrite`](../../docs/core_catalog/bindings/db.lm2#L20100)

  **Call shape [`redisLibsdeventDelWrite`](../../docs/core_catalog/bindings/db.lm2#L20100):**

  ```lm2
  db\redis\hiredis\redisLibsdeventDelWrite(input_userdata)
  ```

  **Implementation in header:** [libsdevent.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibsdevent.h&lang=en#line-110) · [LMX adapter: db.lm2:20076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-20076)

  Source: [libsdevent.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibsdevent.h&lang=en#line-110) · [LMX adapter: db.lm2:20076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-20076)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_bf028fa7dbefae66).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisLibsdeventDestroy`](../../docs/core_catalog/bindings/db.lm2#L20376)

  **Call shape [`redisLibsdeventDestroy`](../../docs/core_catalog/bindings/db.lm2#L20376):**

  ```lm2
  db\redis\hiredis\redisLibsdeventDestroy(input_e)
  ```

  **Implementation in header:** [libsdevent.h:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibsdevent.h&lang=en#line-20) · [LMX adapter: db.lm2:20371](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-20371)

  Source: [libsdevent.h:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibsdevent.h&lang=en#line-20) · [LMX adapter: db.lm2:20371](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-20371)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_3eee01950962774b).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisLibsdeventHandler`](../../docs/core_catalog/bindings/db.lm2#L19007)

  **Call shape [`redisLibsdeventHandler`](../../docs/core_catalog/bindings/db.lm2#L19007):**

  ```lm2
  db\redis\hiredis\redisLibsdeventHandler(input_s input_fd input_event input_userdata)
  ```

  **Implementation in header:** [libsdevent.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibsdevent.h&lang=en#line-39) · [LMX adapter: db.lm2:18996](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18996)

  Source: [libsdevent.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibsdevent.h&lang=en#line-39) · [LMX adapter: db.lm2:18996](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18996)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_47223b057b754518).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisLibuvPoll`](../../docs/core_catalog/bindings/db.lm2#L19095)

  **Call shape [`redisLibuvPoll`](../../docs/core_catalog/bindings/db.lm2#L19095):**

  ```lm2
  db\redis\hiredis\redisLibuvPoll(input_handle input_status input_events)
  ```

  **Implementation in header:** [libuv.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibuv.h&lang=en#line-17) · [LMX adapter: db.lm2:19088](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19088)

  Source: [libuv.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibuv.h&lang=en#line-17) · [LMX adapter: db.lm2:19088](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19088)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_afd9b90c2c11f934).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisMacOSAsyncCallback`](../../docs/core_catalog/bindings/db.lm2#L17686)

  **Call shape [`redisMacOSAsyncCallback`](../../docs/core_catalog/bindings/db.lm2#L17686):**

  ```lm2
  db\redis\hiredis\redisMacOSAsyncCallback(input_s input_callbackType input_address input_data input_info)
  ```

  **Implementation in header:** [macosx.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fmacosx.h&lang=en#line-88) · [LMX adapter: db.lm2:17674](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17674)

  Source: [macosx.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fmacosx.h&lang=en#line-88) · [LMX adapter: db.lm2:17674](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17674)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_ba029d60e4b996f1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Asynchronous I/O](https://en.wikipedia.org/wiki/Asynchronous_I/O) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisModuleWriteEvent`](../../docs/core_catalog/bindings/db.lm2#L18113)

  **Call shape [`redisModuleWriteEvent`](../../docs/core_catalog/bindings/db.lm2#L18113):**

  ```lm2
  db\redis\hiredis\redisModuleWriteEvent(input_fd input_privdata input_mask)
  ```

  **Implementation in header:** [redismoduleapi.h:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fredismoduleapi.h&lang=en#line-28) · [LMX adapter: db.lm2:18098](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18098)

  Source: [redismoduleapi.h:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fredismoduleapi.h&lang=en#line-28) · [LMX adapter: db.lm2:18098](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18098)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_1bceb9a0ad00e5ed).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisPollAddWrite`](../../docs/core_catalog/bindings/db.lm2#L19822)

  **Call shape [`redisPollAddWrite`](../../docs/core_catalog/bindings/db.lm2#L19822):**

  ```lm2
  db\redis\hiredis\redisPollAddWrite(input_data)
  ```

  **Implementation in header:** [poll.h:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fpoll.h&lang=en#line-139) · [LMX adapter: db.lm2:19813](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19813)

  Source: [poll.h:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fpoll.h&lang=en#line-139) · [LMX adapter: db.lm2:19813](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19813)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_b8ee4f1a9f53c0f8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisPollAttach`](../../docs/core_catalog/bindings/db.lm2#L20236)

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

  This example uses Redis at 127.0.0.1:6379. The last argument supplies the value for SET. Example license — BSD-3-Clause.

  **Call shape [`redisPollAttach`](../../docs/core_catalog/bindings/db.lm2#L20236):**

  ```lm2
  db\redis\hiredis\redisPollAttach(input_ac)
  ```

  **Implementation in header:** [poll.h:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fpoll.h&lang=en#line-166) · [LMX adapter: db.lm2:20226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-20226)

  Source: [poll.h:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fpoll.h&lang=en#line-166) · [LMX adapter: db.lm2:20226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-20226) · [example-poll.c:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fhiredis%2Fexamples%2Fexample-poll.c&lang=en#line-52)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_da040babca26d447).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisPollCleanup`](../../docs/core_catalog/bindings/db.lm2#L19827)

  **Call shape [`redisPollCleanup`](../../docs/core_catalog/bindings/db.lm2#L19827):**

  ```lm2
  db\redis\hiredis\redisPollCleanup(input_data)
  ```

  **Implementation in header:** [poll.h:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fpoll.h&lang=en#line-149) · [LMX adapter: db.lm2:19813](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19813)

  Source: [poll.h:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fpoll.h&lang=en#line-149) · [LMX adapter: db.lm2:19813](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19813)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_e473b63e32f63b44).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisPollDelWrite`](../../docs/core_catalog/bindings/db.lm2#L19837)

  **Call shape [`redisPollDelWrite`](../../docs/core_catalog/bindings/db.lm2#L19837):**

  ```lm2
  db\redis\hiredis\redisPollDelWrite(input_data)
  ```

  **Implementation in header:** [poll.h:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fpoll.h&lang=en#line-144) · [LMX adapter: db.lm2:19813](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19813)

  Source: [poll.h:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fpoll.h&lang=en#line-144) · [LMX adapter: db.lm2:19813](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19813)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_b4470f35adac0394).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisPollGetNow`](../../docs/core_catalog/bindings/db.lm2#L19521)

  **Call shape [`redisPollGetNow`](../../docs/core_catalog/bindings/db.lm2#L19521):**

  ```lm2
  db\redis\hiredis\redisPollGetNow()
  ```

  <a id="worked-capi_747b5fe698787578"></a>
  **LMX example · `redisPollGetNow`**

  Measure how far the result of `redisPollGetNow` lies from `reference`.

  ```lm2
  double: observed := db\redis\hiredis\redisPollGetNow(), difference := observed - reference
  ```

  The sign gives the direction. For 2.5 and 2 the difference is 0.5.

  **Implementation in header:** [poll.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fpoll.h&lang=en#line-34) · [LMX adapter: db.lm2:19516](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19516)

  Source: [poll.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fpoll.h&lang=en#line-34) · [LMX adapter: db.lm2:19516](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19516)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_747b5fe698787578).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisPollScheduleTimer`](../../docs/core_catalog/bindings/db.lm2#L18224)

  **Call shape [`redisPollScheduleTimer`](../../docs/core_catalog/bindings/db.lm2#L18224):**

  ```lm2
  db\redis\hiredis\redisPollScheduleTimer(input_data input_tv)
  ```

  **Implementation in header:** [poll.h:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fpoll.h&lang=en#line-159) · [LMX adapter: db.lm2:18217](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18217)

  Source: [poll.h:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fpoll.h&lang=en#line-159) · [LMX adapter: db.lm2:18217](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18217)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_2bfe5df84cc577d6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisPollTick`](../../docs/core_catalog/bindings/db.lm2#L18436)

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

  This example uses Redis at 127.0.0.1:6379. The last argument supplies the value for SET. Example license — BSD-3-Clause.

  **Call shape [`redisPollTick`](../../docs/core_catalog/bindings/db.lm2#L18436):**

  ```lm2
  db\redis\hiredis\redisPollTick(input_ac input_timeout)
  ```

  **Implementation in header:** [poll.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fpoll.h&lang=en#line-52) · [LMX adapter: db.lm2:18427](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18427)

  Source: [poll.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fpoll.h&lang=en#line-49) · [LMX adapter: db.lm2:18427](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18427) · [poll.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fpoll.h&lang=en#line-52) · [LMX adapter: db.lm2:18427](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18427)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_84c7c7d74a5b2376).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisPollTimevalToDouble`](../../docs/core_catalog/bindings/db.lm2#L20427)

  **Call shape [`redisPollTimevalToDouble`](../../docs/core_catalog/bindings/db.lm2#L20427):**

  ```lm2
  db\redis\hiredis\redisPollTimevalToDouble(input_tv)
  ```

  **Implementation in header:** [poll.h:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fpoll.h&lang=en#line-28) · [LMX adapter: db.lm2:20421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-20421)

  Source: [poll.h:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fpoll.h&lang=en#line-28) · [LMX adapter: db.lm2:20421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-20421)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_8e22746b40b4a3f1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisSetPushCallback`](../../docs/core_catalog/bindings/db.lm2#L18833)

  Set a user provided RESP3 PUSH handler and return any old one set.

  **Call shape [`redisSetPushCallback`](../../docs/core_catalog/bindings/db.lm2#L18833):**

  ```lm2
  db\redis\hiredis\redisSetPushCallback(input_c input_fn)
  ```

  **C implementation:** [hiredis.c:972](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=en#line-972)

  Source: [hiredis.c:971](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=en#line-971) · [hiredis.h:323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=en#line-323) · [LMX adapter: db.lm2:18825](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18825)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_689f3fd55904c3b9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [C source: hiredis.h:323 (hiredis: redisSetPushCallback)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=en#line-323) · [LMX adapter: db.lm2:18825](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18825)

- [`db\redis\win32_poll`](../../docs/core_catalog/bindings/db.lm2#L19083)

  **Call shape [`win32_poll`](../../docs/core_catalog/bindings/db.lm2#L19083):**

  ```lm2
  db\redis\hiredis\win32_poll(input_fds input_nfds input_timeout)
  ```

  **C implementation:** [sockcompat.c:258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsockcompat.c&lang=en#line-258)

  Source: [sockcompat.h:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsockcompat.h&lang=en#line-73) · [LMX adapter: db.lm2:19074](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19074)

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

- [`db\redis\sdsAllocPtr`](../../docs/core_catalog/bindings/db.lm2#L20496)

  Return the pointer of the actual SDS allocation (normally SDS strings are referenced by the start of the string buffer).

  **Call shape [`sdsAllocPtr`](../../docs/core_catalog/bindings/db.lm2#L20496):**

  ```lm2
  db\redis\hiredis\sdsAllocPtr(input_s)
  ```

  **C implementation:** [sds.c:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-290)

  Source: [sds.c:288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-288) · [sds.h:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=en#line-270) · [LMX adapter: db.lm2:20489](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-20489)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_5ea7d1363dddcc81).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [C source: sds.h:270 (hiredis: sdsAllocPtr)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=en#line-270) · [LMX adapter: db.lm2:20489](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-20489)

- [`db\redis\sdsAllocSize`](../../docs/core_catalog/bindings/db.lm2#L20507)

  Return the total size of the allocation of the specifed sds string, including: 1) The sds header before the pointer. 2) The string. 3) The free buffer at the end if any. 4) The implicit null term.

  **Call shape [`sdsAllocSize`](../../docs/core_catalog/bindings/db.lm2#L20507):**

  ```lm2
  db\redis\hiredis\sdsAllocSize(input_s)
  ```

  <a id="worked-capi_c372b436a49df255"></a>
  **LMX example · `sdsAllocSize`**

  Compare the result of `sdsAllocSize` with a threshold of 16, including the boundary.

  ```lm2
  size_t: measured := db\redis\hiredis\sdsAllocSize(s)
  int: atLeast16 := measured >= 16
  ```

  The test is false for 15 and true for 16. The measured value remains available.

  **C implementation:** [sds.c:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-283)

  Source: [sds.c:276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-276) · [sds.h:269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=en#line-269) · [LMX adapter: db.lm2:20500](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-20500)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_c372b436a49df255).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [C source: sds.h:269 (hiredis: sdsAllocSize)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=en#line-269) · [LMX adapter: db.lm2:20500](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-20500)

- [`db\redis\sdsIncrLen`](../../docs/core_catalog/bindings/db.lm2#L19245)

  Increment the sds length and decrements the left free space at the end of the string according to 'incr'. Also set the null term in the new end of the string.

  **Call shape [`sdsIncrLen`](../../docs/core_catalog/bindings/db.lm2#L19245):**

  ```lm2
  db\redis\hiredis\sdsIncrLen(input_s input_incr)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function is used in order to fix the string length after the
  user calls sdsMakeRoomFor(), writes something after the end of
  the current string, and finally needs to set the new length.

  Note: it is possible to use a negative increment in order to
  right-trim the string.

  Usage example:

  Using sdsIncrLen() and sdsMakeRoomFor() it is possible to mount the
  following schema, to cat bytes coming from the kernel to the end of an
  sds string without copying into an intermediate buffer:

  oldlen = sdslen(s);
  s = sdsMakeRoomFor(s, BUFFER_SIZE);
  nread = read(fd, s+oldlen, BUFFER_SIZE);
  ... check for nread <= 0 and handle it ...
  sdsIncrLen(s, nread);

  </details>

  **C implementation:** [sds.c:317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-317)

  Source: [sds.c:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-294) · [sds.h:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=en#line-267) · [LMX adapter: db.lm2:19237](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19237)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_d65909a53c2109f9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [C source: sds.h:267 (hiredis: sdsIncrLen)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=en#line-267) · [LMX adapter: db.lm2:19237](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19237)

- [`db\redis\sdsMakeRoomFor`](../../docs/core_catalog/bindings/db.lm2#L19275)

  Low level functions exposed to the user API

  **Call shape [`sdsMakeRoomFor`](../../docs/core_catalog/bindings/db.lm2#L19275):**

  ```lm2
  db\redis\hiredis\sdsMakeRoomFor(input_s input_addlen)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Enlarge the free space at the end of the sds string so that the caller
  is sure that after calling this function can overwrite up to addlen
  bytes after the end of the string, plus one more byte for nul term.

  Note: this does not change the *length* of the sds string as returned
  by sdslen(), but only the free buffer space we have.

  </details>

  **C implementation:** [sds.c:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-197)

  Source: [sds.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-191) · [sds.h:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=en#line-265) · [LMX adapter: db.lm2:19267](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19267)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_625857ea8da979dd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [C source: sds.h:266 (hiredis: sdsMakeRoomFor)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=en#line-266) · [LMX adapter: db.lm2:19267](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19267)

- [`db\redis\sdsRemoveFreeSpace`](../../docs/core_catalog/bindings/db.lm2#L20485)

  Reallocate the sds string so that it has no free space at the end. The contained string remains not altered, but next concatenation operations will require a reallocation.

  **Call shape [`sdsRemoveFreeSpace`](../../docs/core_catalog/bindings/db.lm2#L20485):**

  ```lm2
  db\redis\hiredis\sdsRemoveFreeSpace(input_s)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  After the call, the passed sds string is no longer valid and all the
  references must be substituted with the new pointer returned by the call.

  </details>

  **C implementation:** [sds.c:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-250)

  Source: [sds.c:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-244) · [sds.h:268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=en#line-268) · [LMX adapter: db.lm2:20478](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-20478)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_0e8553d2517efa63).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [C source: sds.h:268 (hiredis: sdsRemoveFreeSpace)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=en#line-268) · [LMX adapter: db.lm2:20478](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-20478)

- [`db\redis\sdsTest`](../../docs/core_catalog/bindings/db.lm2#L18093)

  **Call shape [`sdsTest`](../../docs/core_catalog/bindings/db.lm2#L18093):**

  ```lm2
  db\redis\hiredis\sdsTest(input_argc input_argv)
  ```

  Source: [sds.h:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=en#line-281) · [LMX adapter: db.lm2:18086](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18086)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_3140008981a5ca51).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [C source: sds.h:281 (hiredis: sdsTest)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=en#line-281) · [LMX adapter: db.lm2:18086](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18086)

- [`db\redis\sds_free`](../../docs/core_catalog/bindings/db.lm2#L20063)

  **Call shape [`sds_free`](../../docs/core_catalog/bindings/db.lm2#L20063):**

  ```lm2
  db\redis\hiredis\sds_free(input_ptr)
  ```

  **C implementation:** [sds.c:1116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-1116)

  Source: [sds.h:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=en#line-278) · [LMX adapter: db.lm2:20054](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-20054)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_cff81671f128a4bf).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [C source: sds.h:278 (hiredis: sds_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=en#line-278) · [LMX adapter: db.lm2:20054](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-20054)

- [`db\redis\sds_malloc`](../../docs/core_catalog/bindings/db.lm2#L20571)

  Export the allocator used by SDS to the program using SDS. Sometimes the program SDS is linked to, may use a different set of allocators, but may want to allocate or free things that SDS will respectively free or allocate.

  **Call shape [`sds_malloc`](../../docs/core_catalog/bindings/db.lm2#L20571):**

  ```lm2
  db\redis\hiredis\sds_malloc(input_size)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Wrappers to the allocators used by SDS. Note that SDS will actually
  just use the macros defined into sdsalloc.h in order to avoid to pay
  the overhead of function calls. Here we define these wrappers only for
  the programs SDS is linked to, if they want to touch the SDS internals
  even if they use a different allocator.

  </details>

  **C implementation:** [sds.c:1114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-1114)

  Source: [sds.c:1109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-1109) · [sds.h:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=en#line-272) · [LMX adapter: db.lm2:20558](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-20558)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_1195bd3f70855df0).

  **Further reading:** [DevDocs: malloc (related C operation)](https://devdocs.io/c/memory/malloc) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [C source: sds.h:276 (hiredis: sds_malloc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=en#line-276) · [LMX adapter: db.lm2:20558](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-20558)

- [`db\redis\sds_realloc`](../../docs/core_catalog/bindings/db.lm2#L18212)

  **Call shape [`sds_realloc`](../../docs/core_catalog/bindings/db.lm2#L18212):**

  ```lm2
  db\redis\hiredis\sds_realloc(input_ptr input_size)
  ```

  **C implementation:** [sds.c:1115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-1115)

  Source: [sds.h:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=en#line-277) · [LMX adapter: db.lm2:18199](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18199)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_d5f2eea9b536de88).

  **Further reading:** [DevDocs: realloc (related C operation)](https://devdocs.io/c/memory/realloc) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [C source: sds.h:277 (hiredis: sds_realloc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=en#line-277) · [LMX adapter: db.lm2:18199](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18199)

- [`db\redis\sdsalloc`](../../docs/core_catalog/bindings/db.lm2#L17394)

  sdsalloc() = sdsavail() + sdslen()

  **Call shape [`sdsalloc`](../../docs/core_catalog/bindings/db.lm2#L17394):**

  ```lm2
  db\redis\hiredis\sdsalloc(input_s)
  ```

  **Implementation in header:** [sds.h:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=en#line-190) · [LMX adapter: db.lm2:17388](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17388)

  Source: [sds.h:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=en#line-189) · [LMX adapter: db.lm2:17388](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17388) · [sds.h:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=en#line-190) · [LMX adapter: db.lm2:17388](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17388)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_a07f1f7b78e3037c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [C source: sds.h:190 (hiredis: sdsalloc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=en#line-190) · [LMX adapter: db.lm2:17388](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17388)

- [`db\redis\sdsavail`](../../docs/core_catalog/bindings/db.lm2#L17399)

  **Call shape [`sdsavail`](../../docs/core_catalog/bindings/db.lm2#L17399):**

  ```lm2
  db\redis\hiredis\sdsavail(input_s)
  ```

  **Implementation in header:** [sds.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=en#line-114) · [LMX adapter: db.lm2:17388](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17388)

  Source: [sds.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=en#line-114) · [LMX adapter: db.lm2:17388](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17388)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_6f092252bab7e64b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [C source: sds.h:114 (hiredis: sdsavail)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=en#line-114) · [LMX adapter: db.lm2:17388](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17388)

- [`db\redis\sdscat`](../../docs/core_catalog/bindings/db.lm2#L19132)

  Append the specified null termianted C string to the sds string 's'.

  **Call shape [`sdscat`](../../docs/core_catalog/bindings/db.lm2#L19132):**

  ```lm2
  db\redis\hiredis\sdscat(input_s input_t)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  After the call, the passed sds string is no longer valid and all the
  references must be substituted with the new pointer returned by the call.

  </details>

  **C implementation:** [sds.c:396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-396)

  Source: [sds.c:392](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-392) · [sds.h:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=en#line-235) · [LMX adapter: db.lm2:19124](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19124)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_c663a12f3c6c3465).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [C source: sds.h:235 (hiredis: sdscat)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=en#line-235) · [LMX adapter: db.lm2:19124](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19124)

- [`db\redis\sdscatfmt`](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_ea1817eabf280a90)

  **Call form `sdscatfmt`:** variadic arguments require a finite typed specialization

  **C implementation:** [sds.c:584](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-584)

  Source: [sds.h:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=en#line-248) · [LMX description: databases_hiredis.lmx:518](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_hiredis.lmx&lang=en#line-518)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_ea1817eabf280a90).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [C source: sds.h:248 (hiredis: sdscatfmt)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=en#line-248) · [LMX description: databases_hiredis.lmx:518](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_hiredis.lmx&lang=en#line-518)

- [`db\redis\sdscatlen`](../../docs/core_catalog/bindings/db.lm2#L19232)

  Append the specified binary-safe string pointed by 't' of 'len' bytes to the end of the specified sds string 's'.

  **Call shape [`sdscatlen`](../../docs/core_catalog/bindings/db.lm2#L19232):**

  ```lm2
  db\redis\hiredis\sdscatlen(input_s input_t input_len)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  After the call, the passed sds string is no longer valid and all the
  references must be substituted with the new pointer returned by the call.

  </details>

  **C implementation:** [sds.c:381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-381)

  Source: [sds.c:376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-376) · [sds.h:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=en#line-234) · [LMX adapter: db.lm2:19221](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19221)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_770021b9490020c8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [C source: sds.h:234 (hiredis: sdscatlen)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=en#line-234) · [LMX adapter: db.lm2:19221](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19221)

- [`db\redis\sdscatprintf`](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_22804c7b2d8d47ab)

  **Call form `sdscatprintf`:** variadic arguments require a finite typed specialization

  **C implementation:** [sds.c:559](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-559)

  Source: [sds.h:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=en#line-242) · [LMX description: databases_hiredis.lmx:520](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_hiredis.lmx&lang=en#line-520)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_22804c7b2d8d47ab).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [C source: sds.h:242 (hiredis: sdscatprintf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=en#line-242) · [LMX description: databases_hiredis.lmx:520](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_hiredis.lmx&lang=en#line-520)

- [`db\redis\sdscatrepr`](../../docs/core_catalog/bindings/db.lm2#L19173)

  Append to the sds string "s" an escaped string representation where all the non-printable characters (tested with isprint()) are turned into escapes in the form "\n\r\a...." or "\x<hex-number>".

  **Call shape [`sdscatrepr`](../../docs/core_catalog/bindings/db.lm2#L19173):**

  ```lm2
  db\redis\hiredis\sdscatrepr(input_s input_p input_len)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  After the call, the modified sds string is no longer valid and all the
  references must be substituted with the new pointer returned by the call.

  </details>

  **C implementation:** [sds.c:875](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-875)

  Source: [sds.c:869](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-869) · [sds.h:259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=en#line-259) · [LMX adapter: db.lm2:19162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19162)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_15a8ebc275173bed).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [C source: sds.h:259 (hiredis: sdscatrepr)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=en#line-259) · [LMX adapter: db.lm2:19162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19162)

- [`db\redis\sdscatsds`](../../docs/core_catalog/bindings/db.lm2#L19216)

  Append the specified sds 't' to the existing sds 's'.

  **Call shape [`sdscatsds`](../../docs/core_catalog/bindings/db.lm2#L19216):**

  ```lm2
  db\redis\hiredis\sdscatsds(input_s input_t)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  After the call, the modified sds string is no longer valid and all the
  references must be substituted with the new pointer returned by the call.

  </details>

  **C implementation:** [sds.c:404](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-404)

  Source: [sds.c:400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-400) · [sds.h:236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=en#line-236) · [LMX adapter: db.lm2:19208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19208)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_1219456f18aa2970).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [C source: sds.h:236 (hiredis: sdscatsds)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=en#line-236) · [LMX adapter: db.lm2:19208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19208)

- [`db\redis\sdscatvprintf`](../../docs/core_catalog/bindings/db.lm2#L19203)

  Like sdscatprintf() but gets va_list instead of being variadic.

  **Call shape [`sdscatvprintf`](../../docs/core_catalog/bindings/db.lm2#L19203):**

  ```lm2
  db\redis\hiredis\sdscatvprintf(input_s input_fmt input_ap)
  ```

  **C implementation:** [sds.c:506](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-506)

  Source: [sds.c:505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-505) · [sds.h:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=en#line-240) · [LMX adapter: db.lm2:19193](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19193)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_36effcd5d7e6769b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [C source: sds.h:240 (hiredis: sdscatvprintf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=en#line-240) · [LMX adapter: db.lm2:19193](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19193)

- [`db\redis\sdsclear`](../../docs/core_catalog/bindings/db.lm2#L20518)

  Modify an sds string in-place to make it empty (zero length). However all the existing buffer is not discarded but set as free space so that next append operations will not require allocations up to the number of bytes previously available.

  **Call shape [`sdsclear`](../../docs/core_catalog/bindings/db.lm2#L20518):**

  ```lm2
  db\redis\hiredis\sdsclear(input_s)
  ```

  **C implementation:** [sds.c:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-186)

  Source: [sds.c:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-182) · [sds.h:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=en#line-252) · [LMX adapter: db.lm2:20511](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-20511)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_904e39db26b10c4f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [C source: sds.h:252 (hiredis: sdsclear)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=en#line-252) · [LMX adapter: db.lm2:20511](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-20511)

- [`db\redis\sdscmp`](../../docs/core_catalog/bindings/db.lm2#L17374)

  Compare two sds strings s1 and s2 with memcmp().

  **Result:** positive if s1 > s2.
  negative if s1 < s2.
  0 if s1 and s2 are exactly the same binary string.

  If two strings share exactly the same prefix, but one of the two has
  additional characters, the longer string is considered to be greater than
  the smaller one.

  **Call shape [`sdscmp`](../../docs/core_catalog/bindings/db.lm2#L17374):**

  ```lm2
  db\redis\hiredis\sdscmp(input_s1 input_s2)
  ```

  **C implementation:** [sds.c:784](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-784)

  Source: [sds.c:773](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-773) · [sds.h:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=en#line-253) · [LMX adapter: db.lm2:17364](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17364)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_eb5f7451e448fa2e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [C source: sds.h:253 (hiredis: sdscmp)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=en#line-253) · [LMX adapter: db.lm2:17364](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17364)

- [`db\redis\sdscpy`](../../docs/core_catalog/bindings/db.lm2#L19140)

  Like sdscpylen() but 't' must be a null-terminated string so that the length of the string is obtained with strlen().

  **Call shape [`sdscpy`](../../docs/core_catalog/bindings/db.lm2#L19140):**

  ```lm2
  db\redis\hiredis\sdscpy(input_s input_t)
  ```

  **C implementation:** [sds.c:423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-423)

  Source: [sds.c:421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-421) · [sds.h:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=en#line-238) · [LMX adapter: db.lm2:19124](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19124)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_b4ce178c3dd22948).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [C source: sds.h:238 (hiredis: sdscpy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=en#line-238) · [LMX adapter: db.lm2:19124](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19124)

- [`db\redis\sdscpylen`](../../docs/core_catalog/bindings/db.lm2#L19188)

  Destructively modify the sds string 's' to hold the specified binary safe string pointed by 't' of length 'len' bytes.

  **Call shape [`sdscpylen`](../../docs/core_catalog/bindings/db.lm2#L19188):**

  ```lm2
  db\redis\hiredis\sdscpylen(input_s input_t input_len)
  ```

  **C implementation:** [sds.c:410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-410)

  Source: [sds.c:408](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-408) · [sds.h:237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=en#line-237) · [LMX adapter: db.lm2:19177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19177)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_208fff52ff97d2c0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [C source: sds.h:237 (hiredis: sdscpylen)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=en#line-237) · [LMX adapter: db.lm2:19177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19177)

- [`db\redis\sdsdup`](../../docs/core_catalog/bindings/db.lm2#L17384)

  Duplicate an sds string.

  **Call shape [`sdsdup`](../../docs/core_catalog/bindings/db.lm2#L17384):**

  ```lm2
  db\redis\hiredis\sdsdup(input_s)
  ```

  **C implementation:** [sds.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-153)

  Source: [sds.c:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-152) · [sds.h:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=en#line-231) · [LMX adapter: db.lm2:17378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17378)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_2573fd0ba47db05c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [C source: sds.h:231 (hiredis: sdsdup)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=en#line-231) · [LMX adapter: db.lm2:17378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17378)

- [`db\redis\sdsempty`](../../docs/core_catalog/bindings/db.lm2#L19562)

  Create an empty (zero length) sds string. Even in this case the string always has an implicit null term.

  **Call shape [`sdsempty`](../../docs/core_catalog/bindings/db.lm2#L19562):**

  ```lm2
  db\redis\hiredis\sdsempty()
  ```

  **C implementation:** [sds.c:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-142)

  Source: [sds.c:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-140) · [sds.h:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=en#line-230) · [LMX adapter: db.lm2:19556](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19556)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_71b9a254666d4ec2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [C source: sds.h:230 (hiredis: sdsempty)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=en#line-230) · [LMX adapter: db.lm2:19556](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19556)

- [`db\redis\sdsfree`](../../docs/core_catalog/bindings/db.lm2#L20524)

  Free an sds string. No operation is performed if 's' is NULL.

  **Call shape [`sdsfree`](../../docs/core_catalog/bindings/db.lm2#L20524):**

  ```lm2
  db\redis\hiredis\sdsfree(input_s)
  ```

  **C implementation:** [sds.c:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-158)

  Source: [sds.c:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-157) · [sds.h:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=en#line-232) · [LMX adapter: db.lm2:20511](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-20511)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_571e7a3d75625160).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [C source: sds.h:232 (hiredis: sdsfree)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=en#line-232) · [LMX adapter: db.lm2:20511](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-20511)

- [`db\redis\sdsfreesplitres`](../../docs/core_catalog/bindings/db.lm2#L19033)

  Free the result returned by sdssplitlen(), or do nothing if 'tokens' is NULL.

  **Call shape [`sdsfreesplitres`](../../docs/core_catalog/bindings/db.lm2#L19033):**

  ```lm2
  db\redis\hiredis\sdsfreesplitres(input_tokens input_count)
  ```

  **C implementation:** [sds.c:862](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-862)

  Source: [sds.c:861](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-861) · [sds.h:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=en#line-255) · [LMX adapter: db.lm2:19026](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19026)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_6070977ddb5dcee7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [C source: sds.h:255 (hiredis: sdsfreesplitres)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=en#line-255) · [LMX adapter: db.lm2:19026](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19026)

- [`db\redis\sdsfromlonglong`](../../docs/core_catalog/bindings/db.lm2#L17669)

  Create an sds string from a long long value. It is much faster than:

  **Call shape [`sdsfromlonglong`](../../docs/core_catalog/bindings/db.lm2#L17669):**

  ```lm2
  db\redis\hiredis\sdsfromlonglong(input_value)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  sdscatprintf(sdsempty(),"%lld\n", value);

  </details>

  **C implementation:** [sds.c:498](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-498)

  Source: [sds.c:494](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-494) · [sds.h:258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=en#line-258) · [LMX adapter: db.lm2:17663](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17663)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_7bc95fdc5e030697).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [C source: sds.h:258 (hiredis: sdsfromlonglong)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=en#line-258) · [LMX adapter: db.lm2:17663](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17663)

- [`db\redis\sdsgrowzero`](../../docs/core_catalog/bindings/db.lm2#L19298)

  Grow the sds to have the specified length. Bytes that were not part of the original length of the sds will be set to zero.

  **Call shape [`sdsgrowzero`](../../docs/core_catalog/bindings/db.lm2#L19298):**

  ```lm2
  db\redis\hiredis\sdsgrowzero(input_s input_len)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  if the specified length is smaller than the current length, no operation
  is performed.

  </details>

  **C implementation:** [sds.c:363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-363)

  Source: [sds.c:358](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-358) · [sds.h:233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=en#line-233) · [LMX adapter: db.lm2:19289](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19289)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_e28f98ce51d45b5a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [C source: sds.h:233 (hiredis: sdsgrowzero)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=en#line-233) · [LMX adapter: db.lm2:19289](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19289)

- [`db\redis\sdsinclen`](../../docs/core_catalog/bindings/db.lm2#L19285)

  **Call shape [`sdsinclen`](../../docs/core_catalog/bindings/db.lm2#L19285):**

  ```lm2
  db\redis\hiredis\sdsinclen(input_s input_inc)
  ```

  **Implementation in header:** [sds.h:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=en#line-164) · [LMX adapter: db.lm2:19279](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19279)

  Source: [sds.h:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=en#line-164) · [LMX adapter: db.lm2:19279](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19279)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_ac4646f1a3f022cb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [C source: sds.h:164 (hiredis: sdsinclen)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=en#line-164) · [LMX adapter: db.lm2:19279](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19279)

- [`db\redis\sdsjoin`](../../docs/core_catalog/bindings/db.lm2#L18991)

  Join an array of C strings using the specified separator (also a C string). Returns the result as an sds string.

  **Call shape [`sdsjoin`](../../docs/core_catalog/bindings/db.lm2#L18991):**

  ```lm2
  db\redis\hiredis\sdsjoin(input_argv input_argc input_sep)
  ```

  **C implementation:** [sds.c:1086](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-1086)

  Source: [sds.c:1084](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-1084) · [sds.h:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=en#line-262) · [LMX adapter: db.lm2:18981](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18981)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_62cc635fee6ac47e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [C source: sds.h:262 (hiredis: sdsjoin)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=en#line-262) · [LMX adapter: db.lm2:18981](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18981)

- [`db\redis\sdsjoinsds`](../../docs/core_catalog/bindings/db.lm2#L19069)

  Like sdsjoin, but joins an array of SDS strings.

  **Call shape [`sdsjoinsds`](../../docs/core_catalog/bindings/db.lm2#L19069):**

  ```lm2
  db\redis\hiredis\sdsjoinsds(input_argv input_argc input_sep input_seplen)
  ```

  **C implementation:** [sds.c:1098](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-1098)

  Source: [sds.c:1097](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-1097) · [sds.h:263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=en#line-263) · [LMX adapter: db.lm2:19057](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19057)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_1aeb3ac667375cb6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [C source: sds.h:263 (hiredis: sdsjoinsds)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=en#line-263) · [LMX adapter: db.lm2:19057](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19057)

- [`db\redis\sdslen`](../../docs/core_catalog/bindings/db.lm2#L17404)

  **Call shape [`sdslen`](../../docs/core_catalog/bindings/db.lm2#L17404):**

  ```lm2
  db\redis\hiredis\sdslen(input_s)
  ```

  **Implementation in header:** [sds.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=en#line-97) · [LMX adapter: db.lm2:17388](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17388)

  Source: [sds.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=en#line-97) · [LMX adapter: db.lm2:17388](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17388)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_7c33f7f035161c35).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [C source: sds.h:97 (hiredis: sdslen)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=en#line-97) · [LMX adapter: db.lm2:17388](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17388)

- [`db\redis\sdsmapchars`](../../docs/core_catalog/bindings/db.lm2#L19157)

  Modify the string substituting all the occurrences of the set of characters specified in the 'from' string to the corresponding character in the 'to' array.

  **Call shape [`sdsmapchars`](../../docs/core_catalog/bindings/db.lm2#L19157):**

  ```lm2
  db\redis\hiredis\sdsmapchars(input_s input_from input_to input_setlen)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  For instance: sdsmapchars(mystring, "ho", "01", 2)
  will have the effect of turning the string "hello" into "0ell1".

  The function returns the sds string pointer, that is always the same
  as the input pointer since no resize is needed.

  </details>

  **C implementation:** [sds.c:1070](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-1070)

  Source: [sds.c:1061](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-1061) · [sds.h:261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=en#line-261) · [LMX adapter: db.lm2:19145](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19145)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_cb6a6d6763f47f98).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [C source: sds.h:261 (hiredis: sdsmapchars)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=en#line-261) · [LMX adapter: db.lm2:19145](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19145)

- [`db\redis\sdsnew`](../../docs/core_catalog/bindings/db.lm2#L17327)

  Create a new sds string starting from a null terminated C string.

  **Call shape [`sdsnew`](../../docs/core_catalog/bindings/db.lm2#L17327):**

  ```lm2
  db\redis\hiredis\sdsnew(input_init)
  ```

  **C implementation:** [sds.c:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-147)

  Source: [sds.c:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-146) · [sds.h:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=en#line-229) · [LMX adapter: db.lm2:17321](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17321)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_de12b44eb4bf15d6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [C source: sds.h:229 (hiredis: sdsnew)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=en#line-229) · [LMX adapter: db.lm2:17321](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17321)

- [`db\redis\sdsnewlen`](../../docs/core_catalog/bindings/db.lm2#L18068)

  Create a new sds string with the content specified by the 'init' pointer and 'initlen'. If NULL is used for 'init' the string is initialized with zero bytes.

  **Call shape [`sdsnewlen`](../../docs/core_catalog/bindings/db.lm2#L18068):**

  ```lm2
  db\redis\hiredis\sdsnewlen(input_init input_initlen)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The string is always null-terminated (all the sds strings are, always) so
  even if you create an sds string with:

  mystring = sdsnewlen("abc",3);

  You can print the string with printf() as there is an implicit \0 at the
  end of the string. However the string is binary safe and can contain
  \0 characters in the middle, as the length is stored in the sds header.

  </details>

  **C implementation:** [sds.c:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-83)

  Source: [sds.c:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-71) · [sds.h:228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=en#line-228) · [LMX adapter: db.lm2:18059](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18059)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_de7fa1cce642e54b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [C source: sds.h:228 (hiredis: sdsnewlen)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=en#line-228) · [LMX adapter: db.lm2:18059](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18059)

- [`db\redis\sdsrange`](../../docs/core_catalog/bindings/db.lm2#L19262)

  Turn the string into a smaller (or equal) string containing only the substring specified by the 'start' and 'end' indexes.

  **Result:** -1 (error) if sdslen(s) is larger than maximum positive ssize_t value.
  0 on success.

  Example:

  s = sdsnew("Hello World");
  sdsrange(s,1,-1); => "ello World"

  **Call shape [`sdsrange`](../../docs/core_catalog/bindings/db.lm2#L19262):**

  ```lm2
  db\redis\hiredis\sdsrange(input_s input_start input_end)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  start and end can be negative, where -1 means the last character of the
  string, -2 the penultimate character, and so forth.

  The interval is inclusive, so the start and end characters will be part
  of the resulting string.

  The string is modified in-place.

  </details>

  **C implementation:** [sds.c:729](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-729)

  Source: [sds.c:709](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-709) · [sds.h:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=en#line-250) · [LMX adapter: db.lm2:19250](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19250)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_89268329fd5df91a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [C source: sds.h:250 (hiredis: sdsrange)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=en#line-250) · [LMX adapter: db.lm2:19250](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19250)

- [`db\redis\sdssetalloc`](../../docs/core_catalog/bindings/db.lm2#L19308)

  **Call shape [`sdssetalloc`](../../docs/core_catalog/bindings/db.lm2#L19308):**

  ```lm2
  db\redis\hiredis\sdssetalloc(input_s input_newlen)
  ```

  **Implementation in header:** [sds.h:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=en#line-207) · [LMX adapter: db.lm2:19302](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19302)

  Source: [sds.h:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=en#line-207) · [LMX adapter: db.lm2:19302](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19302)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_b8a0ebd788edd852).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [C source: sds.h:207 (hiredis: sdssetalloc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=en#line-207) · [LMX adapter: db.lm2:19302](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19302)

- [`db\redis\sdssetlen`](../../docs/core_catalog/bindings/db.lm2#L19314)

  **Call shape [`sdssetlen`](../../docs/core_catalog/bindings/db.lm2#L19314):**

  ```lm2
  db\redis\hiredis\sdssetlen(input_s input_newlen)
  ```

  **Implementation in header:** [sds.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=en#line-140) · [LMX adapter: db.lm2:19302](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19302)

  Source: [sds.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=en#line-140) · [LMX adapter: db.lm2:19302](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19302)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_1ef63e9b3ad0032a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [C source: sds.h:140 (hiredis: sdssetlen)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=en#line-140) · [LMX adapter: db.lm2:19302](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19302)

- [`db\redis\sdssplitargs`](../../docs/core_catalog/bindings/db.lm2#L18041)

  Split a line into arguments, where every argument can be in the following programming-language REPL-alike form:

  **Call shape [`sdssplitargs`](../../docs/core_catalog/bindings/db.lm2#L18041):**

  ```lm2
  db\redis\hiredis\sdssplitargs(input_line input_argc)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  foo bar "newline are supported\n" and "\xff\x00otherstuff"

  The number of arguments is stored into *argc, and an array
  of sds is returned.

  The caller should free the resulting array of sds strings with
  sdsfreesplitres().

  Note that sdscatrepr() is able to convert back a string into
  a quoted string in the same format sdssplitargs() is able to parse.

  The function returns the allocated tokens on success, even when the
  input string is empty, or NULL if the input contains unbalanced
  quotes or closed quotes followed by non space characters
  as in: "foo"bar or "foo'

  </details>

  **C implementation:** [sds.c:943](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-943)

  Source: [sds.c:924](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-924) · [sds.h:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=en#line-260) · [LMX adapter: db.lm2:18033](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18033)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_9ecdf24d0dd115d4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [C source: sds.h:260 (hiredis: sdssplitargs)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=en#line-260) · [LMX adapter: db.lm2:18033](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18033)

- [`db\redis\sdssplitlen`](../../docs/core_catalog/bindings/db.lm2#L18013)

  Split 's' with separator in 'sep'. An array of sds strings is returned. *count will be set by reference to the number of tokens returned.

  **Call shape [`sdssplitlen`](../../docs/core_catalog/bindings/db.lm2#L18013):**

  ```lm2
  db\redis\hiredis\sdssplitlen(input_s input_len input_sep input_seplen input_count)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  On out of memory, zero length string, zero length
  separator, NULL is returned.

  Note that 'sep' is able to split a string using
  a multi-character separator. For example
  sdssplit("foo_-_bar","_-_"); will return two
  elements "foo" and "bar".

  This version of the function is binary-safe but
  requires length arguments. sdssplit() is just the
  same function but for zero-terminated strings.

  </details>

  **C implementation:** [sds.c:812](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-812)

  Source: [sds.c:796](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-796) · [sds.h:254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=en#line-254) · [LMX adapter: db.lm2:17998](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17998)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_0b17891cf6ecd908).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [C source: sds.h:254 (hiredis: sdssplitlen)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=en#line-254) · [LMX adapter: db.lm2:17998](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17998)

- [`db\redis\sdstolower`](../../docs/core_catalog/bindings/db.lm2#L20530)

  Apply tolower() to every character of the sds string 's'.

  **Call shape [`sdstolower`](../../docs/core_catalog/bindings/db.lm2#L20530):**

  ```lm2
  db\redis\hiredis\sdstolower(input_s)
  ```

  **C implementation:** [sds.c:760](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-760)

  Source: [sds.c:759](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-759) · [sds.h:256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=en#line-256) · [LMX adapter: db.lm2:20511](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-20511)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_dcd2fb8040cfc31d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [C source: sds.h:256 (hiredis: sdstolower)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=en#line-256) · [LMX adapter: db.lm2:20511](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-20511)

- [`db\redis\sdstoupper`](../../docs/core_catalog/bindings/db.lm2#L20536)

  Apply toupper() to every character of the sds string 's'.

  **Call shape [`sdstoupper`](../../docs/core_catalog/bindings/db.lm2#L20536):**

  ```lm2
  db\redis\hiredis\sdstoupper(input_s)
  ```

  **C implementation:** [sds.c:767](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-767)

  Source: [sds.c:766](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-766) · [sds.h:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=en#line-257) · [LMX adapter: db.lm2:20511](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-20511)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_6c891d56da70276e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [C source: sds.h:257 (hiredis: sdstoupper)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=en#line-257) · [LMX adapter: db.lm2:20511](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-20511)

- [`db\redis\sdstrim`](../../docs/core_catalog/bindings/db.lm2#L19120)

  Remove the part of the string from left and from right composed just of contiguous characters found in 'cset', that is a null terminted C string.

  **Call shape [`sdstrim`](../../docs/core_catalog/bindings/db.lm2#L19120):**

  ```lm2
  db\redis\hiredis\sdstrim(input_s input_cset)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  After the call, the modified sds string is no longer valid and all the
  references must be substituted with the new pointer returned by the call.

  Example:

  s = sdsnew("AA...AA.a.aa.aHelloWorld     :::");
  s = sdstrim(s,"Aa. :");
  printf("%s\n", s);

  Output will be just "Hello World".

  </details>

  **C implementation:** [sds.c:694](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-694)

  Source: [sds.c:680](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-680) · [sds.h:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=en#line-249) · [LMX adapter: db.lm2:19111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19111)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_0b44087a60a6b5ad).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [C source: sds.h:249 (hiredis: sdstrim)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=en#line-249) · [LMX adapter: db.lm2:19111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19111)

- [`db\redis\sdsupdatelen`](../../docs/core_catalog/bindings/db.lm2#L20543)

  Set the sds string length to the length as obtained with strlen(), so considering as content only up to the first null term character.

  **Call shape [`sdsupdatelen`](../../docs/core_catalog/bindings/db.lm2#L20543):**

  ```lm2
  db\redis\hiredis\sdsupdatelen(input_s)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function is useful when the sds string is hacked manually in some
  way, like in the following example:

  s = sdsnew("foobar");
  s[2] = '\0';
  sdsupdatelen(s);
  printf("%d\n", sdslen(s));

  The output will be "2", but if we comment out the call to sdsupdatelen()
  the output will be "6" as the string was modified but the logical length
  remains 6 bytes.

  </details>

  **C implementation:** [sds.c:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-177)

  Source: [sds.c:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-163) · [sds.h:251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=en#line-251) · [LMX adapter: db.lm2:20511](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-20511)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_945373c122e9a167).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [C source: sds.h:251 (hiredis: sdsupdatelen)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=en#line-251) · [LMX adapter: db.lm2:20511](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-20511)

### Allocators and cleanup

| Arguments | Meaning and use |
| --- | --- |
| `c` | The selected API object: synchronous/asynchronous client, RESP reader, APR Redis client/server or iterator. It retains state between calls. |
| `size`, `ptr`, `nmemb`, `str`, `ha`, `res` | Memory to free/resize, allocation size or element count. ha provides a compatible set of hiredis allocators. |

- [`db\redis\freeRedisRunLoop`](../../docs/core_catalog/bindings/db.lm2#L20141)

  **Call shape [`freeRedisRunLoop`](../../docs/core_catalog/bindings/db.lm2#L20141):**

  ```lm2
  db\redis\hiredis\freeRedisRunLoop(input_redisRunLoop)
  ```

  **Implementation in header:** [macosx.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fmacosx.h&lang=en#line-48) · [LMX adapter: db.lm2:20136](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-20136)

  Source: [macosx.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fmacosx.h&lang=en#line-48) · [LMX adapter: db.lm2:20136](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-20136)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_488d49dfcff1691e).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\hi_calloc`](../../docs/core_catalog/bindings/db.lm2#L20554)

  **Call shape [`hi_calloc`](../../docs/core_catalog/bindings/db.lm2#L20554):**

  ```lm2
  db\redis\hiredis\hi_calloc(input_nmemb input_size)
  ```

  **C implementation:** [alloc.c:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Falloc.c&lang=en#line-70)

  **Implementation in header:** [alloc.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Falloc.h&lang=en#line-62) · [LMX adapter: db.lm2:20548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-20548)

  Source: [alloc.h:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Falloc.h&lang=en#line-85) · [LMX adapter: db.lm2:20548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-20548)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_bdfd54abc10f2e40).

  **Further reading:** [DevDocs: calloc (related C operation)](https://devdocs.io/c/memory/calloc) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\hi_free`](../../docs/core_catalog/bindings/db.lm2#L20058)

  **Call shape [`hi_free`](../../docs/core_catalog/bindings/db.lm2#L20058):**

  ```lm2
  db\redis\hiredis\hi_free(input_ptr)
  ```

  **C implementation:** [alloc.c:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Falloc.c&lang=en#line-86)

  **Implementation in header:** [alloc.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Falloc.h&lang=en#line-78) · [LMX adapter: db.lm2:20054](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-20054)

  Source: [alloc.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Falloc.h&lang=en#line-88) · [LMX adapter: db.lm2:20054](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-20054)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_d7b9f5be111eda8f).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\hi_malloc`](../../docs/core_catalog/bindings/db.lm2#L20563)

  **Call shape [`hi_malloc`](../../docs/core_catalog/bindings/db.lm2#L20563):**

  ```lm2
  db\redis\hiredis\hi_malloc(input_size)
  ```

  **C implementation:** [alloc.c:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Falloc.c&lang=en#line-66)

  **Implementation in header:** [alloc.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Falloc.h&lang=en#line-58) · [LMX adapter: db.lm2:20558](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-20558)

  Source: [alloc.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Falloc.h&lang=en#line-84) · [LMX adapter: db.lm2:20558](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-20558)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_db3d2228f8aae427).

  **Further reading:** [DevDocs: malloc (related C operation)](https://devdocs.io/c/memory/malloc) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\hi_realloc`](../../docs/core_catalog/bindings/db.lm2#L18206)

  **Call shape [`hi_realloc`](../../docs/core_catalog/bindings/db.lm2#L18206):**

  ```lm2
  db\redis\hiredis\hi_realloc(input_ptr input_size)
  ```

  **C implementation:** [alloc.c:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Falloc.c&lang=en#line-78)

  **Implementation in header:** [alloc.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Falloc.h&lang=en#line-70) · [LMX adapter: db.lm2:18199](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18199)

  Source: [alloc.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Falloc.h&lang=en#line-86) · [LMX adapter: db.lm2:18199](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18199)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_5ee611f80c09ef31).

  **Further reading:** [DevDocs: realloc (related C operation)](https://devdocs.io/c/memory/realloc) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\hi_strdup`](../../docs/core_catalog/bindings/db.lm2#L17359)

  **Call shape [`hi_strdup`](../../docs/core_catalog/bindings/db.lm2#L17359):**

  ```lm2
  db\redis\hiredis\hi_strdup(input_str)
  ```

  **C implementation:** [alloc.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Falloc.c&lang=en#line-82)

  **Implementation in header:** [alloc.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Falloc.h&lang=en#line-74) · [LMX adapter: db.lm2:17354](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17354)

  Source: [alloc.h:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Falloc.h&lang=en#line-87) · [LMX adapter: db.lm2:17354](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17354)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_561f2934b320712c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\hiredisResetAllocators`](../../docs/core_catalog/bindings/db.lm2#L19570)

  Reset allocators to use libc defaults

  **Call shape [`hiredisResetAllocators`](../../docs/core_catalog/bindings/db.lm2#L19570):**

  ```lm2
  db\redis\hiredis\hiredisResetAllocators()
  ```

  **C implementation:** [alloc.c:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Falloc.c&lang=en#line-54)

  Source: [alloc.c:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Falloc.c&lang=en#line-53) · [alloc.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Falloc.h&lang=en#line-51) · [LMX adapter: db.lm2:19565](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19565)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_5f2e7f93f9abcdca).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\hiredisSetAllocators`](../../docs/core_catalog/bindings/db.lm2#L20212)

  Override hiredis' allocators with ones supplied by the user

  **Call shape [`hiredisSetAllocators`](../../docs/core_catalog/bindings/db.lm2#L20212):**

  ```lm2
  db\redis\hiredis\hiredisSetAllocators(input_ha)
  ```

  <a id="worked-capi_1deb0c51eaec7ca4"></a>
  **LMX example · `hiredisSetAllocators`**

  Collect the inputs of `hiredisSetAllocators` in one method description.

  ```lm2
  ReadHiredisSetAllocators:
      @db\redis\hiredis\hiredisAllocFuncs: ha
      return: db\redis\hiredis\hiredisAllocFuncs
      run:
          return: db\redis\hiredis\hiredisSetAllocators(ha)
  ```

  Calling `run` yields a `hiredisAllocFuncs` value that another method of the same input type can receive.

  **C implementation:** [alloc.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Falloc.c&lang=en#line-45)

  Source: [alloc.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Falloc.c&lang=en#line-44) · [alloc.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Falloc.h&lang=en#line-50) · [LMX adapter: db.lm2:20206](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-20206)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_1deb0c51eaec7ca4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisFree`](../../docs/core_catalog/bindings/db.lm2#L20351)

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

  Supply a Redis host and port or a Unix socket. The default address is 127.0.0.1:6379. Example license — BSD-3-Clause.

  **Call shape [`redisFree`](../../docs/core_catalog/bindings/db.lm2#L20351):**

  ```lm2
  db\redis\hiredis\redisFree(input_c)
  ```

  **C implementation:** [hiredis.c:737](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=en#line-737)

  Source: [hiredis.h:328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=en#line-328) · [LMX adapter: db.lm2:20347](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-20347) · [example.c:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fhiredis%2Fexamples%2Fexample.c&lang=en#line-83)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_14aab942ef923835).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [C source: hiredis.h:328 (hiredis: redisFree)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=en#line-328) · [LMX adapter: db.lm2:20347](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-20347)

- [`db\redis\redisFreeKeepFd`](../../docs/core_catalog/bindings/db.lm2#L20343)

  **Call shape [`redisFreeKeepFd`](../../docs/core_catalog/bindings/db.lm2#L20343):**

  ```lm2
  db\redis\hiredis\redisFreeKeepFd(input_c)
  ```

  **C implementation:** [hiredis.c:764](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=en#line-764)

  Source: [hiredis.h:329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=en#line-329) · [LMX adapter: db.lm2:20338](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-20338)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_a5f503659de112ca).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [C source: hiredis.h:329 (hiredis: redisFreeKeepFd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=en#line-329) · [LMX adapter: db.lm2:20338](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-20338)

- [`db\redis\win32_freeaddrinfo`](../../docs/core_catalog/bindings/db.lm2#L20416)

  **Call shape [`win32_freeaddrinfo`](../../docs/core_catalog/bindings/db.lm2#L20416):**

  ```lm2
  db\redis\hiredis\win32_freeaddrinfo(input_res)
  ```

  **C implementation:** [sockcompat.c:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsockcompat.c&lang=en#line-149)

  Source: [sockcompat.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsockcompat.h&lang=en#line-62) · [LMX adapter: db.lm2:20412](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-20412)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_5720252c7608f449).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

### Connection buffers

| Arguments | Meaning and use |
| --- | --- |
| `c` | The selected API object: synchronous/asynchronous client, RESP reader, APR Redis client/server or iterator. It retains state between calls. |
| `done` | Receives the completion flag from redisBufferWrite, indicating whether the output buffer has been fully sent. |

- [`db\redis\redisBufferWrite`](../../docs/core_catalog/bindings/db.lm2#L18820)

  Write the output buffer to the socket.

  **Call shape [`redisBufferWrite`](../../docs/core_catalog/bindings/db.lm2#L18820):**

  ```lm2
  db\redis\hiredis\redisBufferWrite(input_c input_done)
  ```

  <a id="worked-capi_a52bcefafbc2c14e"></a>
  **LMX example · `redisBufferWrite`**

  Compare the result of `redisBufferWrite` with a reference value `expected` of the same type.

  ```lm2
  int: observed := db\redis\hiredis\redisBufferWrite(c done), matches := observed = expected
  ```

  The call runs once. On a mismatch both the actual and expected values remain available.

  <details>
  <summary>Details from the library documentation</summary>

  Returns REDIS_OK when the buffer is empty, or (a part of) the buffer was
  successfully written to the socket. When the buffer is empty after the
  write operation, "done" is set to 1 (if given).

  Returns REDIS_ERR if an unrecoverable error occurred in the underlying
  c->funcs->write function.

  </details>

  **C implementation:** [hiredis.c:1011](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=en#line-1011)

  Source: [hiredis.c:1002](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=en#line-1002) · [hiredis.h:331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=en#line-331) · [LMX adapter: db.lm2:18812](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18812)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_a52bcefafbc2c14e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [C source: hiredis.h:331 (hiredis: redisBufferWrite)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=en#line-331) · [LMX adapter: db.lm2:18812](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18812)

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

- [`db\redis\redis_add_server`](../../docs/core_catalog/bindings/db.lm2#L17096)

  Adds a server to a client object Adding servers is not thread safe, and should be done once at startup.

  **Call shape [`apr_redis_add_server`](../../docs/core_catalog/bindings/db.lm2#L17096):**

  ```lm2
  db\redis\apr_util\redis_add_server(input_rc input_server)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  warning: Changing servers after startup may cause keys to go to
  different servers.

  </details>

  **C implementation:** [apr_redis.c:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fredis%2Fapr_redis.c&lang=en#line-143)

  Source: [apr_redis.h:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=en#line-176) · [LMX adapter: db.lm2:17088](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17088) · [apr_redis.h:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=en#line-184) · [LMX adapter: db.lm2:17088](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17088)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_02111ffbc879e844).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\redis\redis_create`](../../docs/core_catalog/bindings/db.lm2#L16838)

  Creates a new redisd client object

  **Call shape [`apr_redis_create`](../../docs/core_catalog/bindings/db.lm2#L16838):**

  ```lm2
  db\redis\apr_util\redis_create(input_p input_max_servers input_flags input_rc)
  ```

  **C implementation:** [apr_redis.c:483](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fredis%2Fapr_redis.c&lang=en#line-483)

  Source: [apr_redis.h:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=en#line-239) · [LMX adapter: db.lm2:16826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-16826) · [apr_redis.h:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=en#line-246) · [LMX adapter: db.lm2:16826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-16826)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_d0e1566f5fa06fc1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\redis\redis_decr`](../../docs/core_catalog/bindings/db.lm2#L16930)

  Decrements a value

  **Call shape [`apr_redis_decr`](../../docs/core_catalog/bindings/db.lm2#L16930):**

  ```lm2
  db\redis\apr_util\redis_decr(input_rc input_key input_inc input_new_value)
  ```

  **C implementation:** [apr_redis.c:1403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fredis%2Fapr_redis.c&lang=en#line-1403)

  Source: [apr_redis.h:339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=en#line-339) · [LMX adapter: db.lm2:16918](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-16918) · [apr_redis.h:346](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=en#line-346) · [LMX adapter: db.lm2:16918](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-16918)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_eaa565f194e81e59).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\redis\redis_delete`](../../docs/core_catalog/bindings/db.lm2#L16970)

  Deletes a key from a server

  **Call shape [`apr_redis_delete`](../../docs/core_catalog/bindings/db.lm2#L16970):**

  ```lm2
  db\redis\apr_util\redis_delete(input_rc input_key input_timeout)
  ```

  **C implementation:** [apr_redis.c:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fredis%2Fapr_redis.c&lang=en#line-1030)

  Source: [apr_redis.h:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=en#line-298) · [LMX adapter: db.lm2:16960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-16960) · [apr_redis.h:304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=en#line-304) · [LMX adapter: db.lm2:16960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-16960)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_58d75b1a88e7f02f).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\redis\redis_disable_server`](../../docs/core_catalog/bindings/db.lm2#L17077)

  Disable a Server

  **Call shape [`apr_redis_disable_server`](../../docs/core_catalog/bindings/db.lm2#L17077):**

  ```lm2
  db\redis\apr_util\redis_disable_server(input_rc input_rs)
  ```

  **C implementation:** [apr_redis.c:297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fredis%2Fapr_redis.c&lang=en#line-297)

  Source: [apr_redis.h:208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=en#line-208) · [LMX adapter: db.lm2:17069](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17069) · [apr_redis.h:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=en#line-213) · [LMX adapter: db.lm2:17069](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17069)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_0a3d190135de4c7e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\redis\redis_enable_server`](../../docs/core_catalog/bindings/db.lm2#L17084)

  Enables a Server for use again

  **Call shape [`apr_redis_enable_server`](../../docs/core_catalog/bindings/db.lm2#L17084):**

  ```lm2
  db\redis\apr_util\redis_enable_server(input_rc input_rs)
  ```

  **C implementation:** [apr_redis.c:285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fredis%2Fapr_redis.c&lang=en#line-285)

  Source: [apr_redis.h:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=en#line-199) · [LMX adapter: db.lm2:17069](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17069) · [apr_redis.h:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=en#line-204) · [LMX adapter: db.lm2:17069](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17069)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_adb2913a005881ce).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\redis\redis_find_server`](../../docs/core_catalog/bindings/db.lm2#L16955)

  Finds a Server object based on a hostname/port pair

  **Result:** Server with matching Hostname and Port, or NULL if none was found.

  **Call shape [`apr_redis_find_server`](../../docs/core_catalog/bindings/db.lm2#L16955):**

  ```lm2
  db\redis\apr_util\redis_find_server(input_rc input_host input_port)
  ```

  **C implementation:** [apr_redis.c:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fredis%2Fapr_redis.c&lang=en#line-219)

  Source: [apr_redis.h:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=en#line-188) · [LMX adapter: db.lm2:16944](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-16944) · [apr_redis.h:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=en#line-195) · [LMX adapter: db.lm2:16944](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-16944)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_6c9ccb4c518c0e89).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\redis\redis_find_server_hash`](../../docs/core_catalog/bindings/db.lm2#L16913)

  Picks a server based on a hash

  **Result:** server that controls specified hash

  **Call shape [`apr_redis_find_server_hash`](../../docs/core_catalog/bindings/db.lm2#L16913):**

  ```lm2
  db\redis\apr_util\redis_find_server_hash(input_rc input_hash)
  ```

  <a id="worked-capi_0ea96f1bf90f2e84"></a>
  **LMX example · `apr_redis_find_server_hash`**

  Save the address returned by `redis_find_server_hash` and check it before accessing the data.

  ```lm2
  @db\redis\apr_util\apr_redis_server_t: address := db\redis\apr_util\redis_find_server_hash(rc hash)
  int: hasAddress := address != 0
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  <details>
  <summary>Details from the library documentation</summary>

  see: apr_redis_hash

  </details>

  **C implementation:** [apr_redis.c:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fredis%2Fapr_redis.c&lang=en#line-158)

  Source: [apr_redis.h:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=en#line-159) · [LMX adapter: db.lm2:16904](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-16904) · [apr_redis.h:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=en#line-166) · [LMX adapter: db.lm2:16904](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-16904)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_0ea96f1bf90f2e84).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hash table](https://en.wikipedia.org/wiki/Hash_table) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\redis\redis_find_server_hash_default`](../../docs/core_catalog/bindings/db.lm2#L16821)

  server selection compatible with the standard Perl Client.

  **Call shape [`apr_redis_find_server_hash_default`](../../docs/core_catalog/bindings/db.lm2#L16821):**

  ```lm2
  db\redis\apr_util\redis_find_server_hash_default(input_baton input_rc input_hash)
  ```

  **C implementation:** [apr_redis.c:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fredis%2Fapr_redis.c&lang=en#line-169)

  Source: [apr_redis.h:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=en#line-169) · [LMX adapter: db.lm2:16810](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-16810) · [apr_redis.h:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=en#line-172) · [LMX adapter: db.lm2:16810](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-16810)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_a13472fb8435ba91).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hash table](https://en.wikipedia.org/wiki/Hash_table) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\redis\redis_getp`](../../docs/core_catalog/bindings/db.lm2#L17048)

  Gets a value from the server, allocating the value out of p

  **Call shape [`apr_redis_getp`](../../docs/core_catalog/bindings/db.lm2#L17048):**

  ```lm2
  db\redis\apr_util\redis_getp(input_rc input_p input_key input_baton input_len input_flags)
  ```

  **C implementation:** [apr_redis.c:938](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fredis%2Fapr_redis.c&lang=en#line-938)

  Source: [apr_redis.h:251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=en#line-251) · [LMX adapter: db.lm2:17032](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17032) · [apr_redis.h:261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=en#line-261) · [LMX adapter: db.lm2:17032](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17032)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_f21095fc223f0872).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\redis\redis_hash`](../../docs/core_catalog/bindings/db.lm2#L16987)

  Creates a crc32 hash used to split keys between servers The crc32 hash is not compatible with old redisd clients.

  **Result:** crc32 hash of data

  **Call shape [`apr_redis_hash`](../../docs/core_catalog/bindings/db.lm2#L16987):**

  ```lm2
  db\redis\apr_util\redis_hash(input_rc input_data input_data_len)
  ```

  **C implementation:** [apr_redis.c:603](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fredis%2Fapr_redis.c&lang=en#line-603)

  Source: [apr_redis.h:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=en#line-133) · [LMX adapter: db.lm2:16975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-16975) · [apr_redis.h:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=en#line-141) · [LMX adapter: db.lm2:16975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-16975)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_b24fb25c54aac5c7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hash table](https://en.wikipedia.org/wiki/Hash_table) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\redis\redis_hash_crc32`](../../docs/core_catalog/bindings/db.lm2#L16796)

  Pure CRC32 Hash. Used by some clients.

  **Call shape [`apr_redis_hash_crc32`](../../docs/core_catalog/bindings/db.lm2#L16796):**

  ```lm2
  db\redis\apr_util\redis_hash_crc32(input_baton input_data input_data_len)
  ```

  **C implementation:** [apr_redis.c:579](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fredis%2Fapr_redis.c&lang=en#line-579)

  Source: [apr_redis.h:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=en#line-145) · [LMX adapter: db.lm2:16785](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-16785) · [apr_redis.h:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=en#line-148) · [LMX adapter: db.lm2:16785](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-16785)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_4505ddcc0ec4daa8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hash table](https://en.wikipedia.org/wiki/Hash_table) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\redis\redis_hash_default`](../../docs/core_catalog/bindings/db.lm2#L16805)

  hash compatible with the standard Perl Client.

  **Call shape [`apr_redis_hash_default`](../../docs/core_catalog/bindings/db.lm2#L16805):**

  ```lm2
  db\redis\apr_util\redis_hash_default(input_baton input_data input_data_len)
  ```

  **C implementation:** [apr_redis.c:593](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fredis%2Fapr_redis.c&lang=en#line-593)

  Source: [apr_redis.h:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=en#line-152) · [LMX adapter: db.lm2:16785](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-16785) · [apr_redis.h:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=en#line-155) · [LMX adapter: db.lm2:16785](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-16785)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_960531d96badc468).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hash table](https://en.wikipedia.org/wiki/Hash_table) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\redis\redis_incr`](../../docs/core_catalog/bindings/db.lm2#L16939)

  Increments a value

  **Call shape [`apr_redis_incr`](../../docs/core_catalog/bindings/db.lm2#L16939):**

  ```lm2
  db\redis\apr_util\redis_incr(input_rc input_key input_inc input_new_value)
  ```

  **C implementation:** [apr_redis.c:1397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fredis%2Fapr_redis.c&lang=en#line-1397)

  Source: [apr_redis.h:328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=en#line-328) · [LMX adapter: db.lm2:16918](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-16918) · [apr_redis.h:335](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=en#line-335) · [LMX adapter: db.lm2:16918](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-16918)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_ef8ec22de442f1ba).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\redis\redis_info`](../../docs/core_catalog/bindings/db.lm2#L16891)

  Query a server's INFO

  **Call shape [`apr_redis_info`](../../docs/core_catalog/bindings/db.lm2#L16891):**

  ```lm2
  db\redis\apr_util\redis_info(input_rs input_p input_baton)
  ```

  **C implementation:** [apr_redis.c:1159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fredis%2Fapr_redis.c&lang=en#line-1159)

  Source: [apr_redis.h:318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=en#line-318) · [LMX adapter: db.lm2:16881](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-16881) · [apr_redis.h:324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=en#line-324) · [LMX adapter: db.lm2:16881](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-16881)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_38172d803dec10d1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\redis\redis_multgetp`](../../docs/core_catalog/bindings/db.lm2#L17064)

  Gets multiple values from the server, allocating the values out of p

  **Call shape [`apr_redis_multgetp`](../../docs/core_catalog/bindings/db.lm2#L17064):**

  ```lm2
  db\redis\apr_util\redis_multgetp(input_rc input_temp_pool input_data_pool input_values)
  ```

  **C implementation:** [apr_redis.c:1409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fredis%2Fapr_redis.c&lang=en#line-1409)

  Source: [apr_redis.h:358](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=en#line-358) · [LMX adapter: db.lm2:17053](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17053) · [apr_redis.h:368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=en#line-368) · [LMX adapter: db.lm2:17053](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17053)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_b6263fa623c9a745).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\redis\redis_ping`](../../docs/core_catalog/bindings/db.lm2#L17107)

  Pings the server

  **Call shape [`apr_redis_ping`](../../docs/core_catalog/bindings/db.lm2#L17107):**

  ```lm2
  db\redis\apr_util\redis_ping(input_rs)
  ```

  **C implementation:** [apr_redis.c:1112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fredis%2Fapr_redis.c&lang=en#line-1112)

  Source: [apr_redis.h:352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=en#line-352) · [LMX adapter: db.lm2:17101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17101) · [apr_redis.h:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=en#line-356) · [LMX adapter: db.lm2:17101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17101)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_11ab2d4c063bdbd4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\redis\redis_server_create`](../../docs/core_catalog/bindings/db.lm2#L16861)

  Creates a new Server Object min, smax, and max are only used when APR_HAS_THREADS

  **Call shape [`apr_redis_server_create`](../../docs/core_catalog/bindings/db.lm2#L16861):**

  ```lm2
  db\redis\apr_util\redis_server_create(input_p input_host input_port input_min input_smax input_max input_ttl input_rwto input_ns)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  see: apr_reslist_create

  </details>

  **C implementation:** [apr_redis.c:425](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fredis%2Fapr_redis.c&lang=en#line-425)

  Source: [apr_redis.h:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=en#line-216) · [LMX adapter: db.lm2:16843](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-16843) · [apr_redis.h:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=en#line-230) · [LMX adapter: db.lm2:16843](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-16843)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_412f78c8ad3acb3e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\redis\redis_set`](../../docs/core_catalog/bindings/db.lm2#L17006)

  Sets a value by key on the server

  **Call shape [`apr_redis_set`](../../docs/core_catalog/bindings/db.lm2#L17006):**

  ```lm2
  db\redis\apr_util\redis_set(input_rc input_key input_baton input_data_size input_flags)
  ```

  **C implementation:** [apr_redis.c:639](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fredis%2Fapr_redis.c&lang=en#line-639)

  Source: [apr_redis.h:268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=en#line-268) · [LMX adapter: db.lm2:16992](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-16992) · [apr_redis.h:276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=en#line-276) · [LMX adapter: db.lm2:16992](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-16992)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_80c8ecce28d0e018).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\redis\redis_setex`](../../docs/core_catalog/bindings/db.lm2#L17027)

  Sets a value by key on the server

  **Call shape [`apr_redis_setex`](../../docs/core_catalog/bindings/db.lm2#L17027):**

  ```lm2
  db\redis\apr_util\redis_setex(input_rc input_key input_baton input_data_size input_timeout input_flags)
  ```

  **C implementation:** [apr_redis.c:740](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fredis%2Fapr_redis.c&lang=en#line-740)

  Source: [apr_redis.h:282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=en#line-282) · [LMX adapter: db.lm2:17011](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17011) · [apr_redis.h:291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=en#line-291) · [LMX adapter: db.lm2:17011](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17011)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_0a2ec092cfb05510).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\redis\redis_stats`](../../docs/core_catalog/bindings/db.lm2#L16876)

  Query a server for statistics

  **Call shape [`apr_redis_stats`](../../docs/core_catalog/bindings/db.lm2#L16876):**

  ```lm2
  db\redis\apr_util\redis_stats(input_rs input_p input_stats)
  ```

  **C implementation:** [apr_redis.c:1520](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fredis%2Fapr_redis.c&lang=en#line-1520)

  Source: [apr_redis.h:443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=en#line-443) · [LMX adapter: db.lm2:16866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-16866) · [apr_redis.h:449](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=en#line-449) · [LMX adapter: db.lm2:16866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-16866)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_583fa44a8e49f382).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\redis\redis_version`](../../docs/core_catalog/bindings/db.lm2#L16899)

  Query a server's version

  **Call shape [`apr_redis_version`](../../docs/core_catalog/bindings/db.lm2#L16899):**

  ```lm2
  db\redis\apr_util\redis_version(input_rs input_p input_baton)
  ```

  **C implementation:** [apr_redis.c:1221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fredis%2Fapr_redis.c&lang=en#line-1221)

  Source: [apr_redis.h:308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=en#line-308) · [LMX adapter: db.lm2:16881](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-16881) · [apr_redis.h:314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=en#line-314) · [LMX adapter: db.lm2:16881](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-16881)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_1dba297c8f4325cd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

### Parsing numbers from a range

| Arguments | Meaning and use |
| --- | --- |
| `start`, `end`, `out`, `options` | Start/end bounds the character range to parse; out receives the resulting float/double. Options controls numeric syntax recognition. |

- [`db\redis\ffc_from_chars_double`](../../docs/core_catalog/bindings/db.lm2#L17852)

  When included from a FFC_IMPL translation unit, the critical-path API functions are declared always_inline so GCC inlines them at call sites in the same TU. In non-FFC_IMPL TUs the declarations are plain extern.

  **Call shape [`ffc_from_chars_double`](../../docs/core_catalog/bindings/db.lm2#L17852):**

  ```lm2
  db\redis\hiredis\ffc_from_chars_double(input_start input_end input_out)
  ```

  Source: [ffc.h:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=en#line-239) · [LMX adapter: db.lm2:17842](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17842) · [ffc.h:254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=en#line-254) · [LMX adapter: db.lm2:17842](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17842)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_c20f64d947d812e6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\ffc_from_chars_double_options`](../../docs/core_catalog/bindings/db.lm2#L17867)

  **Call shape [`ffc_from_chars_double_options`](../../docs/core_catalog/bindings/db.lm2#L17867):**

  ```lm2
  db\redis\hiredis\ffc_from_chars_double_options(input_start input_end input_out input_options)
  ```

  **Implementation in header:** [ffc.h:3252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=en#line-3252) · [LMX adapter: db.lm2:17857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17857)

  Source: [ffc.h:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=en#line-255) · [LMX adapter: db.lm2:17857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17857)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_9f6bb8556ee14c00).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\ffc_from_chars_float`](../../docs/core_catalog/bindings/db.lm2#L17893)

  **Call shape [`ffc_from_chars_float`](../../docs/core_catalog/bindings/db.lm2#L17893):**

  ```lm2
  db\redis\hiredis\ffc_from_chars_float(input_start input_end input_out)
  ```

  <a id="worked-capi_84adb41ef766db8e"></a>
  **LMX example · `ffc_from_chars_float`**

  Collect the inputs of `ffc_from_chars_float` in one method description.

  ```lm2
  ReadFfcFromCharsFloat:
      const: @char: start
      const: @char: end
      @float: givenOut
      return: db\redis\hiredis\ffc_result
      run:
          return: db\redis\hiredis\ffc_from_chars_float(start end givenOut)
  ```

  Calling `run` yields a `ffc_result` value that another method of the same input type can receive.

  Source: [ffc.h:263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=en#line-263) · [LMX adapter: db.lm2:17885](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17885)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_84adb41ef766db8e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\ffc_from_chars_float_options`](../../docs/core_catalog/bindings/db.lm2#L17908)

  **Call shape [`ffc_from_chars_float_options`](../../docs/core_catalog/bindings/db.lm2#L17908):**

  ```lm2
  db\redis\hiredis\ffc_from_chars_float_options(input_start input_end input_out input_options)
  ```

  **Implementation in header:** [ffc.h:3278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=en#line-3278) · [LMX adapter: db.lm2:17898](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17898)

  Source: [ffc.h:264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=en#line-264) · [LMX adapter: db.lm2:17898](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17898)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_f85d584416170f96).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

### Event-loop integration

| Arguments | Meaning and use |
| --- | --- |
| `ac` | The selected API object: synchronous/asynchronous client, RESP reader, APR Redis client/server or iterator. It retains state between calls. |
| `privdata`, `loop` | A callback, its user data and the event loop. The asynchronous client invokes the handler after an event or reply. |

- [`db\redis\redisAeAddWrite`](../../docs/core_catalog/bindings/db.lm2#L19850)

  **Call shape [`redisAeAddWrite`](../../docs/core_catalog/bindings/db.lm2#L19850):**

  ```lm2
  db\redis\hiredis\redisAeAddWrite(input_privdata)
  ```

  **Implementation in header:** [ae.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fae.h&lang=en#line-77) · [LMX adapter: db.lm2:19841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19841)

  Source: [ae.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fae.h&lang=en#line-77) · [LMX adapter: db.lm2:19841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19841)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_a729ce022c8e7f65).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisAeAttach`](../../docs/core_catalog/bindings/db.lm2#L18309)

  **Call shape [`redisAeAttach`](../../docs/core_catalog/bindings/db.lm2#L18309):**

  ```lm2
  db\redis\hiredis\redisAeAttach(input_loop input_ac)
  ```

  **Implementation in header:** [ae.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fae.h&lang=en#line-102) · [LMX adapter: db.lm2:18302](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18302)

  Source: [ae.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fae.h&lang=en#line-102) · [LMX adapter: db.lm2:18302](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18302)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_52bd84af92e0f68e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisAeCleanup`](../../docs/core_catalog/bindings/db.lm2#L19855)

  **Call shape [`redisAeCleanup`](../../docs/core_catalog/bindings/db.lm2#L19855):**

  ```lm2
  db\redis\hiredis\redisAeCleanup(input_privdata)
  ```

  **Implementation in header:** [ae.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fae.h&lang=en#line-95) · [LMX adapter: db.lm2:19841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19841)

  Source: [ae.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fae.h&lang=en#line-95) · [LMX adapter: db.lm2:19841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19841)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_061c000d7963d72d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisAeDelWrite`](../../docs/core_catalog/bindings/db.lm2#L19865)

  **Call shape [`redisAeDelWrite`](../../docs/core_catalog/bindings/db.lm2#L19865):**

  ```lm2
  db\redis\hiredis\redisAeDelWrite(input_privdata)
  ```

  **Implementation in header:** [ae.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fae.h&lang=en#line-86) · [LMX adapter: db.lm2:19841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19841)

  Source: [ae.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fae.h&lang=en#line-86) · [LMX adapter: db.lm2:19841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19841)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_bae0f1fffd9ea52f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisIvykisAddWrite`](../../docs/core_catalog/bindings/db.lm2#L19875)

  **Call shape [`redisIvykisAddWrite`](../../docs/core_catalog/bindings/db.lm2#L19875):**

  ```lm2
  db\redis\hiredis\redisIvykisAddWrite(input_privdata)
  ```

  **Implementation in header:** [ivykis.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fivykis.h&lang=en#line-32) · [LMX adapter: db.lm2:19841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19841)

  Source: [ivykis.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fivykis.h&lang=en#line-32) · [LMX adapter: db.lm2:19841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19841)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_5344a5e34dddbe7a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisIvykisAttach`](../../docs/core_catalog/bindings/db.lm2#L20231)

  **Call shape [`redisIvykisAttach`](../../docs/core_catalog/bindings/db.lm2#L20231):**

  ```lm2
  db\redis\hiredis\redisIvykisAttach(input_ac)
  ```

  **Implementation in header:** [ivykis.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fivykis.h&lang=en#line-49) · [LMX adapter: db.lm2:20226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-20226)

  Source: [ivykis.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fivykis.h&lang=en#line-49) · [LMX adapter: db.lm2:20226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-20226)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_803804b828958406).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisIvykisCleanup`](../../docs/core_catalog/bindings/db.lm2#L19880)

  **Call shape [`redisIvykisCleanup`](../../docs/core_catalog/bindings/db.lm2#L19880):**

  ```lm2
  db\redis\hiredis\redisIvykisCleanup(input_privdata)
  ```

  **Implementation in header:** [ivykis.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fivykis.h&lang=en#line-42) · [LMX adapter: db.lm2:19841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19841)

  Source: [ivykis.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fivykis.h&lang=en#line-42) · [LMX adapter: db.lm2:19841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19841)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_ad04ea2705820db9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisIvykisDelWrite`](../../docs/core_catalog/bindings/db.lm2#L19890)

  **Call shape [`redisIvykisDelWrite`](../../docs/core_catalog/bindings/db.lm2#L19890):**

  ```lm2
  db\redis\hiredis\redisIvykisDelWrite(input_privdata)
  ```

  **Implementation in header:** [ivykis.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fivykis.h&lang=en#line-37) · [LMX adapter: db.lm2:19841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19841)

  Source: [ivykis.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fivykis.h&lang=en#line-37) · [LMX adapter: db.lm2:19841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19841)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_2a420727fbda1435).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisLibevAddWrite`](../../docs/core_catalog/bindings/db.lm2#L19900)

  **Call shape [`redisLibevAddWrite`](../../docs/core_catalog/bindings/db.lm2#L19900):**

  ```lm2
  db\redis\hiredis\redisLibevAddWrite(input_privdata)
  ```

  **Implementation in header:** [libev.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibev.h&lang=en#line-89) · [LMX adapter: db.lm2:19841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19841)

  Source: [libev.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibev.h&lang=en#line-89) · [LMX adapter: db.lm2:19841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19841)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_0f5f29223203528c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisLibevAttach`](../../docs/core_catalog/bindings/db.lm2#L20111)

  **Call shape [`redisLibevAttach`](../../docs/core_catalog/bindings/db.lm2#L20111):**

  ```lm2
  db\redis\hiredis\redisLibevAttach(input_ac)
  ```

  <a id="worked-capi_d697c81ed25abb1d"></a>
  **LMX example · `redisLibevAttach`**

  Compare the result of `redisLibevAttach` with a reference value `expected` of the same type.

  ```lm2
  int: observed := db\redis\hiredis\redisLibevAttach(ac), matches := observed = expected
  ```

  The call runs once. On a mismatch both the actual and expected values remain available.

  **Implementation in header:** [libev.h:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibev.h&lang=en#line-151) · [LMX adapter: db.lm2:20105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-20105)

  Source: [libev.h:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibev.h&lang=en#line-151) · [LMX adapter: db.lm2:20105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-20105)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_d697c81ed25abb1d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisLibevCleanup`](../../docs/core_catalog/bindings/db.lm2#L19905)

  **Call shape [`redisLibevCleanup`](../../docs/core_catalog/bindings/db.lm2#L19905):**

  ```lm2
  db\redis\hiredis\redisLibevCleanup(input_privdata)
  ```

  **Implementation in header:** [libev.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibev.h&lang=en#line-119) · [LMX adapter: db.lm2:19841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19841)

  Source: [libev.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibev.h&lang=en#line-119) · [LMX adapter: db.lm2:19841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19841)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_9d87d56092f09fcd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisLibevDelWrite`](../../docs/core_catalog/bindings/db.lm2#L19915)

  **Call shape [`redisLibevDelWrite`](../../docs/core_catalog/bindings/db.lm2#L19915):**

  ```lm2
  db\redis\hiredis\redisLibevDelWrite(input_privdata)
  ```

  **Implementation in header:** [libev.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibev.h&lang=en#line-100) · [LMX adapter: db.lm2:19841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19841)

  Source: [libev.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibev.h&lang=en#line-100) · [LMX adapter: db.lm2:19841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19841)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_fa768db5a9553699).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisLibevStopTimer`](../../docs/core_catalog/bindings/db.lm2#L19920)

  **Call shape [`redisLibevStopTimer`](../../docs/core_catalog/bindings/db.lm2#L19920):**

  ```lm2
  db\redis\hiredis\redisLibevStopTimer(input_privdata)
  ```

  **Implementation in header:** [libev.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibev.h&lang=en#line-111) · [LMX adapter: db.lm2:19841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19841)

  Source: [libev.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibev.h&lang=en#line-111) · [LMX adapter: db.lm2:19841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19841)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_d7e12583337ca943).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisLibhvAddWrite`](../../docs/core_catalog/bindings/db.lm2#L19955)

  **Call shape [`redisLibhvAddWrite`](../../docs/core_catalog/bindings/db.lm2#L19955):**

  ```lm2
  db\redis\hiredis\redisLibhvAddWrite(input_privdata)
  ```

  **Implementation in header:** [libhv.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibhv.h&lang=en#line-35) · [LMX adapter: db.lm2:19841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19841)

  Source: [libhv.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibhv.h&lang=en#line-35) · [LMX adapter: db.lm2:19841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19841)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_6964d195f2d3ff73).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisLibhvAttach`](../../docs/core_catalog/bindings/db.lm2#L18461)

  **Call shape [`redisLibhvAttach`](../../docs/core_catalog/bindings/db.lm2#L18461):**

  ```lm2
  db\redis\hiredis\redisLibhvAttach(input_ac input_loop)
  ```

  **Implementation in header:** [libhv.h:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibhv.h&lang=en#line-87) · [LMX adapter: db.lm2:18454](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18454)

  Source: [libhv.h:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibhv.h&lang=en#line-87) · [LMX adapter: db.lm2:18454](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18454)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_512c7fb10db7b3e9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisLibhvCleanup`](../../docs/core_catalog/bindings/db.lm2#L19960)

  **Call shape [`redisLibhvCleanup`](../../docs/core_catalog/bindings/db.lm2#L19960):**

  ```lm2
  db\redis\hiredis\redisLibhvCleanup(input_privdata)
  ```

  **Implementation in header:** [libhv.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibhv.h&lang=en#line-45) · [LMX adapter: db.lm2:19841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19841)

  Source: [libhv.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibhv.h&lang=en#line-45) · [LMX adapter: db.lm2:19841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19841)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_182d170259738625).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisLibhvDelWrite`](../../docs/core_catalog/bindings/db.lm2#L19970)

  **Call shape [`redisLibhvDelWrite`](../../docs/core_catalog/bindings/db.lm2#L19970):**

  ```lm2
  db\redis\hiredis\redisLibhvDelWrite(input_privdata)
  ```

  **Implementation in header:** [libhv.h:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibhv.h&lang=en#line-40) · [LMX adapter: db.lm2:19841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19841)

  Source: [libhv.h:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibhv.h&lang=en#line-40) · [LMX adapter: db.lm2:19841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19841)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_a83fa4edba7662e2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisLibuvAddWrite`](../../docs/core_catalog/bindings/db.lm2#L19980)

  **Call shape [`redisLibuvAddWrite`](../../docs/core_catalog/bindings/db.lm2#L19980):**

  ```lm2
  db\redis\hiredis\redisLibuvAddWrite(input_privdata)
  ```

  **Implementation in header:** [libuv.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibuv.h&lang=en#line-56) · [LMX adapter: db.lm2:19841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19841)

  Source: [libuv.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibuv.h&lang=en#line-56) · [LMX adapter: db.lm2:19841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19841)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_9ee686d3535eca00).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisLibuvAttach`](../../docs/core_catalog/bindings/db.lm2#L18603)

  **Call shape [`redisLibuvAttach`](../../docs/core_catalog/bindings/db.lm2#L18603):**

  ```lm2
  db\redis\hiredis\redisLibuvAttach(input_ac input_loop)
  ```

  **Implementation in header:** [libuv.h:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibuv.h&lang=en#line-141) · [LMX adapter: db.lm2:18596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18596)

  Source: [libuv.h:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibuv.h&lang=en#line-141) · [LMX adapter: db.lm2:18596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18596)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_0903a6bfd11a53df).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisLibuvCleanup`](../../docs/core_catalog/bindings/db.lm2#L19985)

  **Call shape [`redisLibuvCleanup`](../../docs/core_catalog/bindings/db.lm2#L19985):**

  ```lm2
  db\redis\hiredis\redisLibuvCleanup(input_privdata)
  ```

  **Implementation in header:** [libuv.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibuv.h&lang=en#line-130) · [LMX adapter: db.lm2:19841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19841)

  Source: [libuv.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibuv.h&lang=en#line-130) · [LMX adapter: db.lm2:19841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19841)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_876b7bc4111d9397).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisLibuvDelWrite`](../../docs/core_catalog/bindings/db.lm2#L19995)

  **Call shape [`redisLibuvDelWrite`](../../docs/core_catalog/bindings/db.lm2#L19995):**

  ```lm2
  db\redis\hiredis\redisLibuvDelWrite(input_privdata)
  ```

  **Implementation in header:** [libuv.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibuv.h&lang=en#line-69) · [LMX adapter: db.lm2:19841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19841)

  Source: [libuv.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibuv.h&lang=en#line-69) · [LMX adapter: db.lm2:19841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19841)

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

  **Implementation in header:** [win32.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fwin32.h&lang=en#line-38) · [LMX description: databases_hiredis.lmx:113](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_hiredis.lmx&lang=en#line-113)

  Source: [win32.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fwin32.h&lang=en#line-38) · [LMX description: databases_hiredis.lmx:113](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_hiredis.lmx&lang=en#line-113)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_cafc2c3b84540eff).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\c99_vsnprintf`](../../docs/core_catalog/bindings/db.lm2#L18325)

  **Call shape [`c99_vsnprintf`](../../docs/core_catalog/bindings/db.lm2#L18325):**

  ```lm2
  db\redis\hiredis\c99_vsnprintf(input_str input_size input_format input_ap)
  ```

  **Implementation in header:** [win32.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fwin32.h&lang=en#line-26) · [LMX adapter: db.lm2:18314](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18314)

  Source: [win32.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fwin32.h&lang=en#line-26) · [LMX adapter: db.lm2:18314](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18314)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_45d67b73f59a1b65).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\dictAdd`](../../docs/core_catalog/bindings/db.lm2#L18388)

  Add an element to the target hash table

  **Call shape [`dictAdd`](../../docs/core_catalog/bindings/db.lm2#L18388):**

  ```lm2
  db\redis\hiredis\dictAdd(input_ht input_key input_val)
  ```

  **C implementation:** [dict.c:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fdict.c&lang=en#line-141)

  Source: [dict.c:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fdict.c&lang=en#line-140) · [dict.h:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fdict.h&lang=en#line-117) · [LMX adapter: db.lm2:18379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18379)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_6c985de3d60a1217).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\dictCreate`](../../docs/core_catalog/bindings/db.lm2#L18350)

  Create a new hash table

  **Call shape [`dictCreate`](../../docs/core_catalog/bindings/db.lm2#L18350):**

  ```lm2
  db\redis\hiredis\dictCreate(input_type input_privDataPtr)
  ```

  **C implementation:** [dict.c:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fdict.c&lang=en#line-74)

  Source: [dict.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fdict.c&lang=en#line-73) · [dict.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fdict.h&lang=en#line-115) · [LMX adapter: db.lm2:18341](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18341)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_b88b58751d0c0b8d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\dictDelete`](../../docs/core_catalog/bindings/db.lm2#L18363)

  Search and remove an element

  **Call shape [`dictDelete`](../../docs/core_catalog/bindings/db.lm2#L18363):**

  ```lm2
  db\redis\hiredis\dictDelete(input_ht input_key)
  ```

  **C implementation:** [dict.c:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fdict.c&lang=en#line-194)

  Source: [dict.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fdict.c&lang=en#line-193) · [dict.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fdict.h&lang=en#line-119) · [LMX adapter: db.lm2:18355](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18355)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_84f36d21d82a24e4).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\dictExpand`](../../docs/core_catalog/bindings/db.lm2#L18410)

  Expand or create the hashtable

  **Call shape [`dictExpand`](../../docs/core_catalog/bindings/db.lm2#L18410):**

  ```lm2
  db\redis\hiredis\dictExpand(input_ht input_size)
  ```

  **C implementation:** [dict.c:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fdict.c&lang=en#line-92)

  Source: [dict.c:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fdict.c&lang=en#line-91) · [dict.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fdict.h&lang=en#line-116) · [LMX adapter: db.lm2:18402](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18402)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_eab6179b517c14eb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\dictFind`](../../docs/core_catalog/bindings/db.lm2#L18374)

  **Call shape [`dictFind`](../../docs/core_catalog/bindings/db.lm2#L18374):**

  ```lm2
  db\redis\hiredis\dictFind(input_ht input_key)
  ```

  **C implementation:** [dict.c:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fdict.c&lang=en#line-255)

  Source: [dict.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fdict.h&lang=en#line-121) · [LMX adapter: db.lm2:18367](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18367)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_44143ce98ef4e967).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\dictGenHashFunction`](../../docs/core_catalog/bindings/db.lm2#L18054)

  API

  **Call shape [`dictGenHashFunction`](../../docs/core_catalog/bindings/db.lm2#L18054):**

  ```lm2
  db\redis\hiredis\dictGenHashFunction(input_buf input_len)
  ```

  <a id="worked-capi_b61fc4bffd70b419"></a>
  **LMX example · `dictGenHashFunction`**

  Compare the result of `dictGenHashFunction` with a reference value `expected` of the same type.

  ```lm2
  uint: observed := db\redis\hiredis\dictGenHashFunction(buf len)
  int: matches := observed = expected
  ```

  The call runs once. On a mismatch both the actual and expected values remain available.

  <details>
  <summary>Details from the library documentation</summary>

  Generic hash function (a popular one from Bernstein).
  I tested a few and this was the best.

  </details>

  **C implementation:** [dict.c:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fdict.c&lang=en#line-54)

  Source: [dict.c:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fdict.c&lang=en#line-52) · [dict.h:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fdict.h&lang=en#line-113) · [LMX adapter: db.lm2:18046](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18046)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_b61fc4bffd70b419).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\dictInitIterator`](../../docs/core_catalog/bindings/db.lm2#L18336)

  **Call shape [`dictInitIterator`](../../docs/core_catalog/bindings/db.lm2#L18336):**

  ```lm2
  db\redis\hiredis\dictInitIterator(input_iter input_ht)
  ```

  **C implementation:** [dict.c:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fdict.c&lang=en#line-270)

  Source: [dict.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fdict.h&lang=en#line-122) · [LMX adapter: db.lm2:18330](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18330)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_8674c7657b82480d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\dictNext`](../../docs/core_catalog/bindings/db.lm2#L20192)

  **Call shape [`dictNext`](../../docs/core_catalog/bindings/db.lm2#L20192):**

  ```lm2
  db\redis\hiredis\dictNext(input_iter)
  ```

  **C implementation:** [dict.c:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fdict.c&lang=en#line-277)

  Source: [dict.h:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fdict.h&lang=en#line-123) · [LMX adapter: db.lm2:20187](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-20187)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_1222f651ba47fe69).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\dictRelease`](../../docs/core_catalog/bindings/db.lm2#L20182)

  Clear & Release the hash table

  **Call shape [`dictRelease`](../../docs/core_catalog/bindings/db.lm2#L20182):**

  ```lm2
  db\redis\hiredis\dictRelease(input_ht)
  ```

  **C implementation:** [dict.c:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fdict.c&lang=en#line-250)

  Source: [dict.c:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fdict.c&lang=en#line-249) · [dict.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fdict.h&lang=en#line-120) · [LMX adapter: db.lm2:20177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-20177)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_eec8535436eb8863).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\dictReplace`](../../docs/core_catalog/bindings/db.lm2#L18397)

  Add an element, discarding the old if the key already exists. Return 1 if the key was added from scratch, 0 if there was already an element with such key and dictReplace() just performed a value update operation.

  **Call shape [`dictReplace`](../../docs/core_catalog/bindings/db.lm2#L18397):**

  ```lm2
  db\redis\hiredis\dictReplace(input_ht input_key input_val)
  ```

  **C implementation:** [dict.c:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fdict.c&lang=en#line-169)

  Source: [dict.c:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fdict.c&lang=en#line-165) · [dict.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fdict.h&lang=en#line-118) · [LMX adapter: db.lm2:18379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18379)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_e0afef6809a7fa0e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\on_timer_close`](../../docs/core_catalog/bindings/db.lm2#L20441)

  **Call shape [`on_timer_close`](../../docs/core_catalog/bindings/db.lm2#L20441):**

  ```lm2
  db\redis\hiredis\on_timer_close(input_handle)
  ```

  **Implementation in header:** [libuv.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibuv.h&lang=en#line-81) · [LMX adapter: db.lm2:20432](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-20432)

  Source: [libuv.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibuv.h&lang=en#line-81) · [LMX adapter: db.lm2:20432](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-20432)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_e0726c60d4af8a88).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisCheckSocketError`](../../docs/core_catalog/bindings/db.lm2#L20308)

  **Call shape [`redisCheckSocketError`](../../docs/core_catalog/bindings/db.lm2#L20308):**

  ```lm2
  db\redis\hiredis\redisCheckSocketError(input_c)
  ```

  **C implementation:** [net.c:433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fnet.c&lang=en#line-433)

  Source: [net.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fnet.h&lang=en#line-44) · [LMX adapter: db.lm2:20296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-20296)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_559ad4b4f88b4b10).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisEnableKeepAlive`](../../docs/core_catalog/bindings/db.lm2#L20314)

  Enable connection KeepAlive.

  **Call shape [`redisEnableKeepAlive`](../../docs/core_catalog/bindings/db.lm2#L20314):**

  ```lm2
  db\redis\hiredis\redisEnableKeepAlive(input_c)
  ```

  **C implementation:** [hiredis.c:962](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=en#line-962)

  Source: [hiredis.c:961](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=en#line-961) · [hiredis.h:325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=en#line-325) · [LMX adapter: db.lm2:20296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-20296)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_955be16b68d646f4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [C source: hiredis.h:325 (hiredis: redisEnableKeepAlive)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=en#line-325) · [LMX adapter: db.lm2:20296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-20296)

- [`db\redis\redisEnableKeepAliveWithInterval`](../../docs/core_catalog/bindings/db.lm2#L18745)

  **Call shape [`redisEnableKeepAliveWithInterval`](../../docs/core_catalog/bindings/db.lm2#L18745):**

  ```lm2
  db\redis\hiredis\redisEnableKeepAliveWithInterval(input_c input_interval)
  ```

  **C implementation:** [hiredis.c:957](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=en#line-957)

  Source: [hiredis.h:326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=en#line-326) · [LMX adapter: db.lm2:18738](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18738)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_7f76854790dd2ded).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [C source: hiredis.h:326 (hiredis: redisEnableKeepAliveWithInterval)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=en#line-326) · [LMX adapter: db.lm2:18738](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18738)

- [`db\redis\redisKeepAlive`](../../docs/core_catalog/bindings/db.lm2#L18751)

  **Call shape [`redisKeepAlive`](../../docs/core_catalog/bindings/db.lm2#L18751):**

  ```lm2
  db\redis\hiredis\redisKeepAlive(input_c input_interval)
  ```

  **C implementation:** [net.c:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fnet.c&lang=en#line-201)

  Source: [net.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fnet.h&lang=en#line-51) · [LMX adapter: db.lm2:18738](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18738)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_1a890f2e8ae171a5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisMacOSAddWrite`](../../docs/core_catalog/bindings/db.lm2#L20005)

  **Call shape [`redisMacOSAddWrite`](../../docs/core_catalog/bindings/db.lm2#L20005):**

  ```lm2
  db\redis\hiredis\redisMacOSAddWrite(input_privdata)
  ```

  **Implementation in header:** [macosx.h:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fmacosx.h&lang=en#line-73) · [LMX adapter: db.lm2:19841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19841)

  Source: [macosx.h:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fmacosx.h&lang=en#line-73) · [LMX adapter: db.lm2:19841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19841)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_2695bb2b37d2fcd6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisMacOSAttach`](../../docs/core_catalog/bindings/db.lm2#L18422)

  **Call shape [`redisMacOSAttach`](../../docs/core_catalog/bindings/db.lm2#L18422):**

  ```lm2
  db\redis\hiredis\redisMacOSAttach(input_redisAsyncCtx input_runLoop)
  ```

  **Implementation in header:** [macosx.h:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fmacosx.h&lang=en#line-105) · [LMX adapter: db.lm2:18415](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18415)

  Source: [macosx.h:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fmacosx.h&lang=en#line-105) · [LMX adapter: db.lm2:18415](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18415)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_16f3d21c09ed15a4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisMacOSCleanup`](../../docs/core_catalog/bindings/db.lm2#L20010)

  **Call shape [`redisMacOSCleanup`](../../docs/core_catalog/bindings/db.lm2#L20010):**

  ```lm2
  db\redis\hiredis\redisMacOSCleanup(input_privdata)
  ```

  **Implementation in header:** [macosx.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fmacosx.h&lang=en#line-83) · [LMX adapter: db.lm2:19841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19841)

  Source: [macosx.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fmacosx.h&lang=en#line-83) · [LMX adapter: db.lm2:19841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19841)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_2a6f21834bd8d1de).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisMacOSDelWrite`](../../docs/core_catalog/bindings/db.lm2#L20020)

  **Call shape [`redisMacOSDelWrite`](../../docs/core_catalog/bindings/db.lm2#L20020):**

  ```lm2
  db\redis\hiredis\redisMacOSDelWrite(input_privdata)
  ```

  **Implementation in header:** [macosx.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fmacosx.h&lang=en#line-78) · [LMX adapter: db.lm2:19841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19841)

  Source: [macosx.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fmacosx.h&lang=en#line-78) · [LMX adapter: db.lm2:19841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19841)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_cf81fd622f32f667).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisModuleAddWrite`](../../docs/core_catalog/bindings/db.lm2#L20030)

  **Call shape [`redisModuleAddWrite`](../../docs/core_catalog/bindings/db.lm2#L20030):**

  ```lm2
  db\redis\hiredis\redisModuleAddWrite(input_privdata)
  ```

  **Implementation in header:** [redismoduleapi.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fredismoduleapi.h&lang=en#line-52) · [LMX adapter: db.lm2:19841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19841)

  Source: [redismoduleapi.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fredismoduleapi.h&lang=en#line-52) · [LMX adapter: db.lm2:19841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19841)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_9eb677e93dfe3e5e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisModuleAttach`](../../docs/core_catalog/bindings/db.lm2#L18449)

  **Call shape [`redisModuleAttach`](../../docs/core_catalog/bindings/db.lm2#L18449):**

  ```lm2
  db\redis\hiredis\redisModuleAttach(input_ac input_module_ctx)
  ```

  **Implementation in header:** [redismoduleapi.h:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fredismoduleapi.h&lang=en#line-113) · [LMX adapter: db.lm2:18441](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18441)

  Source: [redismoduleapi.h:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fredismoduleapi.h&lang=en#line-113) · [LMX adapter: db.lm2:18441](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18441)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_e0f05508d838d2e2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisModuleCleanup`](../../docs/core_catalog/bindings/db.lm2#L20035)

  **Call shape [`redisModuleCleanup`](../../docs/core_catalog/bindings/db.lm2#L20035):**

  ```lm2
  db\redis\hiredis\redisModuleCleanup(input_privdata)
  ```

  **Implementation in header:** [redismoduleapi.h:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fredismoduleapi.h&lang=en#line-76) · [LMX adapter: db.lm2:19841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19841)

  Source: [redismoduleapi.h:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fredismoduleapi.h&lang=en#line-76) · [LMX adapter: db.lm2:19841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19841)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_57cf7dc4da8adab9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisModuleCompatibilityCheck`](../../docs/core_catalog/bindings/db.lm2#L19545)

  Check if Redis version is compatible with the adapter.

  **Call shape [`redisModuleCompatibilityCheck`](../../docs/core_catalog/bindings/db.lm2#L19545):**

  ```lm2
  db\redis\hiredis\redisModuleCompatibilityCheck()
  ```

  **Implementation in header:** [redismoduleapi.h:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fredismoduleapi.h&lang=en#line-103) · [LMX adapter: db.lm2:19533](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19533)

  Source: [redismoduleapi.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fredismoduleapi.h&lang=en#line-102) · [LMX adapter: db.lm2:19533](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19533) · [redismoduleapi.h:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fredismoduleapi.h&lang=en#line-103) · [LMX adapter: db.lm2:19533](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19533)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_512bbb171abeae85).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisModuleDelWrite`](../../docs/core_catalog/bindings/db.lm2#L20045)

  **Call shape [`redisModuleDelWrite`](../../docs/core_catalog/bindings/db.lm2#L20045):**

  ```lm2
  db\redis\hiredis\redisModuleDelWrite(input_privdata)
  ```

  **Implementation in header:** [redismoduleapi.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fredismoduleapi.h&lang=en#line-60) · [LMX adapter: db.lm2:19841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19841)

  Source: [redismoduleapi.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fredismoduleapi.h&lang=en#line-60) · [LMX adapter: db.lm2:19841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19841)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_e1f7947ecaa73fd3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisModuleStopTimer`](../../docs/core_catalog/bindings/db.lm2#L20050)

  **Call shape [`redisModuleStopTimer`](../../docs/core_catalog/bindings/db.lm2#L20050):**

  ```lm2
  db\redis\hiredis\redisModuleStopTimer(input_privdata)
  ```

  **Implementation in header:** [redismoduleapi.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fredismoduleapi.h&lang=en#line-68) · [LMX adapter: db.lm2:19841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19841)

  Source: [redismoduleapi.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fredismoduleapi.h&lang=en#line-68) · [LMX adapter: db.lm2:19841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19841)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_b45cf12e162eb917).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisNetClose`](../../docs/core_catalog/bindings/db.lm2#L20356)

  **Call shape [`redisNetClose`](../../docs/core_catalog/bindings/db.lm2#L20356):**

  ```lm2
  db\redis\hiredis\redisNetClose(input_c)
  ```

  **C implementation:** [net.c:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fnet.c&lang=en#line-76)

  Source: [net.h:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fnet.h&lang=en#line-40) · [LMX adapter: db.lm2:20347](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-20347)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_c8c1f4162486ba59).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisNetWrite`](../../docs/core_catalog/bindings/db.lm2#L20334)

  **Call shape [`redisNetWrite`](../../docs/core_catalog/bindings/db.lm2#L20334):**

  ```lm2
  db\redis\hiredis\redisNetWrite(input_c)
  ```

  **C implementation:** [net.c:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fnet.c&lang=en#line-105)

  Source: [net.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fnet.h&lang=en#line-42) · [LMX adapter: db.lm2:20329](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-20329)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_34fec9fb989d494c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisSetTcpNoDelay`](../../docs/core_catalog/bindings/db.lm2#L20325)

  **Call shape [`redisSetTcpNoDelay`](../../docs/core_catalog/bindings/db.lm2#L20325):**

  ```lm2
  db\redis\hiredis\redisSetTcpNoDelay(input_c)
  ```

  **C implementation:** [net.c:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fnet.c&lang=en#line-255)

  Source: [net.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fnet.h&lang=en#line-54) · [LMX adapter: db.lm2:20296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-20296)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_45f0944409996f9b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redis_source_add_write`](../../docs/core_catalog/bindings/db.lm2#L17574)

  **Call shape [`redis_source_add_write`](../../docs/core_catalog/bindings/db.lm2#L17574):**

  ```lm2
  db\redis\hiredis\redis_source_add_write(input_data)
  ```

  **Implementation in header:** [glib.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fglib.h&lang=en#line-35) · [LMX adapter: db.lm2:17565](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17565)

  Source: [glib.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fglib.h&lang=en#line-35) · [LMX adapter: db.lm2:17565](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17565)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_4add2314b4811bfb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redis_source_check`](../../docs/core_catalog/bindings/db.lm2#L20122)

  **Call shape [`redis_source_check`](../../docs/core_catalog/bindings/db.lm2#L20122):**

  ```lm2
  db\redis\hiredis\redis_source_check(input_source)
  ```

  **Implementation in header:** [glib.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fglib.h&lang=en#line-81) · [LMX adapter: db.lm2:20116](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-20116)

  Source: [glib.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fglib.h&lang=en#line-81) · [LMX adapter: db.lm2:20116](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-20116)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_d79dc39de175364d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redis_source_cleanup`](../../docs/core_catalog/bindings/db.lm2#L17579)

  **Call shape [`redis_source_cleanup`](../../docs/core_catalog/bindings/db.lm2#L17579):**

  ```lm2
  db\redis\hiredis\redis_source_cleanup(input_data)
  ```

  **Implementation in header:** [glib.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fglib.h&lang=en#line-53) · [LMX adapter: db.lm2:17565](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17565)

  Source: [glib.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fglib.h&lang=en#line-53) · [LMX adapter: db.lm2:17565](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17565)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_34b877c2c0ab18a9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redis_source_del_write`](../../docs/core_catalog/bindings/db.lm2#L17589)

  **Call shape [`redis_source_del_write`](../../docs/core_catalog/bindings/db.lm2#L17589):**

  ```lm2
  db\redis\hiredis\redis_source_del_write(input_data)
  ```

  **Implementation in header:** [glib.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fglib.h&lang=en#line-44) · [LMX adapter: db.lm2:17565](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17565)

  Source: [glib.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fglib.h&lang=en#line-44) · [LMX adapter: db.lm2:17565](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17565)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_c447784ef3bbdf40).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redis_source_dispatch`](../../docs/core_catalog/bindings/db.lm2#L18157)

  **Call shape [`redis_source_dispatch`](../../docs/core_catalog/bindings/db.lm2#L18157):**

  ```lm2
  db\redis\hiredis\redis_source_dispatch(input_source input_callback input_user_data)
  ```

  **Implementation in header:** [glib.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fglib.h&lang=en#line-88) · [LMX adapter: db.lm2:18146](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18146)

  Source: [glib.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fglib.h&lang=en#line-88) · [LMX adapter: db.lm2:18146](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18146)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_d6ba2717bf01f030).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redis_source_finalize`](../../docs/core_catalog/bindings/db.lm2#L20131)

  **Call shape [`redis_source_finalize`](../../docs/core_catalog/bindings/db.lm2#L20131):**

  ```lm2
  db\redis\hiredis\redis_source_finalize(input_source)
  ```

  **Implementation in header:** [glib.h:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fglib.h&lang=en#line-112) · [LMX adapter: db.lm2:20126](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-20126)

  Source: [glib.h:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fglib.h&lang=en#line-112) · [LMX adapter: db.lm2:20126](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-20126)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_058192825da3ede6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redis_source_new`](../../docs/core_catalog/bindings/db.lm2#L20245)

  **Call shape [`redis_source_new`](../../docs/core_catalog/bindings/db.lm2#L20245):**

  ```lm2
  db\redis\hiredis\redis_source_new(input_ac)
  ```

  **Implementation in header:** [glib.h:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fglib.h&lang=en#line-123) · [LMX adapter: db.lm2:20240](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-20240)

  Source: [glib.h:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fglib.h&lang=en#line-123) · [LMX adapter: db.lm2:20240](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-20240)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_ff9f3f142ed2ba79).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redis_source_prepare`](../../docs/core_catalog/bindings/db.lm2#L18170)

  **Call shape [`redis_source_prepare`](../../docs/core_catalog/bindings/db.lm2#L18170):**

  ```lm2
  db\redis\hiredis\redis_source_prepare(input_source input_timeout_)
  ```

  **Implementation in header:** [glib.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fglib.h&lang=en#line-72) · [LMX adapter: db.lm2:18162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18162)

  Source: [glib.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fglib.h&lang=en#line-72) · [LMX adapter: db.lm2:18162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18162)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_93d55d746da9d125).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\win32_close`](../../docs/core_catalog/bindings/db.lm2#L17304)

  **Call shape [`win32_close`](../../docs/core_catalog/bindings/db.lm2#L17304):**

  ```lm2
  db\redis\hiredis\win32_close(input_fd)
  ```

  **C implementation:** [sockcompat.c:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsockcompat.c&lang=en#line-240)

  Source: [sockcompat.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsockcompat.h&lang=en#line-69) · [LMX adapter: db.lm2:17299](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17299)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_a7762eb72fa5f09e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\win32_gai_strerror`](../../docs/core_catalog/bindings/db.lm2#L17658)

  **Call shape [`win32_gai_strerror`](../../docs/core_catalog/bindings/db.lm2#L17658):**

  ```lm2
  db\redis\hiredis\win32_gai_strerror(input_errcode)
  ```

  **C implementation:** [sockcompat.c:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsockcompat.c&lang=en#line-134)

  Source: [sockcompat.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsockcompat.h&lang=en#line-61) · [LMX adapter: db.lm2:17653](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17653)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_6a67ff95e916f58c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\win32_getaddrinfo`](../../docs/core_catalog/bindings/db.lm2#L17837)

  Emulate the parts of the BSD socket API that we need (override the winsock signatures).

  **Call shape [`win32_getaddrinfo`](../../docs/core_catalog/bindings/db.lm2#L17837):**

  ```lm2
  db\redis\hiredis\win32_getaddrinfo(input_node input_service input_hints input_res)
  ```

  **C implementation:** [sockcompat.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsockcompat.c&lang=en#line-115)

  Source: [sockcompat.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsockcompat.h&lang=en#line-59) · [LMX adapter: db.lm2:17825](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17825) · [sockcompat.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsockcompat.h&lang=en#line-60) · [LMX adapter: db.lm2:17825](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17825)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_5101ecdadc8fa69f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\win32_getsockopt`](../../docs/core_catalog/bindings/db.lm2#L17750)

  **Call shape [`win32_getsockopt`](../../docs/core_catalog/bindings/db.lm2#L17750):**

  ```lm2
  db\redis\hiredis\win32_getsockopt(input_sockfd input_level input_optname input_optval input_optlen)
  ```

  **C implementation:** [sockcompat.c:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsockcompat.c&lang=en#line-198)

  Source: [sockcompat.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsockcompat.h&lang=en#line-67) · [LMX adapter: db.lm2:17738](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17738)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_3b181a98bef1d52c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\win32_ioctl`](../../docs/core_catalog/bindings/db.lm2#L17803)

  **Call shape [`win32_ioctl`](../../docs/core_catalog/bindings/db.lm2#L17803):**

  ```lm2
  db\redis\hiredis\win32_ioctl(input_fd input_request input_argp)
  ```

  **C implementation:** [sockcompat.c:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsockcompat.c&lang=en#line-165)

  Source: [sockcompat.h:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsockcompat.h&lang=en#line-64) · [LMX adapter: db.lm2:17794](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17794)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_c7627eb20901d8dc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\win32_recv`](../../docs/core_catalog/bindings/db.lm2#L17768)

  **Call shape [`win32_recv`](../../docs/core_catalog/bindings/db.lm2#L17768):**

  ```lm2
  db\redis\hiredis\win32_recv(input_sockfd input_buf input_len input_flags)
  ```

  **C implementation:** [sockcompat.c:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsockcompat.c&lang=en#line-246)

  Source: [sockcompat.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsockcompat.h&lang=en#line-70) · [LMX adapter: db.lm2:17755](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17755)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_fec60fdb93692e5e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\win32_redisKeepAlive`](../../docs/core_catalog/bindings/db.lm2#L17716)

  **Call shape [`win32_redisKeepAlive`](../../docs/core_catalog/bindings/db.lm2#L17716):**

  ```lm2
  db\redis\hiredis\win32_redisKeepAlive(input_sockfd input_interval_ms)
  ```

  **C implementation:** [sockcompat.c:264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsockcompat.c&lang=en#line-264)

  Source: [sockcompat.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsockcompat.h&lang=en#line-75) · [LMX adapter: db.lm2:17708](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17708)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_6cafc390fc89a60a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\win32_send`](../../docs/core_catalog/bindings/db.lm2#L17703)

  **Call shape [`win32_send`](../../docs/core_catalog/bindings/db.lm2#L17703):**

  ```lm2
  db\redis\hiredis\win32_send(input_sockfd input_buf input_len input_flags)
  ```

  **C implementation:** [sockcompat.c:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsockcompat.c&lang=en#line-252)

  Source: [sockcompat.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsockcompat.h&lang=en#line-71) · [LMX adapter: db.lm2:17691](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17691)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_3494eb43032b7283).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\win32_setsockopt`](../../docs/core_catalog/bindings/db.lm2#L17733)

  **Call shape [`win32_setsockopt`](../../docs/core_catalog/bindings/db.lm2#L17733):**

  ```lm2
  db\redis\hiredis\win32_setsockopt(input_sockfd input_level input_optname input_optval input_optlen)
  ```

  **C implementation:** [sockcompat.c:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsockcompat.c&lang=en#line-227)

  Source: [sockcompat.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsockcompat.h&lang=en#line-68) · [LMX adapter: db.lm2:17721](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17721)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_397aa8afc2818807).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

- [`db\redis\win32_socket`](../../docs/core_catalog/bindings/db.lm2#L17649)

  **Call shape [`win32_socket`](../../docs/core_catalog/bindings/db.lm2#L17649):**

  ```lm2
  db\redis\hiredis\win32_socket(input_domain input_type input_protocol)
  ```

  **C implementation:** [sockcompat.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsockcompat.c&lang=en#line-153)

  Source: [sockcompat.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsockcompat.h&lang=en#line-63) · [LMX adapter: db.lm2:17642](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17642)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_65f8b3864284898b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

[All operator groups](../operators.en.md)
