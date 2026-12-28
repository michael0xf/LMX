# Buffers, timers and system services

Buffers, timers and system services — the cute_net, ENet and lwIP libraries.

[All operator groups](../operators.en.md) · [Network operations](net.en.md)

An **adapter** is an LMX method that passes arguments to an external library function. Tables use that function's parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `net`.

A network loop needs buffers, queues, timers and error information. These operations manage shared communication infrastructure: allocate state, schedule the next step and release completed resources.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| cute_net | [Help](../../docs/core_catalog/bindings/bundles_extra_cute_net.help.lm2) · [Example](../../docs/core_catalog/bindings/help/bundles_extra_cute_net.md#example) | [Adapters](../../docs/core_catalog/bindings/net.lm2#L3640) | Client/server packet transport, endpoint values and connection tokens. |
| lwIP | [Help](../../docs/core_catalog/bindings/control_extra_lwip.help.lm2) · [Example](../../docs/core_catalog/bindings/help/control_extra_lwip.md#example) | [Adapters](../../docs/core_catalog/bindings/net.lm2#L18605) | Lightweight IP/TCP/UDP stack with explicit host port and allocator configuration. |
| ENet | [Help](../../docs/core_catalog/bindings/systems_enet.help.lm2) · [Example](../../docs/core_catalog/bindings/help/systems_enet.md#example) | [Adapters](../../docs/core_catalog/bindings/net.lm2#L8191) | Reliable packet delivery over UDP and connection management. |

<a id="purpose-runtime"></a>
## Buffers, timers and system services

### Errors and capabilities

Error codes and text describe operation outcomes; capability information helps select a supported form.

`details`, `result`, `err` — Details supplies a Cute Net failure message; is_error tests result. Err is a lwIP code to convert to errno or text. Success and the ENet version query take no arguments.

- [`net.cn_error_failure`](../../docs/core_catalog/bindings/net.lm2#L3691)

  **Call shape [`cn_error_failure`](../../docs/core_catalog/bindings/net.lm2#L3691):**

  ```lm2
  net.cute_net\cn_error_failure(input_details)
  ```

  **Implementation in header:** [cute_net.h:576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-576) · [LMX adapter: net.lm2:3686](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3686)

  Source: [cute_net.h:576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-576) · [LMX adapter: net.lm2:3686](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3686)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_net.md#method-capi_819d63a9f80afa8d).

  <a id="reading-method-capi_819d63a9f80afa8d"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.cn_error_success`](../../docs/core_catalog/bindings/net.lm2#L4064)

  **Call shape [`cn_error_success`](../../docs/core_catalog/bindings/net.lm2#L4064):**

  ```lm2
  net.cute_net\cn_error_success()
  ```

  **Implementation in header:** [cute_net.h:577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-577) · [LMX adapter: net.lm2:4059](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4059)

  Source: [cute_net.h:577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-577) · [LMX adapter: net.lm2:4059](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4059)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_net.md#method-capi_06b89b8b3690784a).

  <a id="reading-method-capi_06b89b8b3690784a"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.cn_is_error`](../../docs/core_catalog/bindings/net.lm2#L3670)

  **Call shape [`cn_is_error`](../../docs/core_catalog/bindings/net.lm2#L3670):**

  ```lm2
  net.cute_net\cn_is_error(input_result)
  ```

  **Implementation in header:** [cute_net.h:575](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-575) · [LMX adapter: net.lm2:3665](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3665)

  Source: [cute_net.h:575](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-575) · [LMX adapter: net.lm2:3665](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3665)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_net.md#method-capi_53e1bb4634ea748a).

  <a id="reading-method-capi_53e1bb4634ea748a"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.enet_linked_version`](../../docs/core_catalog/bindings/net.lm2#L9108)

  Gives the linked version of the ENet library.

  **Result:** the version number

  **Call shape [`enet_linked_version`](../../docs/core_catalog/bindings/net.lm2#L9108):**

  ```lm2
  net.enet\enet_linked_version()
  ```

  <a id="worked-capi_e9f8f3732a9cfb93"></a>
  **LMX example · `enet_linked_version`**

  Collect the inputs of `enet_linked_version` in one method description.

  ```lm2
  ReadEnetLinkedVersion:
      return: net.enet\ENetVersion
      run:
          return: net.enet\enet_linked_version()
  ```

  Calling `run` yields a `ENetVersion` value that another method of the same input type can receive.

  **C implementation:** [callbacks.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fcallbacks.c&lang=en#line-32)

  Source: [enet.h:476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-476) · [LMX adapter: net.lm2:9101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-9101) · [enet.h:480](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-480) · [LMX adapter: net.lm2:9101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-9101)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_enet.md#method-capi_e9f8f3732a9cfb93).

  <a id="reading-method-capi_e9f8f3732a9cfb93"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.err_to_errno`](../../docs/core_catalog/bindings/net.lm2#L18776)

  **Call shape [`err_to_errno`](../../docs/core_catalog/bindings/net.lm2#L18776):**

  ```lm2
  net.lwip\err_to_errno(input_err)
  ```

  Source: [err.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ferr.h&lang=en#line-110) · [LMX adapter: net.lm2:18771](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-18771)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_3e31f01f279eae09).

  <a id="reading-method-capi_3e31f01f279eae09"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.lwip_strerr`](../../docs/core_catalog/bindings/net.lm2#L18767)

  **Call shape [`lwip_strerr`](../../docs/core_catalog/bindings/net.lm2#L18767):**

  ```lm2
  net.lwip\lwip_strerr(input_err)
  ```

  Source: [err.h:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ferr.h&lang=en#line-104) · [LMX adapter: net.lm2:18762](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-18762)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_1e67ba3633783fca).

  <a id="reading-method-capi_1e67ba3633783fca"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

### State preparation and reset

Creation and initialization prepare working state; reset returns it to the starting point of the selected protocol.

| Arguments | Purpose and use |
| --- | --- |
| `version`, `inits` | Version selects the ENet API version; inits supplies allocation, deallocation, and out-of-memory callbacks. |
| `ifindex`, `ifname`, `result`, `bufsize`, `number`, `buffer`, `token`, `n` | Index-to-name writes ifname; name-to-index reads it. Itoa formats number into result with bufsize-byte capacity. Strnstr/strnistr searches for token within the first n bytes of buffer. |
| `head`, `tail`, `buf`, `dataptr`, `len`, `size` | Head/tail joins netbuf chains. Data returns the current span through dataptr and its length through len; ref references size bytes at dataptr from buf. First/next changes the current span. |
| `proto`, `name`, `sys` | Proto/sys holds the counters to print; name labels the protocol group. |
| `sem`, `mutex`, `count`, `timeout`, `ms`, `pval` | Sem/mutex is a synchronization object; count sets the initial semaphore state. Timeout and ms are milliseconds; zero timeout waits indefinitely. Unprotect restores pval returned by protect. |

- [`net.enet_deinitialize`](../../docs/core_catalog/bindings/net.lm2#L9148)

  Shuts down ENet globally. Should be called when a program that has initialized ENet exits.

  **Call shape [`enet_deinitialize`](../../docs/core_catalog/bindings/net.lm2#L9148):**

  ```lm2
  net.enet\enet_deinitialize()
  ```

  **C implementation — source variants:** [unix.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=en#line-73) · [win32.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fwin32.c&lang=en#line-38)

  Source: [enet.h:470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-470) · [LMX adapter: net.lm2:9143](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-9143) · [enet.h:474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-474) · [LMX adapter: net.lm2:9143](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-9143)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_enet.md#method-capi_d687bcd92a334e83).

  <a id="reading-method-capi_d687bcd92a334e83"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.enet_initialize`](../../docs/core_catalog/bindings/net.lm2#L9132)

  Initializes ENet globally. Must be called prior to using any functions in ENet.

  **Result:** 0 on success, < 0 on failure

  **Call shape [`enet_initialize`](../../docs/core_catalog/bindings/net.lm2#L9132):**

  ```lm2
  net.enet\enet_initialize()
  ```

  **C implementation — source variants:** [unix.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=en#line-67) · [win32.c:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fwin32.c&lang=en#line-16)

  Source: [enet.h:454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-454) · [LMX adapter: net.lm2:9125](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-9125) · [enet.h:459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-459) · [LMX adapter: net.lm2:9125](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-9125)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_enet.md#method-capi_0999b4a7787886f9).

  <a id="reading-method-capi_0999b4a7787886f9"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.enet_initialize_with_callbacks`](../../docs/core_catalog/bindings/net.lm2#L8647)

  Initializes ENet globally and supplies user-overridden callbacks. Must be called prior to using any functions in ENet. Do not use enet_initialize() if you use this variant. Make sure the ENetCallbacks structure is zeroed out so that any additional callbacks added in future versions will be properly ignored.

  **Result:** 0 on success, < 0 on failure

  **Call shape [`enet_initialize_with_callbacks`](../../docs/core_catalog/bindings/net.lm2#L8647):**

  ```lm2
  net.enet\enet_initialize_with_callbacks(input_version input_inits)
  ```

  **C implementation:** [callbacks.c:11](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fcallbacks.c&lang=en#line-11)

  Source: [enet.h:461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-461) · [LMX adapter: net.lm2:8635](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-8635) · [enet.h:468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-468) · [LMX adapter: net.lm2:8635](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-8635)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_enet.md#method-capi_f2b4f130166b8ba7).

  <a id="reading-method-capi_f2b4f130166b8ba7"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.lwip_fuzz_rand`](../../docs/core_catalog/bindings/net.lm2#L23086)

  Use a special, reproducible version of rand() for fuzz tests?

  **Call shape [`lwip_fuzz_rand`](../../docs/core_catalog/bindings/net.lm2#L23086):**

  ```lm2
  net.lwip\lwip_fuzz_rand()
  ```

  Source: [arch.h:385](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Farch.h&lang=en#line-385) · [LMX adapter: net.lm2:23080](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-23080) · [arch.h:390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Farch.h&lang=en#line-390) · [LMX adapter: net.lm2:23080](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-23080)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_9c006489c5b24766).

  <a id="reading-method-capi_9c006489c5b24766"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.lwip_if_indextoname`](../../docs/core_catalog/bindings/net.lm2#L23015)

  **Call shape [`lwip_if_indextoname`](../../docs/core_catalog/bindings/net.lm2#L23015):**

  ```lm2
  net.lwip\lwip_if_indextoname(input_ifindex input_ifname)
  ```

  Source: [if_api.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fif_api.h&lang=en#line-56) · [LMX adapter: net.lm2:23008](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-23008)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_fe891894cfd73e9e).

  <a id="reading-method-capi_fe891894cfd73e9e"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.lwip_if_nametoindex`](../../docs/core_catalog/bindings/net.lm2#L18705)

  **Call shape [`lwip_if_nametoindex`](../../docs/core_catalog/bindings/net.lm2#L18705):**

  ```lm2
  net.lwip\lwip_if_nametoindex(input_ifname)
  ```

  Source: [if_api.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fif_api.h&lang=en#line-57) · [LMX adapter: net.lm2:18700](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-18700)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_d280d3375f0e4b2d).

  <a id="reading-method-capi_d280d3375f0e4b2d"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.lwip_init`](../../docs/core_catalog/bindings/net.lm2#L23196)

  Modules initialization

  **Call shape [`lwip_init`](../../docs/core_catalog/bindings/net.lm2#L23196):**

  ```lm2
  net.lwip\lwip_init()
  ```

  **C implementation:** [init.c:342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Finit.c&lang=en#line-342)

  Source: [init.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Finit.h&lang=en#line-93) · [LMX adapter: net.lm2:23114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-23114) · [init.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Finit.h&lang=en#line-94) · [LMX adapter: net.lm2:23114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-23114)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_7a3848ee657db89c).

  <a id="reading-method-capi_7a3848ee657db89c"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.lwip_itoa`](../../docs/core_catalog/bindings/net.lm2#L19679)

  This can be #defined to itoa() or snprintf(result, bufsize, "%d", number) depending on your platform

  **Call shape [`lwip_itoa`](../../docs/core_catalog/bindings/net.lm2#L19679):**

  ```lm2
  net.lwip\lwip_itoa(input_result input_bufsize input_number)
  ```

  **C implementation:** [def.c:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fdef.c&lang=en#line-222)

  Source: [def.h:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fdef.h&lang=en#line-132) · [LMX adapter: net.lm2:19670](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-19670) · [def.h:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fdef.h&lang=en#line-133) · [LMX adapter: net.lm2:19670](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-19670)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_a5ff621174d189d5).

  <a id="reading-method-capi_a5ff621174d189d5"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.lwip_strnistr`](../../docs/core_catalog/bindings/net.lm2#L18891)

  This can be #defined to strnistr() depending on your platform

  **Call shape [`lwip_strnistr`](../../docs/core_catalog/bindings/net.lm2#L18891):**

  ```lm2
  net.lwip\lwip_strnistr(input_buffer input_token input_n)
  ```

  **C implementation:** [def.c:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fdef.c&lang=en#line-128)

  Source: [def.h:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fdef.h&lang=en#line-148) · [LMX adapter: net.lm2:18882](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-18882) · [def.h:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fdef.h&lang=en#line-149) · [LMX adapter: net.lm2:18882](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-18882)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_b7f012a70b2ead63).

  <a id="reading-method-capi_b7f012a70b2ead63"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.lwip_strnstr`](../../docs/core_catalog/bindings/net.lm2#L18899)

  This can be #defined to strnstr() depending on your platform

  **Call shape [`lwip_strnstr`](../../docs/core_catalog/bindings/net.lm2#L18899):**

  ```lm2
  net.lwip\lwip_strnstr(input_buffer input_token input_n)
  ```

  **C implementation:** [def.c:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fdef.c&lang=en#line-105)

  Source: [def.h:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fdef.h&lang=en#line-144) · [LMX adapter: net.lm2:18882](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-18882) · [def.h:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fdef.h&lang=en#line-145) · [LMX adapter: net.lm2:18882](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-18882)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_53dca5ee3d28554f).

  <a id="reading-method-capi_53dca5ee3d28554f"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.netbuf_chain`](../../docs/core_catalog/bindings/net.lm2#L23699)

  **Call shape [`netbuf_chain`](../../docs/core_catalog/bindings/net.lm2#L23699):**

  ```lm2
  net.lwip\netbuf_chain(input_head input_tail)
  ```

  Source: [netbuf.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetbuf.h&lang=en#line-80) · [LMX adapter: net.lm2:23694](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-23694)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_eca6672811c8f4e1).

  <a id="reading-method-capi_eca6672811c8f4e1"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.netbuf_data`](../../docs/core_catalog/bindings/net.lm2#L20313)

  **Call shape [`netbuf_data`](../../docs/core_catalog/bindings/net.lm2#L20313):**

  ```lm2
  net.lwip\netbuf_data(input_buf input_dataptr input_len)
  ```

  Source: [netbuf.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetbuf.h&lang=en#line-82) · [LMX adapter: net.lm2:20304](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-20304)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_962fee5476d1c7ff).

  <a id="reading-method-capi_962fee5476d1c7ff"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.netbuf_delete`](../../docs/core_catalog/bindings/net.lm2#L23680)

  **Call shape [`netbuf_delete`](../../docs/core_catalog/bindings/net.lm2#L23680):**

  ```lm2
  net.lwip\netbuf_delete(input_buf)
  ```

  Source: [netbuf.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetbuf.h&lang=en#line-75) · [LMX adapter: net.lm2:23676](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-23676)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_b6580e29311a747d).

  <a id="reading-method-capi_b6580e29311a747d"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.netbuf_first`](../../docs/core_catalog/bindings/net.lm2#L23685)

  **Call shape [`netbuf_first`](../../docs/core_catalog/bindings/net.lm2#L23685):**

  ```lm2
  net.lwip\netbuf_first(input_buf)
  ```

  Source: [netbuf.h:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetbuf.h&lang=en#line-85) · [LMX adapter: net.lm2:23676](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-23676)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_075ad22dedd9fce6).

  <a id="reading-method-capi_075ad22dedd9fce6"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.netbuf_new`](../../docs/core_catalog/bindings/net.lm2#L23041)

  Network buffer functions:

  **Call shape [`netbuf_new`](../../docs/core_catalog/bindings/net.lm2#L23041):**

  ```lm2
  net.lwip\netbuf_new()
  ```

  Source: [netbuf.h:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetbuf.h&lang=en#line-73) · [LMX adapter: net.lm2:23035](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-23035) · [netbuf.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetbuf.h&lang=en#line-74) · [LMX adapter: net.lm2:23035](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-23035)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_f21d2c06975cb73a).

  <a id="reading-method-capi_f21d2c06975cb73a"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.netbuf_next`](../../docs/core_catalog/bindings/net.lm2#L23672)

  **Call shape [`netbuf_next`](../../docs/core_catalog/bindings/net.lm2#L23672):**

  ```lm2
  net.lwip\netbuf_next(input_buf)
  ```

  Source: [netbuf.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetbuf.h&lang=en#line-84) · [LMX adapter: net.lm2:23667](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-23667)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_ec275e8d8faa3d80).

  <a id="reading-method-capi_ec275e8d8faa3d80"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.netbuf_ref`](../../docs/core_catalog/bindings/net.lm2#L20299)

  **Call shape [`netbuf_ref`](../../docs/core_catalog/bindings/net.lm2#L20299):**

  ```lm2
  net.lwip\netbuf_ref(input_buf input_dataptr input_size)
  ```

  Source: [netbuf.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetbuf.h&lang=en#line-78) · [LMX adapter: net.lm2:20290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-20290)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_f685b13f3d0e5a82).

  <a id="reading-method-capi_f685b13f3d0e5a82"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.stats_display`](../../docs/core_catalog/bindings/net.lm2#L23271)

  Display of statistics

  **Call shape [`stats_display`](../../docs/core_catalog/bindings/net.lm2#L23271):**

  ```lm2
  net.lwip\stats_display()
  ```

  **C implementation:** [stats.c:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fstats.c&lang=en#line-147)

  Source: [stats.h:473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fstats.h&lang=en#line-473) · [LMX adapter: net.lm2:23114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-23114) · [stats.h:475](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fstats.h&lang=en#line-475) · [LMX adapter: net.lm2:23114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-23114)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_bd7f92798e4874c1).

  <a id="reading-method-capi_bd7f92798e4874c1"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.stats_display_proto`](../../docs/core_catalog/bindings/net.lm2#L22185)

  **Call shape [`stats_display_proto`](../../docs/core_catalog/bindings/net.lm2#L22185):**

  ```lm2
  net.lwip\stats_display_proto(input_proto input_name)
  ```

  **C implementation:** [stats.c:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fstats.c&lang=en#line-64)

  Source: [stats.h:476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fstats.h&lang=en#line-476) · [LMX adapter: net.lm2:22179](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-22179)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_d20c7c752dc413df).

  <a id="reading-method-capi_d20c7c752dc413df"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.stats_display_sys`](../../docs/core_catalog/bindings/net.lm2#L24082)

  **Call shape [`stats_display_sys`](../../docs/core_catalog/bindings/net.lm2#L24082):**

  ```lm2
  net.lwip\stats_display_sys(input_sys)
  ```

  **C implementation:** [stats.c:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fstats.c&lang=en#line-131)

  Source: [stats.h:480](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fstats.h&lang=en#line-480) · [LMX adapter: net.lm2:24078](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-24078)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_9a20318f3b938bea).

  <a id="reading-method-capi_9a20318f3b938bea"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.stats_init`](../../docs/core_catalog/bindings/net.lm2#L23277)

  Init statistics

  **Call shape [`stats_init`](../../docs/core_catalog/bindings/net.lm2#L23277):**

  ```lm2
  net.lwip\stats_init()
  ```

  **C implementation:** [stats.c:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fstats.c&lang=en#line-53)

  Source: [stats.h:309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fstats.h&lang=en#line-309) · [LMX adapter: net.lm2:23114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-23114) · [stats.h:310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fstats.h&lang=en#line-310) · [LMX adapter: net.lm2:23114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-23114)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_f3748e20a5b3694e).

  <a id="reading-method-capi_f3748e20a5b3694e"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.sys_arch_protect`](../../docs/core_catalog/bindings/net.lm2#L23077)

  sys_prot_t sys_arch_protect(void)

  **Call shape [`sys_arch_protect`](../../docs/core_catalog/bindings/net.lm2#L23077):**

  ```lm2
  net.lwip\sys_arch_protect()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This optional function does a "fast" critical region protection and returns
  the previous protection level. This function is only called during very short
  critical regions. An embedded system which supports ISR-based drivers might
  want to implement this function by disabling interrupts. Task-based systems
  might want to implement this by using a mutex or disabling tasking. This
  function should support recursive calls from the same task or interrupt. In
  other words, sys_arch_protect() could be called while already protected. In
  that case the return value indicates that it is already protected.

  sys_arch_protect() is only required if your port is supporting an operating
  system.

  </details>

  **C implementation — source variants:** [freertos/sys_arch.c:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Ffreertos%2Fsys_arch.c&lang=en#line-140) · [port/sys_arch.c:787](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Funix%2Fport%2Fsys_arch.c&lang=en#line-787) · [win32/sys_arch.c:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Fwin32%2Fsys_arch.c&lang=en#line-164)

  Source: [sys_arch.c:772](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Funix%2Fport%2Fsys_arch.c&lang=en#line-772) · [sys.h:496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsys.h&lang=en#line-496) · [LMX adapter: net.lm2:23071](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-23071)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_b01eb6845331da9e).

  <a id="reading-method-capi_b01eb6845331da9e"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.sys_arch_sem_wait`](../../docs/core_catalog/bindings/net.lm2#L22717)

  semaphores are 1-based because RAM is initialized as 0, which would be valid

  **Result:** SYS_ARCH_TIMEOUT on timeout, any other value on success

  **Call shape [`sys_arch_sem_wait`](../../docs/core_catalog/bindings/net.lm2#L22717):**

  ```lm2
  net.lwip\sys_arch_sem_wait(input_sem input_timeout)
  ```

  **C implementation — source variants:** [freertos/sys_arch.c:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Ffreertos%2Fsys_arch.c&lang=en#line-283) · [port/sys_arch.c:554](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Funix%2Fport%2Fsys_arch.c&lang=en#line-554) · [win32/sys_arch.c:288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Fwin32%2Fsys_arch.c&lang=en#line-288)

  Source: [sys_arch.c:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Ftest%2Funit%2Farch%2Fsys_arch.c&lang=en#line-96) · [sys.h:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsys.h&lang=en#line-202) · [LMX adapter: net.lm2:22708](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-22708)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_24ff033e527926f4).

  <a id="reading-method-capi_24ff033e527926f4"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.sys_arch_unprotect`](../../docs/core_catalog/bindings/net.lm2#L24313)

  void sys_arch_unprotect(sys_prot_t pval)

  **Call shape [`sys_arch_unprotect`](../../docs/core_catalog/bindings/net.lm2#L24313):**

  ```lm2
  net.lwip\sys_arch_unprotect(input_pval)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This optional function does a "fast" set of critical region protection to the
  value specified by pval. See the documentation for sys_arch_protect() for
  more information. This function is only required if your port is supporting
  an operating system.

  </details>

  **C implementation — source variants:** [freertos/sys_arch.c:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Ffreertos%2Fsys_arch.c&lang=en#line-165) · [port/sys_arch.c:814](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Funix%2Fport%2Fsys_arch.c&lang=en#line-814) · [win32/sys_arch.c:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Fwin32%2Fsys_arch.c&lang=en#line-183)

  Source: [sys_arch.c:806](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Funix%2Fport%2Fsys_arch.c&lang=en#line-806) · [sys.h:508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsys.h&lang=en#line-508) · [LMX adapter: net.lm2:24308](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-24308)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_5e558bcc9f8ac685).

  <a id="reading-method-capi_5e558bcc9f8ac685"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.sys_init`](../../docs/core_catalog/bindings/net.lm2#L23282)

  **Call shape [`sys_init`](../../docs/core_catalog/bindings/net.lm2#L23282):**

  ```lm2
  net.lwip\sys_init()
  ```

  **C implementation — source variants:** [freertos/sys_arch.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Ffreertos%2Fsys_arch.c&lang=en#line-109) · [port/sys_arch.c:762](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Funix%2Fport%2Fsys_arch.c&lang=en#line-762) · [win32/sys_arch.c:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Fwin32%2Fsys_arch.c&lang=en#line-223)

  Source: [sys.h:434](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsys.h&lang=en#line-434) · [LMX adapter: net.lm2:23114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-23114) · [sys.h:439](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsys.h&lang=en#line-439) · [LMX adapter: net.lm2:23114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-23114)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_70f6adfc0f1d0923).

  <a id="reading-method-capi_70f6adfc0f1d0923"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.sys_jiffies`](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_db6dc9cb9846d4fb)

  Ticks/jiffies since power up.

  **Call form `sys_jiffies`:** application/port-owned hook requires an explicit owner implementation

  **C implementation — source variants:** [freertos/sys_arch.c:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Ffreertos%2Fsys_arch.c&lang=en#line-132) · [port/sys_arch.c:750](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Funix%2Fport%2Fsys_arch.c&lang=en#line-750) · [win32/sys_arch.c:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Fwin32%2Fsys_arch.c&lang=en#line-137)

  Source: [sys.h:442](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsys.h&lang=en#line-442) · [LMX description: control_extra_lwip.lmx:1262](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fcontrol_extra_lwip.lmx&lang=en#line-1262) · [sys.h:445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsys.h&lang=en#line-445) · [LMX description: control_extra_lwip.lmx:1262](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fcontrol_extra_lwip.lmx&lang=en#line-1262)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_db6dc9cb9846d4fb).

  <a id="reading-method-capi_db6dc9cb9846d4fb"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.sys_msleep`](../../docs/core_catalog/bindings/net.lm2#L24335)

  Sleep for some ms. Timeouts are NOT processed while sleeping.

  **Call shape [`sys_msleep`](../../docs/core_catalog/bindings/net.lm2#L24335):**

  ```lm2
  net.lwip\sys_msleep(input_ms)
  ```

  **C implementation:** [sys.c:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fsys.c&lang=en#line-135)

  Source: [sys.c:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fsys.c&lang=en#line-129) · [sys.h:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsys.h&lang=en#line-262) · [LMX adapter: net.lm2:24330](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-24330)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_80bd15115e920c42).

  <a id="reading-method-capi_80bd15115e920c42"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.sys_mutex_lock`](../../docs/core_catalog/bindings/net.lm2#L24245)

  **Call shape [`sys_mutex_lock`](../../docs/core_catalog/bindings/net.lm2#L24245):**

  ```lm2
  net.lwip\sys_mutex_lock(input_mutex)
  ```

  **C implementation — source variants:** [freertos/sys_arch.c:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Ffreertos%2Fsys_arch.c&lang=en#line-214) · [port/sys_arch.c:648](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Funix%2Fport%2Fsys_arch.c&lang=en#line-648) · [win32/sys_arch.c:371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Fwin32%2Fsys_arch.c&lang=en#line-371)

  Source: [sys.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsys.h&lang=en#line-138) · [LMX adapter: net.lm2:24236](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-24236) · [sys.h:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsys.h&lang=en#line-143) · [LMX adapter: net.lm2:24236](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-24236)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_3a1a17bd4483e701).

  <a id="reading-method-capi_3a1a17bd4483e701"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.sys_mutex_new`](../../docs/core_catalog/bindings/net.lm2#L24223)

  Create a new mutex

  **Result:** ERR_OK if successful, another err_t otherwise

  **Call shape [`sys_mutex_new`](../../docs/core_catalog/bindings/net.lm2#L24223):**

  ```lm2
  net.lwip\sys_mutex_new(input_mutex)
  ```

  <a id="worked-capi_99239eb2c34ee346"></a>
  **LMX example · `sys_mutex_new`**

  Call `sys_mutex_new` once and compare the status with the one expected for this case.

  ```lm2
  observed :net.lwip\err_t net.lwip\sys_mutex_new(mutex)
  matched :int (observed = expectedStatus)
  ```

  Let `expectedStatus` hold the expected code of the same type. A match gives 1, including when testing an expected failure.

  **C implementation — source variants:** [freertos/sys_arch.c:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Ffreertos%2Fsys_arch.c&lang=en#line-200) · [port/sys_arch.c:630](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Funix%2Fport%2Fsys_arch.c&lang=en#line-630) · [win32/sys_arch.c:332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Fwin32%2Fsys_arch.c&lang=en#line-332)

  Source: [sys_arch.c:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Ffreertos%2Fsys_arch.c&lang=en#line-198) · [sys.h:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsys.h&lang=en#line-123) · [LMX adapter: net.lm2:24216](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-24216)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_99239eb2c34ee346).

  <a id="reading-method-capi_99239eb2c34ee346"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.sys_mutex_set_invalid`](../../docs/core_catalog/bindings/net.lm2#L24250)

  **Call shape [`sys_mutex_set_invalid`](../../docs/core_catalog/bindings/net.lm2#L24250):**

  ```lm2
  net.lwip\sys_mutex_set_invalid(input_mutex)
  ```

  Source: [sys.h:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsys.h&lang=en#line-167) · [LMX adapter: net.lm2:24236](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-24236) · [sys.h:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsys.h&lang=en#line-174) · [LMX adapter: net.lm2:24236](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-24236)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_52b65579d984d10b).

  <a id="reading-method-capi_52b65579d984d10b"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.sys_mutex_unlock`](../../docs/core_catalog/bindings/net.lm2#L24255)

  **Call shape [`sys_mutex_unlock`](../../docs/core_catalog/bindings/net.lm2#L24255):**

  ```lm2
  net.lwip\sys_mutex_unlock(input_mutex)
  ```

  **C implementation — source variants:** [freertos/sys_arch.c:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Ffreertos%2Fsys_arch.c&lang=en#line-225) · [port/sys_arch.c:656](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Funix%2Fport%2Fsys_arch.c&lang=en#line-656) · [win32/sys_arch.c:384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Fwin32%2Fsys_arch.c&lang=en#line-384)

  Source: [sys.h:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsys.h&lang=en#line-144) · [LMX adapter: net.lm2:24236](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-24236) · [sys.h:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsys.h&lang=en#line-149) · [LMX adapter: net.lm2:24236](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-24236)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_a72fac059250d58a).

  <a id="reading-method-capi_a72fac059250d58a"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.sys_mutex_valid`](../../docs/core_catalog/bindings/net.lm2#L24232)

  **Call shape [`sys_mutex_valid`](../../docs/core_catalog/bindings/net.lm2#L24232):**

  ```lm2
  net.lwip\sys_mutex_valid(input_mutex)
  ```

  Source: [sys.h:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsys.h&lang=en#line-157) · [LMX adapter: net.lm2:24227](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-24227) · [sys.h:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsys.h&lang=en#line-164) · [LMX adapter: net.lm2:24227](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-24227)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_209d7e1a46008e60).

  <a id="reading-method-capi_209d7e1a46008e60"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.sys_now`](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_a863350c59bb80f6)

  Time

  **Call form `sys_now`:** application/port-owned hook requires an explicit owner implementation

  **C implementation — source variants:** [freertos/sys_arch.c:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Ffreertos%2Fsys_arch.c&lang=en#line-125) · [port/sys_arch.c:736](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Funix%2Fport%2Fsys_arch.c&lang=en#line-736) · [win32/sys_arch.c:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Fwin32%2Fsys_arch.c&lang=en#line-143)

  Source: [sys_arch.c:734](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Funix%2Fport%2Fsys_arch.c&lang=en#line-734) · [sys.h:453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsys.h&lang=en#line-453) · [LMX description: control_extra_lwip.lmx:1294](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fcontrol_extra_lwip.lmx&lang=en#line-1294)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_a863350c59bb80f6).

  <a id="reading-method-capi_a863350c59bb80f6"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.sys_sem_new`](../../docs/core_catalog/bindings/net.lm2#L22730)

  **Result:** ERR_OK if successful, another err_t otherwise

  **Call shape [`sys_sem_new`](../../docs/core_catalog/bindings/net.lm2#L22730):**

  ```lm2
  net.lwip\sys_sem_new(input_sem input_count)
  ```

  **C implementation — source variants:** [freertos/sys_arch.c:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Ffreertos%2Fsys_arch.c&lang=en#line-249) · [port/sys_arch.c:484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Funix%2Fport%2Fsys_arch.c&lang=en#line-484) · [win32/sys_arch.c:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Fwin32%2Fsys_arch.c&lang=en#line-240)

  Source: [sys.h:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsys.h&lang=en#line-180) · [LMX adapter: net.lm2:22722](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-22722) · [sys.h:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsys.h&lang=en#line-195) · [LMX adapter: net.lm2:22722](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-22722)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_2def166d35437e7a).

  <a id="reading-method-capi_2def166d35437e7a"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.sys_sem_set_invalid`](../../docs/core_catalog/bindings/net.lm2#L24278)

  **Call shape [`sys_sem_set_invalid`](../../docs/core_catalog/bindings/net.lm2#L24278):**

  ```lm2
  net.lwip\sys_sem_set_invalid(input_sem)
  ```

  Source: [sys.h:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsys.h&lang=en#line-239) · [LMX adapter: net.lm2:24269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-24269) · [sys.h:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsys.h&lang=en#line-246) · [LMX adapter: net.lm2:24269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-24269)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_e1d0ceb7cdca95fa).

  <a id="reading-method-capi_e1d0ceb7cdca95fa"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.sys_sem_signal`](../../docs/core_catalog/bindings/net.lm2#L24283)

  **Call shape [`sys_sem_signal`](../../docs/core_catalog/bindings/net.lm2#L24283):**

  ```lm2
  net.lwip\sys_sem_signal(input_sem)
  ```

  **C implementation — source variants:** [freertos/sys_arch.c:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Ffreertos%2Fsys_arch.c&lang=en#line-270) · [port/sys_arch.c:589](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Funix%2Fport%2Fsys_arch.c&lang=en#line-589) · [win32/sys_arch.c:319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Fwin32%2Fsys_arch.c&lang=en#line-319)

  Source: [sys.h:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsys.h&lang=en#line-196) · [LMX adapter: net.lm2:24269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-24269) · [sys.h:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsys.h&lang=en#line-201) · [LMX adapter: net.lm2:24269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-24269)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_5053e23d837036d9).

  <a id="reading-method-capi_5053e23d837036d9"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.sys_sem_valid`](../../docs/core_catalog/bindings/net.lm2#L24265)

  **Call shape [`sys_sem_valid`](../../docs/core_catalog/bindings/net.lm2#L24265):**

  ```lm2
  net.lwip\sys_sem_valid(input_sem)
  ```

  Source: [sys.h:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsys.h&lang=en#line-229) · [LMX adapter: net.lm2:24260](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-24260) · [sys.h:236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsys.h&lang=en#line-236) · [LMX adapter: net.lm2:24260](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-24260)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_1d84b6040dc76b8d).

  <a id="reading-method-capi_1d84b6040dc76b8d"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

### Allocation and resizing

Allocation specifies block size; resizing follows the supported content-preservation rules.

| Arguments | Purpose and use |
| --- | --- |
| `size`, `count`, `memory`, `mem`, `m` | Malloc/calloc allocates size bytes or count elements of size bytes. Trim resizes mem; free releases the corresponding memory/mem/m allocation. |
| `type`, `file`, `line` | Memp type selects a fixed-size object pool; file/line identifies the allocation site for diagnostics. |
| `buf`, `mutex`, `sem` | Buf is the netbuf whose payload alloc/free creates or releases. Mutex/sem is the synchronization object to release. |
| `name`, `index` | Stats_display reads mem statistics; name labels memory, and index identifies the pool. |

- [`net.enet_free`](../../docs/core_catalog/bindings/net.lm2#L9157)

  **Call shape [`enet_free`](../../docs/core_catalog/bindings/net.lm2#L9157):**

  ```lm2
  net.enet\enet_free(input_arg1)
  ```

  **C implementation:** [callbacks.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fcallbacks.c&lang=en#line-49)

  Source: [callbacks.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fcallbacks.h&lang=en#line-22) · [LMX adapter: net.lm2:9153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-9153) · [callbacks.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fcallbacks.c&lang=en#line-49)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_enet.md#method-capi_d538aad89a218910).

  <a id="reading-method-capi_d538aad89a218910"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.enet_malloc`](../../docs/core_catalog/bindings/net.lm2#L9290)

  **Call shape [`enet_malloc`](../../docs/core_catalog/bindings/net.lm2#L9290):**

  ```lm2
  net.enet\enet_malloc(input_arg1)
  ```

  **C implementation:** [callbacks.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fcallbacks.c&lang=en#line-38)

  Source: [callbacks.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fcallbacks.h&lang=en#line-17) · [LMX adapter: net.lm2:9285](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-9285) · [callbacks.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fcallbacks.h&lang=en#line-21) · [LMX adapter: net.lm2:9285](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-9285)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_enet.md#method-capi_6934a297d9649cfd).

  <a id="reading-method-capi_6934a297d9649cfd"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.mem_calloc`](../../docs/core_catalog/bindings/net.lm2#L18842)

  Contiguously allocates enough space for count objects that are size bytes of memory each and returns a pointer to the allocated memory.

  **Result:** pointer to allocated memory / NULL pointer if there is an error

  **Call shape [`mem_calloc`](../../docs/core_catalog/bindings/net.lm2#L18842):**

  ```lm2
  net.lwip\mem_calloc(input_count input_size)
  ```

  <a id="worked-capi_c6d6a60caddff84e"></a>
  **LMX example · `mem_calloc`**

  Save the address returned by `mem_calloc` and check it before accessing the data.

  ```lm2
  address :@ net.lwip\mem_calloc(count size)
  hasAddress :int (address != 0)
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  <details>
  <summary>Details from the library documentation</summary>

  The allocated memory is filled with bytes of value zero.

  </details>

  **C implementation — source variants:** [mem.c:969](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fmem.c&lang=en#line-969) · [mem.c:986](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fmem.c&lang=en#line-986)

  Source: [mem.c:975](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fmem.c&lang=en#line-975) · [mem.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fmem.h&lang=en#line-75) · [LMX adapter: net.lm2:18833](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-18833)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_c6d6a60caddff84e).

  <a id="reading-method-capi_c6d6a60caddff84e"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.mem_free`](../../docs/core_catalog/bindings/net.lm2#L23328)

  **Call shape [`mem_free`](../../docs/core_catalog/bindings/net.lm2#L23328):**

  ```lm2
  net.lwip\mem_free(input_mem)
  ```

  **C implementation — source variants:** [mem.c:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fmem.c&lang=en#line-215) · [mem.c:295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fmem.c&lang=en#line-295) · [mem.c:604](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fmem.c&lang=en#line-604)

  Source: [mem.h:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fmem.h&lang=en#line-76) · [LMX adapter: net.lm2:23324](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-23324) · [mem.c:212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fmem.c&lang=en#line-212)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_439a7381a42e9d3b).

  <a id="reading-method-capi_439a7381a42e9d3b"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.mem_free_callback`](../../docs/core_catalog/bindings/net.lm2#L23320)

  **Call shape [`mem_free_callback`](../../docs/core_catalog/bindings/net.lm2#L23320):**

  ```lm2
  net.lwip\mem_free_callback(input_m)
  ```

  Source: [tcpip.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcpip.h&lang=en#line-97) · [LMX adapter: net.lm2:23315](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-23315)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_e4f0f881c014efef).

  <a id="reading-method-capi_e4f0f881c014efef"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.mem_init`](../../docs/core_catalog/bindings/net.lm2#L23213)

  **Call shape [`mem_init`](../../docs/core_catalog/bindings/net.lm2#L23213):**

  ```lm2
  net.lwip\mem_init()
  ```

  **C implementation — source variants:** [mem.c:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fmem.c&lang=en#line-161) · [mem.c:503](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fmem.c&lang=en#line-503)

  Source: [mem.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fmem.h&lang=en#line-72) · [LMX adapter: net.lm2:23114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-23114)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_a865ab7c4b82827b).

  <a id="reading-method-capi_a865ab7c4b82827b"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.mem_malloc`](../../docs/core_catalog/bindings/net.lm2#L18851)

  **Call shape [`mem_malloc`](../../docs/core_catalog/bindings/net.lm2#L18851):**

  ```lm2
  net.lwip\mem_malloc(input_size)
  ```

  **C implementation — source variants:** [mem.c:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fmem.c&lang=en#line-194) · [mem.c:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fmem.c&lang=en#line-238) · [mem.c:818](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fmem.c&lang=en#line-818)

  Source: [mem.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fmem.h&lang=en#line-74) · [LMX adapter: net.lm2:18846](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-18846) · [mem.c:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fmem.c&lang=en#line-188)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_cbe7736a80237456).

  <a id="reading-method-capi_cbe7736a80237456"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.mem_trim`](../../docs/core_catalog/bindings/net.lm2#L19593)

  **Call shape [`mem_trim`](../../docs/core_catalog/bindings/net.lm2#L19593):**

  ```lm2
  net.lwip\mem_trim(input_mem input_size)
  ```

  **C implementation — source variants:** [mem.c:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fmem.c&lang=en#line-170) · [mem.c:686](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fmem.c&lang=en#line-686)

  Source: [mem.h:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fmem.h&lang=en#line-73) · [LMX adapter: net.lm2:19586](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-19586) · [mem.c:678](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fmem.c&lang=en#line-678)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_1643c0af6b43b612).

  <a id="reading-method-capi_1643c0af6b43b612"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.memp_free`](../../docs/core_catalog/bindings/net.lm2#L19502)

  Put an element back into its pool.

  **Call shape [`memp_free`](../../docs/core_catalog/bindings/net.lm2#L19502):**

  ```lm2
  net.lwip\memp_free(input_type input_mem)
  ```

  **C implementation:** [memp.c:420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fmemp.c&lang=en#line-420)

  Source: [memp.c:413](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fmemp.c&lang=en#line-413) · [memp.h:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fmemp.h&lang=en#line-149) · [LMX adapter: net.lm2:19495](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-19495)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_1ee5a71cf5d3ada7).

  <a id="reading-method-capi_1ee5a71cf5d3ada7"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.memp_init`](../../docs/core_catalog/bindings/net.lm2#L23219)

  Initializes lwIP built-in pools. Related functions: memp_malloc, memp_free

  **Call shape [`memp_init`](../../docs/core_catalog/bindings/net.lm2#L23219):**

  ```lm2
  net.lwip\memp_init()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Carves out memp_memory into linked lists for each pool-type.

  </details>

  **C implementation:** [memp.c:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fmemp.c&lang=en#line-224)

  Source: [memp.c:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fmemp.c&lang=en#line-217) · [memp.h:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fmemp.h&lang=en#line-141) · [LMX adapter: net.lm2:23114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-23114)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_0752c30bcd369819).

  <a id="reading-method-capi_0752c30bcd369819"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.memp_malloc`](../../docs/core_catalog/bindings/net.lm2#L18861)

  **Call shape [`memp_malloc`](../../docs/core_catalog/bindings/net.lm2#L18861):**

  ```lm2
  net.lwip\memp_malloc(input_type)
  ```

  Source: [memp.h:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fmemp.h&lang=en#line-147) · [LMX adapter: net.lm2:18856](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-18856)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_3c6ce8233a3e4a1c).

  <a id="reading-method-capi_3c6ce8233a3e4a1c"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.memp_malloc_fn`](../../docs/core_catalog/bindings/net.lm2#L19490)

  **Call shape [`memp_malloc_fn`](../../docs/core_catalog/bindings/net.lm2#L19490):**

  ```lm2
  net.lwip\memp_malloc_fn(input_type input_file input_line)
  ```

  **C implementation:** [memp.c:339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fmemp.c&lang=en#line-339)

  Source: [memp.h:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fmemp.h&lang=en#line-144) · [LMX adapter: net.lm2:19481](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-19481)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_c34b2a1a395fafed).

  <a id="reading-method-capi_c34b2a1a395fafed"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.netbuf_alloc`](../../docs/core_catalog/bindings/net.lm2#L20325)

  **Call shape [`netbuf_alloc`](../../docs/core_catalog/bindings/net.lm2#L20325):**

  ```lm2
  net.lwip\netbuf_alloc(input_buf input_size)
  ```

  Source: [netbuf.h:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetbuf.h&lang=en#line-76) · [LMX adapter: net.lm2:20318](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-20318)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_7bd11d13b0541704).

  <a id="reading-method-capi_7bd11d13b0541704"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.netbuf_free`](../../docs/core_catalog/bindings/net.lm2#L23690)

  **Call shape [`netbuf_free`](../../docs/core_catalog/bindings/net.lm2#L23690):**

  ```lm2
  net.lwip\netbuf_free(input_buf)
  ```

  Source: [netbuf.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetbuf.h&lang=en#line-77) · [LMX adapter: net.lm2:23676](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-23676)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_3d15ad666277e384).

  <a id="reading-method-capi_3d15ad666277e384"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.stats_display_mem`](../../docs/core_catalog/bindings/net.lm2#L22163)

  **Call shape [`stats_display_mem`](../../docs/core_catalog/bindings/net.lm2#L22163):**

  ```lm2
  net.lwip\stats_display_mem(input_mem input_name)
  ```

  **C implementation:** [stats.c:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fstats.c&lang=en#line-105)

  Source: [stats.h:478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fstats.h&lang=en#line-478) · [LMX adapter: net.lm2:22157](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-22157)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_2c2cc174bd8ab8bc).

  <a id="reading-method-capi_2c2cc174bd8ab8bc"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.stats_display_memp`](../../docs/core_catalog/bindings/net.lm2#L22174)

  **Call shape [`stats_display_memp`](../../docs/core_catalog/bindings/net.lm2#L22174):**

  ```lm2
  net.lwip\stats_display_memp(input_mem input_index)
  ```

  **C implementation:** [stats.c:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fstats.c&lang=en#line-116)

  Source: [stats.h:479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fstats.h&lang=en#line-479) · [LMX adapter: net.lm2:22168](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-22168)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_3e1c0bbbca1f3803).

  <a id="reading-method-capi_3e1c0bbbca1f3803"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.sys_mutex_free`](../../docs/core_catalog/bindings/net.lm2#L24240)

  **Call shape [`sys_mutex_free`](../../docs/core_catalog/bindings/net.lm2#L24240):**

  ```lm2
  net.lwip\sys_mutex_free(input_mutex)
  ```

  **C implementation — source variants:** [freertos/sys_arch.c:236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Ffreertos%2Fsys_arch.c&lang=en#line-236) · [port/sys_arch.c:664](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Funix%2Fport%2Fsys_arch.c&lang=en#line-664) · [win32/sys_arch.c:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Fwin32%2Fsys_arch.c&lang=en#line-356)

  Source: [sys.h:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsys.h&lang=en#line-150) · [LMX adapter: net.lm2:24236](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-24236) · [sys.h:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsys.h&lang=en#line-155) · [LMX adapter: net.lm2:24236](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-24236)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_49382c0187396a41).

  <a id="reading-method-capi_49382c0187396a41"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.sys_sem_free`](../../docs/core_catalog/bindings/net.lm2#L24273)

  **Call shape [`sys_sem_free`](../../docs/core_catalog/bindings/net.lm2#L24273):**

  ```lm2
  net.lwip\sys_sem_free(input_sem)
  ```

  **C implementation — source variants:** [freertos/sys_arch.c:310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Ffreertos%2Fsys_arch.c&lang=en#line-310) · [port/sys_arch.c:616](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Funix%2Fport%2Fsys_arch.c&lang=en#line-616) · [win32/sys_arch.c:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Fwin32%2Fsys_arch.c&lang=en#line-272)

  Source: [sys.h:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsys.h&lang=en#line-220) · [LMX adapter: net.lm2:24269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-24269) · [sys.h:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsys.h&lang=en#line-225) · [LMX adapter: net.lm2:24269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-24269)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_74dac9b2ba17e33b).

  <a id="reading-method-capi_74dac9b2ba17e33b"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

### Queues and event servicing

Queues retain pending work and event servicing advances communication.

| Arguments | Purpose and use |
| --- | --- |
| `list`, `position`, `data`, `dataFirst`, `dataLast` | List is an ENet list. Insert places data before position; move transfers dataFirst…dataLast before position. Remove removes the element at position. |
| `mbox`, `size`, `msg`, `timeout` | Mbox is a message queue with size-entry capacity. Post submits pointer msg; fetch returns it through msg. Timeout is milliseconds to wait; zero waits indefinitely. |

- [`net.enet_list_clear`](../../docs/core_catalog/bindings/net.lm2#L9223)

  **Call shape [`enet_list_clear`](../../docs/core_catalog/bindings/net.lm2#L9223):**

  ```lm2
  net.enet\enet_list_clear(input_arg1)
  ```

  **C implementation:** [list.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Flist.c&lang=en#line-14)

  Source: [list.h:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Flist.h&lang=en#line-23) · [LMX adapter: net.lm2:9219](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-9219) · [list.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Flist.c&lang=en#line-14)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_enet.md#method-capi_d53b4e0c569f3d19).

  <a id="reading-method-capi_d53b4e0c569f3d19"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.enet_list_insert`](../../docs/core_catalog/bindings/net.lm2#L8461)

  **Call shape [`enet_list_insert`](../../docs/core_catalog/bindings/net.lm2#L8461):**

  ```lm2
  net.enet\enet_list_insert(input_arg1 input_arg2)
  ```

  **C implementation:** [list.c:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Flist.c&lang=en#line-21)

  Source: [list.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Flist.h&lang=en#line-25) · [LMX adapter: net.lm2:8454](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-8454) · [list.c:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Flist.c&lang=en#line-21)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_enet.md#method-capi_a4023ab55bfbac26).

  <a id="reading-method-capi_a4023ab55bfbac26"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.enet_list_move`](../../docs/core_catalog/bindings/net.lm2#L8474)

  **Call shape [`enet_list_move`](../../docs/core_catalog/bindings/net.lm2#L8474):**

  ```lm2
  net.enet\enet_list_move(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [list.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Flist.c&lang=en#line-44)

  Source: [list.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Flist.h&lang=en#line-27) · [LMX adapter: net.lm2:8466](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-8466) · [list.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Flist.c&lang=en#line-44)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_enet.md#method-capi_12239a8a449f4f6a).

  <a id="reading-method-capi_12239a8a449f4f6a"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.enet_list_remove`](../../docs/core_catalog/bindings/net.lm2#L8410)

  **Call shape [`enet_list_remove`](../../docs/core_catalog/bindings/net.lm2#L8410):**

  ```lm2
  net.enet\enet_list_remove(input_arg1)
  ```

  **C implementation:** [list.c:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Flist.c&lang=en#line-35)

  Source: [list.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Flist.h&lang=en#line-26) · [LMX adapter: net.lm2:8405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-8405) · [list.c:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Flist.c&lang=en#line-35)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_enet.md#method-capi_a378d1f975619f59).

  <a id="reading-method-capi_a378d1f975619f59"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.enet_list_size`](../../docs/core_catalog/bindings/net.lm2#L9215)

  **Call shape [`enet_list_size`](../../docs/core_catalog/bindings/net.lm2#L9215):**

  ```lm2
  net.enet\enet_list_size(input_arg1)
  ```

  **C implementation:** [list.c:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Flist.c&lang=en#line-62)

  Source: [list.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Flist.h&lang=en#line-29) · [LMX adapter: net.lm2:9210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-9210) · [list.c:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Flist.c&lang=en#line-62)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_enet.md#method-capi_7c035c48814806b1).

  <a id="reading-method-capi_7c035c48814806b1"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.sys_arch_mbox_fetch`](../../docs/core_catalog/bindings/net.lm2#L22703)

  **Result:** SYS_ARCH_TIMEOUT on timeout, any other value if a message has been received

  **Call shape [`sys_arch_mbox_fetch`](../../docs/core_catalog/bindings/net.lm2#L22703):**

  ```lm2
  net.lwip\sys_arch_mbox_fetch(input_mbox input_msg input_timeout)
  ```

  **C implementation — source variants:** [freertos/sys_arch.c:385](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Ffreertos%2Fsys_arch.c&lang=en#line-385) · [port/sys_arch.c:415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Funix%2Fport%2Fsys_arch.c&lang=en#line-415) · [win32/sys_arch.c:632](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Fwin32%2Fsys_arch.c&lang=en#line-632)

  Source: [sys.h:315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsys.h&lang=en#line-315) · [LMX adapter: net.lm2:22693](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-22693) · [sys.h:336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsys.h&lang=en#line-336) · [LMX adapter: net.lm2:22693](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-22693)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_98852c67b43f6429).

  <a id="reading-method-capi_98852c67b43f6429"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.sys_arch_mbox_tryfetch`](../../docs/core_catalog/bindings/net.lm2#L22688)

  **Result:** 0 (milliseconds) if a message has been received
  or SYS_MBOX_EMPTY if the mailbox is empty

  **Call shape [`sys_arch_mbox_tryfetch`](../../docs/core_catalog/bindings/net.lm2#L22688):**

  ```lm2
  net.lwip\sys_arch_mbox_tryfetch(input_mbox input_msg)
  ```

  **C implementation — source variants:** [freertos/sys_arch.c:418](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Ffreertos%2Fsys_arch.c&lang=en#line-418) · [port/sys_arch.c:382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Funix%2Fport%2Fsys_arch.c&lang=en#line-382) · [win32/sys_arch.c:672](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Fwin32%2Fsys_arch.c&lang=en#line-672)

  Source: [sys.h:339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsys.h&lang=en#line-339) · [LMX adapter: net.lm2:22680](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-22680) · [sys.h:355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsys.h&lang=en#line-355) · [LMX adapter: net.lm2:22680](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-22680)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_38419793c2274e7f).

  <a id="reading-method-capi_38419793c2274e7f"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.sys_mbox_free`](../../docs/core_catalog/bindings/net.lm2#L24206)

  **Call shape [`sys_mbox_free`](../../docs/core_catalog/bindings/net.lm2#L24206):**

  ```lm2
  net.lwip\sys_mbox_free(input_mbox)
  ```

  **C implementation — source variants:** [freertos/sys_arch.c:440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Ffreertos%2Fsys_arch.c&lang=en#line-440) · [port/sys_arch.c:285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Funix%2Fport%2Fsys_arch.c&lang=en#line-285) · [win32/sys_arch.c:548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Fwin32%2Fsys_arch.c&lang=en#line-548)

  Source: [sys.h:361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsys.h&lang=en#line-361) · [LMX adapter: net.lm2:24202](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-24202) · [sys.h:369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsys.h&lang=en#line-369) · [LMX adapter: net.lm2:24202](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-24202)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_c2f3868ad2a59d53).

  <a id="reading-method-capi_c2f3868ad2a59d53"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.sys_mbox_new`](../../docs/core_catalog/bindings/net.lm2#L22647)

  **Result:** ERR_OK if successful, another err_t otherwise

  **Call shape [`sys_mbox_new`](../../docs/core_catalog/bindings/net.lm2#L22647):**

  ```lm2
  net.lwip\sys_mbox_new(input_mbox input_size)
  ```

  **C implementation — source variants:** [freertos/sys_arch.c:321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Ffreertos%2Fsys_arch.c&lang=en#line-321) · [port/sys_arch.c:264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Funix%2Fport%2Fsys_arch.c&lang=en#line-264) · [win32/sys_arch.c:526](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Fwin32%2Fsys_arch.c&lang=en#line-526)

  Source: [sys.h:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsys.h&lang=en#line-271) · [LMX adapter: net.lm2:22639](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-22639) · [sys.h:285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsys.h&lang=en#line-285) · [LMX adapter: net.lm2:22639](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-22639)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_f37375bafa236685).

  <a id="reading-method-capi_f37375bafa236685"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.sys_mbox_post`](../../docs/core_catalog/bindings/net.lm2#L22675)

  **Call shape [`sys_mbox_post`](../../docs/core_catalog/bindings/net.lm2#L22675):**

  ```lm2
  net.lwip\sys_mbox_post(input_mbox input_msg)
  ```

  **C implementation — source variants:** [freertos/sys_arch.c:336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Ffreertos%2Fsys_arch.c&lang=en#line-336) · [port/sys_arch.c:345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Funix%2Fport%2Fsys_arch.c&lang=en#line-345) · [win32/sys_arch.c:565](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Fwin32%2Fsys_arch.c&lang=en#line-565)

  Source: [sys.h:286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsys.h&lang=en#line-286) · [LMX adapter: net.lm2:22669](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-22669) · [sys.h:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsys.h&lang=en#line-294) · [LMX adapter: net.lm2:22669](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-22669)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_a6990bc9af7d707d).

  <a id="reading-method-capi_a6990bc9af7d707d"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.sys_mbox_set_invalid`](../../docs/core_catalog/bindings/net.lm2#L24211)

  **Call shape [`sys_mbox_set_invalid`](../../docs/core_catalog/bindings/net.lm2#L24211):**

  ```lm2
  net.lwip\sys_mbox_set_invalid(input_mbox)
  ```

  Source: [sys.h:382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsys.h&lang=en#line-382) · [LMX adapter: net.lm2:24202](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-24202) · [sys.h:389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsys.h&lang=en#line-389) · [LMX adapter: net.lm2:24202](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-24202)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_5afab5e4af7617e0).

  <a id="reading-method-capi_5afab5e4af7617e0"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.sys_mbox_trypost`](../../docs/core_catalog/bindings/net.lm2#L22659)

  **Call shape [`sys_mbox_trypost`](../../docs/core_catalog/bindings/net.lm2#L22659):**

  ```lm2
  net.lwip\sys_mbox_trypost(input_mbox input_msg)
  ```

  **C implementation — source variants:** [freertos/sys_arch.c:347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Ffreertos%2Fsys_arch.c&lang=en#line-347) · [port/sys_arch.c:302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Funix%2Fport%2Fsys_arch.c&lang=en#line-302) · [win32/sys_arch.c:591](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Fwin32%2Fsys_arch.c&lang=en#line-591)

  Source: [sys.h:295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsys.h&lang=en#line-295) · [LMX adapter: net.lm2:22652](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-22652) · [sys.h:304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsys.h&lang=en#line-304) · [LMX adapter: net.lm2:22652](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-22652)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_1e72565c69fbb3e9).

  <a id="reading-method-capi_1e72565c69fbb3e9"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.sys_mbox_trypost_fromisr`](../../docs/core_catalog/bindings/net.lm2#L22665)

  **Call shape [`sys_mbox_trypost_fromisr`](../../docs/core_catalog/bindings/net.lm2#L22665):**

  ```lm2
  net.lwip\sys_mbox_trypost_fromisr(input_mbox input_msg)
  ```

  **C implementation — source variants:** [freertos/sys_arch.c:364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Ffreertos%2Fsys_arch.c&lang=en#line-364) · [port/sys_arch.c:339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Funix%2Fport%2Fsys_arch.c&lang=en#line-339) · [win32/sys_arch.c:626](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Fwin32%2Fsys_arch.c&lang=en#line-626)

  Source: [sys.h:305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsys.h&lang=en#line-305) · [LMX adapter: net.lm2:22652](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-22652) · [sys.h:314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsys.h&lang=en#line-314) · [LMX adapter: net.lm2:22652](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-22652)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_cf19824a7ab09058).

  <a id="reading-method-capi_cf19824a7ab09058"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.sys_mbox_valid`](../../docs/core_catalog/bindings/net.lm2#L24198)

  **Call shape [`sys_mbox_valid`](../../docs/core_catalog/bindings/net.lm2#L24198):**

  ```lm2
  net.lwip\sys_mbox_valid(input_mbox)
  ```

  <a id="worked-capi_0d88fc9c0d0eaf71"></a>
  **LMX example · `sys_mbox_valid`**

  Compare the result of `sys_mbox_valid` with a reference value `expected` of the same type.

  ```lm2
  int:
      observed := net.lwip\sys_mbox_valid(mbox), matches := observed = expected
  ```

  The call runs once. On a mismatch both the actual and expected values remain available.

  Source: [sys.h:372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsys.h&lang=en#line-372) · [LMX adapter: net.lm2:24193](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-24193) · [sys.h:379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsys.h&lang=en#line-379) · [LMX adapter: net.lm2:24193](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-24193)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_0d88fc9c0d0eaf71).

  <a id="reading-method-capi_0d88fc9c0d0eaf71"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

<a id="example-capi_7c035c48814806b1"></a>
#### LMX example · `enet_list_size`

Initialize an ENet list with `enet_list_clear` and insert three distinct nodes. Check the queue length.

```lm2
QueuedItems:
    queue :@net.enet\ENetList
    return: size_t
    run:
        return: net.enet\enet_list_size(queue)
```

The function counts 3 nodes, excluding the list’s sentinel.

[`enet_list_size`](../../docs/core_catalog/bindings/help/systems_enet.md#method-capi_7c035c48814806b1) · [Reference inputs](../../docs/core_catalog/bindings/systems_enet.help.lm2#L48) · [Call check](../../docs/core_catalog/bindings/systems_enet.help.lm2#L61)

**Practical examples**

- [Extend an ENet packet before sending it](../../docs/core_catalog/bindings/help/systems_enet.md#scenario-more_systems_enet_packet_resize)

### Timers and time

A timer schedules handling after an interval; time queries help determine the next step.

| Arguments | Purpose and use |
| --- | --- |
| `newTimeBase`, `msecs`, `handler`, `arg`, `handler_name` | NewTimeBase sets the ENet clock in milliseconds. Timeout schedules handler(arg) after msecs milliseconds; untimeout cancels the same pair. Handler_name is a diagnostic label; cyclic_timer takes a cyclic-timer description as arg. |
| `s1`, `s2`, `len` | Memcmp_consttime compares len bytes of spans s1/s2. |

- [`net.enet_time_get`](../../docs/core_catalog/bindings/net.lm2#L9122)

  Returns the wall-time in milliseconds. Its initial value is unspecified unless otherwise set.

  **Call shape [`enet_time_get`](../../docs/core_catalog/bindings/net.lm2#L9122):**

  ```lm2
  net.enet\enet_time_get()
  ```

  <a id="worked-capi_ba04ff619bdb43b3"></a>
  **LMX example · `enet_time_get`**

  Collect the inputs of `enet_time_get` in one method description.

  ```lm2
  ReadEnetTimeGet:
      return: net.enet\enet_uint32
      run:
          return: net.enet\enet_time_get()
  ```

  Calling `run` yields a `enet_uint32` value that another method of the same input type can receive.

  **C implementation — source variants:** [unix.c:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=en#line-84) · [win32.c:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fwin32.c&lang=en#line-52)

  Source: [enet.h:486](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-486) · [LMX adapter: net.lm2:9111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-9111) · [enet.h:490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-490) · [LMX adapter: net.lm2:9111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-9111)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_enet.md#method-capi_ba04ff619bdb43b3).

  <a id="reading-method-capi_ba04ff619bdb43b3"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.enet_time_set`](../../docs/core_catalog/bindings/net.lm2#L8439)

  Sets the current wall-time in milliseconds.

  **Call shape [`enet_time_set`](../../docs/core_catalog/bindings/net.lm2#L8439):**

  ```lm2
  net.enet\enet_time_set(input_arg1)
  ```

  **C implementation — source variants:** [unix.c:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=en#line-94) · [win32.c:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fwin32.c&lang=en#line-58)

  Source: [enet.h:491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-491) · [LMX adapter: net.lm2:8434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-8434) · [enet.h:494](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-494) · [LMX adapter: net.lm2:8434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-8434)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_enet.md#method-capi_c7933224b6c69530).

  <a id="reading-method-capi_c7933224b6c69530"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.lwip_cyclic_timer`](../../docs/core_catalog/bindings/net.lm2#L23311)

  Timer callback function that calls cyclic->handler() and reschedules itself.

  **Call shape [`lwip_cyclic_timer`](../../docs/core_catalog/bindings/net.lm2#L23311):**

  ```lm2
  net.lwip\lwip_cyclic_timer(input_arg)
  ```

  **C implementation:** [timeouts.c:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftimeouts.c&lang=en#line-232)

  Source: [timeouts.c:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftimeouts.c&lang=en#line-223) · [timeouts.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftimeouts.h&lang=en#line-119) · [LMX adapter: net.lm2:23306](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-23306)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_928f37af39f05c8d).

  <a id="reading-method-capi_928f37af39f05c8d"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.lwip_memcmp_consttime`](../../docs/core_catalog/bindings/net.lm2#L19128)

  This could be #defined to something existing on your platform The goal of this function is to compare memory with constant runtime in order to prevent timing attacks to various parts in the stack. To do that, in contrast to memcmp(), it only returns: 0: equal != 0: not equal

  **Call shape [`lwip_memcmp_consttime`](../../docs/core_catalog/bindings/net.lm2#L19128):**

  ```lm2
  net.lwip\lwip_memcmp_consttime(input_s1 input_s2 input_len)
  ```

  **C implementation:** [def.c:274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fdef.c&lang=en#line-274)

  Source: [def.h:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fdef.h&lang=en#line-152) · [LMX adapter: net.lm2:19117](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-19117) · [def.h:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fdef.h&lang=en#line-159) · [LMX adapter: net.lm2:19117](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-19117)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_5225f3cc3b280df5).

  <a id="reading-method-capi_5225f3cc3b280df5"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.sys_check_timeouts`](../../docs/core_catalog/bindings/net.lm2#L23091)

  **Call shape [`sys_check_timeouts`](../../docs/core_catalog/bindings/net.lm2#L23091):**

  ```lm2
  net.lwip\sys_check_timeouts()
  ```

  **C implementation:** [timeouts.c:355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftimeouts.c&lang=en#line-355)

  Source: [timeouts.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftimeouts.h&lang=en#line-114) · [LMX adapter: net.lm2:23080](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-23080)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_25626c6cddee5a1d).

  <a id="reading-method-capi_25626c6cddee5a1d"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.sys_restart_timeouts`](../../docs/core_catalog/bindings/net.lm2#L23289)

  Rebase the timeout times to the current time. This is necessary if sys_check_timeouts() hasn't been called for a long time (e.g. while saving energy) to prevent all timer functions of that period being called.

  **Call shape [`sys_restart_timeouts`](../../docs/core_catalog/bindings/net.lm2#L23289):**

  ```lm2
  net.lwip\sys_restart_timeouts()
  ```

  **C implementation:** [timeouts.c:409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftimeouts.c&lang=en#line-409)

  Source: [timeouts.c:403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftimeouts.c&lang=en#line-403) · [timeouts.h:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftimeouts.h&lang=en#line-113) · [LMX adapter: net.lm2:23114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-23114)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_fd04b7af1384e231).

  <a id="reading-method-capi_fd04b7af1384e231"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.sys_timeout`](../../docs/core_catalog/bindings/net.lm2#L22900)

  **Call shape [`sys_timeout`](../../docs/core_catalog/bindings/net.lm2#L22900):**

  ```lm2
  net.lwip\sys_timeout(input_msecs input_handler input_arg)
  ```

  **C implementation:** [timeouts.c:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftimeouts.c&lang=en#line-290)

  Source: [timeouts.h:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftimeouts.h&lang=en#line-109) · [LMX adapter: net.lm2:22892](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-22892)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_3d6ab7288210ac79).

  <a id="reading-method-capi_3d6ab7288210ac79"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.sys_timeout_debug`](../../docs/core_catalog/bindings/net.lm2#L22915)

  **Call shape [`sys_timeout_debug`](../../docs/core_catalog/bindings/net.lm2#L22915):**

  ```lm2
  net.lwip\sys_timeout_debug(input_msecs input_handler input_arg input_handler_name)
  ```

  Source: [timeouts.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftimeouts.h&lang=en#line-106) · [LMX adapter: net.lm2:22905](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-22905)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_5e2f5a19580707ce).

  <a id="reading-method-capi_5e2f5a19580707ce"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.sys_timeouts_get_next_timeout`](../../docs/core_catalog/bindings/net.lm2#L23032)

  **Call shape [`sys_timeouts_get_next_timeout`](../../docs/core_catalog/bindings/net.lm2#L23032):**

  ```lm2
  net.lwip\sys_timeouts_get_next_timeout()
  ```

  **C implementation:** [timeouts.c:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftimeouts.c&lang=en#line-128)

  Source: [timeouts.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftimeouts.h&lang=en#line-118) · [LMX adapter: net.lm2:23027](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-23027)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_b3ff98232ccc4863).

  <a id="reading-method-capi_b3ff98232ccc4863"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.sys_timeouts_init`](../../docs/core_catalog/bindings/net.lm2#L23295)

  Initialize this module

  **Call shape [`sys_timeouts_init`](../../docs/core_catalog/bindings/net.lm2#L23295):**

  ```lm2
  net.lwip\sys_timeouts_init()
  ```

  **C implementation:** [timeouts.c:264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftimeouts.c&lang=en#line-264)

  Source: [timeouts.c:263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftimeouts.c&lang=en#line-263) · [timeouts.h:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftimeouts.h&lang=en#line-103) · [LMX adapter: net.lm2:23114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-23114)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_e561a089aebeabfd).

  <a id="reading-method-capi_e561a089aebeabfd"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.sys_timeouts_sleeptime`](../../docs/core_catalog/bindings/net.lm2#L23097)

  Return the time left before the next timeout is due. If no timeouts are enqueued, returns 0xffffffff

  **Call shape [`sys_timeouts_sleeptime`](../../docs/core_catalog/bindings/net.lm2#L23097):**

  ```lm2
  net.lwip\sys_timeouts_sleeptime()
  ```

  **C implementation:** [timeouts.c:431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftimeouts.c&lang=en#line-431)

  Source: [timeouts.c:427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftimeouts.c&lang=en#line-427) · [timeouts.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftimeouts.h&lang=en#line-115) · [LMX adapter: net.lm2:23080](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-23080)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_1c1b01f223e6cbe1).

  <a id="reading-method-capi_1c1b01f223e6cbe1"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.sys_untimeout`](../../docs/core_catalog/bindings/net.lm2#L22814)

  Go through timeout list (for this task only) and remove the first matching entry (subsequent entries remain untouched), even though the timeout has not triggered yet.

  **Call shape [`sys_untimeout`](../../docs/core_catalog/bindings/net.lm2#L22814):**

  ```lm2
  net.lwip\sys_untimeout(input_handler input_arg)
  ```

  **C implementation:** [timeouts.c:317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftimeouts.c&lang=en#line-317)

  Source: [timeouts.c:308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftimeouts.c&lang=en#line-308) · [timeouts.h:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftimeouts.h&lang=en#line-112) · [LMX adapter: net.lm2:22806](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-22806)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_0441da45e245430f).

  <a id="reading-method-capi_0441da45e245430f"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

### Byte order

Conversions translate integers between host byte order and network representation.

`x` — An integer word to convert between host and network byte order; htons handles 16 bits and htonl handles 32.

- [`net.lwip_htonl`](../../docs/core_catalog/bindings/net.lm2#L24357)

  Convert an u32_t from host- to network byte order.

  **Result:** n in network byte order

  **Call shape [`lwip_htonl`](../../docs/core_catalog/bindings/net.lm2#L24357):**

  ```lm2
  net.lwip\lwip_htonl(input_x)
  ```

  <a id="worked-capi_d95e7e07688ff430"></a>
  **LMX example · `lwip_htonl`**

  Collect the inputs of `lwip_htonl` in one method description.

  ```lm2
  ReadLwipHtonl:
      x :net.lwip\u32_t
      return: net.lwip\u32_t
      run:
          return: net.lwip\lwip_htonl(x)
  ```

  Calling `run` yields a `u32_t` value that another method of the same input type can receive.

  **C implementation:** [def.c:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fdef.c&lang=en#line-90)

  Source: [def.c:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fdef.c&lang=en#line-83) · [def.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fdef.h&lang=en#line-101) · [LMX adapter: net.lm2:24350](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-24350)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_d95e7e07688ff430).

  <a id="reading-method-capi_d95e7e07688ff430"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.lwip_htons`](../../docs/core_catalog/bindings/net.lm2#L24325)

  Convert an u16_t from host- to network byte order.

  **Result:** n in network byte order

  **Call shape [`lwip_htons`](../../docs/core_catalog/bindings/net.lm2#L24325):**

  ```lm2
  net.lwip\lwip_htons(input_x)
  ```

  **C implementation:** [def.c:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fdef.c&lang=en#line-76)

  Source: [def.c:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fdef.c&lang=en#line-69) · [def.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fdef.h&lang=en#line-96) · [LMX adapter: net.lm2:24318](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-24318)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_ca767eec311ea079).

  <a id="reading-method-capi_ca767eec311ea079"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

[All operator groups](../operators.en.md) · [Network operations](net.en.md)
