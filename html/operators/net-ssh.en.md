# SSH connections

SSH connections — the libssh2 library.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `net\ssh`.

Establish an SSH session, verify the remote peer’s key and authenticate the user. Then open command or data channels; SFTP provides a separate file-operation interface over the session.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| libssh2 | [Help](../../docs/core_catalog/bindings/systems_libssh2.help.lm2) | [Adapters](../../docs/core_catalog/bindings/net.lm2#L29804) | SSH2 connections, remote commands and SCP/SFTP file transfer. |

## Contents

- [Sessions and connections](#purpose-session)
- [Authentication and keys](#purpose-authentication)
- [Channels and commands](#purpose-channels)
- [File transfer](#purpose-files)
- [Configuration, resources and diagnostics](#purpose-resources)

<a id="purpose-session"></a>
## Sessions and connections

Create an SSH session over the transport and perform a handshake before authentication and channel creation.

### Settings and callbacks

Settings control subsequent work; a callback connects an event to an application handler.

| Arguments | Purpose and use |
| --- | --- |
| `session`, `banner`, `blocking` | session is the SSH session to configure; banner supplies the greeting and blocking selects blocking mode. |
| `cbtype`, `callback`, `errcode`, `errmsg` | cbtype selects the callback role. Set_last_error stores errcode and errmsg in the session. |
| `want_reply`, `interval`, `timeout` | want_reply requests a keepalive reply; interval is seconds between checks. Set_timeout takes milliseconds and 0 disables the timeout. Set_read_timeout takes seconds; a value ≤ 0 selects 60 seconds. |

- [`net\ssh\keepalive_config`](../../docs/core_catalog/bindings/net.lm2#L31091)

  libssh2_keepalive_config()

  **Call shape [`libssh2_keepalive_config`](../../docs/core_catalog/bindings/net.lm2#L31091):**

  ```lm2
  net\ssh\libssh2\keepalive_config(input_session input_want_reply input_interval)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [keepalive.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fkeepalive.c&lang=en#line-46)

  Source: [keepalive.c:43](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/keepalive.c#L43) · [libssh2.h:1459](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1459)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libssh2.md#method-capi_922b44198dec93cf).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_keepalive_config](https://libssh2.org/libssh2_keepalive_config.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)

- [`net\ssh\session_banner_set`](../../docs/core_catalog/bindings/net.lm2#L30713)

  libssh2_session_banner_set Set the local banner to use in the server handshake.

  **Call shape [`libssh2_session_banner_set`](../../docs/core_catalog/bindings/net.lm2#L30713):**

  ```lm2
  net\ssh\libssh2\session_banner_set(input_session input_banner)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [session.c:390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsession.c&lang=en#line-390)

  Source: [session.c:386](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/session.c#L386) · [libssh2.h:662](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L662)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libssh2.md#method-capi_d49326b6895bfa61).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_session_banner_set](https://libssh2.org/libssh2_session_banner_set.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)

- [`net\ssh\session_callback_set`](../../docs/core_catalog/bindings/help/systems_libssh2.md#method-capi_d434939f4decbffd)

  'type cast': from function pointer to data pointer

  **Call form `libssh2_session_callback_set`:** the extracted source declaration is unresolved; result: C type needs a resolved declaration

  **C implementation:** [session.c:576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsession.c&lang=en#line-576)

  Source: [session.c:569](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/session.c#L569) · [libssh2.h:660](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L660)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libssh2.md#method-capi_d434939f4decbffd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_session_callback_set](https://libssh2.org/libssh2_session_callback_set.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)

- [`net\ssh\session_callback_set2`](../../docs/core_catalog/bindings/net.lm2#L31077)

  libssh2_session_callback_set2

  **Call shape [`libssh2_session_callback_set2`](../../docs/core_catalog/bindings/net.lm2#L31077):**

  ```lm2
  net\ssh\libssh2\session_callback_set2(input_session input_cbtype input_callback)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [session.c:492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsession.c&lang=en#line-492)

  Source: [session.c:485](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/session.c#L485) · [libssh2.h:656](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L656)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libssh2.md#method-capi_41d2708655d39350).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_session_callback_set2](https://libssh2.org/libssh2_session_callback_set2.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)

- [`net\ssh\session_set_blocking`](../../docs/core_catalog/bindings/net.lm2#L30962)

  libssh2_session_set_blocking

  **Upstream usage excerpt:**

  ```c
      fprintf(stderr, "Could not initialize SSH session.\n");
      goto shutdown;
  }

  /* Since we have set non-blocking, tell libssh2 we are blocking */
  libssh2_session_set_blocking(session, 1);

  /* ... start it up. This will trade welcome banners, exchange keys,
   * and setup crypto, compression, and MAC layers
   */
  rc = libssh2_session_handshake(session, sock);
  if(rc) {
      fprintf(stderr, "Failure establishing SSH session: %d\n", rc);
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: BSD-3-Clause. Execution: NOT_RUN. Source prerequisites: Свой SSH-сервер, доступная учётная запись, пароль или поддерживаемый приватный ключ; команды/пути задаются исходником и argv.

  **Call shape [`libssh2_session_set_blocking`](../../docs/core_catalog/bindings/net.lm2#L30962):**

  ```lm2
  net\ssh\libssh2\session_set_blocking(input_session input_blocking)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [session.c:1464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsession.c&lang=en#line-1464)

  Source: [session.c:1458](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/session.c#L1458) · [libssh2.h:988](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L988)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libssh2.md#method-capi_dec40dc1cf20fe86).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_session_set_blocking](https://libssh2.org/libssh2_session_set_blocking.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)

- [`net\ssh\session_set_last_error`](../../docs/core_catalog/bindings/net.lm2#L31001)

  libssh2_session_set_last_error

  **Call shape [`libssh2_session_set_last_error`](../../docs/core_catalog/bindings/net.lm2#L31001):**

  ```lm2
  net\ssh\libssh2\session_set_last_error(input_session input_errcode input_errmsg)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [session.c:1406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsession.c&lang=en#line-1406)

  Source: [session.c:1397](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/session.c#L1397) · [libssh2.h:699](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L699)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libssh2.md#method-capi_08db38349e9ff476).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_session_set_last_error](https://libssh2.org/libssh2_session_set_last_error.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)

- [`net\ssh\session_set_read_timeout`](../../docs/core_catalog/bindings/net.lm2#L31117)

  libssh2_session_set_read_timeout

  **Call shape [`libssh2_session_set_read_timeout`](../../docs/core_catalog/bindings/net.lm2#L31117):**

  ```lm2
  net\ssh\libssh2\session_set_read_timeout(input_session input_timeout)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [session.c:1507](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsession.c&lang=en#line-1507)

  Source: [session.c:1501](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/session.c#L1501) · [libssh2.h:999](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L999)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libssh2.md#method-capi_206ddc39c1b4d003).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_session_set_read_timeout](https://libssh2.org/libssh2_session_set_read_timeout.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)

- [`net\ssh\session_set_timeout`](../../docs/core_catalog/bindings/net.lm2#L31124)

  libssh2_session_set_timeout

  **Call shape [`libssh2_session_set_timeout`](../../docs/core_catalog/bindings/net.lm2#L31124):**

  ```lm2
  net\ssh\libssh2\session_set_timeout(input_session input_timeout)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [session.c:1486](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsession.c&lang=en#line-1486)

  Source: [session.c:1480](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/session.c#L1480) · [libssh2.h:995](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L995)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libssh2.md#method-capi_3c73ef10426fa31a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_session_set_timeout](https://libssh2.org/libssh2_session_set_timeout.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)

### Operations on working state

The following methods operate on the selected family’s state and data.

| Arguments | Purpose and use |
| --- | --- |
| `session`, `sock`, `flag`, `value` | session is the SSH session; handshake/startup uses the already connected socket sock. flag/value selects and sets a session property. |
| `reason`, `description`, `lang`, `seconds_to_next` | Disconnect sends the reason code, description, and message language. Keepalive_send returns seconds until the next check through seconds_to_next. |
| `errmsg`, `errmsg_len`, `want_buf` | Last_error returns text and its byte length; want_buf requests an allocated copy instead of the internal pointer. Release the copy with libssh2_free. |
| `method_type`, `prefs`, `algs` | method_type selects an algorithm category. prefs supplies preferences, methods returns the negotiated algorithm, and supported_algs returns available names through algs. |

- [`net\ssh\keepalive_send`](../../docs/core_catalog/bindings/net.lm2#L31163)

  libssh2_keepalive_send()

  **Call shape [`libssh2_keepalive_send`](../../docs/core_catalog/bindings/net.lm2#L31163):**

  ```lm2
  net\ssh\libssh2\keepalive_send(input_session input_seconds_to_next)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [keepalive.c:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fkeepalive.c&lang=en#line-58)

  Source: [libssh2.h:1476](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1476) · [libssh2.h:1484](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1484)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libssh2.md#method-capi_b3e06160e6e38e7b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_keepalive_send](https://libssh2.org/libssh2_keepalive_send.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)

- [`net\ssh\session_abstract`](../../docs/core_catalog/bindings/net.lm2#L31784)

  libssh2_session_abstract Retrieve a pointer to the abstract property

  **Call shape [`libssh2_session_abstract`](../../docs/core_catalog/bindings/net.lm2#L31784):**

  ```lm2
  net\ssh\libssh2\session_abstract(input_session)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [session.c:1327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsession.c&lang=en#line-1327)

  Source: [session.c:1323](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/session.c#L1323) · [libssh2.h:651](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L651)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libssh2.md#method-capi_47aa38ff0fa10c0f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_session_abstract](https://libssh2.org/libssh2_session_abstract.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)

- [`net\ssh\session_disconnect_ex`](../../docs/core_catalog/bindings/net.lm2#L31032)

  libssh2_session_disconnect_ex

  **Call shape [`libssh2_session_disconnect_ex`](../../docs/core_catalog/bindings/net.lm2#L31032):**

  ```lm2
  net\ssh\libssh2\session_disconnect_ex(input_session input_reason input_description input_lang)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [session.c:1244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsession.c&lang=en#line-1244)

  Source: [session.c:1240](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/session.c#L1240) · [libssh2.h:674](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L674)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libssh2.md#method-capi_b2a6c5a7294a0702).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_session_disconnect_ex](https://libssh2.org/libssh2_session_disconnect_ex.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)

- [`net\ssh\session_flag`](../../docs/core_catalog/bindings/net.lm2#L31062)

  libssh2_session_flag

  **Call shape [`libssh2_session_flag`](../../docs/core_catalog/bindings/net.lm2#L31062):**

  ```lm2
  net\ssh\libssh2\session_flag(input_session input_flag input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [session.c:1421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsession.c&lang=en#line-1421)

  Source: [session.c:1414](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/session.c#L1414) · [libssh2.h:704](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L704)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libssh2.md#method-capi_b1ea56fab3b87cda).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_session_flag](https://libssh2.org/libssh2_session_flag.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)

- [`net\ssh\session_handshake`](../../docs/core_catalog/bindings/net.lm2#L31105)

  libssh2_session_handshake

  **Result:** 0 on success, or non-zero on failure

  **Upstream usage excerpt:**

  ```c
  libssh2_session_set_blocking(session, 1);

  /* ... start it up. This will trade welcome banners, exchange keys,
   * and setup crypto, compression, and MAC layers
   */
  rc = libssh2_session_handshake(session, sock);
  if(rc) {
      fprintf(stderr, "Failure establishing SSH session: %d\n", rc);
      goto shutdown;
  }

  /* At this point we have not yet authenticated.  The first thing to do
   * is check the hostkey's fingerprint against our known hosts Your app
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: BSD-3-Clause. Execution: NOT_RUN. Source prerequisites: Свой SSH-сервер, доступная учётная запись, пароль или поддерживаемый приватный ключ; команды/пути задаются исходником и argv.

  **Call shape [`libssh2_session_handshake`](../../docs/core_catalog/bindings/net.lm2#L31105):**

  ```lm2
  net\ssh\libssh2\session_handshake(input_session input_sock)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [session.c:874](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsession.c&lang=en#line-874)

  Source: [session.c:865](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/session.c#L865) · [libssh2.h:672](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L672)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libssh2.md#method-capi_0f77e79cdd32c328).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_session_handshake](https://libssh2.org/libssh2_session_handshake.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)

- [`net\ssh\session_last_errno`](../../docs/core_catalog/bindings/net.lm2#L31711)

  libssh2_session_last_errno

  **Upstream usage excerpt:**

  ```c
  fprintf(stderr, "libssh2_sftp_init().\n");
  do {
      sftp_session = libssh2_sftp_init(session);

      if(!sftp_session) {
          if(libssh2_session_last_errno(session) == LIBSSH2_ERROR_EAGAIN) {
              fprintf(stderr, "non-blocking init\n");
              waitsocket(sock, session); /* now we wait */
          }
          else {
              fprintf(stderr, "Unable to init SFTP session\n");
              goto shutdown;
          }
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: BSD-3-Clause. Execution: NOT_RUN. Source prerequisites: Свой SSH-сервер, доступная учётная запись, пароль или поддерживаемый приватный ключ; команды/пути задаются исходником и argv.

  **Call shape [`libssh2_session_last_errno`](../../docs/core_catalog/bindings/net.lm2#L31711):**

  ```lm2
  net\ssh\libssh2\session_last_errno(input_session)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [session.c:1392](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsession.c&lang=en#line-1392)

  Source: [session.c:1387](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/session.c#L1387) · [libssh2.h:698](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L698)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libssh2.md#method-capi_3ec512da8f82916d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_session_last_errno](https://libssh2.org/libssh2_session_last_errno.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)

- [`net\ssh\session_last_error`](../../docs/core_catalog/bindings/net.lm2#L31193)

  libssh2_session_last_error

  **Upstream usage excerpt:**

  ```c

  /* Exec non-blocking on the remote host */
  do {
      channel = libssh2_channel_open_session(session);
      if(channel ||
         libssh2_session_last_error(session, NULL, NULL, 0) !=
         LIBSSH2_ERROR_EAGAIN)
          break;
      waitsocket(sock, session);
  } while(1);
  if(!channel) {
      fprintf(stderr, "Error\n");
      exit(1);
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: BSD-3-Clause. Execution: NOT_RUN. Source prerequisites: Свой SSH-сервер, доступная учётная запись, пароль или поддерживаемый приватный ключ; команды/пути задаются исходником и argv.

  **Call shape [`libssh2_session_last_error`](../../docs/core_catalog/bindings/net.lm2#L31193):**

  ```lm2
  net\ssh\libssh2\session_last_error(input_session input_errmsg input_errmsg_len input_want_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [session.c:1339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsession.c&lang=en#line-1339)

  Source: [session.c:1332](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/session.c#L1332) · [libssh2.h:695](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L695)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libssh2.md#method-capi_0ce0e800cd9a0091).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_session_last_error](https://libssh2.org/libssh2_session_last_error.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)

- [`net\ssh\session_method_pref`](../../docs/core_catalog/bindings/net.lm2#L31015)

  libssh2_session_method_pref Set preferred method

  **Call shape [`libssh2_session_method_pref`](../../docs/core_catalog/bindings/net.lm2#L31015):**

  ```lm2
  net\ssh\libssh2\session_method_pref(input_session input_method_type input_prefs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [kex.c:4192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fkex.c&lang=en#line-4192)

  Source: [kex.c:4188](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/kex.c#L4188) · [libssh2.h:690](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L690)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libssh2.md#method-capi_719b0229e833d928).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_session_method_pref](https://libssh2.org/libssh2_session_method_pref.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)

- [`net\ssh\session_methods`](../../docs/core_catalog/bindings/net.lm2#L30986)

  libssh2_session_methods

  **Call shape [`libssh2_session_methods`](../../docs/core_catalog/bindings/net.lm2#L30986):**

  ```lm2
  net\ssh\libssh2\session_methods(input_session input_method_type)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [session.c:1264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsession.c&lang=en#line-1264)

  Source: [session.c:1256](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/session.c#L1256) · [libssh2.h:693](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L693)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libssh2.md#method-capi_acda8a99e838a70d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_session_methods](https://libssh2.org/libssh2_session_methods.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)

- [`net\ssh\session_startup`](../../docs/core_catalog/bindings/help/systems_libssh2.md#method-capi_2e7e2cc2bee2615a)

  libssh2_session_startup

  **Result:** 0 on success, or non-zero on failure

  **Call form `libssh2_session_startup`:** the extracted source declaration is unresolved; result: C type needs a resolved declaration

  **C implementation:** [session.c:896](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsession.c&lang=en#line-896)

  Source: [session.c:884](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/session.c#L884) · [libssh2.h:670](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L670)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libssh2.md#method-capi_2e7e2cc2bee2615a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_session_startup](https://libssh2.org/libssh2_session_startup.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)

- [`net\ssh\session_supported_algs`](../../docs/core_catalog/bindings/net.lm2#L31047)

  libssh2_session_supported_algs()

  **Call shape [`libssh2_session_supported_algs`](../../docs/core_catalog/bindings/net.lm2#L31047):**

  ```lm2
  net\ssh\libssh2\session_supported_algs(input_session input_method_type input_algs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [kex.c:4331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fkex.c&lang=en#line-4331)

  Source: [kex.c:4325](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/kex.c#L4325) · [libssh2.h:630](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L630)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libssh2.md#method-capi_cfa87105ea531c6e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_session_supported_algs](https://libssh2.org/libssh2_session_supported_algs.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)

### State and parameter queries

Queries return properties of an existing object, sizes and results of earlier work.

`session` is an existing session; the query returns its banner, blocking mode, or timeout. Get_timeout returns milliseconds; get_read_timeout returns seconds.

- [`net\ssh\session_banner_get`](../../docs/core_catalog/bindings/net.lm2#L31683)

  libssh2_session_banner_get Get the remote banner (server ID string)

  **Call shape [`libssh2_session_banner_get`](../../docs/core_catalog/bindings/net.lm2#L31683):**

  ```lm2
  net\ssh\libssh2\session_banner_get(input_session)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [session.c:1948](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsession.c&lang=en#line-1948)

  Source: [session.c:1943](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/session.c#L1943) · [libssh2.h:706](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L706)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libssh2.md#method-capi_6e6338cbe1ee54d4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_session_banner_get](https://libssh2.org/libssh2_session_banner_get.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)

- [`net\ssh\session_get_blocking`](../../docs/core_catalog/bindings/net.lm2#L31705)

  libssh2_session_get_blocking

  **Call shape [`libssh2_session_get_blocking`](../../docs/core_catalog/bindings/net.lm2#L31705):**

  ```lm2
  net\ssh\libssh2\session_get_blocking(input_session)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [session.c:1474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsession.c&lang=en#line-1474)

  Source: [session.c:1469](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/session.c#L1469) · [libssh2.h:990](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L990)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libssh2.md#method-capi_a6a231b558cfc21e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_session_get_blocking](https://libssh2.org/libssh2_session_get_blocking.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)

- [`net\ssh\session_get_read_timeout`](../../docs/core_catalog/bindings/net.lm2#L31728)

  libssh2_session_get_read_timeout

  **Call shape [`libssh2_session_get_read_timeout`](../../docs/core_catalog/bindings/net.lm2#L31728):**

  ```lm2
  net\ssh\libssh2\session_get_read_timeout(input_session)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [session.c:1520](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsession.c&lang=en#line-1520)

  Source: [session.c:1515](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/session.c#L1515) · [libssh2.h:1001](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1001)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libssh2.md#method-capi_4b844768fb82112d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_session_get_read_timeout](https://libssh2.org/libssh2_session_get_read_timeout.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)

- [`net\ssh\session_get_timeout`](../../docs/core_catalog/bindings/net.lm2#L31734)

  libssh2_session_get_timeout

  **Call shape [`libssh2_session_get_timeout`](../../docs/core_catalog/bindings/net.lm2#L31734):**

  ```lm2
  net\ssh\libssh2\session_get_timeout(input_session)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [session.c:1496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsession.c&lang=en#line-1496)

  Source: [session.c:1491](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/session.c#L1491) · [libssh2.h:997](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L997)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libssh2.md#method-capi_9804452fd85ac2ba).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_session_get_timeout](https://libssh2.org/libssh2_session_get_timeout.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)

<a id="example-capi_a6a231b558cfc21e"></a>
#### Call template: `net\ssh\session_get_blocking`

Set a fresh session to nonblocking mode and read back the mode flag.

The caller supplies the initialized DATA described below. This template uses existing native resources and buffers, kept alive for the call.

```lm2
Examples:
    usage:
        @net\ssh\libssh2\LIBSSH2_SESSION: session
        return: int
        run:
            return: net\ssh\session_get_blocking(session)
```

Native inputs of this example:

| Argument | Value and meaning |
| --- | --- |
| `session` | A valid newly allocated LIBSSH2_SESSION after libssh2_session_set_blocking(session,0). |

Conditions of this example:

- Initialize the library and allocate the session successfully. No socket, handshake or remote host is needed for this accessor.
- The fixture owns the session and frees it through libssh2_session_free before ending the library lifecycle.

The check expects the native result: `0`.

[LMX example](../../docs/core_catalog/bindings/systems_libssh2.help.lm2#L48) · [LMX test](../../docs/core_catalog/bindings/systems_libssh2.help.lm2#L61)

Test execution status: `NOT_RUN`.

### Completion and release

Completion operations close an exchange or release resources owned by an object.

`session` is the SSH session to free; a successful return ends its lifetime.

- [`net\ssh\session_free`](../../docs/core_catalog/bindings/net.lm2#L31699)

  libssh2_session_free

  **Upstream usage excerpt:**

  ```c

  shutdown:

      if(session) {
          libssh2_session_disconnect(session, "Normal Shutdown");
          libssh2_session_free(session);
      }

      if(sock != LIBSSH2_INVALID_SOCKET) {
          shutdown(sock, 2);
          LIBSSH2_SOCKET_CLOSE(sock);
      }

  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: BSD-3-Clause. Execution: NOT_RUN. Source prerequisites: Свой SSH-сервер, доступная учётная запись, пароль или поддерживаемый приватный ключ; команды/пути задаются исходником и argv.

  **Call shape [`libssh2_session_free`](../../docs/core_catalog/bindings/net.lm2#L31699):**

  ```lm2
  net\ssh\libssh2\session_free(input_session)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [session.c:1176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsession.c&lang=en#line-1176)

  Source: [session.c:1169](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/session.c#L1169) · [libssh2.h:682](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L682)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libssh2.md#method-capi_b648ae195fcbd073).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_session_free](https://libssh2.org/libssh2_session_free.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)

### State preparation and reset

Creation and initialization prepare working state; reset returns it to the starting point of the selected protocol.

| Arguments | Purpose and use |
| --- | --- |
| `my_alloc`, `my_free`, `my_realloc` | Optional allocation, release, and resizing functions for the new session; NULL selects the default function. |
| `abstract` | User pointer associated with the session and supplied to its callbacks. |

- [`net\ssh\session_init_ex`](../../docs/core_catalog/bindings/help/systems_libssh2.md#method-capi_1db83bfcf9a7d16e)

  Session API

  **Call form `libssh2_session_init_ex`:** source types are resolved; a native adapter body and its admission have not been generated for this retained contract

  **C implementation:** [session.c:442](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsession.c&lang=en#line-442)

  Source: [session.c:432](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/session.c#L432) · [libssh2.h:644](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L644)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libssh2.md#method-capi_1db83bfcf9a7d16e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_session_init_ex](https://libssh2.org/libssh2_session_init_ex.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)

<a id="purpose-authentication"></a>
## Authentication and keys

The selected authentication method associates a user with a password, key or responses to server challenges.

### Operations on working state

The following methods operate on the selected family’s state and data.

| Arguments | Purpose and use |
| --- | --- |
| `session`, `agent`, `channel`, `pkey`, `hosts` | Session, agent connection, channel, public-key subsystem, and known-host collection select the operation object. |
| `identity`, `username`, `username_len`, `password`, `password_len`, `passphrase`, `hostname`, `hostname_len`, `local_username`, `local_username_len` | identity selects an agent key. User/host names and password carry byte lengths where supplied; passphrase unlocks an encrypted private key. |
| `publickey`, `privatekey`, `publickeyfiledata`, `publickeyfiledata_len`, `privatekeyfiledata`, `privatekeyfiledata_len`, `pubkeydata`, `pubkeydata_len`, `privatekeydata`, `privatekeydata_len` | In fromfile, publickey/privatekey are file paths. In frommemory and variants with pubkeydata/privatekeydata, the inputs are key bytes with separate lengths. |
| `passwd_change_cb`, `response_callback`, `sign_callback`, `abstract` | Callbacks handle password changes, keyboard-interactive responses, and signing; abstract associates user data with the signing callback. |
| `data`, `d_len`, `method`, `method_len`, `sig`, `s_len`, `hash_type` | Agent_sign signs d_len bytes of data using method and returns an allocated signature through sig and its length through s_len. hash_type selects the server-key hash. |
| `host`, `port`, `salt`, `key`, `keylen`, `typemask`, `store`, `knownhost`, `entry` | Host/port and a key of the supplied length identify the record to check. typemask specifies host/key encoding; salt is used for a hashed host. Add/check returns the record through store/knownhost; del takes entry. |
| `filename`, `line`, `len`, `type`, `known`, `buffer`, `buflen`, `outlen`, `comment`, `commentlen` | Readfile/writeline reads or writes records in format type; line/comment have byte lengths. Writeline formats known into buffer of capacity buflen and reports outlen. For session_hostkey, len/type are key-length/type outputs. |
| `name`, `name_len`, `blob`, `blob_len`, `attrs`, `num_attrs`, `overwrite`, `num_keys`, `pkey_list`, `banner` | Public-key management takes a name, binary data, and num_attrs attributes; overwrite permits replacement. List_fetch returns num_keys records through pkey_list. Userauth_banner returns a greeting through banner. |

- [`net\ssh\agent_connect`](../../docs/core_catalog/bindings/net.lm2#L31556)

  libssh2_agent_connect()

  **Call shape [`libssh2_agent_connect`](../../docs/core_catalog/bindings/net.lm2#L31556):**

  ```lm2
  net\ssh\libssh2\agent_connect(input_agent)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [agent.c:816](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fagent.c&lang=en#line-816)

  Source: [agent.c:808](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/agent.c#L808) · [libssh2.h:1355](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1355)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libssh2.md#method-capi_f4a34fad7704030c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_agent_connect](https://libssh2.org/libssh2_agent_connect.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)

- [`net\ssh\agent_disconnect`](../../docs/core_catalog/bindings/net.lm2#L31562)

  libssh2_agent_disconnect()

  **Call shape [`libssh2_agent_disconnect`](../../docs/core_catalog/bindings/net.lm2#L31562):**

  ```lm2
  net\ssh\libssh2\agent_disconnect(input_agent)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [agent.c:970](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fagent.c&lang=en#line-970)

  Source: [agent.c:962](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/agent.c#L962) · [libssh2.h:1421](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1421)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libssh2.md#method-capi_1ecb223bb7401e6e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_agent_disconnect](https://libssh2.org/libssh2_agent_disconnect.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)

- [`net\ssh\agent_list_identities`](../../docs/core_catalog/bindings/net.lm2#L31568)

  libssh2_agent_list_identities()

  **Call shape [`libssh2_agent_list_identities`](../../docs/core_catalog/bindings/net.lm2#L31568):**

  ```lm2
  net\ssh\libssh2\agent_list_identities(input_agent)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [agent.c:836](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fagent.c&lang=en#line-836)

  Source: [agent.c:828](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/agent.c#L828) · [libssh2.h:1365](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1365)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libssh2.md#method-capi_3b175b5881bd333f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_agent_list_identities](https://libssh2.org/libssh2_agent_list_identities.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)

- [`net\ssh\agent_sign`](../../docs/core_catalog/bindings/net.lm2#L30160)

  libssh2_agent_sign()

  **Call shape [`libssh2_agent_sign`](../../docs/core_catalog/bindings/net.lm2#L30160):**

  ```lm2
  net\ssh\libssh2\agent_sign(input_agent input_identity input_sig input_s_len input_data input_d_len input_method input_method_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [agent.c:919](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fagent.c&lang=en#line-919)

  Source: [agent.c:911](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/agent.c#L911) · [libssh2.h:1404](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1404)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libssh2.md#method-capi_c14b67e02db40f2d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_agent_sign](https://libssh2.org/libssh2_agent_sign.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)

- [`net\ssh\agent_userauth`](../../docs/core_catalog/bindings/net.lm2#L30119)

  libssh2_agent_userauth()

  **Call shape [`libssh2_agent_userauth`](../../docs/core_catalog/bindings/net.lm2#L30119):**

  ```lm2
  net\ssh\libssh2\agent_userauth(input_agent input_username input_identity)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [agent.c:889](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fagent.c&lang=en#line-889)

  Source: [agent.c:881](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/agent.c#L881) · [libssh2.h:1392](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1392)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libssh2.md#method-capi_cef5e4bd797a009c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_agent_userauth](https://libssh2.org/libssh2_agent_userauth.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)

- [`net\ssh\channel_request_auth_agent`](../../docs/core_catalog/bindings/net.lm2#L31612)

  libssh2_channel_request_auth_agent

  **Call shape [`libssh2_channel_request_auth_agent`](../../docs/core_catalog/bindings/net.lm2#L31612):**

  ```lm2
  net\ssh\libssh2\channel_request_auth_agent(input_channel)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [channel.c:1222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fchannel.c&lang=en#line-1222)

  Source: [channel.c:1213](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/channel.c#L1213) · [libssh2.h:883](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L883)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libssh2.md#method-capi_1a92a97867dee381).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_channel_request_auth_agent](https://libssh2.org/libssh2_channel_request_auth_agent.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)

- [`net\ssh\hostkey_hash`](../../docs/core_catalog/bindings/net.lm2#L30974)

  libssh2_hostkey_hash

  **Upstream usage excerpt:**

  ```c
  /* At this point we have not yet authenticated.  The first thing to do
   * is check the hostkey's fingerprint against our known hosts Your app
   * may have it hard coded, may go to a file, may present it to the
   * user, that's your call
   */
  fingerprint = libssh2_hostkey_hash(session, LIBSSH2_HOSTKEY_HASH_SHA1);
  fprintf(stderr, "Fingerprint: ");
  for(i = 0; i < 20; i++) {
      fprintf(stderr, "%02X ", (unsigned char)fingerprint[i]);
  }
  fprintf(stderr, "\n");

  /* check what authentication methods are available */
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: BSD-3-Clause. Execution: NOT_RUN. Source prerequisites: Свой SSH-сервер, доступная учётная запись, пароль или поддерживаемый приватный ключ; команды/пути задаются исходником и argv.

  **Call shape [`libssh2_hostkey_hash`](../../docs/core_catalog/bindings/net.lm2#L30974):**

  ```lm2
  net\ssh\libssh2\hostkey_hash(input_session input_hash_type)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [hostkey.c:1392](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fhostkey.c&lang=en#line-1392)

  Source: [hostkey.c:1383](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/hostkey.c#L1383) · [libssh2.h:684](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L684)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libssh2.md#method-capi_b29d195275c1b6a0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_hostkey_hash](https://libssh2.org/libssh2_hostkey_hash.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)

- [`net\ssh\knownhost_add`](../../docs/core_catalog/bindings/net.lm2#L30474)

  libssh2_knownhost_add

  **Call shape [`libssh2_knownhost_add`](../../docs/core_catalog/bindings/net.lm2#L30474):**

  ```lm2
  net\ssh\libssh2\knownhost_add(input_hosts input_host input_salt input_key input_keylen input_typemask input_store)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [knownhost.c:284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fknownhost.c&lang=en#line-284)

  Source: [knownhost.c:261](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/knownhost.c#L261) · [libssh2.h:1158](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1158)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libssh2.md#method-capi_25c6910a61a3edcb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_knownhost_add](https://libssh2.org/libssh2_knownhost_add.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)

- [`net\ssh\knownhost_addc`](../../docs/core_catalog/bindings/net.lm2#L30451)

  libssh2_knownhost_addc()

  **Call shape [`libssh2_knownhost_addc`](../../docs/core_catalog/bindings/net.lm2#L30451):**

  ```lm2
  net\ssh\libssh2\knownhost_addc(input_hosts input_host input_salt input_key input_keylen input_comment input_commentlen input_typemask input_store)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [knownhost.c:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fknownhost.c&lang=en#line-322)

  Source: [knownhost.c:294](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/knownhost.c#L294) · [libssh2.h:1164](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1164)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libssh2.md#method-capi_b36be01363a6c0ad).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_knownhost_addc](https://libssh2.org/libssh2_knownhost_addc.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)

- [`net\ssh\knownhost_check`](../../docs/core_catalog/bindings/net.lm2#L30497)

  libssh2_knownhost_check()

  **Result:** LIBSSH2_KNOWNHOST_CHECK_* values, see below

  LIBSSH2_KNOWNHOST_CHECK_FAILURE
  LIBSSH2_KNOWNHOST_CHECK_NOTFOUND
  LIBSSH2_KNOWNHOST_CHECK_MATCH
  LIBSSH2_KNOWNHOST_CHECK_MISMATCH

  **Call shape [`libssh2_knownhost_check`](../../docs/core_catalog/bindings/net.lm2#L30497):**

  ```lm2
  net\ssh\libssh2\knownhost_check(input_hosts input_host input_key input_keylen input_typemask input_knownhost)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [knownhost.c:518](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fknownhost.c&lang=en#line-518)

  Source: [knownhost.c:499](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/knownhost.c#L499) · [libssh2.h:1199](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1199)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libssh2.md#method-capi_7dabfdfc1ca7606c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_knownhost_check](https://libssh2.org/libssh2_knownhost_check.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)

- [`net\ssh\knownhost_checkp`](../../docs/core_catalog/bindings/net.lm2#L30546)

  this function is identital to the above one, but also takes a port argument that allows libssh2 to do a better check

  **Result:** LIBSSH2_KNOWNHOST_CHECK_FAILURE
  LIBSSH2_KNOWNHOST_CHECK_NOTFOUND
  LIBSSH2_KNOWNHOST_CHECK_MATCH
  LIBSSH2_KNOWNHOST_CHECK_MISMATCH

  **Upstream usage excerpt:**

  ```c
                              LIBSSH2_KNOWNHOST_FILE_OPENSSH);

  fingerprint = libssh2_session_hostkey(session, &len, &type);
  if(fingerprint) {
      struct libssh2_knownhost *host;
      int check = libssh2_knownhost_checkp(nh, hostname, 22,
                                           fingerprint, len,
                                           LIBSSH2_KNOWNHOST_TYPE_PLAIN|
                                           LIBSSH2_KNOWNHOST_KEYENC_RAW,
                                           &host);

      fprintf(stderr, "Host check: %d, key: %s\n", check,
              (check <= LIBSSH2_KNOWNHOST_CHECK_MISMATCH) ?
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: BSD-3-Clause. Execution: NOT_RUN. Source prerequisites: Свой SSH-сервер, доступная учётная запись, пароль или поддерживаемый приватный ключ; команды/пути задаются исходником и argv.

  **Call shape [`libssh2_knownhost_checkp`](../../docs/core_catalog/bindings/net.lm2#L30546):**

  ```lm2
  net\ssh\libssh2\knownhost_checkp(input_hosts input_host input_port input_key input_keylen input_typemask input_knownhost)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [knownhost.c:551](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fknownhost.c&lang=en#line-551)

  Source: [knownhost.c:527](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/knownhost.c#L527) · [libssh2.h:1229](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1229)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libssh2.md#method-capi_4bf9e2b984771692).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_knownhost_checkp](https://libssh2.org/libssh2_knownhost_checkp.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)

- [`net\ssh\knownhost_del`](../../docs/core_catalog/bindings/net.lm2#L30592)

  libssh2_knownhost_del()

  **Call shape [`libssh2_knownhost_del`](../../docs/core_catalog/bindings/net.lm2#L30592):**

  ```lm2
  net\ssh\libssh2\knownhost_del(input_hosts input_entry)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [knownhost.c:569](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fknownhost.c&lang=en#line-569)

  Source: [knownhost.c:562](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/knownhost.c#L562) · [libssh2.h:1238](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1238)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libssh2.md#method-capi_2bfbf83ba1fdf475).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_knownhost_del](https://libssh2.org/libssh2_knownhost_del.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)

- [`net\ssh\knownhost_readfile`](../../docs/core_catalog/bindings/net.lm2#L30512)

  libssh2_knownhost_readfile()

  **Upstream usage excerpt:**

  ```c
      /* eeek, do cleanup here */
      return 2;
  }

  /* read all hosts from here */
  libssh2_knownhost_readfile(nh, "known_hosts",
                             LIBSSH2_KNOWNHOST_FILE_OPENSSH);

  /* store all known hosts to here */
  libssh2_knownhost_writefile(nh, "dumpfile",
                              LIBSSH2_KNOWNHOST_FILE_OPENSSH);

  fingerprint = libssh2_session_hostkey(session, &len, &type);
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: BSD-3-Clause. Execution: NOT_RUN. Source prerequisites: Свой SSH-сервер, доступная учётная запись, пароль или поддерживаемый приватный ключ; команды/пути задаются исходником и argv.

  **Call shape [`libssh2_knownhost_readfile`](../../docs/core_catalog/bindings/net.lm2#L30512):**

  ```lm2
  net\ssh\libssh2\knownhost_readfile(input_hosts input_filename input_type)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [knownhost.c:960](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fknownhost.c&lang=en#line-960)

  Source: [knownhost.c:950](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/knownhost.c#L950) · [libssh2.h:1270](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1270)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libssh2.md#method-capi_fb03d0be8dc139a2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_knownhost_readfile](https://libssh2.org/libssh2_knownhost_readfile.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)

- [`net\ssh\knownhost_readline`](../../docs/core_catalog/bindings/net.lm2#L30563)

  libssh2_knownhost_readline()

  **Call shape [`libssh2_knownhost_readline`](../../docs/core_catalog/bindings/net.lm2#L30563):**

  ```lm2
  net\ssh\libssh2\knownhost_readline(input_hosts input_line input_len input_type)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [knownhost.c:879](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fknownhost.c&lang=en#line-879)

  Source: [knownhost.c:850](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/knownhost.c#L850) · [libssh2.h:1258](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1258)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libssh2.md#method-capi_3d2af56b34609659).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_knownhost_readline](https://libssh2.org/libssh2_knownhost_readline.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)

- [`net\ssh\knownhost_writefile`](../../docs/core_catalog/bindings/net.lm2#L30520)

  libssh2_knownhost_writefile()

  **Upstream usage excerpt:**

  ```c
  /* read all hosts from here */
  libssh2_knownhost_readfile(nh, "known_hosts",
                             LIBSSH2_KNOWNHOST_FILE_OPENSSH);

  /* store all known hosts to here */
  libssh2_knownhost_writefile(nh, "dumpfile",
                              LIBSSH2_KNOWNHOST_FILE_OPENSSH);

  fingerprint = libssh2_session_hostkey(session, &len, &type);
  if(fingerprint) {
      struct libssh2_knownhost *host;
      int check = libssh2_knownhost_checkp(nh, hostname, 22,
                                           fingerprint, len,
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: BSD-3-Clause. Execution: NOT_RUN. Source prerequisites: Свой SSH-сервер, доступная учётная запись, пароль или поддерживаемый приватный ключ; команды/пути задаются исходником и argv.

  **Call shape [`libssh2_knownhost_writefile`](../../docs/core_catalog/bindings/net.lm2#L30520):**

  ```lm2
  net\ssh\libssh2\knownhost_writefile(input_hosts input_filename input_type)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [knownhost.c:1200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fknownhost.c&lang=en#line-1200)

  Source: [knownhost.c:1194](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/knownhost.c#L1194) · [libssh2.h:1306](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1306)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libssh2.md#method-capi_2c138bfd0cd9a675).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_knownhost_writefile](https://libssh2.org/libssh2_knownhost_writefile.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)

- [`net\ssh\knownhost_writeline`](../../docs/core_catalog/bindings/net.lm2#L30613)

  libssh2_knownhost_writeline()

  **Call shape [`libssh2_knownhost_writeline`](../../docs/core_catalog/bindings/net.lm2#L30613):**

  ```lm2
  net\ssh\libssh2\knownhost_writeline(input_hosts input_known input_buffer input_buflen input_outlen input_type)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [knownhost.c:1177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fknownhost.c&lang=en#line-1177)

  Source: [libssh2.h:1287](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1287) · [libssh2.h:1300](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1300)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libssh2.md#method-capi_959f615e4685c70b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_knownhost_writeline](https://libssh2.org/libssh2_knownhost_writeline.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)

- [`net\ssh\publickey_add_ex`](../../docs/core_catalog/bindings/net.lm2#L30653)

  libssh2_publickey_add_ex

  **Call shape [`libssh2_publickey_add_ex`](../../docs/core_catalog/bindings/net.lm2#L30653):**

  ```lm2
  net\ssh\libssh2\publickey_add_ex(input_pkey input_name input_name_len input_blob input_blob_len input_overwrite input_num_attrs input_attrs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [publickey.c:589](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fpublickey.c&lang=en#line-589)

  Source: [publickey.c:583](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/publickey.c#L583) · [libssh2_publickey.h:90](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2_publickey.h#L90)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libssh2.md#method-capi_c8fc0a4d736106dd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_publickey_add_ex](https://libssh2.org/libssh2_publickey_add_ex.html) · [Repository: libssh2: libssh2_publickey_add_ex](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2_publickey.h#L90)

- [`net\ssh\publickey_list_fetch`](../../docs/core_catalog/bindings/net.lm2#L30700)

  libssh2_publickey_list_fetch Fetch a list of supported public key from a server

  **Call shape [`libssh2_publickey_list_fetch`](../../docs/core_catalog/bindings/net.lm2#L30700):**

  ```lm2
  net\ssh\libssh2\publickey_list_fetch(input_pkey input_num_keys input_pkey_list)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [publickey.c:822](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fpublickey.c&lang=en#line-822)

  Source: [publickey.c:818](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/publickey.c#L818) · [libssh2_publickey.h:115](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2_publickey.h#L115)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libssh2.md#method-capi_b5dba35622047202).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_publickey_list_fetch](https://libssh2.org/libssh2_publickey_list_fetch.html) · [Repository: libssh2: libssh2_publickey_list_fetch](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2_publickey.h#L115)

- [`net\ssh\publickey_remove_ex`](../../docs/core_catalog/bindings/net.lm2#L30673)

  libssh2_publickey_remove_ex Remove an existing publickey so that authentication can no longer be performed using it

  **Call shape [`libssh2_publickey_remove_ex`](../../docs/core_catalog/bindings/net.lm2#L30673):**

  ```lm2
  net\ssh\libssh2\publickey_remove_ex(input_pkey input_name input_name_len input_blob input_blob_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [publickey.c:737](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fpublickey.c&lang=en#line-737)

  Source: [publickey.c:732](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/publickey.c#L732) · [libssh2_publickey.h:104](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2_publickey.h#L104)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libssh2.md#method-capi_787cf16e0a8d3973).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_publickey_remove_ex](https://libssh2.org/libssh2_publickey_remove_ex.html) · [Repository: libssh2: libssh2_publickey_remove_ex](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2_publickey.h#L104)

- [`net\ssh\session_hostkey`](../../docs/core_catalog/bindings/net.lm2#L31247)

  libssh2_session_hostkey

  **Upstream usage excerpt:**

  ```c

  /* store all known hosts to here */
  libssh2_knownhost_writefile(nh, "dumpfile",
                              LIBSSH2_KNOWNHOST_FILE_OPENSSH);

  fingerprint = libssh2_session_hostkey(session, &len, &type);
  if(fingerprint) {
      struct libssh2_knownhost *host;
      int check = libssh2_knownhost_checkp(nh, hostname, 22,
                                           fingerprint, len,
                                           LIBSSH2_KNOWNHOST_TYPE_PLAIN|
                                           LIBSSH2_KNOWNHOST_KEYENC_RAW,
                                           &host);
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: BSD-3-Clause. Execution: NOT_RUN. Source prerequisites: Свой SSH-сервер, доступная учётная запись, пароль или поддерживаемый приватный ключ; команды/пути задаются исходником и argv.

  **Call shape [`libssh2_session_hostkey`](../../docs/core_catalog/bindings/net.lm2#L31247):**

  ```lm2
  net\ssh\libssh2\session_hostkey(input_session input_len input_type)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [hostkey.c:1479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fhostkey.c&lang=en#line-1479)

  Source: [hostkey.c:1472](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/hostkey.c#L1472) · [libssh2.h:687](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L687)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libssh2.md#method-capi_1ca62bf4663872fe).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_session_hostkey](https://libssh2.org/libssh2_session_hostkey.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)

- [`net\ssh\userauth_authenticated`](../../docs/core_catalog/bindings/net.lm2#L31718)

  libssh2_userauth_authenticated

  **Result:** 0 if not yet authenticated
  1 if already authenticated

  **Call shape [`libssh2_userauth_authenticated`](../../docs/core_catalog/bindings/net.lm2#L31718):**

  ```lm2
  net\ssh\libssh2\userauth_authenticated(input_session)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [userauth.c:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fuserauth.c&lang=en#line-278)

  Source: [userauth.c:271](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/userauth.c#L271) · [libssh2.h:714](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L714)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libssh2.md#method-capi_dcbe8b7dab6343f5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_userauth_authenticated](https://libssh2.org/libssh2_userauth_authenticated.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)

- [`net\ssh\userauth_banner`](../../docs/core_catalog/bindings/net.lm2#L31176)

  libssh2_userauth_banner

  **Call shape [`libssh2_userauth_banner`](../../docs/core_catalog/bindings/net.lm2#L31176):**

  ```lm2
  net\ssh\libssh2\userauth_banner(input_session input_banner)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [userauth.c:254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fuserauth.c&lang=en#line-254)

  Source: [userauth.c:247](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/userauth.c#L247) · [libssh2.h:712](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L712)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libssh2.md#method-capi_2f63f6fe3c1e96a0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_userauth_banner](https://libssh2.org/libssh2_userauth_banner.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)

- [`net\ssh\userauth_hostbased_fromfile_ex`](../../docs/core_catalog/bindings/net.lm2#L30915)

  libssh2_userauth_hostbased_fromfile_ex Authenticate using a keypair found in the named files

  **Call shape [`libssh2_userauth_hostbased_fromfile_ex`](../../docs/core_catalog/bindings/net.lm2#L30915):**

  ```lm2
  net\ssh\libssh2\userauth_hostbased_fromfile_ex(input_session input_username input_username_len input_publickey input_privatekey input_passphrase input_hostname input_hostname_len input_local_username input_local_username_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [userauth.c:1239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fuserauth.c&lang=en#line-1239)

  Source: [userauth.c:1235](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/userauth.c#L1235) · [libssh2.h:756](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L756)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libssh2.md#method-capi_7f2103dcb411aac4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_userauth_hostbased_fromfile_ex](https://libssh2.org/libssh2_userauth_hostbased_fromfile_ex.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)

- [`net\ssh\userauth_keyboard_interactive_ex`](../../docs/core_catalog/bindings/help/systems_libssh2.md#method-capi_5c25bd71c5fa0b69)

  response_callback is provided with filled by library prompts array, but client must allocate and fill individual responses. Responses array is already allocated. Responses data will be freed by libssh2 after callback return, but before subsequent callback invocation.

  **Call form `libssh2_userauth_keyboard_interactive_ex`:** source types are resolved; a native adapter body and its admission have not been generated for this retained contract

  **C implementation:** [userauth.c:2374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fuserauth.c&lang=en#line-2374)

  Source: [userauth.c:2368](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/userauth.c#L2368) · [libssh2.h:788](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L788)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libssh2.md#method-capi_5c25bd71c5fa0b69).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_userauth_keyboard_interactive_ex](https://libssh2.org/libssh2_userauth_keyboard_interactive_ex.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)

- [`net\ssh\userauth_list`](../../docs/core_catalog/bindings/net.lm2#L30865)

  Userauth API

  **Upstream usage excerpt:**

  ```c
      fprintf(stderr, "%02X ", (unsigned char)fingerprint[i]);
  }
  fprintf(stderr, "\n");

  /* check what authentication methods are available */
  userauthlist = libssh2_userauth_list(session, username,
                                       (unsigned int)strlen(username));
  if(userauthlist) {
      fprintf(stderr, "Authentication methods: %s\n", userauthlist);
      if(strstr(userauthlist, "password")) {
          auth_pw |= 1;
      }
      if(strstr(userauthlist, "keyboard-interactive")) {
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: BSD-3-Clause. Execution: NOT_RUN. Source prerequisites: Свой SSH-сервер, доступная учётная запись, пароль или поддерживаемый приватный ключ; команды/пути задаются исходником и argv.

  **Call shape [`libssh2_userauth_list`](../../docs/core_catalog/bindings/net.lm2#L30865):**

  ```lm2
  net\ssh\libssh2\userauth_list(input_session input_username input_username_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [userauth.c:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fuserauth.c&lang=en#line-238)

  Source: [userauth.c:230](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/userauth.c#L230) · [libssh2.h:708](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L708)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libssh2.md#method-capi_39c7acb5656ff490).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_userauth_list](https://libssh2.org/libssh2_userauth_list.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)

- [`net\ssh\userauth_password_ex`](../../docs/core_catalog/bindings/help/systems_libssh2.md#method-capi_6d47999b1b28d253)

  libssh2_userauth_password_ex

  **Call form `libssh2_userauth_password_ex`:** source types are resolved; a native adapter body and its admission have not been generated for this retained contract

  **C implementation:** [userauth.c:548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fuserauth.c&lang=en#line-548)

  Source: [userauth.c:541](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/userauth.c#L541) · [libssh2.h:717](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L717)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libssh2.md#method-capi_6d47999b1b28d253).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_userauth_password_ex](https://libssh2.org/libssh2_userauth_password_ex.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)

- [`net\ssh\userauth_publickey`](../../docs/core_catalog/bindings/help/systems_libssh2.md#method-capi_80c74a563918c3b1)

  libssh2_userauth_publickey_ex Authenticate using an external callback function

  **Call form `libssh2_userauth_publickey`:** source types are resolved; a native adapter body and its admission have not been generated for this retained contract

  **C implementation:** [userauth.c:2072](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fuserauth.c&lang=en#line-2072)

  Source: [userauth.c:2068](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/userauth.c#L2068) · [libssh2.h:747](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L747)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libssh2.md#method-capi_80c74a563918c3b1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_userauth_publickey](https://libssh2.org/libssh2_userauth_publickey.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)

- [`net\ssh\userauth_publickey_fromfile_ex`](../../docs/core_catalog/bindings/net.lm2#L30886)

  libssh2_userauth_publickey_fromfile_ex Authenticate using a keypair found in the named files

  **Call shape [`libssh2_userauth_publickey_fromfile_ex`](../../docs/core_catalog/bindings/net.lm2#L30886):**

  ```lm2
  net\ssh\libssh2\userauth_publickey_fromfile_ex(input_session input_username input_username_len input_publickey input_privatekey input_passphrase)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [userauth.c:2047](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fuserauth.c&lang=en#line-2047)

  Source: [userauth.c:2043](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/userauth.c#L2043) · [libssh2.h:732](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L732)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libssh2.md#method-capi_4c6e8a25c016e258).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_userauth_publickey_fromfile_ex](https://libssh2.org/libssh2_userauth_publickey_fromfile_ex.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)

- [`net\ssh\userauth_publickey_frommemory`](../../docs/core_catalog/bindings/net.lm2#L30850)

  libssh2_userauth_publickey_frommemory Authenticate using a keypair from memory

  **Call shape [`libssh2_userauth_publickey_frommemory`](../../docs/core_catalog/bindings/net.lm2#L30850):**

  ```lm2
  net\ssh\libssh2\userauth_publickey_frommemory(input_session input_username input_username_len input_publickeyfiledata input_publickeyfiledata_len input_privatekeyfiledata input_privatekeyfiledata_len input_passphrase)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [userauth.c:2017](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fuserauth.c&lang=en#line-2017)

  Source: [userauth.c:2013](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/userauth.c#L2013) · [libssh2.h:779](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L779)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libssh2.md#method-capi_53d7382f4479ca49).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_userauth_publickey_frommemory](https://libssh2.org/libssh2_userauth_publickey_frommemory.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)

- [`net\ssh\userauth_publickey_sk`](../../docs/core_catalog/bindings/help/systems_libssh2.md#method-capi_440751f915e4f005)

  libssh2_userauth_publickey_sk

  **Call form `libssh2_userauth_publickey_sk`:** source types are resolved; a native adapter body and its admission have not been generated for this retained contract

  **C implementation:** [userauth.c:2393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fuserauth.c&lang=en#line-2393)

  Source: [userauth.c:2387](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/userauth.c#L2387) · [libssh2.h:808](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L808)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libssh2.md#method-capi_440751f915e4f005).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_userauth_publickey_sk](https://libssh2.org/libssh2_userauth_publickey_sk.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)

### Completion and release

Completion operations close an exchange or release resources owned by an object.

| Arguments | Purpose and use |
| --- | --- |
| `agent`, `hosts` | Agent object or known-host collection released by the corresponding free function. |
| `pkey`, `pkey_list` | List_free releases pkey_list obtained from subsystem pkey; shutdown closes the subsystem itself. |

- [`net\ssh\agent_free`](../../docs/core_catalog/bindings/net.lm2#L31577)

  libssh2_agent_free()

  **Call shape [`libssh2_agent_free`](../../docs/core_catalog/bindings/net.lm2#L31577):**

  ```lm2
  net\ssh\libssh2\agent_free(input_agent)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [agent.c:984](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fagent.c&lang=en#line-984)

  Source: [agent.c:977](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/agent.c#L977) · [libssh2.h:1431](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1431)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libssh2.md#method-capi_a612651f2d8bd1a7).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_agent_free](https://libssh2.org/libssh2_agent_free.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)

- [`net\ssh\knownhost_free`](../../docs/core_catalog/bindings/net.lm2#L31640)

  libssh2_knownhost_free()

  **Upstream usage excerpt:**

  ```c
  }
  else {
      /* eeek, do cleanup here */
      return 3;
  }
  libssh2_knownhost_free(nh);

  if(strlen(password) != 0) {
      /* We could authenticate via password */
      while((rc = libssh2_userauth_password(session, username, password)) ==
            LIBSSH2_ERROR_EAGAIN);
      if(rc) {
          fprintf(stderr, "Authentication by password failed.\n");
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: BSD-3-Clause. Execution: NOT_RUN. Source prerequisites: Свой SSH-сервер, доступная учётная запись, пароль или поддерживаемый приватный ключ; команды/пути задаются исходником и argv.

  **Call shape [`libssh2_knownhost_free`](../../docs/core_catalog/bindings/net.lm2#L31640):**

  ```lm2
  net\ssh\libssh2\knownhost_free(input_hosts)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [knownhost.c:602](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fknownhost.c&lang=en#line-602)

  Source: [knownhost.c:595](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/knownhost.c#L595) · [libssh2.h:1249](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1249)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libssh2.md#method-capi_16a9392296e547b5).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_knownhost_free](https://libssh2.org/libssh2_knownhost_free.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)

- [`net\ssh\publickey_list_free`](../../docs/core_catalog/bindings/net.lm2#L30685)

  libssh2_publickey_list_free Free a previously fetched list of public keys

  **Call shape [`libssh2_publickey_list_free`](../../docs/core_catalog/bindings/net.lm2#L30685):**

  ```lm2
  net\ssh\libssh2\publickey_list_free(input_pkey input_pkey_list)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [publickey.c:1222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fpublickey.c&lang=en#line-1222)

  Source: [publickey.c:1218](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/publickey.c#L1218) · [libssh2_publickey.h:119](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2_publickey.h#L119)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libssh2.md#method-capi_12c83ff6bd789d63).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_publickey_list_free](https://libssh2.org/libssh2_publickey_list_free.html) · [Repository: libssh2: libssh2_publickey_list_free](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2_publickey.h#L119)

- [`net\ssh\publickey_shutdown`](../../docs/core_catalog/bindings/net.lm2#L31672)

  libssh2_publickey_shutdown Shutdown the publickey subsystem

  **Call shape [`libssh2_publickey_shutdown`](../../docs/core_catalog/bindings/net.lm2#L31672):**

  ```lm2
  net\ssh\libssh2\publickey_shutdown(input_pkey)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [publickey.c:1248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fpublickey.c&lang=en#line-1248)

  Source: [publickey.c:1244](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/publickey.c#L1244) · [libssh2_publickey.h:122](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2_publickey.h#L122)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libssh2.md#method-capi_4a312f4dbe0b3300).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_publickey_shutdown](https://libssh2.org/libssh2_publickey_shutdown.html) · [Repository: libssh2: libssh2_publickey_shutdown](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2_publickey.h#L122)

### State and parameter queries

Queries return properties of an existing object, sizes and results of earlier work.

| Arguments | Purpose and use |
| --- | --- |
| `agent`, `hosts` | Agent object or known-host collection to enumerate; get_identity_path returns the agent socket path. |
| `prev`, `store` | prev is the previous record, or NULL to start enumeration; store receives the next record. |

- [`net\ssh\agent_get_identity`](../../docs/core_catalog/bindings/net.lm2#L30135)

  libssh2_agent_get_identity()

  **Result:** 0 if a fine public key was stored in 'store'
  1 if end of public keys
  [negative] on errors

  **Call shape [`libssh2_agent_get_identity`](../../docs/core_catalog/bindings/net.lm2#L30135):**

  ```lm2
  net\ssh\libssh2\agent_get_identity(input_agent input_store input_prev)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [agent.c:857](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fagent.c&lang=en#line-857)

  Source: [agent.c:844](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/agent.c#L844) · [libssh2.h:1375](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1375)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libssh2.md#method-capi_c8fb2fa8cd8e04e5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_agent_get_identity](https://libssh2.org/libssh2_agent_get_identity.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)

- [`net\ssh\agent_get_identity_path`](../../docs/core_catalog/bindings/net.lm2#L31546)

  libssh2_agent_get_identity_path()

  **Call shape [`libssh2_agent_get_identity_path`](../../docs/core_catalog/bindings/net.lm2#L31546):**

  ```lm2
  net\ssh\libssh2\agent_get_identity_path(input_agent)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [agent.c:1029](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fagent.c&lang=en#line-1029)

  Source: [agent.c:1023](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/agent.c#L1023) · [libssh2.h:1450](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1450)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libssh2.md#method-capi_6278d81e00628fa5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_agent_get_identity_path](https://libssh2.org/libssh2_agent_get_identity_path.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)

- [`net\ssh\knownhost_get`](../../docs/core_catalog/bindings/net.lm2#L30579)

  libssh2_knownhost_get()

  **Result:** 0 if a fine host was stored in 'store'
  1 if end of hosts
  [negative] on errors

  **Call shape [`libssh2_knownhost_get`](../../docs/core_catalog/bindings/net.lm2#L30579):**

  ```lm2
  net\ssh\libssh2\knownhost_get(input_hosts input_store input_prev)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [knownhost.c:1257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fknownhost.c&lang=en#line-1257)

  Source: [knownhost.c:1245](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/knownhost.c#L1245) · [libssh2.h:1319](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1319)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libssh2.md#method-capi_df235e6d19d02f1c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_knownhost_get](https://libssh2.org/libssh2_knownhost_get.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)

### State preparation and reset

Creation and initialization prepare working state; reset returns it to the starting point of the selected protocol.

`session` is the session associated with the new agent, known-host collection, or public-key subsystem.

- [`net\ssh\agent_init`](../../docs/core_catalog/bindings/net.lm2#L31744)

  libssh2_agent_init()

  **Call shape [`libssh2_agent_init`](../../docs/core_catalog/bindings/net.lm2#L31744):**

  ```lm2
  net\ssh\libssh2\agent_init(input_session)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [agent.c:784](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fagent.c&lang=en#line-784)

  Source: [agent.c:777](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/agent.c#L777) · [libssh2.h:1346](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1346)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libssh2.md#method-capi_227f387c01fc0796).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_agent_init](https://libssh2.org/libssh2_agent_init.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)

- [`net\ssh\knownhost_init`](../../docs/core_catalog/bindings/net.lm2#L31754)

  libssh2_knownhost_init()

  **Upstream usage excerpt:**

  ```c
  if(rc) {
      fprintf(stderr, "Failure establishing SSH session: %d\n", rc);
      goto shutdown;
  }

  nh = libssh2_knownhost_init(session);
  if(!nh) {
      /* eeek, do cleanup here */
      return 2;
  }

  /* read all hosts from here */
  libssh2_knownhost_readfile(nh, "known_hosts",
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: BSD-3-Clause. Execution: NOT_RUN. Source prerequisites: Свой SSH-сервер, доступная учётная запись, пароль или поддерживаемый приватный ключ; команды/пути задаются исходником и argv.

  **Call shape [`libssh2_knownhost_init`](../../docs/core_catalog/bindings/net.lm2#L31754):**

  ```lm2
  net\ssh\libssh2\knownhost_init(input_session)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [knownhost.c:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fknownhost.c&lang=en#line-94)

  Source: [knownhost.c:87](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/knownhost.c#L87) · [libssh2.h:1103](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1103)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libssh2.md#method-capi_6c838e22d303555a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_knownhost_init](https://libssh2.org/libssh2_knownhost_init.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)

- [`net\ssh\publickey_init`](../../docs/core_catalog/bindings/net.lm2#L31764)

  Publickey Subsystem

  **Call shape [`libssh2_publickey_init`](../../docs/core_catalog/bindings/net.lm2#L31764):**

  ```lm2
  net\ssh\libssh2\publickey_init(input_session)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [publickey.c:572](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fpublickey.c&lang=en#line-572)

  Source: [publickey.c:566](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/publickey.c#L566) · [libssh2_publickey.h:85](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2_publickey.h#L85)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libssh2.md#method-capi_46bcbc15085bfab4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_publickey_init](https://libssh2.org/libssh2_publickey_init.html) · [Repository: libssh2: libssh2_publickey_init](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2_publickey.h#L87)

### Settings and callbacks

Settings control subsequent work; a callback connects an event to an application handler.

`agent` is the agent object; `path` supplies its socket path for the subsequent connection.

- [`net\ssh\agent_set_identity_path`](../../docs/core_catalog/bindings/net.lm2#L30104)

  libssh2_agent_set_identity_path()

  **Call shape [`libssh2_agent_set_identity_path`](../../docs/core_catalog/bindings/net.lm2#L30104):**

  ```lm2
  net\ssh\libssh2\agent_set_identity_path(input_agent input_path)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [agent.c:1005](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fagent.c&lang=en#line-1005)

  Source: [agent.c:998](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/agent.c#L998) · [libssh2.h:1440](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1440)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libssh2.md#method-capi_ac1ee00684dbfb77).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_agent_set_identity_path](https://libssh2.org/libssh2_agent_set_identity_path.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)

<a id="purpose-channels"></a>
## Channels and commands

A channel retains an individual exchange inside an SSH session, including commands, shells and forwarding.

### Completion and release

Completion operations close an exchange or release resources owned by an object.

`channel` is the channel: close starts closing it, wait_closed waits for completion, and free releases the channel object.

- [`net\ssh\channel_close`](../../docs/core_catalog/bindings/net.lm2#L31588)

  libssh2_channel_close

  **Upstream usage excerpt:**

  ```c
      }
      else
          break;
  }
  exitcode = 127;
  while((rc = libssh2_channel_close(channel)) == LIBSSH2_ERROR_EAGAIN)
      waitsocket(sock, session);

  if(rc == 0) {
      exitcode = libssh2_channel_get_exit_status(channel);
      libssh2_channel_get_exit_signal(channel, &exitsignal,
                                      NULL, NULL, NULL, NULL, NULL);
  }
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: BSD-3-Clause. Execution: NOT_RUN. Source prerequisites: Свой SSH-сервер, доступная учётная запись, пароль или поддерживаемый приватный ключ; команды/пути задаются исходником и argv.

  **Call shape [`libssh2_channel_close`](../../docs/core_catalog/bindings/net.lm2#L31588):**

  ```lm2
  net\ssh\libssh2\channel_close(input_channel)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [channel.c:2735](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fchannel.c&lang=en#line-2735)

  Source: [channel.c:2729](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/channel.c#L2729) · [libssh2.h:1045](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1045)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libssh2.md#method-capi_29cb60341dd84180).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_channel_close](https://libssh2.org/libssh2_channel_close.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)

- [`net\ssh\channel_free`](../../docs/core_catalog/bindings/net.lm2#L31600)

  libssh2_channel_free

  **Upstream usage excerpt:**

  ```c
          fprintf(stderr, "\nGot signal: %s\n", exitsignal);
      else
          fprintf(stderr, "\nEXIT: %d bytecount: %ld\n",
                  exitcode, (long)bytecount);

      libssh2_channel_free(channel);
      channel = NULL;

  shutdown:

      if(session) {
          libssh2_session_disconnect(session, "Normal Shutdown");
          libssh2_session_free(session);
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: BSD-3-Clause. Execution: NOT_RUN. Source prerequisites: Свой SSH-сервер, доступная учётная запись, пароль или поддерживаемый приватный ключ; команды/пути задаются исходником и argv.

  **Call shape [`libssh2_channel_free`](../../docs/core_catalog/bindings/net.lm2#L31600):**

  ```lm2
  net\ssh\libssh2\channel_free(input_channel)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [channel.c:2902](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fchannel.c&lang=en#line-2902)

  Source: [channel.c:2893](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/channel.c#L2893) · [libssh2.h:1047](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1047)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libssh2.md#method-capi_f1699f30b1988a24).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_channel_free](https://libssh2.org/libssh2_channel_free.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)

- [`net\ssh\channel_wait_closed`](../../docs/core_catalog/bindings/net.lm2#L31624)

  libssh2_channel_wait_closed

  **Call shape [`libssh2_channel_wait_closed`](../../docs/core_catalog/bindings/net.lm2#L31624):**

  ```lm2
  net\ssh\libssh2\channel_wait_closed(input_channel)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [channel.c:2796](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fchannel.c&lang=en#line-2796)

  Source: [channel.c:2790](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/channel.c#L2790) · [libssh2.h:1046](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1046)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libssh2.md#method-capi_bc98da778b57d7d3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_channel_wait_closed](https://libssh2.org/libssh2_channel_wait_closed.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)

### Operations on working state

The following methods operate on the selected family’s state and data.

| Arguments | Purpose and use |
| --- | --- |
| `session`, `channel`, `listener` | The session creates channels; channel is an active channel, while listener accepts or cancels remote forwarding. |
| `host`, `port`, `socket_path`, `shost`, `sport`, `bound_port`, `queue_maxsize` | host/port or socket_path selects the destination; shost/sport describes the connection origin. Listen returns the bound port through bound_port, and queue_maxsize limits the queue. |
| `channel_type`, `channel_type_len`, `window_size`, `packet_size`, `request`, `request_len`, `message`, `message_len` | Open takes the channel type, initial window, and maximum packet size. Process_startup supplies request, such as exec; message holds request data. String lengths and sizes are bytes. |
| `stream_id`, `streamid`, `buf`, `buflen`, `extended`, `ignore_mode` | Read fills buf and write reads it; buflen is bytes. stream_id/streamid selects a channel stream; extended selects extended data and ignore_mode controls its handling. |
| `adjustment`, `force`, `storewindow`, `read_avail`, `window_size_initial` | adjustment increases the receive window in bytes; force requests immediate transmission of the change. Outputs report the new/initial window and available readable bytes. |
| `term`, `term_len`, `modes`, `modes_len`, `width`, `height`, `width_px`, `height_px` | PTY takes a terminal name and encoded modes with byte lengths; width/height are columns/rows and width_px/height_px are pixels. |
| `signame`, `signame_len`, `single_connection`, `auth_proto`, `auth_cookie`, `screen_number` | signame identifies the signal to send. For X11, single_connection limits connections, auth_proto/auth_cookie supplies authentication, and screen_number selects the screen. |

- [`net\ssh\channel_direct_streamlocal_ex`](../../docs/core_catalog/bindings/net.lm2#L30730)

  libssh2_channel_direct_streamlocal_ex

  **Call shape [`libssh2_channel_direct_streamlocal_ex`](../../docs/core_catalog/bindings/net.lm2#L30730):**

  ```lm2
  net\ssh\libssh2\channel_direct_streamlocal_ex(input_session input_socket_path input_shost input_sport)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [channel.c:521](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fchannel.c&lang=en#line-521)

  Source: [channel.c:515](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/channel.c#L515) · [libssh2.h:856](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L856)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libssh2.md#method-capi_5b4de338abe80f04).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_channel_direct_streamlocal_ex](https://libssh2.org/libssh2_channel_direct_streamlocal_ex.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)

- [`net\ssh\channel_direct_tcpip_ex`](../../docs/core_catalog/bindings/net.lm2#L30749)

  libssh2_channel_direct_tcpip_ex

  **Call shape [`libssh2_channel_direct_tcpip_ex`](../../docs/core_catalog/bindings/net.lm2#L30749):**

  ```lm2
  net\ssh\libssh2\channel_direct_tcpip_ex(input_session input_host input_port input_shost input_sport)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [channel.c:443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fchannel.c&lang=en#line-443)

  Source: [channel.c:437](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/channel.c#L437) · [libssh2.h:850](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L850)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libssh2.md#method-capi_0d07ae9c9df07499).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Transmission Control Protocol](https://en.wikipedia.org/wiki/Transmission_Control_Protocol) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_channel_direct_tcpip_ex](https://libssh2.org/libssh2_channel_direct_tcpip_ex.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)

- [`net\ssh\channel_eof`](../../docs/core_catalog/bindings/net.lm2#L31594)

  libssh2_channel_eof

  **Call shape [`libssh2_channel_eof`](../../docs/core_catalog/bindings/net.lm2#L31594):**

  ```lm2
  net\ssh\libssh2\channel_eof(input_channel)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [channel.c:2544](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fchannel.c&lang=en#line-2544)

  Source: [channel.c:2538](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/channel.c#L2538) · [libssh2.h:1043](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1043)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libssh2.md#method-capi_4bbed693c5d12453).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_channel_eof](https://libssh2.org/libssh2_channel_eof.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)

- [`net\ssh\channel_flush_ex`](../../docs/core_catalog/bindings/net.lm2#L30286)

  libssh2_channel_flush_ex

  **Call shape [`libssh2_channel_flush_ex`](../../docs/core_catalog/bindings/net.lm2#L30286):**

  ```lm2
  net\ssh\libssh2\channel_flush_ex(input_channel input_streamid)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [channel.c:1768](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fchannel.c&lang=en#line-1768)

  Source: [channel.c:1761](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/channel.c#L1761) · [libssh2.h:1028](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1028)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libssh2.md#method-capi_c7a3771913413b26).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_channel_flush_ex](https://libssh2.org/libssh2_channel_flush_ex.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)

- [`net\ssh\channel_forward_accept`](../../docs/core_catalog/bindings/net.lm2#L31661)

  libssh2_channel_forward_accept

  **Call shape [`libssh2_channel_forward_accept`](../../docs/core_catalog/bindings/net.lm2#L31661):**

  ```lm2
  net\ssh\libssh2\channel_forward_accept(input_listener)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [channel.c:865](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fchannel.c&lang=en#line-865)

  Source: [channel.c:859](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/channel.c#L859) · [libssh2.h:870](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L870)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libssh2.md#method-capi_a7569e0363015ed4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_channel_forward_accept](https://libssh2.org/libssh2_channel_forward_accept.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)

- [`net\ssh\channel_forward_cancel`](../../docs/core_catalog/bindings/net.lm2#L31651)

  libssh2_channel_forward_cancel

  **Call shape [`libssh2_channel_forward_cancel`](../../docs/core_catalog/bindings/net.lm2#L31651):**

  ```lm2
  net\ssh\libssh2\channel_forward_cancel(input_listener)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [channel.c:809](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fchannel.c&lang=en#line-809)

  Source: [channel.c:800](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/channel.c#L800) · [libssh2.h:867](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L867)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libssh2.md#method-capi_84ab3728bf1adf4e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_channel_forward_cancel](https://libssh2.org/libssh2_channel_forward_cancel.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)

- [`net\ssh\channel_forward_listen_ex`](../../docs/core_catalog/bindings/net.lm2#L30789)

  libssh2_channel_forward_listen_ex

  **Call shape [`libssh2_channel_forward_listen_ex`](../../docs/core_catalog/bindings/net.lm2#L30789):**

  ```lm2
  net\ssh\libssh2\channel_forward_listen_ex(input_session input_host input_port input_bound_port input_queue_maxsize)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [channel.c:696](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fchannel.c&lang=en#line-696)

  Source: [channel.c:690](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/channel.c#L690) · [libssh2.h:861](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L861)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libssh2.md#method-capi_646dc8de5f49b8cb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_channel_forward_listen_ex](https://libssh2.org/libssh2_channel_forward_listen_ex.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)

- [`net\ssh\channel_handle_extended_data`](../../docs/core_catalog/bindings/help/systems_libssh2.md#method-capi_a327227147429239)

  libssh2_channel_handle_extended_data (DEPRECATED, DO NOT USE!)

  **Call form `libssh2_channel_handle_extended_data`:** the extracted source declaration is unresolved; result: C type needs a resolved declaration

  **C implementation:** [channel.c:2051](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fchannel.c&lang=en#line-2051)

  Source: [channel.c:2042](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/channel.c#L2042) · [libssh2.h:1005](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1005)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libssh2.md#method-capi_a327227147429239).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_channel_handle_extended_data](https://libssh2.org/libssh2_channel_handle_extended_data.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)

- [`net\ssh\channel_handle_extended_data2`](../../docs/core_catalog/bindings/net.lm2#L30274)

  libssh2_channel_handle_extended_data2

  **Call shape [`libssh2_channel_handle_extended_data2`](../../docs/core_catalog/bindings/net.lm2#L30274):**

  ```lm2
  net\ssh\libssh2\channel_handle_extended_data2(input_channel input_ignore_mode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [channel.c:2028](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fchannel.c&lang=en#line-2028)

  Source: [channel.c:2023](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/channel.c#L2023) · [libssh2.h:1008](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1008)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libssh2.md#method-capi_efdfa59577d4b8a1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_channel_handle_extended_data2](https://libssh2.org/libssh2_channel_handle_extended_data2.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)

- [`net\ssh\channel_open_ex`](../../docs/core_catalog/bindings/net.lm2#L30938)

  Returned by any function that would block during a read/write operation

  **Call shape [`libssh2_channel_open_ex`](../../docs/core_catalog/bindings/net.lm2#L30938):**

  ```lm2
  net\ssh\libssh2\channel_open_ex(input_session input_channel_type input_channel_type_len input_window_size input_packet_size input_message input_message_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [channel.c:358](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fchannel.c&lang=en#line-358)

  Source: [channel.c:352](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/channel.c#L352) · [libssh2.h:835](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L835)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libssh2.md#method-capi_8795cf0e3701a886).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_channel_open_ex](https://libssh2.org/libssh2_channel_open_ex.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)

- [`net\ssh\channel_process_startup`](../../docs/core_catalog/bindings/net.lm2#L30193)

  libssh2_channel_process_startup

  **Call shape [`libssh2_channel_process_startup`](../../docs/core_catalog/bindings/net.lm2#L30193):**

  ```lm2
  net\ssh\libssh2\channel_process_startup(input_channel input_request input_request_len input_message input_message_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [channel.c:1634](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fchannel.c&lang=en#line-1634)

  Source: [channel.c:1628](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/channel.c#L1628) · [libssh2.h:922](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L922)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libssh2.md#method-capi_ae41489e08b6da18).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_channel_process_startup](https://libssh2.org/libssh2_channel_process_startup.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)

- [`net\ssh\channel_read_ex`](../../docs/core_catalog/bindings/net.lm2#L30357)

  libssh2_channel_read_ex

  **Call shape [`libssh2_channel_read_ex`](../../docs/core_catalog/bindings/net.lm2#L30357):**

  ```lm2
  net\ssh\libssh2\channel_read_ex(input_channel input_stream_id input_buf input_buflen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [channel.c:2242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fchannel.c&lang=en#line-2242)

  Source: [channel.c:2227](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/channel.c#L2227) · [libssh2.h:938](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L938)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libssh2.md#method-capi_201906a64d697ce9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_channel_read_ex](https://libssh2.org/libssh2_channel_read_ex.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)

- [`net\ssh\channel_receive_window_adjust`](../../docs/core_catalog/bindings/help/systems_libssh2.md#method-capi_6aca0076577e2710)

  libssh2_channel_receive_window_adjust (DEPRECATED, DO NOT USE!)

  **Call form `libssh2_channel_receive_window_adjust`:** the extracted source declaration is unresolved; result: C type needs a resolved declaration

  **C implementation:** [channel.c:1946](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fchannel.c&lang=en#line-1946)

  Source: [channel.c:1934](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/channel.c#L1934) · [libssh2.h:961](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L961)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libssh2.md#method-capi_6aca0076577e2710).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_channel_receive_window_adjust](https://libssh2.org/libssh2_channel_receive_window_adjust.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)

- [`net\ssh\channel_receive_window_adjust2`](../../docs/core_catalog/bindings/net.lm2#L30424)

  libssh2_channel_receive_window_adjust2

  **Call shape [`libssh2_channel_receive_window_adjust2`](../../docs/core_catalog/bindings/net.lm2#L30424):**

  ```lm2
  net\ssh\libssh2\channel_receive_window_adjust2(input_channel input_adjustment input_force input_storewindow)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [channel.c:1979](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fchannel.c&lang=en#line-1979)

  Source: [channel.c:1967](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/channel.c#L1967) · [libssh2.h:966](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L966)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libssh2.md#method-capi_557b5bc57d5cd720).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_channel_receive_window_adjust2](https://libssh2.org/libssh2_channel_receive_window_adjust2.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)

- [`net\ssh\channel_request_pty_ex`](../../docs/core_catalog/bindings/net.lm2#L30238)

  libssh2_channel_request_pty_ex Duh... Request a PTY

  **Call shape [`libssh2_channel_request_pty_ex`](../../docs/core_catalog/bindings/net.lm2#L30238):**

  ```lm2
  net\ssh\libssh2\channel_request_pty_ex(input_channel input_term input_term_len input_modes input_modes_len input_width input_height input_width_px input_height_px)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [channel.c:1272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fchannel.c&lang=en#line-1272)

  Source: [channel.c:1267](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/channel.c#L1267) · [libssh2.h:885](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L885)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libssh2.md#method-capi_d46838c0bd6285d1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_channel_request_pty_ex](https://libssh2.org/libssh2_channel_request_pty_ex.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)

- [`net\ssh\channel_send_eof`](../../docs/core_catalog/bindings/net.lm2#L31618)

  libssh2_channel_send_eof

  **Call shape [`libssh2_channel_send_eof`](../../docs/core_catalog/bindings/net.lm2#L31618):**

  ```lm2
  net\ssh\libssh2\channel_send_eof(input_channel)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [channel.c:2527](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fchannel.c&lang=en#line-2527)

  Source: [channel.c:2521](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/channel.c#L2521) · [libssh2.h:1042](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1042)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libssh2.md#method-capi_c7dea1e9c895aacf).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_channel_send_eof](https://libssh2.org/libssh2_channel_send_eof.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)

- [`net\ssh\channel_signal_ex`](../../docs/core_catalog/bindings/net.lm2#L30174)

  **Call shape [`libssh2_channel_signal_ex`](../../docs/core_catalog/bindings/net.lm2#L30174):**

  ```lm2
  net\ssh\libssh2\channel_signal_ex(input_channel input_signame input_signame_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [channel.c:3063](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fchannel.c&lang=en#line-3063)

  Source: [libssh2.h:916](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L916)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libssh2.md#method-capi_617e229cdc8a9574).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_channel_signal_ex](https://libssh2.org/libssh2_channel_signal_ex.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)

- [`net\ssh\channel_wait_eof`](../../docs/core_catalog/bindings/net.lm2#L31630)

  libssh2_channel_wait_eof

  **Call shape [`libssh2_channel_wait_eof`](../../docs/core_catalog/bindings/net.lm2#L31630):**

  ```lm2
  net\ssh\libssh2\channel_wait_eof(input_channel)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [channel.c:2635](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fchannel.c&lang=en#line-2635)

  Source: [channel.c:2629](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/channel.c#L2629) · [libssh2.h:1044](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1044)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libssh2.md#method-capi_f4f7fb14a0a26456).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_channel_wait_eof](https://libssh2.org/libssh2_channel_wait_eof.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)

- [`net\ssh\channel_window_read_ex`](../../docs/core_catalog/bindings/net.lm2#L30407)

  **Call shape [`libssh2_channel_window_read_ex`](../../docs/core_catalog/bindings/net.lm2#L30407):**

  ```lm2
  net\ssh\libssh2\channel_window_read_ex(input_channel input_read_avail input_window_size_initial)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [channel.c:2922](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fchannel.c&lang=en#line-2922)

  Source: [libssh2.h:952](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L952)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libssh2.md#method-capi_00a091b3db677d48).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_channel_window_read_ex](https://libssh2.org/libssh2_channel_window_read_ex.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)

- [`net\ssh\channel_window_write_ex`](../../docs/core_catalog/bindings/net.lm2#L30393)

  libssh2_channel_window_write_ex

  **Call shape [`libssh2_channel_window_write_ex`](../../docs/core_catalog/bindings/net.lm2#L30393):**

  ```lm2
  net\ssh\libssh2\channel_window_write_ex(input_channel input_window_size_initial)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [channel.c:2978](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fchannel.c&lang=en#line-2978)

  Source: [channel.c:2969](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/channel.c#L2969) · [libssh2.h:983](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L983)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libssh2.md#method-capi_98c75183f8d2440e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_channel_window_write_ex](https://libssh2.org/libssh2_channel_window_write_ex.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)

- [`net\ssh\channel_write_ex`](../../docs/core_catalog/bindings/net.lm2#L30322)

  libssh2_channel_write_ex

  **Call shape [`libssh2_channel_write_ex`](../../docs/core_catalog/bindings/net.lm2#L30322):**

  ```lm2
  net\ssh\libssh2\channel_write_ex(input_channel input_stream_id input_buf input_buflen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [channel.c:2476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fchannel.c&lang=en#line-2476)

  Source: [channel.c:2470](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/channel.c#L2470) · [libssh2.h:971](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L971)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libssh2.md#method-capi_33ed26c8697e55d6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_channel_write_ex](https://libssh2.org/libssh2_channel_write_ex.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)

- [`net\ssh\channel_x11_req_ex`](../../docs/core_catalog/bindings/net.lm2#L30305)

  libssh2_channel_x11_req_ex Request X11 forwarding

  **Call shape [`libssh2_channel_x11_req_ex`](../../docs/core_catalog/bindings/net.lm2#L30305):**

  ```lm2
  net\ssh\libssh2\channel_x11_req_ex(input_channel input_single_connection input_auth_proto input_auth_cookie input_screen_number)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [channel.c:1504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fchannel.c&lang=en#line-1504)

  Source: [channel.c:1499](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/channel.c#L1499) · [libssh2.h:908](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L908)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libssh2.md#method-capi_313bc317232d20b7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_channel_x11_req_ex](https://libssh2.org/libssh2_channel_x11_req_ex.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)

- [`net\ssh\poll_channel_read`](../../docs/core_catalog/bindings/net.lm2#L30262)

  libssh2_poll_channel_read

  **Call shape [`libssh2_poll_channel_read`](../../docs/core_catalog/bindings/net.lm2#L30262):**

  ```lm2
  net\ssh\libssh2\poll_channel_read(input_channel input_extended)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [session.c:1532](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsession.c&lang=en#line-1532)

  Source: [session.c:1525](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/session.c#L1525) · [libssh2.h:948](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L948)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libssh2.md#method-capi_ced40319b1b973c0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_poll_channel_read](https://libssh2.org/libssh2_poll_channel_read.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)

### State and parameter queries

Queries return properties of an existing object, sizes and results of earlier work.

| Arguments | Purpose and use |
| --- | --- |
| `channel`, `sftp` | channel is the remote-process channel; sftp is the subsystem whose channel get_channel returns. |
| `exitsignal`, `exitsignal_len`, `errmsg`, `errmsg_len`, `langtag`, `langtag_len` | Outputs receive the exit signal, error description, and language with separate byte lengths. |
| `width`, `height`, `width_px`, `height_px` | Request_pty_size changes terminal dimensions: columns/rows and optional pixel dimensions. |

- [`net\ssh\channel_get_exit_signal`](../../docs/core_catalog/bindings/net.lm2#L30380)

  libssh2_channel_get_exit_signal

  **Upstream usage excerpt:**

  ```c
  while((rc = libssh2_channel_close(channel)) == LIBSSH2_ERROR_EAGAIN)
      waitsocket(sock, session);

  if(rc == 0) {
      exitcode = libssh2_channel_get_exit_status(channel);
      libssh2_channel_get_exit_signal(channel, &exitsignal,
                                      NULL, NULL, NULL, NULL, NULL);
  }

  if(exitsignal)
      fprintf(stderr, "\nGot signal: %s\n", exitsignal);
  else
      fprintf(stderr, "\nEXIT: %d bytecount: %ld\n",
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: BSD-3-Clause. Execution: NOT_RUN. Source prerequisites: Свой SSH-сервер, доступная учётная запись, пароль или поддерживаемый приватный ключ; команды/пути задаются исходником и argv.

  **Call shape [`libssh2_channel_get_exit_signal`](../../docs/core_catalog/bindings/net.lm2#L30380):**

  ```lm2
  net\ssh\libssh2\channel_get_exit_signal(input_channel input_exitsignal input_exitsignal_len input_errmsg input_errmsg_len input_langtag input_langtag_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [channel.c:1808](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fchannel.c&lang=en#line-1808)

  Source: [channel.c:1797](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/channel.c#L1797) · [libssh2.h:1035](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1035)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libssh2.md#method-capi_c869d83719fe01ea).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_channel_get_exit_signal](https://libssh2.org/libssh2_channel_get_exit_signal.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)

- [`net\ssh\channel_get_exit_status`](../../docs/core_catalog/bindings/net.lm2#L31606)

  libssh2_channel_get_exit_status

  **Upstream usage excerpt:**

  ```c
  exitcode = 127;
  while((rc = libssh2_channel_close(channel)) == LIBSSH2_ERROR_EAGAIN)
      waitsocket(sock, session);

  if(rc == 0) {
      exitcode = libssh2_channel_get_exit_status(channel);
      libssh2_channel_get_exit_signal(channel, &exitsignal,
                                      NULL, NULL, NULL, NULL, NULL);
  }

  if(exitsignal)
      fprintf(stderr, "\nGot signal: %s\n", exitsignal);
  else
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: BSD-3-Clause. Execution: NOT_RUN. Source prerequisites: Свой SSH-сервер, доступная учётная запись, пароль или поддерживаемый приватный ключ; команды/пути задаются исходником и argv.

  **Call shape [`libssh2_channel_get_exit_status`](../../docs/core_catalog/bindings/net.lm2#L31606):**

  ```lm2
  net\ssh\libssh2\channel_get_exit_status(input_channel)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [channel.c:1789](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fchannel.c&lang=en#line-1789)

  Source: [channel.c:1780](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/channel.c#L1780) · [libssh2.h:1034](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1034)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libssh2.md#method-capi_8c6a767239004f0c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_channel_get_exit_status](https://libssh2.org/libssh2_channel_get_exit_status.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)

- [`net\ssh\channel_request_pty_size_ex`](../../docs/core_catalog/bindings/net.lm2#L30340)

  **Call shape [`libssh2_channel_request_pty_size_ex`](../../docs/core_catalog/bindings/net.lm2#L30340):**

  ```lm2
  net\ssh\libssh2\channel_request_pty_size_ex(input_channel input_width input_height input_width_px input_height_px)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [channel.c:1348](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fchannel.c&lang=en#line-1348)

  Source: [libssh2.h:901](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L901)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libssh2.md#method-capi_b28aafd557264b20).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_channel_request_pty_size_ex](https://libssh2.org/libssh2_channel_request_pty_size_ex.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)

- [`net\ssh\sftp_get_channel`](../../docs/core_catalog/bindings/net.lm2#L31805)

  libssh2_sftp_get_channel Return the channel of sftp, then caller can control the channel's behavior.

  **Call shape [`libssh2_sftp_get_channel`](../../docs/core_catalog/bindings/net.lm2#L31805):**

  ```lm2
  net\ssh\libssh2\sftp_get_channel(input_sftp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sftp.c:3968](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsftp.c&lang=en#line-3968)

  Source: [sftp.c:3964](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/sftp.c#L3964) · [libssh2_sftp.h:226](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2_sftp.h#L226)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libssh2.md#method-capi_1f9eb3e647267e4f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH File Transfer Protocol](https://en.wikipedia.org/wiki/SSH_File_Transfer_Protocol) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_sftp_get_channel](https://libssh2.org/libssh2_sftp_get_channel.html) · [Repository: libssh2: libssh2_sftp_get_channel](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2_sftp.h#L226)

### Settings and callbacks

Settings control subsequent work; a callback connects an event to an application handler.

| Arguments | Purpose and use |
| --- | --- |
| `channel`, `blocking` | Channel and blocking-mode flag; the mode is associated with the session containing the channel. |
| `varname`, `varname_len`, `value`, `value_len` | Remote-process environment variable name and value, each with its byte length. |

- [`net\ssh\channel_set_blocking`](../../docs/core_catalog/bindings/net.lm2#L30250)

  libssh2_channel_set_blocking

  **Call shape [`libssh2_channel_set_blocking`](../../docs/core_catalog/bindings/net.lm2#L30250):**

  ```lm2
  net\ssh\libssh2\channel_set_blocking(input_channel input_blocking)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [channel.c:1657](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fchannel.c&lang=en#line-1657)

  Source: [channel.c:1650](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/channel.c#L1650) · [libssh2.h:992](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L992)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libssh2.md#method-capi_076f159eff9774af).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_channel_set_blocking](https://libssh2.org/libssh2_channel_set_blocking.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)

- [`net\ssh\channel_setenv_ex`](../../docs/core_catalog/bindings/net.lm2#L30211)

  libssh2_channel_setenv_ex

  **Call shape [`libssh2_channel_setenv_ex`](../../docs/core_catalog/bindings/net.lm2#L30211):**

  ```lm2
  net\ssh\libssh2\channel_setenv_ex(input_channel input_varname input_varname_len input_value input_value_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [channel.c:992](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fchannel.c&lang=en#line-992)

  Source: [channel.c:986](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/channel.c#L986) · [libssh2.h:872](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L872)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libssh2.md#method-capi_a893b43d8abf410e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_channel_setenv_ex](https://libssh2.org/libssh2_channel_setenv_ex.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)

<a id="purpose-files"></a>
## File transfer

SFTP and SCP provide file transfers with their own handles and transfer state.

### Operations on working state

The following methods operate on the selected family’s state and data.

| Arguments | Purpose and use |
| --- | --- |
| `session`, `sftp`, `handle` | SCP session, SFTP subsystem, or open file/directory handle selects the operation object. |
| `path`, `path_len`, `filename`, `filename_len`, `source_filename`, `srouce_filename_len`, `dest_filename`, `dest_filename_len` | Paths select a file, directory, or rename source/destination; paired lengths are bytes. srouce_filename_len retains the native API spelling. |
| `flags`, `mode`, `open_type`, `size`, `mtime`, `atime` | flags selects open/rename behavior, mode permissions, and open_type file versus directory. SCP takes byte size and modification/access times in Unix seconds. |
| `sb`, `attrs`, `setstat`, `stat_type`, `st` | SCP recv fills sb. Stat/fstat reads or writes attrs according to stat_type/setstat; open_ex_r and readdir return attrs. Statvfs writes filesystem information to st. |
| `buffer`, `buffer_maxlen`, `count`, `longentry`, `longentry_maxlen`, `offset` | Read/readdir fills buffer with buffer_maxlen capacity; write reads count bytes. Readdir can return a long listing entry in longentry. Seek sets absolute byte offset offset. |
| `target`, `target_len`, `link_type` | link_type selects link creation, reading, or path resolution; target is an input path when creating or an output buffer of target_len capacity when reading. |

- [`net\ssh\scp_recv`](../../docs/core_catalog/bindings/help/systems_libssh2.md#method-capi_f28f18025ebd8d5b)

  libssh2_scp_recv

  **Call form `libssh2_scp_recv`:** the extracted source declaration is unresolved; result: C type needs a resolved declaration

  **C implementation:** [scp.c:807](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fscp.c&lang=en#line-807)

  Source: [scp.c:796](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/scp.c#L796) · [libssh2.h:1051](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1051)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libssh2.md#method-capi_f28f18025ebd8d5b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Secure copy protocol](https://en.wikipedia.org/wiki/Secure_copy_protocol) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_scp_recv](https://libssh2.org/libssh2_scp_recv.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)

- [`net\ssh\scp_recv2`](../../docs/core_catalog/bindings/net.lm2#L30825)

  Use libssh2_scp_recv2() for large (> 2GB) file support on windows

  **Call shape [`libssh2_scp_recv2`](../../docs/core_catalog/bindings/net.lm2#L30825):**

  ```lm2
  net\ssh\libssh2\scp_recv2(input_session input_path input_sb)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [scp.c:842](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fscp.c&lang=en#line-842)

  Source: [scp.c:834](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/scp.c#L834) · [libssh2.h:1055](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1055)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libssh2.md#method-capi_10b582d6f0c5d488).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Secure copy protocol](https://en.wikipedia.org/wiki/Secure_copy_protocol) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_scp_recv2](https://libssh2.org/libssh2_scp_recv2.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)

- [`net\ssh\scp_send64`](../../docs/core_catalog/bindings/net.lm2#L30770)

  libssh2_scp_send64

  **Call shape [`libssh2_scp_send64`](../../docs/core_catalog/bindings/net.lm2#L30770):**

  ```lm2
  net\ssh\libssh2\scp_send64(input_session input_path input_mode input_size input_mtime input_atime)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [scp.c:1178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fscp.c&lang=en#line-1178)

  Source: [scp.c:1172](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/scp.c#L1172) · [libssh2.h:1064](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1064)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libssh2.md#method-capi_f7c5ff43bfaa6a6e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Secure copy protocol](https://en.wikipedia.org/wiki/Secure_copy_protocol) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_scp_send64](https://libssh2.org/libssh2_scp_send64.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)

- [`net\ssh\scp_send_ex`](../../docs/core_catalog/bindings/net.lm2#L30810)

  libssh2_scp_send_ex

  **Call shape [`libssh2_scp_send_ex`](../../docs/core_catalog/bindings/net.lm2#L30810):**

  ```lm2
  net\ssh\libssh2\scp_send_ex(input_session input_path input_mode input_size input_mtime input_atime)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [scp.c:1162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fscp.c&lang=en#line-1162)

  Source: [scp.c:1156](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/scp.c#L1156) · [libssh2.h:1059](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1059)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libssh2.md#method-capi_bdd56adb547cf008).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Secure copy protocol](https://en.wikipedia.org/wiki/Secure_copy_protocol) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_scp_send_ex](https://libssh2.org/libssh2_scp_send_ex.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)

- [`net\ssh\session_block_directions`](../../docs/core_catalog/bindings/net.lm2#L31693)

  libssh2_session_block_directions

  **Upstream usage excerpt:**

  ```c
  #if defined(__GNUC__)
  #pragma GCC diagnostic pop
  #endif

      /* now make sure we wait in the correct direction */
      dir = libssh2_session_block_directions(session);

      if(dir & LIBSSH2_SESSION_BLOCK_INBOUND)
          readfd = &fd;

      if(dir & LIBSSH2_SESSION_BLOCK_OUTBOUND)
          writefd = &fd;

  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: BSD-3-Clause. Execution: NOT_RUN. Source prerequisites: Свой SSH-сервер, доступная учётная запись, пароль или поддерживаемый приватный ключ; команды/пути задаются исходником и argv.

  **Call shape [`libssh2_session_block_directions`](../../docs/core_catalog/bindings/net.lm2#L31693):**

  ```lm2
  net\ssh\libssh2\session_block_directions(input_session)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [session.c:1938](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsession.c&lang=en#line-1938)

  Source: [session.c:1930](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/session.c#L1930) · [libssh2.h:702](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L702)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libssh2.md#method-capi_155648a6f97585a5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_session_block_directions](https://libssh2.org/libssh2_session_block_directions.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)

- [`net\ssh\sftp_fstat_ex`](../../docs/core_catalog/bindings/net.lm2#L31289)

  libssh2_sftp_fstat_ex Get or Set stat on a file

  **Call shape [`libssh2_sftp_fstat_ex`](../../docs/core_catalog/bindings/net.lm2#L31289):**

  ```lm2
  net\ssh\libssh2\sftp_fstat_ex(input_handle input_attrs input_setstat)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sftp.c:2527](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsftp.c&lang=en#line-2527)

  Source: [sftp.c:2523](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/sftp.c#L2523) · [libssh2_sftp.h:283](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2_sftp.h#L283)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libssh2.md#method-capi_bcd4fd3e5b3d0d83).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH File Transfer Protocol](https://en.wikipedia.org/wiki/SSH_File_Transfer_Protocol) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_sftp_fstat_ex](https://libssh2.org/libssh2_sftp_fstat_ex.html) · [Repository: libssh2: libssh2_sftp_fstat_ex](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2_sftp.h#L283)

- [`net\ssh\sftp_fstatvfs`](../../docs/core_catalog/bindings/net.lm2#L31303)

  libssh2_sftp_fstatvfs Get filesystem space and inode utilization (requires fstatvfs@openssh.com support on the server)

  **Call shape [`libssh2_sftp_fstatvfs`](../../docs/core_catalog/bindings/net.lm2#L31303):**

  ```lm2
  net\ssh\libssh2\sftp_fstatvfs(input_handle input_st)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sftp.c:3277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsftp.c&lang=en#line-3277)

  Source: [sftp.c:3272](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/sftp.c#L3272) · [libssh2_sftp.h:321](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2_sftp.h#L321)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libssh2.md#method-capi_4271df1d8bf7937a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH File Transfer Protocol](https://en.wikipedia.org/wiki/SSH_File_Transfer_Protocol) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_sftp_fstatvfs](https://libssh2.org/libssh2_sftp_fstatvfs.html) · [Repository: libssh2: libssh2_sftp_fstatvfs](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2_sftp.h#L321)

- [`net\ssh\sftp_fsync`](../../docs/core_catalog/bindings/net.lm2#L31832)

  libssh2_sftp_fsync Commit data on the handle to disk.

  **Call shape [`libssh2_sftp_fsync`](../../docs/core_catalog/bindings/net.lm2#L31832):**

  ```lm2
  net\ssh\libssh2\sftp_fsync(input_handle)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sftp.c:2403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsftp.c&lang=en#line-2403)

  Source: [sftp.c:2399](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/sftp.c#L2399) · [libssh2_sftp.h:269](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2_sftp.h#L269)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libssh2.md#method-capi_e5b955b2b6204c5a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH File Transfer Protocol](https://en.wikipedia.org/wiki/SSH_File_Transfer_Protocol) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_sftp_fsync](https://libssh2.org/libssh2_sftp_fsync.html) · [Repository: libssh2: libssh2_sftp_fsync](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2_sftp.h#L269)

- [`net\ssh\sftp_last_error`](../../docs/core_catalog/bindings/net.lm2#L31815)

  libssh2_sftp_last_error Returns the last error code reported by SFTP

  **Upstream usage excerpt:**

  ```c
  /* Request a file via SFTP */
  sftp_handle = libssh2_sftp_open(sftp_session, sftppath,
                                  LIBSSH2_FXF_READ, 0);
  if(!sftp_handle) {
      fprintf(stderr, "Unable to open file with SFTP: %ld\n",
              libssh2_sftp_last_error(sftp_session));
      goto shutdown;
  }

  fprintf(stderr, "libssh2_sftp_open() is done, now receive data.\n");
  do {
      char mem[1024];
      ssize_t nread;
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: BSD-3-Clause. Execution: NOT_RUN. Source prerequisites: Свой SSH-сервер, доступная учётная запись, пароль или поддерживаемый приватный ключ; команды/пути задаются исходником и argv.

  **Call shape [`libssh2_sftp_last_error`](../../docs/core_catalog/bindings/net.lm2#L31815):**

  ```lm2
  net\ssh\libssh2\sftp_last_error(input_sftp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sftp.c:3956](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsftp.c&lang=en#line-3956)

  Source: [sftp.c:3952](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/sftp.c#L3952) · [libssh2_sftp.h:225](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2_sftp.h#L225)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libssh2.md#method-capi_2179e8f3ca5e952b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH File Transfer Protocol](https://en.wikipedia.org/wiki/SSH_File_Transfer_Protocol) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_sftp_last_error](https://libssh2.org/libssh2_sftp_last_error.html) · [Repository: libssh2: libssh2_sftp_last_error](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2_sftp.h#L225)

- [`net\ssh\sftp_mkdir_ex`](../../docs/core_catalog/bindings/net.lm2#L31476)

  libssh2_sftp_mkdir_ex Create an SFTP directory

  **Call shape [`libssh2_sftp_mkdir_ex`](../../docs/core_catalog/bindings/net.lm2#L31476):**

  ```lm2
  net\ssh\libssh2\sftp_mkdir_ex(input_sftp input_path input_path_len input_mode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sftp.c:3532](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsftp.c&lang=en#line-3532)

  Source: [sftp.c:3528](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/sftp.c#L3528) · [libssh2_sftp.h:329](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2_sftp.h#L329)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libssh2.md#method-capi_4b193c5b48d3f857).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH File Transfer Protocol](https://en.wikipedia.org/wiki/SSH_File_Transfer_Protocol) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_sftp_mkdir_ex](https://libssh2.org/libssh2_sftp_mkdir_ex.html) · [Repository: libssh2: libssh2_sftp_mkdir_ex](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2_sftp.h#L329)

- [`net\ssh\sftp_open_ex`](../../docs/core_catalog/bindings/net.lm2#L31518)

  File / Directory Ops

  **Call shape [`libssh2_sftp_open_ex`](../../docs/core_catalog/bindings/net.lm2#L31518):**

  ```lm2
  net\ssh\libssh2\sftp_open_ex(input_sftp input_filename input_filename_len input_flags input_mode input_open_type)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sftp.c:1364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsftp.c&lang=en#line-1364)

  Source: [sftp.c:1361](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/sftp.c#L1361) · [libssh2_sftp.h:228](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2_sftp.h#L228)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libssh2.md#method-capi_447cc4fe1e29752f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH File Transfer Protocol](https://en.wikipedia.org/wiki/SSH_File_Transfer_Protocol) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_sftp_open_ex](https://libssh2.org/libssh2_sftp_open_ex.html) · [Repository: libssh2: libssh2_sftp_open_ex](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2_sftp.h#L230)

- [`net\ssh\sftp_open_ex_r`](../../docs/core_catalog/bindings/net.lm2#L31390)

  libssh2_sftp_open_ex_r

  **Call shape [`libssh2_sftp_open_ex_r`](../../docs/core_catalog/bindings/net.lm2#L31390):**

  ```lm2
  net\ssh\libssh2\sftp_open_ex_r(input_sftp input_filename input_filename_len input_flags input_mode input_open_type input_attrs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sftp.c:1382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsftp.c&lang=en#line-1382)

  Source: [sftp.c:1379](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/sftp.c#L1379) · [libssh2_sftp.h:244](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2_sftp.h#L244)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libssh2.md#method-capi_85130bc48d4a9b2e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH File Transfer Protocol](https://en.wikipedia.org/wiki/SSH_File_Transfer_Protocol) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_sftp_open_ex_r](https://libssh2.org/libssh2_sftp_open_ex_r.html) · [Repository: libssh2: libssh2_sftp_open_ex_r](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2_sftp.h#L244)

- [`net\ssh\sftp_posix_rename_ex`](../../docs/core_catalog/bindings/net.lm2#L31349)

  libssh2_sftp_posix_rename_ex Rename a file on the remote server using the posix-rename@openssh.com extension.

  **Call shape [`libssh2_sftp_posix_rename_ex`](../../docs/core_catalog/bindings/net.lm2#L31349):**

  ```lm2
  net\ssh\libssh2\sftp_posix_rename_ex(input_sftp input_source_filename input_srouce_filename_len input_dest_filename input_dest_filename_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sftp.c:3137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsftp.c&lang=en#line-3137)

  Source: [sftp.c:3132](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/sftp.c#L3132) · [libssh2_sftp.h:306](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2_sftp.h#L306)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libssh2.md#method-capi_825dc0350b0b3808).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH File Transfer Protocol](https://en.wikipedia.org/wiki/SSH_File_Transfer_Protocol) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_sftp_posix_rename_ex](https://libssh2.org/libssh2_sftp_posix_rename_ex.html) · [Repository: libssh2: libssh2_sftp_posix_rename_ex](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2_sftp.h#L306)

- [`net\ssh\sftp_read`](../../docs/core_catalog/bindings/net.lm2#L31318)

  libssh2_sftp_read Read from an SFTP file handle

  **Upstream usage excerpt:**

  ```c
      char mem[1024];
      ssize_t nread;

      /* loop until we fail */
      fprintf(stderr, "libssh2_sftp_read().\n");
      nread = libssh2_sftp_read(sftp_handle, mem, sizeof(mem));
      if(nread > 0) {
          write(1, mem, (size_t)nread);
      }
      else {
          break;
      }
  } while(1);
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: BSD-3-Clause. Execution: NOT_RUN. Source prerequisites: Свой SSH-сервер, доступная учётная запись, пароль или поддерживаемый приватный ключ; команды/пути задаются исходником и argv.

  **Call shape [`libssh2_sftp_read`](../../docs/core_catalog/bindings/net.lm2#L31318):**

  ```lm2
  net\ssh\libssh2\sftp_read(input_handle input_buffer input_buffer_maxlen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sftp.c:1797](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsftp.c&lang=en#line-1797)

  Source: [sftp.c:1793](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/sftp.c#L1793) · [libssh2_sftp.h:255](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2_sftp.h#L255)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libssh2.md#method-capi_93a9ba4deae5aca9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH File Transfer Protocol](https://en.wikipedia.org/wiki/SSH_File_Transfer_Protocol) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_sftp_read](https://libssh2.org/libssh2_sftp_read.html) · [Repository: libssh2: libssh2_sftp_read](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2_sftp.h#L255)

- [`net\ssh\sftp_readdir_ex`](../../docs/core_catalog/bindings/help/systems_libssh2.md#method-capi_57278a8942ada1d9)

  **Call form `libssh2_sftp_readdir_ex`:** source types are resolved; a native adapter body and its admission have not been generated for this retained contract

  **C implementation:** [sftp.c:2030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsftp.c&lang=en#line-2030)

  Source: [libssh2_sftp.h:258](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2_sftp.h#L258)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libssh2.md#method-capi_57278a8942ada1d9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH File Transfer Protocol](https://en.wikipedia.org/wiki/SSH_File_Transfer_Protocol) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_sftp_readdir_ex](https://libssh2.org/libssh2_sftp_readdir_ex.html) · [Repository: libssh2: libssh2_sftp_readdir_ex](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2_sftp.h#L258)

- [`net\ssh\sftp_rename_ex`](../../docs/core_catalog/bindings/net.lm2#L31440)

  Miscellaneous Ops

  **Call shape [`libssh2_sftp_rename_ex`](../../docs/core_catalog/bindings/net.lm2#L31440):**

  ```lm2
  net\ssh\libssh2\sftp_rename_ex(input_sftp input_source_filename input_srouce_filename_len input_dest_filename input_dest_filename_len input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sftp.c:3007](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsftp.c&lang=en#line-3007)

  Source: [sftp.c:3003](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/sftp.c#L3003) · [libssh2_sftp.h:291](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2_sftp.h#L291)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libssh2.md#method-capi_0a968e5e684d38e2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH File Transfer Protocol](https://en.wikipedia.org/wiki/SSH_File_Transfer_Protocol) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_sftp_rename_ex](https://libssh2.org/libssh2_sftp_rename_ex.html) · [Repository: libssh2: libssh2_sftp_rename_ex](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2_sftp.h#L292)

- [`net\ssh\sftp_rmdir_ex`](../../docs/core_catalog/bindings/net.lm2#L31419)

  libssh2_sftp_rmdir_ex Remove a directory

  **Call shape [`libssh2_sftp_rmdir_ex`](../../docs/core_catalog/bindings/net.lm2#L31419):**

  ```lm2
  net\ssh\libssh2\sftp_rmdir_ex(input_sftp input_path input_path_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sftp.c:3636](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsftp.c&lang=en#line-3636)

  Source: [sftp.c:3632](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/sftp.c#L3632) · [libssh2_sftp.h:335](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2_sftp.h#L335)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libssh2.md#method-capi_4ad12504d74337fe).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH File Transfer Protocol](https://en.wikipedia.org/wiki/SSH_File_Transfer_Protocol) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_sftp_rmdir_ex](https://libssh2.org/libssh2_sftp_rmdir_ex.html) · [Repository: libssh2: libssh2_sftp_rmdir_ex](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2_sftp.h#L335)

- [`net\ssh\sftp_seek`](../../docs/core_catalog/bindings/net.lm2#L31330)

  libssh2_sftp_seek Set the read/write pointer to an arbitrary position within the file

  **Call shape [`libssh2_sftp_seek`](../../docs/core_catalog/bindings/net.lm2#L31330):**

  ```lm2
  net\ssh\libssh2\sftp_seek(input_handle input_offset)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sftp.c:2569](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsftp.c&lang=en#line-2569)

  Source: [sftp.c:2565](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/sftp.c#L2565) · [libssh2_sftp.h:275](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2_sftp.h#L275)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libssh2.md#method-capi_b6a32bd3b0c4746a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH File Transfer Protocol](https://en.wikipedia.org/wiki/SSH_File_Transfer_Protocol) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_sftp_seek](https://libssh2.org/libssh2_sftp_seek.html) · [Repository: libssh2: libssh2_sftp_seek](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2_sftp.h#L275)

- [`net\ssh\sftp_seek64`](../../docs/core_catalog/bindings/net.lm2#L31274)

  libssh2_sftp_seek64 Set the read/write pointer to an arbitrary position within the file

  **Call shape [`libssh2_sftp_seek64`](../../docs/core_catalog/bindings/net.lm2#L31274):**

  ```lm2
  net\ssh\libssh2\sftp_seek64(input_handle input_offset)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sftp.c:2543](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsftp.c&lang=en#line-2543)

  Source: [sftp.c:2539](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/sftp.c#L2539) · [libssh2_sftp.h:276](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2_sftp.h#L276)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libssh2.md#method-capi_5d90aa1cc207e87c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH File Transfer Protocol](https://en.wikipedia.org/wiki/SSH_File_Transfer_Protocol) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_sftp_seek64](https://libssh2.org/libssh2_sftp_seek64.html) · [Repository: libssh2: libssh2_sftp_seek64](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2_sftp.h#L276)

- [`net\ssh\sftp_stat_ex`](../../docs/core_catalog/bindings/net.lm2#L31459)

  libssh2_sftp_stat_ex Stat a file or symbolic link

  **Call shape [`libssh2_sftp_stat_ex`](../../docs/core_catalog/bindings/net.lm2#L31459):**

  ```lm2
  net\ssh\libssh2\sftp_stat_ex(input_sftp input_path input_path_len input_stat_type input_attrs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sftp.c:3777](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsftp.c&lang=en#line-3777)

  Source: [sftp.c:3773](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/sftp.c#L3773) · [libssh2_sftp.h:341](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2_sftp.h#L341)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libssh2.md#method-capi_5ba3b6e6b339c446).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH File Transfer Protocol](https://en.wikipedia.org/wiki/SSH_File_Transfer_Protocol) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_sftp_stat_ex](https://libssh2.org/libssh2_sftp_stat_ex.html) · [Repository: libssh2: libssh2_sftp_stat_ex](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2_sftp.h#L341)

- [`net\ssh\sftp_statvfs`](../../docs/core_catalog/bindings/net.lm2#L31367)

  libssh2_sftp_statvfs_ex Get filesystem space and inode utilization (requires statvfs@openssh.com support on the server)

  **Call shape [`libssh2_sftp_statvfs`](../../docs/core_catalog/bindings/net.lm2#L31367):**

  ```lm2
  net\ssh\libssh2\sftp_statvfs(input_sftp input_path input_path_len input_st)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sftp.c:3412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsftp.c&lang=en#line-3412)

  Source: [sftp.c:3407](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/sftp.c#L3407) · [libssh2_sftp.h:324](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2_sftp.h#L324)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libssh2.md#method-capi_84afa6da9808c7ce).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH File Transfer Protocol](https://en.wikipedia.org/wiki/SSH_File_Transfer_Protocol) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_sftp_statvfs](https://libssh2.org/libssh2_sftp_statvfs.html) · [Repository: libssh2: libssh2_sftp_statvfs](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2_sftp.h#L324)

- [`net\ssh\sftp_symlink_ex`](../../docs/core_catalog/bindings/net.lm2#L31497)

  libssh2_sftp_symlink_ex Read or set a symlink

  **Call shape [`libssh2_sftp_symlink_ex`](../../docs/core_catalog/bindings/net.lm2#L31497):**

  ```lm2
  net\ssh\libssh2\sftp_symlink_ex(input_sftp input_path input_path_len input_target input_target_len input_link_type)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sftp.c:3939](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsftp.c&lang=en#line-3939)

  Source: [sftp.c:3935](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/sftp.c#L3935) · [libssh2_sftp.h:356](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2_sftp.h#L356)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libssh2.md#method-capi_a3007cba8463940d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH File Transfer Protocol](https://en.wikipedia.org/wiki/SSH_File_Transfer_Protocol) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_sftp_symlink_ex](https://libssh2.org/libssh2_sftp_symlink_ex.html) · [Repository: libssh2: libssh2_sftp_symlink_ex](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2_sftp.h#L356)

- [`net\ssh\sftp_tell`](../../docs/core_catalog/bindings/net.lm2#L31852)

  libssh2_sftp_tell Return the current read/write pointer's offset

  **Call shape [`libssh2_sftp_tell`](../../docs/core_catalog/bindings/net.lm2#L31852):**

  ```lm2
  net\ssh\libssh2\sftp_tell(input_handle)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sftp.c:2578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsftp.c&lang=en#line-2578)

  Source: [sftp.c:2574](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/sftp.c#L2574) · [libssh2_sftp.h:280](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2_sftp.h#L280)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libssh2.md#method-capi_94d3e65703ee3026).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH File Transfer Protocol](https://en.wikipedia.org/wiki/SSH_File_Transfer_Protocol) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_sftp_tell](https://libssh2.org/libssh2_sftp_tell.html) · [Repository: libssh2: libssh2_sftp_tell](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2_sftp.h#L280)

- [`net\ssh\sftp_tell64`](../../docs/core_catalog/bindings/net.lm2#L31842)

  libssh2_sftp_tell64 Return the current read/write pointer's offset

  **Call shape [`libssh2_sftp_tell64`](../../docs/core_catalog/bindings/net.lm2#L31842):**

  ```lm2
  net\ssh\libssh2\sftp_tell64(input_handle)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sftp.c:2593](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsftp.c&lang=en#line-2593)

  Source: [sftp.c:2589](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/sftp.c#L2589) · [libssh2_sftp.h:281](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2_sftp.h#L281)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libssh2.md#method-capi_b507f35658462b24).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH File Transfer Protocol](https://en.wikipedia.org/wiki/SSH_File_Transfer_Protocol) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_sftp_tell64](https://libssh2.org/libssh2_sftp_tell64.html) · [Repository: libssh2: libssh2_sftp_tell64](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2_sftp.h#L281)

- [`net\ssh\sftp_unlink_ex`](../../docs/core_catalog/bindings/net.lm2#L31405)

  libssh2_sftp_unlink_ex Delete a file from the remote server

  **Call shape [`libssh2_sftp_unlink_ex`](../../docs/core_catalog/bindings/net.lm2#L31405):**

  ```lm2
  net\ssh\libssh2\sftp_unlink_ex(input_sftp input_filename input_filename_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sftp.c:2868](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsftp.c&lang=en#line-2868)

  Source: [sftp.c:2864](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/sftp.c#L2864) · [libssh2_sftp.h:315](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2_sftp.h#L315)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libssh2.md#method-capi_c5b364146b72541b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH File Transfer Protocol](https://en.wikipedia.org/wiki/SSH_File_Transfer_Protocol) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_sftp_unlink_ex](https://libssh2.org/libssh2_sftp_unlink_ex.html) · [Repository: libssh2: libssh2_sftp_unlink_ex](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2_sftp.h#L315)

- [`net\ssh\sftp_write`](../../docs/core_catalog/bindings/net.lm2#L31262)

  libssh2_sftp_write Write data to a file handle

  **Call shape [`libssh2_sftp_write`](../../docs/core_catalog/bindings/net.lm2#L31262):**

  ```lm2
  net\ssh\libssh2\sftp_write(input_handle input_buffer input_count)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sftp.c:2298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsftp.c&lang=en#line-2298)

  Source: [sftp.c:2294](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/sftp.c#L2294) · [libssh2_sftp.h:267](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2_sftp.h#L267)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libssh2.md#method-capi_f73e2d46aa018fb8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH File Transfer Protocol](https://en.wikipedia.org/wiki/SSH_File_Transfer_Protocol) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_sftp_write](https://libssh2.org/libssh2_sftp_write.html) · [Repository: libssh2: libssh2_sftp_write](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2_sftp.h#L267)

### Completion and release

Completion operations close an exchange or release resources owned by an object.

`handle` is the file/directory to close; `sftp` is the file-transfer subsystem to shut down.

- [`net\ssh\sftp_close_handle`](../../docs/core_catalog/bindings/net.lm2#L31826)

  libssh2_sftp_close_handle

  **Call shape [`libssh2_sftp_close_handle`](../../docs/core_catalog/bindings/net.lm2#L31826):**

  ```lm2
  net\ssh\libssh2\sftp_close_handle(input_handle)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sftp.c:2766](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsftp.c&lang=en#line-2766)

  Source: [sftp.c:2760](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/sftp.c#L2760) · [libssh2_sftp.h:271](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2_sftp.h#L271)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libssh2.md#method-capi_e16496f5ee64722b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH File Transfer Protocol](https://en.wikipedia.org/wiki/SSH_File_Transfer_Protocol) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_sftp_close_handle](https://libssh2.org/libssh2_sftp_close_handle.html) · [Repository: libssh2: libssh2_sftp_close_handle](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2_sftp.h#L271)

- [`net\ssh\sftp_shutdown`](../../docs/core_catalog/bindings/net.lm2#L31795)

  libssh2_sftp_shutdown Shutsdown the SFTP subsystem

  **Upstream usage excerpt:**

  ```c
              break;
          }
      } while(1);

      libssh2_sftp_close(sftp_handle);
      libssh2_sftp_shutdown(sftp_session);

  shutdown:

      if(session) {
          libssh2_session_disconnect(session, "Normal Shutdown");
          libssh2_session_free(session);
      }
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: BSD-3-Clause. Execution: NOT_RUN. Source prerequisites: Свой SSH-сервер, доступная учётная запись, пароль или поддерживаемый приватный ключ; команды/пути задаются исходником и argv.

  **Call shape [`libssh2_sftp_shutdown`](../../docs/core_catalog/bindings/net.lm2#L31795):**

  ```lm2
  net\ssh\libssh2\sftp_shutdown(input_sftp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sftp.c:1129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsftp.c&lang=en#line-1129)

  Source: [sftp.c:1125](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/sftp.c#L1125) · [libssh2_sftp.h:224](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2_sftp.h#L224)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libssh2.md#method-capi_366f8f706ec4ad61).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH File Transfer Protocol](https://en.wikipedia.org/wiki/SSH_File_Transfer_Protocol) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_sftp_shutdown](https://libssh2.org/libssh2_sftp_shutdown.html) · [Repository: libssh2: libssh2_sftp_shutdown](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2_sftp.h#L224)

### State preparation and reset

Creation and initialization prepare working state; reset returns it to the starting point of the selected protocol.

`session` is the established SSH session in which the SFTP subsystem is created.

- [`net\ssh\sftp_init`](../../docs/core_catalog/bindings/net.lm2#L31774)

  SFTP API

  **Upstream usage excerpt:**

  ```c
          goto shutdown;
      }
  }

  fprintf(stderr, "libssh2_sftp_init().\n");
  sftp_session = libssh2_sftp_init(session);

  if(!sftp_session) {
      fprintf(stderr, "Unable to init SFTP session\n");
      goto shutdown;
  }

  fprintf(stderr, "libssh2_sftp_open().\n");
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: BSD-3-Clause. Execution: NOT_RUN. Source prerequisites: Свой SSH-сервер, доступная учётная запись, пароль или поддерживаемый приватный ключ; команды/пути задаются исходником и argv.

  **Call shape [`libssh2_sftp_init`](../../docs/core_catalog/bindings/net.lm2#L31774):**

  ```lm2
  net\ssh\libssh2\sftp_init(input_session)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sftp.c:1034](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsftp.c&lang=en#line-1034)

  Source: [sftp.c:1031](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/sftp.c#L1031) · [libssh2_sftp.h:222](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2_sftp.h#L222)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libssh2.md#method-capi_dcb0478dd26d6763).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH File Transfer Protocol](https://en.wikipedia.org/wiki/SSH_File_Transfer_Protocol) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_sftp_init](https://libssh2.org/libssh2_sftp_init.html) · [Repository: libssh2: libssh2_sftp_init](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2_sftp.h#L223)

<a id="purpose-resources"></a>
## Configuration, resources and diagnostics

Settings determine operating mode; error codes and text describe session-operation outcomes.

| Arguments | Purpose and use |
| --- | --- |
| `session`, `banner`, `flags`, `req_version_num` | session selects the session; banner supplies its greeting. flags controls global initialization; req_version_num is the minimum version requested from version. |
| `src`, `src_len`, `dest`, `dest_len`, `ptr` | Base64_decode reads src_len bytes and returns allocated bytes through dest and their length through dest_len. Libssh2_free releases ptr for the corresponding session. |
| `fds`, `nfds`, `timeout` | Poll checks nfds descriptors in fds; timeout limits waiting in milliseconds. |
| `data`, `data_len`, `sig`, `sig_len`, `abstract` | Security-key signing reads data_len bytes from data, uses abstract state, and returns the signature and length through sig/sig_len. |
| `bitmask`, `context`, `callback` | bitmask selects trace categories; callback receives messages and user context. |

- [`net\ssh\banner_set`](../../docs/core_catalog/bindings/help/systems_libssh2.md#method-capi_cdf0133956abeb3e)

  libssh2_banner_set Set the local banner. DEPRECATED VERSION

  **Call form `libssh2_banner_set`:** the extracted source declaration is unresolved; result: C type needs a resolved declaration

  **C implementation:** [session.c:426](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsession.c&lang=en#line-426)

  Source: [session.c:422](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/session.c#L422) · [libssh2.h:666](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L666)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libssh2.md#method-capi_cdf0133956abeb3e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_banner_set](https://libssh2.org/libssh2_banner_set.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)

- [`net\ssh\base64_decode`](../../docs/core_catalog/bindings/net.lm2#L31212)

  DEPRECATED

  **Call shape [`libssh2_base64_decode`](../../docs/core_catalog/bindings/net.lm2#L31212):**

  ```lm2
  net\ssh\libssh2\base64_decode(input_session input_dest input_dest_len input_src input_src_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [misc.c:361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fmisc.c&lang=en#line-361)

  Source: [misc.c:356](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/misc.c#L356) · [libssh2.h:1070](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1070)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libssh2.md#method-capi_cf3ddf31bace3461).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Base64](https://en.wikipedia.org/wiki/Base64) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_base64_decode](https://libssh2.org/libssh2_base64_decode.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)

- [`net\ssh\crypto_engine`](../../docs/core_catalog/bindings/net.lm2#L31527)

  **Call shape [`libssh2_crypto_engine`](../../docs/core_catalog/bindings/net.lm2#L31527):**

  ```lm2
  net\ssh\libssh2\crypto_engine()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [version.c:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fversion.c&lang=en#line-51)

  Source: [libssh2.h:1088](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1088)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libssh2.md#method-capi_d2ae6c00b02086bd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_crypto_engine](https://libssh2.org/libssh2_crypto_engine.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)

- [`net\ssh\exit`](../../docs/core_catalog/bindings/net.lm2#L31535)

  libssh2_exit()

  **Upstream usage excerpt:**

  ```c
          LIBSSH2_SOCKET_CLOSE(sock);
      }

      fprintf(stderr, "all done\n");

      libssh2_exit();

  #ifdef _WIN32
      WSACleanup();
  #endif

      return 0;
  }
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: BSD-3-Clause. Execution: NOT_RUN. Source prerequisites: Свой SSH-сервер, доступная учётная запись, пароль или поддерживаемый приватный ключ; команды/пути задаются исходником и argv.

  **Call shape [`libssh2_exit`](../../docs/core_catalog/bindings/net.lm2#L31535):**

  ```lm2
  net\ssh\libssh2\exit()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [global.c:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fglobal.c&lang=en#line-60)

  Source: [libssh2.h:616](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L616) · [libssh2.h:621](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L621)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libssh2.md#method-capi_1b35217636878d6a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_exit](https://libssh2.org/libssh2_exit.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)

- [`net\ssh\free`](../../docs/core_catalog/bindings/net.lm2#L31136)

  libssh2_free()

  **Call shape [`libssh2_free`](../../docs/core_catalog/bindings/net.lm2#L31136):**

  ```lm2
  net\ssh\libssh2\free(input_session input_ptr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [misc.c:512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fmisc.c&lang=en#line-512)

  Source: [misc.c:509](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/misc.c#L509) · [libssh2.h:623](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L623)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libssh2.md#method-capi_09cc2e799c91c792).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_free](https://libssh2.org/libssh2_free.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)

- [`net\ssh\init`](../../docs/core_catalog/bindings/net.lm2#L30003)

  libssh2_init()

  **Upstream usage excerpt:**

  ```c
  }
  if(argc > 4) {
      sftppath = argv[4];
  }

  rc = libssh2_init(0);
  if(rc) {
      fprintf(stderr, "libssh2 initialization failed (%d)\n", rc);
      return 1;
  }

  /*
   * The application code is responsible for creating the socket
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: BSD-3-Clause. Execution: NOT_RUN. Source prerequisites: Свой SSH-сервер, доступная учётная запись, пароль или поддерживаемый приватный ключ; команды/пути задаются исходником и argv.

  **Call shape [`libssh2_init`](../../docs/core_catalog/bindings/net.lm2#L30003):**

  ```lm2
  net\ssh\libssh2\init(input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [global.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fglobal.c&lang=en#line-47)

  Source: [libssh2.h:600](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L600) · [libssh2.h:614](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libssh2.md#method-capi_d2e2a72555aba9ee).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_init](https://libssh2.org/libssh2_init.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)

- [`net\ssh\poll`](../../docs/core_catalog/bindings/net.lm2#L30628)

  libssh2_poll

  **Call shape [`libssh2_poll`](../../docs/core_catalog/bindings/net.lm2#L30628):**

  ```lm2
  net\ssh\libssh2\poll(input_fds input_nfds input_timeout)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [session.c:1596](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsession.c&lang=en#line-1596)

  Source: [session.c:1590](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/session.c#L1590) · [libssh2.h:820](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L820)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libssh2.md#method-capi_11a50de4e7a9fece).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_poll](https://libssh2.org/libssh2_poll.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)

- [`net\ssh\sign_sk`](../../docs/core_catalog/bindings/net.lm2#L31232)

  **Call shape [`libssh2_sign_sk`](../../docs/core_catalog/bindings/net.lm2#L31232):**

  ```lm2
  net\ssh\libssh2\sign_sk(input_session input_sig input_sig_len input_data input_data_len input_abstract)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [userauth.c:903](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fuserauth.c&lang=en#line-903)

  Source: [libssh2.h:442](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L442)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libssh2.md#method-capi_bab9f4e3f5f3c953).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_sign_sk](https://libssh2.org/libssh2_sign_sk.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)

- [`net\ssh\trace`](../../docs/core_catalog/bindings/net.lm2#L30951)

  NOTE NOTE NOTE libssh2_trace() has no function in builds that aren't built with debug enabled

  **Upstream usage excerpt:**

  ```c
              fprintf(stderr, "Authentication by public key failed.\n");
              goto shutdown;
          }
      }
  #if 0
      libssh2_trace(session, LIBSSH2_TRACE_CONN);
  #endif
      fprintf(stderr, "libssh2_sftp_init().\n");
      do {
          sftp_session = libssh2_sftp_init(session);

          if(!sftp_session) {
              if(libssh2_session_last_errno(session) == LIBSSH2_ERROR_EAGAIN) {
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: BSD-3-Clause. Execution: NOT_RUN. Source prerequisites: Свой SSH-сервер, доступная учётная запись, пароль или поддерживаемый приватный ключ; команды/пути задаются исходником и argv.

  **Call shape [`libssh2_trace`](../../docs/core_catalog/bindings/net.lm2#L30951):**

  ```lm2
  net\ssh\libssh2\trace(input_session input_bitmask)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [misc.c:521](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fmisc.c&lang=en#line-521) · [misc.c:603](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fmisc.c&lang=en#line-603)

  Source: [libssh2.h:1487](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1487) · [libssh2.h:1491](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1491)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libssh2.md#method-capi_b2920da4f2ecf27d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_trace](https://libssh2.org/libssh2_trace.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)

- [`net\ssh\trace_sethandler`](../../docs/core_catalog/bindings/net.lm2#L31150)

  **Call shape [`libssh2_trace_sethandler`](../../docs/core_catalog/bindings/net.lm2#L31150):**

  ```lm2
  net\ssh\libssh2\trace_sethandler(input_session input_context input_callback)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [misc.c:528](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fmisc.c&lang=en#line-528) · [misc.c:611](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fmisc.c&lang=en#line-611)

  Source: [libssh2.h:1506](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1506)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libssh2.md#method-capi_d3d7d932e64b5a15).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_trace_sethandler](https://libssh2.org/libssh2_trace_sethandler.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)

- [`net\ssh\version`](../../docs/core_catalog/bindings/net.lm2#L30012)

  **Call shape [`libssh2_version`](../../docs/core_catalog/bindings/net.lm2#L30012):**

  ```lm2
  net\ssh\libssh2\version(input_req_version_num)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [version.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fversion.c&lang=en#line-43)

  Source: [libssh2.h:1076](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1076)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libssh2.md#method-capi_9de08b4af9d25c94).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_version](https://libssh2.org/libssh2_version.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)

[All operator groups](../operators.en.md)
