# Event loop and handlers

Event loop and handlers — the Apache APR and Libevent libraries.

[All operator groups](../operators.en.md) · [Network events](net-event.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `net\event`.

A registration connects an event source, a readiness condition and a callback. One loop can service many sources; stopping the loop ends waiting, while deleting an event removes that registration.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| Libevent | [Help](../../docs/core_catalog/bindings/network_extra_libevent.help.lm2) · [Example](../../docs/core_catalog/bindings/help/network_extra_libevent.md#example) | [Adapters](../../docs/core_catalog/bindings/net.lm2#L10293) | Portable event dispatch and buffered I/O. |
| Apache APR | [Help](../../docs/core_catalog/bindings/platform_extra_apr.help.lm2) · [Example](../../docs/core_catalog/bindings/help/platform_extra_apr.md#example) | [Adapters](../../docs/core_catalog/bindings/net.lm2#L9836) | Apache Portable Runtime provides pools, collections and operating-system abstractions. |

<a id="purpose-loop"></a>
## Event loop and handlers

### Readiness polling

Registration defines the observed sources; waiting returns ready events.

| Arguments | Purpose and use |
| --- | --- |
| `aprset`, `numsock`, `nsds` | Poll examines numsock entries in aprset; nsds receives the ready-descriptor count. |
| `pollcb`, `pollset`, `size`, `p`, `flags`, `method`, `descriptor` | Create returns pollcb/pollset with size-entry capacity using pool p. Flags/method selects capabilities and backend; descriptor supplies the entry to add or remove. |
| `timeout`, `func`, `baton`, `num`, `descriptors` | Timeout is in microseconds. Pollcb invokes func with baton for ready descriptors; pollset_poll returns their array through descriptors and count through num. |

- [`net\event\poll`](../../docs/core_catalog/bindings/net.lm2#L10064)

  Poll the descriptors in the poll structure The number of descriptors signalled is returned in the third argument. This is a blocking call, and it will not return until either a descriptor has been signalled or the timeout has expired. The rtnevents field in the apr_pollfd_t array will only be filled- in if the return value is APR_SUCCESS.

  **Call shape [`apr_poll`](../../docs/core_catalog/bindings/net.lm2#L10064):**

  ```lm2
  net\event\apr\poll(input_aprset input_numsock input_nsds input_timeout)
  ```

  **C implementation — source variants:** [os2/poll.c:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fpoll%2Fos2%2Fpoll.c&lang=en#line-21) · [unix/poll.c:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fpoll%2Funix%2Fpoll.c&lang=en#line-71) · [select.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fpoll%2Funix%2Fselect.c&lang=en#line-32)

  Source: [apr_poll.h:284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_poll.h&lang=en#line-284) · [LMX adapter: net.lm2:10047](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-10047) · [apr_poll.h:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_poll.h&lang=en#line-300) · [LMX adapter: net.lm2:10047](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-10047)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_fbbcb3cf99ab7549).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`net\event\poll_method_defname`](../../docs/core_catalog/bindings/net.lm2#L10207)

  Return a printable representation of the default pollset method (APR_POLLSET_DEFAULT).

  **Call shape [`apr_poll_method_defname`](../../docs/core_catalog/bindings/net.lm2#L10207):**

  ```lm2
  net\event\apr\poll_method_defname()
  ```

  **C implementation — source variants:** [os2/pollset.c:311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fpoll%2Fos2%2Fpollset.c&lang=en#line-311) · [unix/pollset.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fpoll%2Funix%2Fpollset.c&lang=en#line-191)

  Source: [apr_poll.h:310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_poll.h&lang=en#line-310) · [LMX adapter: net.lm2:10201](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-10201) · [apr_poll.h:314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_poll.h&lang=en#line-314) · [LMX adapter: net.lm2:10201](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-10201)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_565872ba9edffc6f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`net\event\pollcb_add`](../../docs/core_catalog/bindings/net.lm2#L10033)

  Add a socket or file descriptor to a pollcb If you set client_data in the descriptor, that value will be returned in the client_data field whenever this descriptor is signalled in apr_pollcb_poll(). Unlike the apr_pollset API, the descriptor is not copied, and users must retain the memory used by descriptor, as the same pointer will be returned to them from apr_pollcb_poll. Do not add the same socket or file descriptor to the same pollcb multiple times, even if the requested events differ for the different calls to apr_pollcb_add().

  **Call shape [`apr_pollcb_add`](../../docs/core_catalog/bindings/net.lm2#L10033):**

  ```lm2
  net\event\apr\pollcb_add(input_pollcb input_descriptor)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Add a socket or file descriptor to a pollcb If you set client_data in the descriptor, that value will be returned in the client_data field whenever this descriptor is signalled in apr_pollcb_poll(). Unlike the apr_pollset API, the descriptor is not copied, and users must retain the memory used by descriptor, as the same pointer will be returned to them from apr_pollcb_poll. Do not add the same socket or file descriptor to the same pollcb multiple times, even if the requested events differ for the different calls to apr_pollcb_add().

  If the events of interest for a descriptor change, you must first remove the descriptor from the pollcb with apr_pollcb_remove(), then add it again specifying all requested events.

  </details>

  **C implementation:** [pollcb.c:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fpoll%2Funix%2Fpollcb.c&lang=en#line-192)

  Source: [apr_poll.h:361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_poll.h&lang=en#line-361) · [LMX adapter: net.lm2:10022](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-10022) · [apr_poll.h:378](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_poll.h&lang=en#line-378) · [LMX adapter: net.lm2:10022](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-10022)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_5d33fd3aa0ac3aba).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`net\event\pollcb_create`](../../docs/core_catalog/bindings/net.lm2#L10132)

  Set up a pollcb object If flags contains APR_POLLSET_WAKEABLE, then a pollcb is created with an additional internal pipe object used for the apr_pollcb_wakeup() call. The actual size of pollcb is in that case `size` + 1. Pollcb is only supported on some platforms; the apr_pollcb_create() call will fail with APR_ENOTIMPL on platforms where it is not supported.

  **Call shape [`apr_pollcb_create`](../../docs/core_catalog/bindings/net.lm2#L10132):**

  ```lm2
  net\event\apr\pollcb_create(input_pollcb input_size input_p input_flags)
  ```

  **C implementation:** [pollcb.c:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fpoll%2Funix%2Fpollcb.c&lang=en#line-183)

  Source: [apr_poll.h:319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_poll.h&lang=en#line-319) · [LMX adapter: net.lm2:10117](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-10117) · [apr_poll.h:333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_poll.h&lang=en#line-333) · [LMX adapter: net.lm2:10117](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-10117)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_848f4f22b877663a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`net\event\pollcb_create_ex`](../../docs/core_catalog/bindings/net.lm2#L10154)

  Set up a pollcb object If flags contains APR_POLLSET_WAKEABLE, then a pollcb is created with an additional internal pipe object used for the apr_pollcb_wakeup() call. The actual size of pollcb is in that case `size` + 1. Pollcb is only supported on some platforms; the apr_pollcb_create_ex() call will fail with APR_ENOTIMPL on platforms where it is not supported.

  **Call shape [`apr_pollcb_create_ex`](../../docs/core_catalog/bindings/net.lm2#L10154):**

  ```lm2
  net\event\apr\pollcb_create_ex(input_pollcb input_size input_p input_flags input_method)
  ```

  **C implementation:** [pollcb.c:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fpoll%2Funix%2Fpollcb.c&lang=en#line-90)

  Source: [apr_poll.h:338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_poll.h&lang=en#line-338) · [LMX adapter: net.lm2:10137](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-10137) · [apr_poll.h:355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_poll.h&lang=en#line-355) · [LMX adapter: net.lm2:10137](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-10137)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_0185c22b8fd3ccd9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`net\event\pollcb_method_name`](../../docs/core_catalog/bindings/net.lm2#L10229)

  Return a printable representation of the pollcb method.

  **Call shape [`apr_pollcb_method_name`](../../docs/core_catalog/bindings/net.lm2#L10229):**

  ```lm2
  net\event\apr\pollcb_method_name(input_pollcb)
  ```

  **C implementation:** [pollcb.c:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fpoll%2Funix%2Fpollcb.c&lang=en#line-221)

  Source: [apr_poll.h:433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_poll.h&lang=en#line-433) · [LMX adapter: net.lm2:10223](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-10223) · [apr_poll.h:437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_poll.h&lang=en#line-437) · [LMX adapter: net.lm2:10223](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-10223)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_1cec3b7b8348c78f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`net\event\pollcb_poll`](../../docs/core_catalog/bindings/net.lm2#L10017)

  Block for activity on the descriptor(s) in a pollcb Multiple signalled conditions for the same descriptor may be reported in one or more calls to the callback function, depending on the implementation. APR_EINTR will be returned if the pollset has been created with APR_POLLSET_WAKEABLE and apr_pollcb_wakeup() has been called while waiting for activity.

  **Call shape [`apr_pollcb_poll`](../../docs/core_catalog/bindings/net.lm2#L10017):**

  ```lm2
  net\event\apr\pollcb_poll(input_pollcb input_timeout input_func input_baton)
  ```

  **C implementation:** [pollcb.c:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fpoll%2Funix%2Fpollcb.c&lang=en#line-205)

  Source: [apr_poll.h:403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_poll.h&lang=en#line-403) · [LMX adapter: net.lm2:10000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-10000) · [apr_poll.h:420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_poll.h&lang=en#line-420) · [LMX adapter: net.lm2:10000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-10000)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_a890da2b8f3e6d30).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`net\event\pollcb_remove`](../../docs/core_catalog/bindings/net.lm2#L10042)

  Remove a descriptor from a pollcb If the descriptor is not found, APR_NOTFOUND is returned. apr_pollcb_remove() cannot be used to remove a subset of requested events for a descriptor. The reqevents field in the apr_pollfd_t parameter must contain the same value when removing as when adding.

  **Call shape [`apr_pollcb_remove`](../../docs/core_catalog/bindings/net.lm2#L10042):**

  ```lm2
  net\event\apr\pollcb_remove(input_pollcb input_descriptor)
  ```

  **C implementation:** [pollcb.c:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fpoll%2Funix%2Fpollcb.c&lang=en#line-198)

  Source: [apr_poll.h:380](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_poll.h&lang=en#line-380) · [LMX adapter: net.lm2:10022](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-10022) · [apr_poll.h:389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_poll.h&lang=en#line-389) · [LMX adapter: net.lm2:10022](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-10022)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_612dda35d37ee29b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`net\event\pollcb_wakeup`](../../docs/core_catalog/bindings/net.lm2#L10219)

  Interrupt the blocked apr_pollcb_poll() call. If the pollcb was not created with APR_POLLSET_WAKEABLE the return value is APR_EINIT.

  **Call shape [`apr_pollcb_wakeup`](../../docs/core_catalog/bindings/net.lm2#L10219):**

  ```lm2
  net\event\apr\pollcb_wakeup(input_pollcb)
  ```

  <a id="worked-capi_8693b60fab130aa4"></a>
  **LMX example · `apr_pollcb_wakeup`**

  Call `pollcb_wakeup` once and compare the status with the one expected for this case.

  ```lm2
  net\event\apr\apr_status_t: observed := net\event\apr\pollcb_wakeup(pollcb)
  int: matched := observed = expectedStatus
  ```

  Let `expectedStatus` hold the expected code of the same type. A match gives 1, including when testing an expected failure.

  **C implementation:** [pollcb.c:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fpoll%2Funix%2Fpollcb.c&lang=en#line-213)

  Source: [apr_poll.h:425](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_poll.h&lang=en#line-425) · [LMX adapter: net.lm2:10212](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-10212) · [apr_poll.h:431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_poll.h&lang=en#line-431) · [LMX adapter: net.lm2:10212](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-10212)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_8693b60fab130aa4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`net\event\pollset_add`](../../docs/core_catalog/bindings/net.lm2#L10102)

  Add a socket or file descriptor to a pollset If you set client_data in the descriptor, that value will be returned in the client_data field whenever this descriptor is signalled in apr_pollset_poll().

  **Call shape [`apr_pollset_add`](../../docs/core_catalog/bindings/net.lm2#L10102):**

  ```lm2
  net\event\apr\pollset_add(input_pollset input_descriptor)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Add a socket or file descriptor to a pollset If you set client_data in the descriptor, that value will be returned in the client_data field whenever this descriptor is signalled in apr_pollset_poll().

  If the pollset has been created with APR_POLLSET_THREADSAFE and thread T1 is blocked in a call to apr_pollset_poll() for this same pollset that is being modified via apr_pollset_add() in thread T2, the currently executing apr_pollset_poll() call in T1 will either: (1) automatically include the newly added descriptor in the set of descriptors it is watching or (2) return immediately with APR_EINTR. Option (1) is recommended, but option (2) is allowed for implementations where option (1) is impossible or impractical.

  If the pollset has been created with APR_POLLSET_NOCOPY, the apr_pollfd_t structure referenced by descriptor will not be copied and must have a lifetime at least as long as the pollset. Do not add the same socket or file descriptor to the same pollset multiple times, even if the requested events differ for the different calls to apr_pollset_add(). If the events of interest for a descriptor change, you must first remove the descriptor from the pollset with apr_pollset_remove(), then add it again specifying all requested events.

  </details>

  **C implementation — source variants:** [os2/pollset.c:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fpoll%2Fos2%2Fpollset.c&lang=en#line-118) · [unix/pollset.c:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fpoll%2Funix%2Fpollset.c&lang=en#line-229)

  Source: [apr_poll.h:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_poll.h&lang=en#line-203) · [LMX adapter: net.lm2:10091](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-10091) · [apr_poll.h:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_poll.h&lang=en#line-229) · [LMX adapter: net.lm2:10091](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-10091)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_404ae28788c9ec88).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`net\event\pollset_create`](../../docs/core_catalog/bindings/net.lm2#L10174)

  Set up a pollset object If flags contains APR_POLLSET_THREADSAFE, then a pollset is created on which it is safe to make concurrent calls to apr_pollset_add(), apr_pollset_remove() and apr_pollset_poll() from separate threads. This feature is only supported on some platforms; the apr_pollset_create() call will fail with APR_ENOTIMPL on platforms where it is not supported. If flags contains APR_POLLSET_WAKEABLE, then a pollset is created with an additional internal pipe object used for the apr_pollset_wakeup() call.

  **Call shape [`apr_pollset_create`](../../docs/core_catalog/bindings/net.lm2#L10174):**

  ```lm2
  net\event\apr\pollset_create(input_pollset input_size input_p input_flags)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Set up a pollset object If flags contains APR_POLLSET_THREADSAFE, then a pollset is created on which it is safe to make concurrent calls to apr_pollset_add(), apr_pollset_remove() and apr_pollset_poll() from separate threads. This feature is only supported on some platforms; the apr_pollset_create() call will fail with APR_ENOTIMPL on platforms where it is not supported. If flags contains APR_POLLSET_WAKEABLE, then a pollset is created with an additional internal pipe object used for the apr_pollset_wakeup() call.

  The actual size of pollset is in that case `size` + 1. This feature is only supported on some platforms; the apr_pollset_create() call will fail with APR_ENOTIMPL on platforms where it is not supported. If flags contains APR_POLLSET_NOCOPY, then the apr_pollfd_t structures passed to apr_pollset_add() are not copied and must have a lifetime at least as long as the pollset.

  Some poll methods (including APR_POLLSET_KQUEUE, APR_POLLSET_PORT, and APR_POLLSET_EPOLL) do not have a fixed limit on the size of the pollset. For these methods, the size parameter controls the maximum number of descriptors that will be returned by a single call to apr_pollset_poll().

  </details>

  **C implementation — source variants:** [os2/pollset.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fpoll%2Fos2%2Fpollset.c&lang=en#line-43) · [unix/pollset.c:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fpoll%2Funix%2Fpollset.c&lang=en#line-202)

  Source: [apr_poll.h:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_poll.h&lang=en#line-125) · [LMX adapter: net.lm2:10159](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-10159) · [apr_poll.h:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_poll.h&lang=en#line-154) · [LMX adapter: net.lm2:10159](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-10159)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_c6f73288fc413dbb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`net\event\pollset_create_ex`](../../docs/core_catalog/bindings/net.lm2#L10197)

  Set up a pollset object If flags contains APR_POLLSET_THREADSAFE, then a pollset is created on which it is safe to make concurrent calls to apr_pollset_add(), apr_pollset_remove() and apr_pollset_poll() from separate threads. This feature is only supported on some platforms; the apr_pollset_create_ex() call will fail with APR_ENOTIMPL on platforms where it is not supported. If flags contains APR_POLLSET_WAKEABLE, then a pollset is created with additional internal pipe object used for the apr_pollset_wakeup() call.

  **Call shape [`apr_pollset_create_ex`](../../docs/core_catalog/bindings/net.lm2#L10197):**

  ```lm2
  net\event\apr\pollset_create_ex(input_pollset input_size input_p input_flags input_method)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Set up a pollset object If flags contains APR_POLLSET_THREADSAFE, then a pollset is created on which it is safe to make concurrent calls to apr_pollset_add(), apr_pollset_remove() and apr_pollset_poll() from separate threads. This feature is only supported on some platforms; the apr_pollset_create_ex() call will fail with APR_ENOTIMPL on platforms where it is not supported. If flags contains APR_POLLSET_WAKEABLE, then a pollset is created with additional internal pipe object used for the apr_pollset_wakeup() call.

  The actual size of pollset is in that case size + 1. This feature is only supported on some platforms; the apr_pollset_create_ex() call will fail with APR_ENOTIMPL on platforms where it is not supported. If flags contains APR_POLLSET_NOCOPY, then the apr_pollfd_t structures passed to apr_pollset_add() are not copied and must have a lifetime at least as long as the pollset.

  Some poll methods (including APR_POLLSET_KQUEUE, APR_POLLSET_PORT, and APR_POLLSET_EPOLL) do not have a fixed limit on the size of the pollset. For these methods, the size parameter controls the maximum number of descriptors that will be returned by a single call to apr_pollset_poll().

  </details>

  **C implementation — source variants:** [os2/pollset.c:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fpoll%2Fos2%2Fpollset.c&lang=en#line-92) · [unix/pollset.c:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fpoll%2Funix%2Fpollset.c&lang=en#line-101)

  Source: [apr_poll.h:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_poll.h&lang=en#line-159) · [LMX adapter: net.lm2:10179](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-10179) · [apr_poll.h:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_poll.h&lang=en#line-191) · [LMX adapter: net.lm2:10179](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-10179)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_7543601591e1a4f9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`net\event\pollset_destroy`](../../docs/core_catalog/bindings/net.lm2#L10240)

  Destroy a pollset object

  **Call shape [`apr_pollset_destroy`](../../docs/core_catalog/bindings/net.lm2#L10240):**

  ```lm2
  net\event\apr\pollset_destroy(input_pollset)
  ```

  **C implementation — source variants:** [os2/pollset.c:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fpoll%2Fos2%2Fpollset.c&lang=en#line-108) · [unix/pollset.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fpoll%2Funix%2Fpollset.c&lang=en#line-211)

  Source: [apr_poll.h:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_poll.h&lang=en#line-197) · [LMX adapter: net.lm2:10234](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-10234) · [apr_poll.h:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_poll.h&lang=en#line-201) · [LMX adapter: net.lm2:10234](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-10234)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_2943a4e815559b68).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`net\event\pollset_method_name`](../../docs/core_catalog/bindings/net.lm2#L10257)

  Return a printable representation of the pollset method.

  **Call shape [`apr_pollset_method_name`](../../docs/core_catalog/bindings/net.lm2#L10257):**

  ```lm2
  net\event\apr\pollset_method_name(input_pollset)
  ```

  **C implementation — source variants:** [os2/pollset.c:318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fpoll%2Fos2%2Fpollset.c&lang=en#line-318) · [unix/pollset.c:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fpoll%2Funix%2Fpollset.c&lang=en#line-186)

  Source: [apr_poll.h:304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_poll.h&lang=en#line-304) · [LMX adapter: net.lm2:10251](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-10251) · [apr_poll.h:308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_poll.h&lang=en#line-308) · [LMX adapter: net.lm2:10251](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-10251)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_93bf8456bc63757f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`net\event\pollset_poll`](../../docs/core_catalog/bindings/net.lm2#L10086)

  Block for activity on the descriptor(s) in a pollset APR_EINTR will be returned if the pollset has been created with APR_POLLSET_WAKEABLE, apr_pollset_wakeup() has been called while waiting for activity, and there were no signalled descriptors at the time of the wakeup call. Multiple signalled conditions for the same descriptor may be reported in one or more returned apr_pollfd_t structures, depending on the implementation.

  **Call shape [`apr_pollset_poll`](../../docs/core_catalog/bindings/net.lm2#L10086):**

  ```lm2
  net\event\apr\pollset_poll(input_pollset input_timeout input_num input_descriptors)
  ```

  **C implementation — source variants:** [os2/pollset.c:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fpoll%2Fos2%2Fpollset.c&lang=en#line-206) · [unix/pollset.c:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fpoll%2Funix%2Fpollset.c&lang=en#line-241)

  Source: [apr_poll.h:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_poll.h&lang=en#line-253) · [LMX adapter: net.lm2:10069](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-10069) · [apr_poll.h:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_poll.h&lang=en#line-271) · [LMX adapter: net.lm2:10069](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-10069)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_860d9c2027098f28).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`net\event\pollset_remove`](../../docs/core_catalog/bindings/net.lm2#L10112)

  Remove a descriptor from a pollset If the descriptor is not found, APR_NOTFOUND is returned. If the pollset has been created with APR_POLLSET_THREADSAFE and thread T1 is blocked in a call to apr_pollset_poll() for this same pollset that is being modified via apr_pollset_remove() in thread T2, the currently executing apr_pollset_poll() call in T1 will either: (1) automatically exclude the newly added descriptor in the set of descriptors it is watching or (2) return immediately with APR_EINTR.

  **Call shape [`apr_pollset_remove`](../../docs/core_catalog/bindings/net.lm2#L10112):**

  ```lm2
  net\event\apr\pollset_remove(input_pollset input_descriptor)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Remove a descriptor from a pollset If the descriptor is not found, APR_NOTFOUND is returned. If the pollset has been created with APR_POLLSET_THREADSAFE and thread T1 is blocked in a call to apr_pollset_poll() for this same pollset that is being modified via apr_pollset_remove() in thread T2, the currently executing apr_pollset_poll() call in T1 will either: (1) automatically exclude the newly added descriptor in the set of descriptors it is watching or (2) return immediately with APR_EINTR.

  Option (1) is recommended, but option (2) is allowed for implementations where option (1) is impossible or impractical. apr_pollset_remove() cannot be used to remove a subset of requested events for a descriptor. The reqevents field in the apr_pollfd_t parameter must contain the same value when removing as when adding.

  </details>

  **C implementation — source variants:** [os2/pollset.c:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fpoll%2Fos2%2Fpollset.c&lang=en#line-138) · [unix/pollset.c:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fpoll%2Funix%2Fpollset.c&lang=en#line-235)

  Source: [apr_poll.h:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_poll.h&lang=en#line-232) · [LMX adapter: net.lm2:10091](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-10091) · [apr_poll.h:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_poll.h&lang=en#line-250) · [LMX adapter: net.lm2:10091](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-10091)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_66ebe91fdc60e200).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`net\event\pollset_wakeup`](../../docs/core_catalog/bindings/net.lm2#L10247)

  Interrupt the blocked apr_pollset_poll() call. If the pollset was not created with APR_POLLSET_WAKEABLE the return value is APR_EINIT.

  **Call shape [`apr_pollset_wakeup`](../../docs/core_catalog/bindings/net.lm2#L10247):**

  ```lm2
  net\event\apr\pollset_wakeup(input_pollset)
  ```

  **C implementation — source variants:** [os2/pollset.c:299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fpoll%2Fos2%2Fpollset.c&lang=en#line-299) · [unix/pollset.c:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fpoll%2Funix%2Fpollset.c&lang=en#line-221)

  Source: [apr_poll.h:276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_poll.h&lang=en#line-276) · [LMX adapter: net.lm2:10234](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-10234) · [apr_poll.h:282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_poll.h&lang=en#line-282) · [LMX adapter: net.lm2:10234](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-10234)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_e2cd60cd48fc85d7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

### Event registration and dispatch

An event associates a source with a handler and the base that services it.

| Arguments | Purpose and use |
| --- | --- |
| `ev`, `event`, `base`, `fd`, `events`, `callback`, `cb`, `arg` | Ev/event is the event object; base is its loop, fd its socket/signal, and events its activation conditions. Callback/cb receives the event with arg; finalize cb runs after event servicing ends. |
| `res`, `ncalls`, `timeout`, `tv`, `flags`, `npriorities`, `pri` | Active passes res flags to the callback; ncalls is unused. Add/once/loopexit reads timeout/tv; pending writes the deadline into tv. Flags selects loop/finalize behavior. Npriorities sets the number of priorities; pri is the event priority. |
| `base_out`, `fd_out`, `events_out`, `callback_out`, `arg_out` | Get_assignment returns the event’s assigned parameters through these output pointers. |
| `cfg`, `method`, `feature`, `flag`, `cpus`, `max_interval`, `max_callbacks`, `min_priority` | Cfg holds loop configuration. Method excludes a backend, feature requires capabilities, flag enables behavior, and cpus supplies a CPU-count hint. Max_interval/max_callbacks bounds a dispatch batch for priorities at or below min_priority. |
| `which`, `malloc_fn`, `realloc_fn`, `free_fn` | Which selects debug-logging categories; malloc_fn/realloc_fn/free_fn supplies libevent memory management. |

- [`net\event\active`](../../docs/core_catalog/bindings/net.lm2#L14367)

  Make an event active.

  **Call shape [`event_active`](../../docs/core_catalog/bindings/net.lm2#L14367):**

  ```lm2
  net\event\libevent\active(input_ev input_res input_ncalls)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  You can use this function on a pending or a non-pending event to make it
  active, so that its callback will be run by event_base_dispatch() or
  event_base_loop().

  One common use in multithreaded programs is to wake the thread running
  event_base_loop() from another thread.

  </details>

  **C implementation:** [event.c:2915](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=en#line-2915)

  Source: [event.h:1276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-1276) · [LMX adapter: net.lm2:14358](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14358) · [event.h:1291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-1291) · [LMX adapter: net.lm2:14358](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14358)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_aa37703d68629e10).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\add`](../../docs/core_catalog/bindings/net.lm2#L14381)

  Add an event to the set of pending events.

  **Result:** 0 if successful, or -1 if an error occurred

  **Call shape [`event_add`](../../docs/core_catalog/bindings/net.lm2#L14381):**

  ```lm2
  net\event\libevent\add(input_ev input_timeout)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The function event_add() schedules the execution of the event 'ev' when the
  condition specified by event_assign() or event_new() occurs, or when the time
  specified in timeout has elapsed.  If a timeout is NULL, no timeout
  occurs and the function will only be
  called if a matching event occurs.  The event in the
  ev argument must be already initialized by event_assign() or event_new()
  and may not be used
  in calls to event_assign() until it is no longer pending.

  If the event in the ev argument already has a scheduled timeout, calling
  event_add() replaces the old timeout with the new one if tv is non-NULL.

  see: event_del(), event_assign(), event_new()

  </details>

  **C implementation:** [event.c:2498](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=en#line-2498)

  Source: [event.h:1211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-1211) · [LMX adapter: net.lm2:14372](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14372) · [event.h:1233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-1233) · [LMX adapter: net.lm2:14372](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14372)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_2778bef8bf38c4f4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\assign`](../../docs/core_catalog/bindings/net.lm2#L14403)

  Prepare a new, already-allocated event structure to be added.

  **Result:** 0 if success, or -1 on invalid arguments.

  **Call shape [`event_assign`](../../docs/core_catalog/bindings/net.lm2#L14403):**

  ```lm2
  net\event\libevent\assign(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The function event_assign() prepares the event structure ev to be used
  in future calls to event_add() and event_del().  Unlike event_new(), it
  doesn't allocate memory itself: it requires that you have already
  allocated a struct event, probably on the heap.  Doing this will
  typically make your code depend on the size of the event structure, and
  thereby create incompatibility with future versions of Libevent.

  The easiest way to avoid this problem is just to use event_new() and
  event_free() instead.

  A slightly harder way to future-proof your code is to use
  event_get_struct_event_size() to determine the required size of an event
  at runtime.

  Note that it is NOT safe to call this function on an event that is
  active or pending.  Doing so WILL corrupt internal data structures in
  Libevent, and lead to strange, hard-to-diagnose bugs.  You _can_ use
  event_assign to change an existing event, but only if it is not active
  or pending!

  The arguments for this function, and the behavior of the events that it
  makes, are as for event_new().

  see: event_new(), event_add(), event_del(), event_base_once(),
  event_get_struct_event_size()

  </details>

  **C implementation:** [event.c:2127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=en#line-2127)

  Source: [event.h:1093](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-1093) · [LMX adapter: net.lm2:14386](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14386) · [event.h:1132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-1132) · [LMX adapter: net.lm2:14386](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14386)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_51b37fa35eef5070).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\config_avoid_method`](../../docs/core_catalog/bindings/net.lm2#L14254)

  Enters an event method that should be avoided into the configuration.

  **Result:** 0 on success, -1 on failure.

  **Call shape [`event_config_avoid_method`](../../docs/core_catalog/bindings/net.lm2#L14254):**

  ```lm2
  net\event\libevent\config_avoid_method(input_cfg input_method)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This can be used to avoid event mechanisms that do not support certain
  file descriptor types, or for debugging to avoid certain event
  mechanisms.  An application can make use of multiple event bases to
  accommodate incompatible file descriptor types.

  </details>

  **C implementation:** [event.c:1181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=en#line-1181)

  Source: [event.h:477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-477) · [LMX adapter: net.lm2:14245](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14245) · [event.h:490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-490) · [LMX adapter: net.lm2:14245](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14245)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_eb8d012952d41e6d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\config_free`](../../docs/core_catalog/bindings/net.lm2#L16599)

  Deallocates all memory associated with an event configuration object

  **Call shape [`event_config_free`](../../docs/core_catalog/bindings/net.lm2#L16599):**

  ```lm2
  net\event\libevent\config_free(input_cfg)
  ```

  **C implementation:** [event.c:1160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=en#line-1160)

  Source: [event.h:469](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-469) · [LMX adapter: net.lm2:16594](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16594) · [event.h:475](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-475) · [LMX adapter: net.lm2:16594](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16594)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_ac141703798839e9).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\config_new`](../../docs/core_catalog/bindings/net.lm2#L15568)

  Allocates a new event configuration object.

  **Result:** an event_config object that can be used to store configuration, or
  NULL if an error is encountered.

  **Call shape [`event_config_new`](../../docs/core_catalog/bindings/net.lm2#L15568):**

  ```lm2
  net\event\libevent\config_new()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The event configuration object can be used to change the behavior of
  an event base.

  see: event_base_new_with_config(), event_config_free(), event_config

  </details>

  **C implementation:** [event.c:1136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=en#line-1136)

  Source: [event.h:456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-456) · [LMX adapter: net.lm2:15561](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15561) · [event.h:467](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-467) · [LMX adapter: net.lm2:15561](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15561)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_112cf53faa61fce1).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\config_require_features`](../../docs/core_catalog/bindings/net.lm2#L14283)

  Enters a required event method feature that the application demands.

  **Result:** 0 on success, -1 on failure.

  **Call shape [`event_config_require_features`](../../docs/core_catalog/bindings/net.lm2#L14283):**

  ```lm2
  net\event\libevent\config_require_features(input_cfg input_feature)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Note that not every feature or combination of features is supported
  on every platform.  Code that requests features should be prepared
  to handle the case where event_base_new_with_config() returns NULL, as in:

  event_config_require_features(cfg, EV_FEATURE_ET);
  base = event_base_new_with_config(cfg);
  if (base == NULL) {
  We can't get edge-triggered behavior here.
  event_config_require_features(cfg, 0);
  base = event_base_new_with_config(cfg);
  }

  see: event_method_feature, event_base_new_with_config()

  </details>

  **C implementation:** [event.c:1198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=en#line-1198)

  Source: [event.h:586](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-586) · [LMX adapter: net.lm2:14273](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14273) · [event.h:609](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-609) · [LMX adapter: net.lm2:14273](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14273)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_5e070aac9bcbdc0f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\config_set_flag`](../../docs/core_catalog/bindings/net.lm2#L14297)

  Sets one or more flags to configure what parts of the eventual event_base will be initialized, and how they'll work.

  **Call shape [`event_config_set_flag`](../../docs/core_catalog/bindings/net.lm2#L14297):**

  ```lm2
  net\event\libevent\config_set_flag(input_cfg input_flag)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  see: event_base_config_flags, event_base_new_with_config()

  </details>

  **C implementation:** [event.c:1172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=en#line-1172)

  Source: [event.h:611](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-611) · [LMX adapter: net.lm2:14287](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14287) · [event.h:618](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-618) · [LMX adapter: net.lm2:14287](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14287)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_0caeb88ecdeb45ba).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\config_set_max_dispatch_interval`](../../docs/core_catalog/bindings/net.lm2#L14321)

  Record an interval and/or a number of callbacks after which the event base should check for new events. By default, the event base will run as many events are as activated at the highest activated priority before checking for new events. If you configure it by setting max_interval, it will check the time after each callback, and not allow more than max_interval to elapse before checking for new events. If you configure it by setting max_callbacks to a value >= 0, it will run no more than max_callbacks callbacks before checking for new events.

  **Result:** 0 on success, -1 on failure.

  **Call shape [`event_config_set_max_dispatch_interval`](../../docs/core_catalog/bindings/net.lm2#L14321):**

  ```lm2
  net\event\libevent\config_set_max_dispatch_interval(input_cfg input_max_interval input_max_callbacks input_min_priority)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This option can decrease the latency of high-priority events, and
  avoid priority inversions where multiple low-priority events keep us from
  polling for high-priority events, but at the expense of slightly decreasing
  the throughput.  Use it with caution!

  </details>

  **C implementation:** [event.c:1217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=en#line-1217)

  Source: [event.h:632](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-632) · [LMX adapter: net.lm2:14302](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14302) · [event.h:661](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-661) · [LMX adapter: net.lm2:14302](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14302)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_f9bfeda706c15992).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\config_set_num_cpus_hint`](../../docs/core_catalog/bindings/net.lm2#L14269)

  Records a hint for the number of CPUs in the system. This is used for tuning thread pools, etc, for optimal performance. In Libevent 2.0, it is only on Windows, and only when IOCP is in use.

  **Result:** 0 on success, -1 on failure.

  **Call shape [`event_config_set_num_cpus_hint`](../../docs/core_catalog/bindings/net.lm2#L14269):**

  ```lm2
  net\event\libevent\config_set_num_cpus_hint(input_cfg input_cpus)
  ```

  **C implementation:** [event.c:1208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=en#line-1208)

  Source: [event.h:620](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-620) · [LMX adapter: net.lm2:14259](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14259) · [event.h:630](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-630) · [LMX adapter: net.lm2:14259](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14259)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_04f0409438304710).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\debug_unassign`](../../docs/core_catalog/bindings/net.lm2#L16434)

  When debugging mode is enabled, informs Libevent that an event should no longer be considered as assigned. When debugging mode is not enabled, does nothing.

  **Call shape [`event_debug_unassign`](../../docs/core_catalog/bindings/net.lm2#L16434):**

  ```lm2
  net\event\libevent\debug_unassign(input_arg1)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function must only be called on a non-added event.

  see: event_enable_debug_mode()

  </details>

  **C implementation:** [event.c:2251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=en#line-2251)

  Source: [event.h:324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-324) · [LMX adapter: net.lm2:16428](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16428) · [event.h:334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-334) · [LMX adapter: net.lm2:16428](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16428)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_119b9432b55ba9d2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\del`](../../docs/core_catalog/bindings/net.lm2#L16424)

  Remove an event from the set of monitored events.

  **Result:** 0 if successful, or -1 if an error occurred

  **Call shape [`event_del`](../../docs/core_catalog/bindings/net.lm2#L16424):**

  ```lm2
  net\event\libevent\del(input_arg1)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The function event_del() will cancel the event in the argument ev.  If the
  event has already executed or has never been added the call will have no
  effect.

  see: event_add()

  </details>

  **C implementation:** [event.c:2801](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=en#line-2801)

  Source: [event.h:1247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-1247) · [LMX adapter: net.lm2:16417](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16417) · [event.h:1259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-1259) · [LMX adapter: net.lm2:16417](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16417)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_ed45d876d0d16da8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\del_block`](../../docs/core_catalog/bindings/net.lm2#L16451)

  As event_del(), but always blocks while the event's callback is running in another thread, even if the event was constructed with the EV_FINALIZE flag.

  **Call shape [`event_del_block`](../../docs/core_catalog/bindings/net.lm2#L16451):**

  ```lm2
  net\event\libevent\del_block(input_ev)
  ```

  **C implementation:** [event.c:2807](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=en#line-2807)

  Source: [event.h:1268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-1268) · [LMX adapter: net.lm2:16444](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16444) · [event.h:1274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-1274) · [LMX adapter: net.lm2:16444](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16444)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_18d4867401e46262).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\del_noblock`](../../docs/core_catalog/bindings/net.lm2#L16458)

  As event_del(), but never blocks while the event's callback is running in another thread, even if the event was constructed without the EV_FINALIZE flag.

  **Call shape [`event_del_noblock`](../../docs/core_catalog/bindings/net.lm2#L16458):**

  ```lm2
  net\event\libevent\del_noblock(input_ev)
  ```

  **C implementation:** [event.c:2813](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=en#line-2813)

  Source: [event.h:1261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-1261) · [LMX adapter: net.lm2:16444](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16444) · [event.h:1267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-1267) · [LMX adapter: net.lm2:16444](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16444)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_bdf387f0cc5f561c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\dispatch`](../../docs/core_catalog/bindings/net.lm2#L15452)

  Loop to process events.

  **Call shape [`event_dispatch`](../../docs/core_catalog/bindings/net.lm2#L15452):**

  ```lm2
  net\event\libevent\dispatch()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Like event_base_dispatch(), but uses the "current" base.

  Wait continuously for events.  We exit only if no events are left.

  deprecated: This function is deprecated because it is easily confused by
  multiple calls to event_init(), and because it is not safe for
  multithreaded use.  The replacement is event_base_dispatch().

  see: event_base_dispatch(), event_init()

  </details>

  **C implementation:** [event.c:1823](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=en#line-1823)

  Source: [event.c:1818](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=en#line-1818) · [event_compat.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent_compat.h&lang=en#line-77) · [LMX adapter: net.lm2:15446](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15446)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_714cab424469dae7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\enable_debug_logging`](../../docs/core_catalog/bindings/net.lm2#L10597)

  Turn on debugging logs and have them sent to the default log handler.

  **Call shape [`event_enable_debug_logging`](../../docs/core_catalog/bindings/net.lm2#L10597):**

  ```lm2
  net\event\libevent\enable_debug_logging(input_which)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This is a global setting; if you are going to call it, you must call this
  before any calls that create an event-base.  You must call it before any
  multithreaded use of Libevent.

  Debug logs are verbose.

  </details>

  **C implementation:** [log.c:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Flog.c&lang=en#line-76)

  Source: [event.h:760](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-760) · [LMX adapter: net.lm2:10590](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-10590) · [event.h:775](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-775) · [LMX adapter: net.lm2:10590](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-10590)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_efc3bbd289e3c4ab).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\enable_debug_mode`](../../docs/core_catalog/bindings/net.lm2#L15607)

  Enable some relatively expensive debugging checks in Libevent that would normally be turned off. Generally, these checks cause code that would otherwise crash mysteriously to fail earlier with an assertion failure. Note that this method MUST be called before any events or event_bases have been created.

  **Call shape [`event_enable_debug_mode`](../../docs/core_catalog/bindings/net.lm2#L15607):**

  ```lm2
  net\event\libevent\enable_debug_mode()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Debug mode can currently catch the following errors:
  An event is re-assigned while it is added
  Any function is called on a non-assigned event

  Note that debugging mode uses memory to track every event that has been
  initialized (via event_assign, event_set, or event_new) but not yet
  released (via event_free or event_debug_unassign).  If you want to use
  debug mode, and you find yourself running out of memory, you will need
  to use event_debug_unassign to explicitly stop tracking events that
  are no longer considered set-up.

  see: event_debug_unassign()

  </details>

  **C implementation:** [event.c:570](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=en#line-570)

  Source: [event.h:301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-301) · [LMX adapter: net.lm2:15600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15600) · [event.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-322) · [LMX adapter: net.lm2:15600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15600)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_e9b803f2008e5ae7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\finalize`](../../docs/core_catalog/bindings/net.lm2#L15399)

  **Call shape [`event_finalize`](../../docs/core_catalog/bindings/net.lm2#L15399):**

  ```lm2
  net\event\libevent\finalize(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [event.c:2291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=en#line-2291)

  Source: [event.h:1179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-1179) · [LMX adapter: net.lm2:15390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15390) · [event.c:2291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=en#line-2291)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_1f6439cc0eccf628).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\free`](../../docs/core_catalog/bindings/net.lm2#L16440)

  Deallocate a struct event * returned by event_new().

  **Call shape [`event_free`](../../docs/core_catalog/bindings/net.lm2#L16440):**

  ```lm2
  net\event\libevent\free(input_arg1)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If the event is pending or active, this function makes it non-pending
  and non-active first.

  </details>

  **C implementation:** [event.c:2237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=en#line-2237)

  Source: [event.h:1134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-1134) · [LMX adapter: net.lm2:16428](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16428) · [event.h:1141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-1141) · [LMX adapter: net.lm2:16428](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16428)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_bc8d1f5cbcad48ff).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\free_finalize`](../../docs/core_catalog/bindings/net.lm2#L15406)

  **Call shape [`event_free_finalize`](../../docs/core_catalog/bindings/net.lm2#L15406):**

  ```lm2
  net\event\libevent\free_finalize(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [event.c:2297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=en#line-2297)

  Source: [event.h:1181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-1181) · [LMX adapter: net.lm2:15390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15390) · [event.c:2297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=en#line-2297)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_746a868276127e3e).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\get_assignment`](../../docs/core_catalog/bindings/net.lm2#L12014)

  Extract _all_ of arguments given to construct a given event. The event_base is copied into *base_out, the fd is copied into *fd_out, and so on.

  **Call shape [`event_get_assignment`](../../docs/core_catalog/bindings/net.lm2#L12014):**

  ```lm2
  net\event\libevent\get_assignment(input_event input_base_out input_fd_out input_events_out input_callback_out input_arg_out)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If any of the "_out" arguments is NULL, it will be ignored.

  </details>

  **C implementation:** [event.c:2433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=en#line-2433)

  Source: [event.h:1379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-1379) · [LMX adapter: net.lm2:11998](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11998) · [event.h:1387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-1387) · [LMX adapter: net.lm2:11998](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11998)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_b312bc72d410bb17).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\get_base`](../../docs/core_catalog/bindings/net.lm2#L15759)

  Get the event_base associated with an event.

  **Call shape [`event_get_base`](../../docs/core_catalog/bindings/net.lm2#L15759):**

  ```lm2
  net\event\libevent\get_base(input_ev)
  ```

  **C implementation:** [event.c:2463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=en#line-2463)

  Source: [event.h:1348](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-1348) · [LMX adapter: net.lm2:15753](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15753) · [event.h:1352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-1352) · [LMX adapter: net.lm2:15753](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15753)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_876d5ec66524be9a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\get_callback`](../../docs/core_catalog/bindings/net.lm2#L15712)

  Return the callback assigned to an event.

  **Call shape [`event_get_callback`](../../docs/core_catalog/bindings/net.lm2#L15712):**

  ```lm2
  net\event\libevent\get_callback(input_ev)
  ```

  **C implementation:** [event.c:2477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=en#line-2477)

  Source: [event.h:1360](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-1360) · [LMX adapter: net.lm2:15706](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15706) · [event.h:1364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-1364) · [LMX adapter: net.lm2:15706](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15706)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_2754c559ffe777be).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\get_callback_arg`](../../docs/core_catalog/bindings/net.lm2#L15749)

  Return the callback argument assigned to an event.

  **Call shape [`event_get_callback_arg`](../../docs/core_catalog/bindings/net.lm2#L15749):**

  ```lm2
  net\event\libevent\get_callback_arg(input_ev)
  ```

  **C implementation:** [event.c:2484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=en#line-2484)

  Source: [event.h:1366](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-1366) · [LMX adapter: net.lm2:15743](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15743) · [event.h:1370](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-1370) · [LMX adapter: net.lm2:15743](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15743)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_af6efc3fea85cb56).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\get_events`](../../docs/core_catalog/bindings/net.lm2#L15769)

  Return the events (EV_READ, EV_WRITE, etc) assigned to an event.

  **Call shape [`event_get_events`](../../docs/core_catalog/bindings/net.lm2#L15769):**

  ```lm2
  net\event\libevent\get_events(input_ev)
  ```

  **C implementation:** [event.c:2470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=en#line-2470)

  Source: [event.h:1354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-1354) · [LMX adapter: net.lm2:15763](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15763) · [event.h:1358](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-1358) · [LMX adapter: net.lm2:15763](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15763)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_04636c34fce4a57e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\get_fd`](../../docs/core_catalog/bindings/net.lm2#L15722)

  Get the socket or signal assigned to an event, or -1 if the event has no socket.

  **Call shape [`event_get_fd`](../../docs/core_catalog/bindings/net.lm2#L15722):**

  ```lm2
  net\event\libevent\get_fd(input_ev)
  ```

  **C implementation:** [event.c:2456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=en#line-2456)

  Source: [event.h:1341](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-1341) · [LMX adapter: net.lm2:15716](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15716) · [event.h:1346](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-1346) · [LMX adapter: net.lm2:15716](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15716)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_02b8e224202ffb03).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\get_method`](../../docs/core_catalog/bindings/net.lm2#L15416)

  Get the kernel event notification mechanism used by Libevent.

  **Call shape [`event_get_method`](../../docs/core_catalog/bindings/net.lm2#L15416):**

  ```lm2
  net\event\libevent\get_method()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  No thread-safe interface needed - the information should be the same
  for all threads.

  deprecated: This function is obsolete, and has been replaced by
  event_base_get_method(). Its use is deprecated because it relies on the
  "current" base configured by event_init().

  see: event_base_get_method()

  </details>

  **C implementation:** [event.c:3487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=en#line-3487)

  Source: [event.c:3481](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=en#line-3481) · [event_compat.h:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent_compat.h&lang=en#line-151) · [LMX adapter: net.lm2:15410](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15410)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_8de02d7f0609a3eb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\get_priority`](../../docs/core_catalog/bindings/net.lm2#L15732)

  Return the priority of an event.

  **Call shape [`event_get_priority`](../../docs/core_catalog/bindings/net.lm2#L15732):**

  ```lm2
  net\event\libevent\get_priority(input_ev)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  see: event_priority_init(), event_get_priority()

  </details>

  **C implementation:** [event.c:2491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=en#line-2491)

  Source: [event.h:1372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-1372) · [LMX adapter: net.lm2:15726](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15726) · [event.h:1377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-1377) · [LMX adapter: net.lm2:15726](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15726)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_eedf035434ef784a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\get_struct_event_size`](../../docs/core_catalog/bindings/net.lm2#L15597)

  Return the size of struct event that the Libevent library was compiled with.

  **Call shape [`event_get_struct_event_size`](../../docs/core_catalog/bindings/net.lm2#L15597):**

  ```lm2
  net\event\libevent\get_struct_event_size()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This will be NO GREATER than sizeof(struct event) if you're running with
  the same version of Libevent that your application was built with, but
  otherwise might not.

  Note that it might be SMALLER than sizeof(struct event) if some future
  version of Libevent adds extra padding to the end of struct event.
  We might do this to help ensure ABI-compatibility between different
  versions of Libevent.

  </details>

  **C implementation:** [event.c:2450](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=en#line-2450)

  Source: [event.h:1391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-1391) · [LMX adapter: net.lm2:15591](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15591) · [event.h:1405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-1405) · [LMX adapter: net.lm2:15591](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15591)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_ccce22e58de3d749).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\get_supported_methods`](../../docs/core_catalog/bindings/net.lm2#L15434)

  Gets all event notification mechanisms supported by Libevent.

  **Result:** an array with pointers to the names of support methods.
  The end of the array is indicated by a NULL pointer.  If an
  error is encountered NULL is returned.

  **Call shape [`event_get_supported_methods`](../../docs/core_catalog/bindings/net.lm2#L15434):**

  ```lm2
  net\event\libevent\get_supported_methods()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This functions returns the event mechanism in order preferred by
  Libevent.  Note that this list will include all backends that
  Libevent has compiled-in support for, and will not necessarily check
  your OS to see whether it has the required resources.

  </details>

  **C implementation:** [event.c:1104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=en#line-1104)

  Source: [event.h:384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-384) · [LMX adapter: net.lm2:15426](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15426) · [event.h:397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-397) · [LMX adapter: net.lm2:15426](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15426)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_565dea319d22dc70).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\get_version`](../../docs/core_catalog/bindings/net.lm2#L15423)

  Get the Libevent version.

  **Result:** a string containing the version number of Libevent

  **Call shape [`event_get_version`](../../docs/core_catalog/bindings/net.lm2#L15423):**

  ```lm2
  net\event\libevent\get_version()
  ```

  <a id="worked-capi_282483f696452efa"></a>
  **LMX example · `event_get_version`**

  Save the address returned by `get_version` and check it before accessing the data.

  ```lm2
  const: @char: address := net\event\libevent\get_version()
  int: hasAddress := address != 0
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  <details>
  <summary>Details from the library documentation</summary>

  Note that this will give you the version of the library that you're
  currently linked against, not the version of the headers that you've
  compiled against.

  Functions for debugging

  </details>

  **C implementation:** [event.c:3470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=en#line-3470)

  Source: [event.c:3467](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=en#line-3467) · [event.h:1407](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-1407) · [LMX adapter: net.lm2:15410](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15410)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_282483f696452efa).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\get_version_number`](../../docs/core_catalog/bindings/net.lm2#L15443)

  Return a numeric representation of Libevent's version.

  **Call shape [`event_get_version_number`](../../docs/core_catalog/bindings/net.lm2#L15443):**

  ```lm2
  net\event\libevent\get_version_number()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Note that this will give you the version of the library that you're
  currently linked against, not the version of the headers you've used to
  compile.

  The format uses one byte each for the major, minor, and patchlevel parts of
  the version number.  The low-order byte is unused.  For example, version
  2.0.1-alpha has a numeric representation of 0x02000100

  </details>

  **C implementation:** [event.c:3476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=en#line-3476)

  Source: [event.h:1419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-1419) · [LMX adapter: net.lm2:15437](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15437) · [event.h:1431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-1431) · [LMX adapter: net.lm2:15437](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15437)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_b2418429c3610cc0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\init`](../../docs/core_catalog/bindings/net.lm2#L15558)

  Initialize the event API.

  **Call shape [`event_init`](../../docs/core_catalog/bindings/net.lm2#L15558):**

  ```lm2
  net\event\libevent\init()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The event API needs to be initialized with event_init() before it can be
  used.  Sets the global current base that gets used for events that have no
  base associated with them.

  deprecated: This function is deprecated because it replaces the "current"
  event_base, and is totally unsafe for multithreaded use.  The replacement
  is event_base_new().

  see: event_base_set(), event_base_new()

  </details>

  **C implementation:** [event.c:505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=en#line-505)

  Source: [event_compat.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent_compat.h&lang=en#line-61) · [LMX adapter: net.lm2:15545](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15545) · [event_compat.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent_compat.h&lang=en#line-75) · [LMX adapter: net.lm2:15545](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15545)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_69f3cf2b2df44ac0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\initialized`](../../docs/core_catalog/bindings/net.lm2#L15739)

  Test if an event structure might be initialized.

  **Result:** 1 if the structure might be initialized, or 0 if it has not been
  initialized

  **Call shape [`event_initialized`](../../docs/core_catalog/bindings/net.lm2#L15739):**

  ```lm2
  net\event\libevent\initialized(input_ev)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The event_initialized() function can be used to check if an event has been
  initialized.

  Warning: This function is only useful for distinguishing a zeroed-out
  piece of memory from an initialized event, it can easily be confused by
  uninitialized memory.  Thus, it should ONLY be used to distinguish an
  initialized event from zero.

  </details>

  **C implementation:** [event.c:2424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=en#line-2424)

  Source: [event.h:1318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-1318) · [LMX adapter: net.lm2:15726](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15726) · [event.h:1334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-1334) · [LMX adapter: net.lm2:15726](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15726)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_9ac9ba8148ed8528).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\loop`](../../docs/core_catalog/bindings/net.lm2#L11422)

  Handle events.

  **Call shape [`event_loop`](../../docs/core_catalog/bindings/net.lm2#L11422):**

  ```lm2
  net\event\libevent\loop(input_arg1)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function behaves like event_base_loop(), but uses the "current" base

  not thread safe

  deprecated: This function is deprecated because it uses the event base from
  the last call to event_init, and is therefore not safe for multithreaded
  use.  The replacement is event_base_loop().

  see: event_base_loop(), event_init()

  </details>

  **C implementation:** [event.c:1931](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=en#line-1931)

  Source: [event.c:1928](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=en#line-1928) · [event_compat.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent_compat.h&lang=en#line-91) · [LMX adapter: net.lm2:11416](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11416)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_b78a67b32c0d5076).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\loopbreak`](../../docs/core_catalog/bindings/net.lm2#L15513)

  Abort the active event_loop() immediately.

  **Call shape [`event_loopbreak`](../../docs/core_catalog/bindings/net.lm2#L15513):**

  ```lm2
  net\event\libevent\loopbreak()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function behaves like event_base_loopbreakt(), except that it uses the
  "current" base.

  deprecated: This function is deprecated because it uses the event base from
  the last call to event_init, and is therefore not safe for multithreaded
  use.  The replacement is event_base_loopbreak().

  see: event_base_loopbreak(), event_init()

  </details>

  **C implementation:** [event.c:1865](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=en#line-1865)

  Source: [event_compat.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent_compat.h&lang=en#line-122) · [LMX adapter: net.lm2:15446](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15446) · [event_compat.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent_compat.h&lang=en#line-135) · [LMX adapter: net.lm2:15446](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15446)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_c53d66998a1b17a8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\loopexit`](../../docs/core_catalog/bindings/net.lm2#L15943)

  Exit the event loop after the specified time.

  **Call shape [`event_loopexit`](../../docs/core_catalog/bindings/net.lm2#L15943):**

  ```lm2
  net\event\libevent\loopexit(input_arg1)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function behaves like event_base_loopexit(), except that it uses the
  "current" base.

  deprecated: This function is deprecated because it uses the event base from
  the last call to event_init, and is therefore not safe for multithreaded
  use.  The replacement is event_base_loopexit().

  see: event_init, event_base_loopexit()

  </details>

  **C implementation:** [event.c:1851](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=en#line-1851)

  Source: [event_compat.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent_compat.h&lang=en#line-106) · [LMX adapter: net.lm2:15936](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15936) · [event_compat.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent_compat.h&lang=en#line-119) · [LMX adapter: net.lm2:15936](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15936)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_3431ed0ada413295).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\new`](../../docs/core_catalog/bindings/net.lm2#L13971)

  Allocate and assign a new event structure, ready to be added.

  **Result:** a newly allocated struct event that must later be freed with
  event_free() or NULL if an error occurred.

  **Call shape [`event_new`](../../docs/core_catalog/bindings/net.lm2#L13971):**

  ```lm2
  net\event\libevent\new(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The function event_new() returns a new event that can be used in
  future calls to event_add() and event_del().  The fd and events
  arguments determine which conditions will trigger the event; the
  callback and callback_arg arguments tell Libevent what to do when the
  event becomes active.

  If events contains one of EV_READ, EV_WRITE, or EV_READ|EV_WRITE, then
  fd is a file descriptor or socket that should get monitored for
  readiness to read, readiness to write, or readiness for either operation
  (respectively).  If events contains EV_SIGNAL, then fd is a signal
  number to wait for.  If events contains none of those flags, then the
  event can be triggered only by a timeout or by manual activation with
  event_active(): In this case, fd must be -1.

  The EV_PERSIST flag can also be passed in the events argument: it makes
  event_add() persistent until event_del() is called.

  The EV_ET flag is compatible with EV_READ and EV_WRITE, and supported
  only by certain backends.  It tells Libevent to use edge-triggered
  events.

  The EV_TIMEOUT flag has no effect here.

  It is okay to have multiple events all listening on the same fds; but
  they must either all be edge-triggered, or all not be edge triggered.

  When the event becomes active, the event loop will run the provided
  callback function, with three arguments.  The first will be the provided
  fd value.  The second will be a bitfield of the events that triggered:
  EV_READ, EV_WRITE, or EV_SIGNAL.  Here the EV_TIMEOUT flag indicates
  that a timeout occurred, and EV_ET indicates that an edge-triggered
  event occurred.  The third event will be the callback_arg pointer that
  you provide.

  see: event_free(), event_add(), event_del(), event_assign()

  </details>

  **C implementation:** [event.c:2222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=en#line-2222)

  Source: [event.h:1041](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-1041) · [LMX adapter: net.lm2:13956](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-13956) · [event.h:1090](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-1090) · [LMX adapter: net.lm2:13956](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-13956)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_accc9cbe27e2fbae).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\once`](../../docs/core_catalog/bindings/net.lm2#L11767)

  Schedule a one-time event to occur.

  **Call shape [`event_once`](../../docs/core_catalog/bindings/net.lm2#L11767):**

  ```lm2
  net\event\libevent\once(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  not threadsafe, event scheduled once.

  deprecated: This function is obsolete, and has been replaced by
  event_base_once(). Its use is deprecated because it relies on the
  "current" base configured by event_init().

  see: event_base_once()

  </details>

  **C implementation:** [event.c:2056](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=en#line-2056)

  Source: [event.c:2054](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=en#line-2054) · [event_compat.h:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent_compat.h&lang=en#line-137) · [LMX adapter: net.lm2:11753](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11753)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_f3a71d0a07fff951).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\pending`](../../docs/core_catalog/bindings/net.lm2#L12032)

  Checks if a specific event is pending or scheduled.

  **Result:** true if the event is pending on any of the events in 'what', (that
  is to say, it has been added), or 0 if the event is not added.

  **Call shape [`event_pending`](../../docs/core_catalog/bindings/net.lm2#L12032):**

  ```lm2
  net\event\libevent\pending(input_ev input_events input_tv)
  ```

  **C implementation:** [event.c:2389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=en#line-2389)

  Source: [event.h:1293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-1293) · [LMX adapter: net.lm2:12019](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-12019) · [event.h:1307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-1307) · [LMX adapter: net.lm2:12019](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-12019)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_3d029b55a8ce4e45).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\priority_init`](../../docs/core_catalog/bindings/net.lm2#L11428)

  Set the number of different event priorities.

  **Call shape [`event_priority_init`](../../docs/core_catalog/bindings/net.lm2#L11428):**

  ```lm2
  net\event\libevent\priority_init(input_arg1)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: This function is deprecated because it is easily confused by
  multiple calls to event_init(), and because it is not safe for
  multithreaded use.  The replacement is event_base_priority_init().

  see: event_base_priority_init()

  </details>

  **C implementation:** [event.c:1234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=en#line-1234)

  Source: [event_compat.h:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent_compat.h&lang=en#line-164) · [LMX adapter: net.lm2:11416](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11416) · [event_compat.h:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent_compat.h&lang=en#line-174) · [LMX adapter: net.lm2:11416](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11416)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_fce1877ea7d570ea).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\priority_set`](../../docs/core_catalog/bindings/net.lm2#L14353)

  Assign a priority to an event.

  **Result:** 0 if successful, or -1 if an error occurred

  **Call shape [`event_priority_set`](../../docs/core_catalog/bindings/net.lm2#L14353):**

  ```lm2
  net\event\libevent\priority_set(input_arg1 input_arg2)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Set's the priority of an event - if an event is already scheduled
  changing the priority is going to fail.

  see: event_priority_init(), event_get_priority()

  </details>

  **C implementation:** [event.c:2370](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=en#line-2370)

  Source: [event.c:2364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=en#line-2364) · [event.h:1481](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-1481) · [LMX adapter: net.lm2:14344](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14344)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_b4a6eecfbab6efc9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\reinit`](../../docs/core_catalog/bindings/net.lm2#L16545)

  Reinitialize the event base after a fork

  **Result:** 0 if successful, or -1 if some events could not be re-added.

  **Call shape [`event_reinit`](../../docs/core_catalog/bindings/net.lm2#L16545):**

  ```lm2
  net\event\libevent\reinit(input_base)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Some event mechanisms do not survive across fork.   The event base needs
  to be reinitialized with the event_reinit() function.

  reinitialize the event base after a fork

  see: event_base_new()

  </details>

  **C implementation:** [event.c:981](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=en#line-981)

  Source: [event.c:979](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=en#line-979) · [event.h:346](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-346) · [LMX adapter: net.lm2:16524](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16524)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_98430fd82ca93f36).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\self_cbarg`](../../docs/core_catalog/bindings/net.lm2#L15523)

  Return a value used to specify that the event itself must be used as the callback argument.

  **Result:** a value to be passed as the callback argument to event_new() or
  event_assign().

  **Call shape [`event_self_cbarg`](../../docs/core_catalog/bindings/net.lm2#L15523):**

  ```lm2
  net\event\libevent\self_cbarg()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The function event_new() takes a callback argument which is passed
  to the event's callback function. To specify that the argument to be
  passed to the callback function is the event that event_new() returns,
  pass in the return value of event_self_cbarg() as the callback argument
  for event_new().

  For example:

  struct event *ev = event_new(base, sock, events, callback, %event_self_cbarg());

  For consistency with event_new(), it is possible to pass the return value
  of this function as the callback argument for event_assign() – this
  achieves the same result as passing the event in directly.

  see: event_new(), event_assign()

  </details>

  **C implementation:** [event.c:2202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=en#line-2202)

  Source: [event.h:1016](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-1016) · [LMX adapter: net.lm2:15516](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15516) · [event.h:1039](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-1039) · [LMX adapter: net.lm2:15516](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15516)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_0c0a9029fd0d6ad0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\set`](../../docs/core_catalog/bindings/net.lm2#L14339)

  Prepare an event structure to be added.

  **Call shape [`event_set`](../../docs/core_catalog/bindings/net.lm2#L14339):**

  ```lm2
  net\event\libevent\set(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: event_set() is not recommended for new code, because it requires
  a subsequent call to event_base_set() to be safe under most circumstances.
  Use event_assign() or event_new() instead.

  </details>

  **C implementation:** [event.c:2193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=en#line-2193)

  Source: [event_compat.h:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent_compat.h&lang=en#line-176) · [LMX adapter: net.lm2:14326](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14326) · [event_compat.h:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent_compat.h&lang=en#line-184) · [LMX adapter: net.lm2:14326](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14326)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_f3df4d48eb089c26).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\set_fatal_callback`](../../docs/core_catalog/bindings/net.lm2#L10846)

  Override Libevent's behavior in the event of a fatal internal error.

  **Call shape [`event_set_fatal_callback`](../../docs/core_catalog/bindings/net.lm2#L10846):**

  ```lm2
  net\event\libevent\set_fatal_callback(input_cb)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  By default, Libevent will call exit(1) if a programming error makes it
  impossible to continue correct operation.  This function allows you to supply
  another callback instead.  Note that if the function is ever invoked,
  something is wrong with your program, or with Libevent: any subsequent calls
  to Libevent may result in undefined behavior.

  Libevent will (almost) always log an EVENT_LOG_ERR message before calling
  this function; look at the last log message to see why Libevent has died.

  </details>

  **C implementation:** [log.c:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Flog.c&lang=en#line-84)

  Source: [event.h:742](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-742) · [LMX adapter: net.lm2:10841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-10841) · [event.h:755](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-755) · [LMX adapter: net.lm2:10841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-10841)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_13e00eb557254393).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\set_log_callback`](../../docs/core_catalog/bindings/net.lm2#L10882)

  Redirect Libevent's log messages.

  **Call shape [`event_set_log_callback`](../../docs/core_catalog/bindings/net.lm2#L10882):**

  ```lm2
  net\event\libevent\set_log_callback(input_cb)
  ```

  **C implementation:** [log.c:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Flog.c&lang=en#line-213)

  Source: [event.h:722](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-722) · [LMX adapter: net.lm2:10875](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-10875) · [event.h:733](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-733) · [LMX adapter: net.lm2:10875](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-10875)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_5140adb135a0dd90).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\set_mem_functions`](../../docs/core_catalog/bindings/net.lm2#L11696)

  Override the functions that Libevent uses for memory management.

  **Call shape [`event_set_mem_functions`](../../docs/core_catalog/bindings/net.lm2#L11696):**

  ```lm2
  net\event\libevent\set_mem_functions(input_malloc_fn input_realloc_fn input_free_fn)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Usually, Libevent uses the standard libc functions malloc, realloc, and
  free to allocate memory.  Passing replacements for those functions to
  event_set_mem_functions() overrides this behavior.

  Note that all memory returned from Libevent will be allocated by the
  replacement functions rather than by malloc() and realloc().  Thus, if you
  have replaced those functions, it will not be appropriate to free() memory
  that you get from Libevent.  Instead, you must use the free_fn replacement
  that you provided.

  Note also that if you are going to call this function, you should do so
  before any call to any Libevent function that does allocation.
  Otherwise, those functions will allocate their memory using malloc(), but
  then later free it using your provided free_fn.

  </details>

  **C implementation:** [event.c:3585](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=en#line-3585)

  Source: [event.h:1516](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-1516) · [LMX adapter: net.lm2:11687](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11687) · [event.h:1539](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-1539) · [LMX adapter: net.lm2:11687](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11687)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_3581fd1e57f8cde2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\libevent_global_shutdown`](../../docs/core_catalog/bindings/net.lm2#L15639)

  Release up all globally-allocated resources allocated by Libevent.

  **Call shape [`libevent_global_shutdown`](../../docs/core_catalog/bindings/net.lm2#L15639):**

  ```lm2
  net\event\libevent\libevent_global_shutdown()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function does not free developer-controlled resources like
  event_bases, events, bufferevents, listeners, and so on.  It only releases
  resources like global locks that there is no other way to free.

  It is not actually necessary to call this function before exit: every
  resource that it frees would be released anyway on exit.  It mainly exists
  so that resource-leak debugging tools don't see Libevent as holding
  resources at exit.

  You should only call this function when no other Libevent functions will
  be invoked -- e.g., when cleanly exiting a program.

  </details>

  **C implementation:** [event.c:3946](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=en#line-3946)

  Source: [event.h:1651](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-1651) · [LMX adapter: net.lm2:15600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15600) · [event.h:1666](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-1666) · [LMX adapter: net.lm2:15600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15600)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_713545821f884f86).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

### Event base and loop

A base retains registrations and dispatches ready events.

| Arguments | Purpose and use |
| --- | --- |
| `base`, `event_base`, `eb`, `cfg`, `ev` | Base/event_base/eb is the event loop; cfg configures a new loop. Set associates ev with base. |
| `fd`, `events`, `callback`, `arg`, `fn` | Fd/events selects a readiness event; callback receives it with arg. Foreach_event invokes fn for registered events with arg. |
| `flags`, `tv`, `npriorities`, `type`, `clear`, `output` | Flags selects loop behavior; tv specifies an once/loopexit delay or receives cached time. Npriorities sets priority levels. Type selects events to count; clear resets the maximum; output is the dump_events stream. |

- [`net\event\base_active_by_fd`](../../docs/core_catalog/bindings/net.lm2#L13929)

  Activates all pending events for the given fd and event mask.

  **Call shape [`event_base_active_by_fd`](../../docs/core_catalog/bindings/net.lm2#L13929):**

  ```lm2
  net\event\libevent\base_active_by_fd(input_base input_fd input_events)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function activates pending events only.  Events which have not been
  added will not become active.

  </details>

  **C implementation:** [event.c:3840](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=en#line-3840)

  Source: [event.h:1562](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-1562) · [LMX adapter: net.lm2:13920](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-13920) · [event.h:1573](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-1573) · [LMX adapter: net.lm2:13920](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-13920)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_cfa23c3fd857adaf).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\base_dispatch`](../../docs/core_catalog/bindings/net.lm2#L16477)

  Event dispatching loop

  **Result:** 0 if successful, -1 if an error occurred, or 1 if we exited because
  no events were pending or active.

  **Call shape [`event_base_dispatch`](../../docs/core_catalog/bindings/net.lm2#L16477):**

  ```lm2
  net\event\libevent\base_dispatch(input_arg1)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This loop will run the event base until either there are no more pending or
  active, or until something calls event_base_loopbreak() or
  event_base_loopexit().

  see: event_base_loop()

  </details>

  **C implementation:** [event.c:1829](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=en#line-1829)

  Source: [event.h:359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-359) · [LMX adapter: net.lm2:16470](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16470) · [event.h:373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-373) · [LMX adapter: net.lm2:16470](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16470)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_32409816402c5b1f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\base_dump_events`](../../docs/core_catalog/bindings/net.lm2#L14046)

  Writes a human-readable description of all inserted and/or active events to a provided stdio stream.

  **Call shape [`event_base_dump_events`](../../docs/core_catalog/bindings/net.lm2#L14046):**

  ```lm2
  net\event\libevent\base_dump_events(input_arg1 input_arg2)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This is intended for debugging; its format is not guaranteed to be the same
  between libevent versions.

  </details>

  **C implementation:** [event.c:3828](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=en#line-3828)

  Source: [event.h:1548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-1548) · [LMX adapter: net.lm2:14039](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14039) · [event.h:1559](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-1559) · [LMX adapter: net.lm2:14039](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14039)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_c84316023cb6570f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\base_foreach_event`](../../docs/core_catalog/bindings/net.lm2#L13857)

  Iterate over all added or active events events in an event loop, and invoke a given callback on each one.

  **Result:** 0 if we iterated over every event, or the value returned by the
  callback function if the loop exited early.

  **Call shape [`event_base_foreach_event`](../../docs/core_catalog/bindings/net.lm2#L13857):**

  ```lm2
  net\event\libevent\base_foreach_event(input_base input_fn input_arg)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The callback must not call any function that modifies the event base, that
  modifies any event in the event base, or that adds or removes any event to
  the event base.  Doing so is unsupported and will lead to undefined
  behavior -- likely, to crashes.

  event_base_foreach_event() holds a lock on the event_base() for the whole
  time it's running: slow callbacks are not advisable.

  Note that Libevent adds some events of its own to make pieces of its
  functionality work.  You must not assume that the only events you'll
  encounter will be the ones you added yourself.

  The callback function must return 0 to continue iteration, or some other
  integer to stop iterating.

  </details>

  **C implementation:** [event.c:3813](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=en#line-3813)

  Source: [event.h:1592](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-1592) · [LMX adapter: net.lm2:13845](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-13845) · [event.h:1618](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-1618) · [LMX adapter: net.lm2:13845](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-13845)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_16e4f7480de8b912).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\base_free`](../../docs/core_catalog/bindings/net.lm2#L16514)

  Deallocate all memory associated with an event_base, and free the base.

  **Call shape [`event_base_free`](../../docs/core_catalog/bindings/net.lm2#L16514):**

  ```lm2
  net\event\libevent\base_free(input_arg1)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Note that this function will not close any fds or free any memory passed
  to event_new as the argument to callback.

  If there are any pending finalizer callbacks, this function will invoke
  them.

  </details>

  **C implementation:** [event.c:955](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=en#line-955)

  Source: [event.h:680](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-680) · [LMX adapter: net.lm2:16509](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16509) · [event.h:692](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-692) · [LMX adapter: net.lm2:16509](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16509)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_4a48b24cff169686).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\base_free_nofinalize`](../../docs/core_catalog/bindings/net.lm2#L16520)

  As event_base_free, but do not run finalizers.

  **Call shape [`event_base_free_nofinalize`](../../docs/core_catalog/bindings/net.lm2#L16520):**

  ```lm2
  net\event\libevent\base_free_nofinalize(input_arg1)
  ```

  **C implementation:** [event.c:949](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=en#line-949)

  Source: [event.h:694](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-694) · [LMX adapter: net.lm2:16509](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16509) · [event.h:698](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-698) · [LMX adapter: net.lm2:16509](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16509)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_09bd217470e59479).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\base_get_features`](../../docs/core_catalog/bindings/net.lm2#L15792)

  Return a bitmask of the features implemented by an event base. This will be a bitwise OR of one or more of the values of event_method_feature

  **Call shape [`event_base_get_features`](../../docs/core_catalog/bindings/net.lm2#L15792):**

  ```lm2
  net\event\libevent\base_get_features(input_base)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  see: event_method_feature

  </details>

  **C implementation:** [event.c:564](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=en#line-564)

  Source: [event.h:576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-576) · [LMX adapter: net.lm2:15785](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15785) · [event.h:584](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-584) · [LMX adapter: net.lm2:15785](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15785)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_92c9cde96a6fb1d2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\base_get_max_events`](../../docs/core_catalog/bindings/net.lm2#L14240)

  Get the maximum number of events in a given event_base as specified in the flags.

  **Result:** the number of events specified in the flags

  **Call shape [`event_base_get_max_events`](../../docs/core_catalog/bindings/net.lm2#L14240):**

  ```lm2
  net\event\libevent\base_get_max_events(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [event.c:1315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=en#line-1315)

  Source: [event.h:443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-443) · [LMX adapter: net.lm2:14229](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14229) · [event.h:454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-454) · [LMX adapter: net.lm2:14229](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14229)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_2b7b0bbd45a3ad46).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\base_get_method`](../../docs/core_catalog/bindings/net.lm2#L15781)

  Get the kernel event notification mechanism used by Libevent.

  **Result:** a string identifying the kernel event mechanism (kqueue, epoll, etc.)

  **Call shape [`event_base_get_method`](../../docs/core_catalog/bindings/net.lm2#L15781):**

  ```lm2
  net\event\libevent\base_get_method(input_arg1)
  ```

  **C implementation:** [event.c:1835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=en#line-1835)

  Source: [event.h:375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-375) · [LMX adapter: net.lm2:15774](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15774) · [event.h:382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-382) · [LMX adapter: net.lm2:15774](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15774)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_59469cea266f6a57).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\base_get_npriorities`](../../docs/core_catalog/bindings/net.lm2#L16589)

  Get the number of different event priorities.

  **Result:** Number of different event priorities

  **Call shape [`event_base_get_npriorities`](../../docs/core_catalog/bindings/net.lm2#L16589):**

  ```lm2
  net\event\libevent\base_get_npriorities(input_eb)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  see: event_base_priority_init()

  </details>

  **C implementation:** [event.c:1280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=en#line-1280)

  Source: [event.h:1471](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-1471) · [LMX adapter: net.lm2:16582](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16582) · [event.h:1479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-1479) · [LMX adapter: net.lm2:16582](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16582)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_908f177a39f2cda5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\base_get_num_events`](../../docs/core_catalog/bindings/net.lm2#L14224)

  Gets the number of events in event_base, as specified in the flags.

  **Result:** the number of events specified in the flags

  **Call shape [`event_base_get_num_events`](../../docs/core_catalog/bindings/net.lm2#L14224):**

  ```lm2
  net\event\libevent\base_get_num_events(input_arg1 input_arg2)
  ```

  <a id="worked-capi_f39065169f2b00fa"></a>
  **LMX example · `event_base_get_num_events`**

  Compare the result of `base_get_num_events` with a threshold of 16, including the boundary.

  ```lm2
  int:
      measured := net\event\libevent\base_get_num_events(inputStructEventBase1 inputUint2)
      atLeast16 := measured >= 16
  ```

  The test is false for 15 and true for 16. The measured value remains available.

  <details>
  <summary>Details from the library documentation</summary>

  Since event base has some internal events added to make some of its
  functionalities work, EVENT_BASE_COUNT_ADDED may return more than the
  number of events you added using event_add().

  If you pass EVENT_BASE_COUNT_ACTIVE and EVENT_BASE_COUNT_ADDED together, an
  active event will be counted twice. However, this might not be the case in
  future libevent versions.  The return value is an indication of the work
  load, but the user shouldn't rely on the exact value as this may change in
  the future.

  </details>

  **C implementation:** [event.c:1294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=en#line-1294)

  Source: [event.h:422](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-422) · [LMX adapter: net.lm2:14215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14215) · [event.h:441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-441) · [LMX adapter: net.lm2:14215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14215)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_f39065169f2b00fa).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\base_get_running_event`](../../docs/core_catalog/bindings/net.lm2#L16555)

  If called from within the callback for an event, returns that event.

  **Call shape [`event_base_get_running_event`](../../docs/core_catalog/bindings/net.lm2#L16555):**

  ```lm2
  net\event\libevent\base_get_running_event(input_base)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The behavior of this function is not defined when called from outside the
  callback function for an event.

  </details>

  **C implementation:** [event.c:2208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=en#line-2208)

  Source: [event.h:1309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-1309) · [LMX adapter: net.lm2:16549](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16549) · [event.h:1316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-1316) · [LMX adapter: net.lm2:16549](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16549)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_6dda938c70b4c28b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\base_gettimeofday_cached`](../../docs/core_catalog/bindings/net.lm2#L14210)

  Sets 'tv' to the current time (as returned by gettimeofday()), looking at the cached value in 'base' if possible, and calling gettimeofday() or clock_gettime() as appropriate if there is no cached time.

  **Call shape [`event_base_gettimeofday_cached`](../../docs/core_catalog/bindings/net.lm2#L14210):**

  ```lm2
  net\event\libevent\base_gettimeofday_cached(input_base input_tv)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Generally, this value will only be cached while actually
  processing event callbacks, and may be very inaccurate if your
  callbacks take a long time to execute.

  Returns 0 on success, negative on failure.

  </details>

  **C implementation:** [event.c:438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=en#line-438)

  Source: [event.h:1621](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-1621) · [LMX adapter: net.lm2:14201](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14201) · [event.h:1633](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-1633) · [LMX adapter: net.lm2:14201](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14201)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_1076e3ce8a395c35).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\base_got_break`](../../docs/core_catalog/bindings/net.lm2#L16484)

  Checks if the event loop was told to abort immediately by event_base_loopbreak().

  **Result:** true if event_base_loopbreak() was called on this event base,
  or 0 otherwise

  **Call shape [`event_base_got_break`](../../docs/core_catalog/bindings/net.lm2#L16484):**

  ```lm2
  net\event\libevent\base_got_break(input_arg1)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function will return true for an event_base at every point after
  event_base_loopbreak() is called, until the event loop is next entered.

  see: event_base_loopbreak()
  see: event_base_got_exit()

  </details>

  **C implementation:** [event.c:1909](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=en#line-1909)

  Source: [event.h:897](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-897) · [LMX adapter: net.lm2:16470](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16470) · [event.h:910](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-910) · [LMX adapter: net.lm2:16470](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16470)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_f4c02001c59e8b83).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\base_got_exit`](../../docs/core_catalog/bindings/net.lm2#L16491)

  Checks if the event loop was told to exit by event_base_loopexit().

  **Result:** true if event_base_loopexit() was called on this event base,
  or 0 otherwise

  **Call shape [`event_base_got_exit`](../../docs/core_catalog/bindings/net.lm2#L16491):**

  ```lm2
  net\event\libevent\base_got_exit(input_arg1)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function will return true for an event_base at every point after
  event_loopexit() is called, until the event loop is next entered.

  see: event_base_loopexit()
  see: event_base_got_break()

  </details>

  **C implementation:** [event.c:1919](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=en#line-1919)

  Source: [event.h:882](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-882) · [LMX adapter: net.lm2:16470](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16470) · [event.h:895](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-895) · [LMX adapter: net.lm2:16470](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16470)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_31fd4ec49747bbb6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\base_loop`](../../docs/core_catalog/bindings/net.lm2#L13985)

  Wait for events to become active, and run their callbacks.

  **Result:** 0 if successful, -1 if an error occurred, or 1 if we exited because
  no events were pending or active.

  **Call shape [`event_base_loop`](../../docs/core_catalog/bindings/net.lm2#L13985):**

  ```lm2
  net\event\libevent\base_loop(input_arg1 input_arg2)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This is a more flexible version of event_base_dispatch().

  By default, this loop will run the event base until either there are no more
  pending or active events, or until something calls event_base_loopbreak() or
  event_base_loopexit().  You can override this behavior with the 'flags'
  argument.

  see: event_base_loopexit(), event_base_dispatch(), EVLOOP_ONCE,
  EVLOOP_NONBLOCK

  </details>

  **C implementation:** [event.c:1937](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=en#line-1937)

  Source: [event.h:807](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-807) · [LMX adapter: net.lm2:13976](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-13976) · [event.h:826](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-826) · [LMX adapter: net.lm2:13976](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-13976)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_078414b9fe964ae4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\base_loopbreak`](../../docs/core_catalog/bindings/net.lm2#L16498)

  Abort the active event_base_loop() immediately.

  **Result:** 0 if successful, or -1 if an error occurred

  **Call shape [`event_base_loopbreak`](../../docs/core_catalog/bindings/net.lm2#L16498):**

  ```lm2
  net\event\libevent\base_loopbreak(input_arg1)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  event_base_loop() will abort the loop after the next event is completed;
  event_base_loopbreak() is typically invoked from this event's callback.
  This behavior is analogous to the "break;" statement.

  Subsequent invocations of event_base_loop() will proceed normally.

  see: event_base_loopexit()

  </details>

  **C implementation:** [event.c:1871](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=en#line-1871)

  Source: [event.h:846](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-846) · [LMX adapter: net.lm2:16470](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16470) · [event.h:860](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-860) · [LMX adapter: net.lm2:16470](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16470)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_484f1091a0b8b1ba).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\base_loopcontinue`](../../docs/core_catalog/bindings/net.lm2#L16505)

  Tell the active event_base_loop() to scan for new events immediately.

  **Result:** 0 if successful, or -1 if an error occurred

  **Call shape [`event_base_loopcontinue`](../../docs/core_catalog/bindings/net.lm2#L16505):**

  ```lm2
  net\event\libevent\base_loopcontinue(input_arg1)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Calling this function makes the currently active event_base_loop()
  start the loop over again (scanning for new events) after the current
  event callback finishes.  If the event loop is not running, this
  function has no effect.

  event_base_loopbreak() is typically invoked from this event's callback.
  This behavior is analogous to the "continue;" statement.

  Subsequent invocations of event loop will proceed normally.

  see: event_base_loopbreak()

  </details>

  **C implementation:** [event.c:1890](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=en#line-1890)

  Source: [event.h:862](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-862) · [LMX adapter: net.lm2:16470](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16470) · [event.h:880](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-880) · [LMX adapter: net.lm2:16470](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16470)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_cfa33e90186fe5db).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\base_loopexit`](../../docs/core_catalog/bindings/net.lm2#L14079)

  Exit the event loop after the specified time

  **Result:** 0 if successful, or -1 if an error occurred

  **Call shape [`event_base_loopexit`](../../docs/core_catalog/bindings/net.lm2#L14079):**

  ```lm2
  net\event\libevent\base_loopexit(input_arg1 input_arg2)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The next event_base_loop() iteration after the given timer expires will
  complete normally (handling all queued events) then exit without
  blocking for events again.

  Subsequent invocations of event_base_loop() will proceed normally.

  see: event_base_loopbreak()

  </details>

  **C implementation:** [event.c:1858](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=en#line-1858)

  Source: [event.h:828](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-828) · [LMX adapter: net.lm2:14069](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14069) · [event.h:844](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-844) · [LMX adapter: net.lm2:14069](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14069)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_6198be5e3c1b5d10).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\base_new`](../../docs/core_catalog/bindings/net.lm2#L15552)

  Create and return a new event_base to use with the rest of Libevent.

  **Result:** a new event_base on success, or NULL on failure.

  **Call shape [`event_base_new`](../../docs/core_catalog/bindings/net.lm2#L15552):**

  ```lm2
  net\event\libevent\base_new()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  see: event_base_free(), event_base_new_with_config()

  </details>

  **C implementation:** [event.c:520](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=en#line-520)

  Source: [event.h:336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-336) · [LMX adapter: net.lm2:15545](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15545) · [event.h:344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-344) · [LMX adapter: net.lm2:15545](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15545)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_085861865ad929fa).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\base_new_with_config`](../../docs/core_catalog/bindings/net.lm2#L15806)

  Initialize the event API.

  **Result:** an initialized event_base that can be used to registering events,
  or NULL if no event base can be created with the requested event_config.

  **Call shape [`event_base_new_with_config`](../../docs/core_catalog/bindings/net.lm2#L15806):**

  ```lm2
  net\event\libevent\base_new_with_config(input_arg1)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Use event_base_new_with_config() to initialize a new event base, taking
  the specified configuration under consideration.  The configuration object
  can currently be used to avoid certain event notification mechanisms.

  see: event_base_new(), event_base_free(), event_init(), event_assign()

  </details>

  **C implementation:** [event.c:605](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=en#line-605)

  Source: [event.h:665](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-665) · [LMX adapter: net.lm2:15797](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15797) · [event.h:678](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-678) · [LMX adapter: net.lm2:15797](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15797)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_ee64172afe9db741).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\base_once`](../../docs/core_catalog/bindings/net.lm2#L13951)

  Schedule a one-time event

  **Result:** 0 if successful, or -1 if an error occurred

  **Call shape [`event_base_once`](../../docs/core_catalog/bindings/net.lm2#L13951):**

  ```lm2
  net\event\libevent\base_once(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The function event_base_once() is similar to event_new().  However, it
  schedules a callback to be called exactly once, and does not require the
  caller to prepare an event structure.

  Note that in Libevent 2.0 and earlier, if the event is never triggered, the
  internal memory used to hold it will never be freed.  In Libevent 2.1,
  the internal memory will get freed by event_base_free() if the event
  is never triggered.  The 'arg' value, however, will not get freed in either
  case--you'll need to free that on your own if you want it to go away.

  </details>

  **C implementation:** [event.c:2065](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=en#line-2065)

  Source: [event.h:1184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-1184) · [LMX adapter: net.lm2:13934](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-13934) · [event.h:1209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-1209) · [LMX adapter: net.lm2:13934](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-13934)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_cc31fc81ea9fdc12).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\base_priority_init`](../../docs/core_catalog/bindings/net.lm2#L13993)

  Set the number of different event priorities

  **Result:** 0 if successful, or -1 if an error occurred

  **Call shape [`event_base_priority_init`](../../docs/core_catalog/bindings/net.lm2#L13993):**

  ```lm2
  net\event\libevent\base_priority_init(input_arg1 input_arg2)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  By default Libevent schedules all active events with the same priority.
  However, some time it is desirable to process some events with a higher
  priority than others.  For that reason, Libevent supports strict priority
  queues.  Active events with a lower priority are always processed before
  events with a higher priority.

  The number of different priorities can be set initially with the
  event_base_priority_init() function.  This function should be called
  before the first call to event_base_dispatch().  The
  event_priority_set() function can be used to assign a priority to an
  event.  By default, Libevent assigns the middle priority to all events
  unless their priority is explicitly set.

  Note that urgent-priority events can starve less-urgent events: after
  running all urgent-priority callbacks, Libevent checks for more urgent
  events again, before running less-urgent events.  Less-urgent events
  will not have their callbacks run until there are no events more urgent
  than them that want to be active.

  see: event_priority_set()

  </details>

  **C implementation:** [event.c:1240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=en#line-1240)

  Source: [event.h:1441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-1441) · [LMX adapter: net.lm2:13976](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-13976) · [event.h:1469](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-1469) · [LMX adapter: net.lm2:13976](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-13976)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_3477461d34689354).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\base_set`](../../docs/core_catalog/bindings/net.lm2#L14184)

  Associate a different event base with an event.

  **Result:** 0 on success, -1 on failure.

  **Call shape [`event_base_set`](../../docs/core_catalog/bindings/net.lm2#L14184):**

  ```lm2
  net\event\libevent\base_set(input_arg1 input_arg2)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The event to be associated must not be currently active or pending.

  </details>

  **C implementation:** [event.c:2178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=en#line-2178)

  Source: [event.h:777](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-777) · [LMX adapter: net.lm2:14175](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14175) · [event.h:787](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-787) · [LMX adapter: net.lm2:14175](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14175)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_fcecdccc8b9e7b79).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\base_update_cache_time`](../../docs/core_catalog/bindings/net.lm2#L16531)

  Update cached_tv in the 'base' to the current time

  **Result:** 0 on success, -1 on failure

  **Call shape [`event_base_update_cache_time`](../../docs/core_catalog/bindings/net.lm2#L16531):**

  ```lm2
  net\event\libevent\base_update_cache_time(input_base)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  You can use this function is useful for selectively increasing
  the accuracy of the cached time value in 'base' during callbacks
  that take a long time to execute.

  This function has no effect if the base is currently not in its
  event loop, or if timeval caching is disabled via
  EVENT_BASE_FLAG_NO_CACHE_TIME.

  </details>

  **C implementation:** [event.c:475](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=en#line-475)

  Source: [event.h:1636](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-1636) · [LMX adapter: net.lm2:16524](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16524) · [event.h:1649](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-1649) · [LMX adapter: net.lm2:16524](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16524)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_3ab997edb248fb3a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

### Errors and capabilities

Error codes and text describe operation outcomes; capability information helps select a supported form.

| Arguments | Purpose and use |
| --- | --- |
| `evbuf`, `buf`, `src`, `dst`, `tag`, `need_tag`, `ptag` | Marshal appends a record with tag to evbuf/buf. Unmarshal reads src/evbuf, checks need_tag or returns ptag, and transfers payload into dst. |
| `data`, `len`, `number`, `integer`, `string`, `pinteger`, `pstring`, `plength` | Marshal reads data/number/integer/string; unmarshal writes data/pinteger/pstring. Len counts bytes. Plength receives record length or payload length according to the query. |
| `base`, `cbs`, `id_fn` | Base is the loop made notifiable across threads. Cbs supplies lock/condition callbacks; id_fn returns the current thread ID. |
| `str1`, `str2`, `n`, `s`, `endptr` | Strcasecmp/strncasecmp compares strings ignoring ASCII case; n limits length. Strtoll reads a number from s and returns the ending position through endptr; its base selects the radix. |
| `date`, `datelen`, `tm`, `err`, `buflen`, `format`, `varargs`, `ap` | Date receives RFC1123 text for tm within datelen bytes. Snprintf/vsnprintf formats into buf with buflen-byte capacity; format and its arguments supply content. Err is a resolver error code. |

- [`net\event\evtag_consume`](../../docs/core_catalog/bindings/net.lm2#L16250)

  **Call shape [`evtag_consume`](../../docs/core_catalog/bindings/net.lm2#L16250):**

  ```lm2
  net\event\libevent\evtag_consume(input_evbuf)
  ```

  **C implementation:** [event_tagging.c:459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent_tagging.c&lang=en#line-459)

  Source: [tag.h:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Ftag.h&lang=en#line-123) · [LMX adapter: net.lm2:16245](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16245)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_a2cba449e9673969).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evtag_encode_int`](../../docs/core_catalog/bindings/net.lm2#L12741)

  Encode an integer and store it in an evbuffer.

  **Call shape [`evtag_encode_int`](../../docs/core_catalog/bindings/net.lm2#L12741):**

  ```lm2
  net\event\libevent\evtag_encode_int(input_evbuf input_number)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  We encode integers by nybbles; the first nibble contains the number
  of significant nibbles - 1;  this allows us to encode up to 64-bit
  integers.  This function is byte-order independent.

  </details>

  **C implementation:** [event_tagging.c:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent_tagging.c&lang=en#line-157)

  Source: [tag.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Ftag.h&lang=en#line-83) · [LMX adapter: net.lm2:12734](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-12734) · [tag.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Ftag.h&lang=en#line-94) · [LMX adapter: net.lm2:12734](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-12734)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_b7cd4437c24492f5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evtag_encode_int64`](../../docs/core_catalog/bindings/net.lm2#L12927)

  **Call shape [`evtag_encode_int64`](../../docs/core_catalog/bindings/net.lm2#L12927):**

  ```lm2
  net\event\libevent\evtag_encode_int64(input_evbuf input_number)
  ```

  **C implementation:** [event_tagging.c:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent_tagging.c&lang=en#line-165)

  Source: [tag.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Ftag.h&lang=en#line-96) · [LMX adapter: net.lm2:12921](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-12921)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_1b1a87f01fbe8f37).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evtag_init`](../../docs/core_catalog/bindings/net.lm2#L15620)

  Marshaling tagged data - We assume that all tags are inserted in their numeric order - so that unknown tags will always be higher than the known ones - and we can just ignore the end of an event buffer.

  **Call shape [`evtag_init`](../../docs/core_catalog/bindings/net.lm2#L15620):**

  ```lm2
  net\event\libevent\evtag_init()
  ```

  **C implementation:** [event_tagging.c:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent_tagging.c&lang=en#line-106)

  Source: [tag.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Ftag.h&lang=en#line-55) · [LMX adapter: net.lm2:15600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15600) · [tag.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Ftag.h&lang=en#line-62) · [LMX adapter: net.lm2:15600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15600)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_a73f5289c9bd4bbe).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evtag_marshal`](../../docs/core_catalog/bindings/net.lm2#L12770)

  Marshal a data type, the general format is as follows:

  **Call shape [`evtag_marshal`](../../docs/core_catalog/bindings/net.lm2#L12770):**

  ```lm2
  net\event\libevent\evtag_marshal(input_evbuf input_tag input_data input_len)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  tag number: one byte; length: var bytes; payload: var bytes

  </details>

  **C implementation:** [event_tagging.c:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent_tagging.c&lang=en#line-262)

  Source: [event_tagging.c:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent_tagging.c&lang=en#line-255) · [tag.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Ftag.h&lang=en#line-77) · [LMX adapter: net.lm2:12759](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-12759)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_9ffa2d161d62a649).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evtag_marshal_int`](../../docs/core_catalog/bindings/net.lm2#L12783)

  Marshaling for integers

  **Call shape [`evtag_marshal_int`](../../docs/core_catalog/bindings/net.lm2#L12783):**

  ```lm2
  net\event\libevent\evtag_marshal_int(input_evbuf input_tag input_integer)
  ```

  **C implementation:** [event_tagging.c:282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent_tagging.c&lang=en#line-282)

  Source: [event_tagging.c:280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent_tagging.c&lang=en#line-280) · [tag.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Ftag.h&lang=en#line-99) · [LMX adapter: net.lm2:12775](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-12775)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_205b92e1bfef11a5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evtag_marshal_int64`](../../docs/core_catalog/bindings/net.lm2#L12796)

  **Call shape [`evtag_marshal_int64`](../../docs/core_catalog/bindings/net.lm2#L12796):**

  ```lm2
  net\event\libevent\evtag_marshal_int64(input_evbuf input_tag input_integer)
  ```

  **C implementation:** [event_tagging.c:293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent_tagging.c&lang=en#line-293)

  Source: [tag.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Ftag.h&lang=en#line-102) · [LMX adapter: net.lm2:12788](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-12788)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_583aff84de5e9be8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evtag_marshal_string`](../../docs/core_catalog/bindings/net.lm2#L12754)

  **Call shape [`evtag_marshal_string`](../../docs/core_catalog/bindings/net.lm2#L12754):**

  ```lm2
  net\event\libevent\evtag_marshal_string(input_buf input_tag input_string)
  ```

  **C implementation:** [event_tagging.c:305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent_tagging.c&lang=en#line-305)

  Source: [tag.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Ftag.h&lang=en#line-106) · [LMX adapter: net.lm2:12746](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-12746)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_9c1736aaab7c3899).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evtag_payload_length`](../../docs/core_catalog/bindings/net.lm2#L13154)

  **Call shape [`evtag_payload_length`](../../docs/core_catalog/bindings/net.lm2#L13154):**

  ```lm2
  net\event\libevent\evtag_payload_length(input_evbuf input_plength)
  ```

  **C implementation:** [event_tagging.c:425](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent_tagging.c&lang=en#line-425)

  Source: [tag.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Ftag.h&lang=en#line-121) · [LMX adapter: net.lm2:13147](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-13147)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_396d7e2fcea19f09).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evtag_peek`](../../docs/core_catalog/bindings/net.lm2#L13171)

  **Call shape [`evtag_peek`](../../docs/core_catalog/bindings/net.lm2#L13171):**

  ```lm2
  net\event\libevent\evtag_peek(input_evbuf input_ptag)
  ```

  **C implementation:** [event_tagging.c:401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent_tagging.c&lang=en#line-401)

  Source: [tag.h:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Ftag.h&lang=en#line-117) · [LMX adapter: net.lm2:13164](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-13164)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_e67709c695dad17d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evtag_peek_length`](../../docs/core_catalog/bindings/net.lm2#L13160)

  **Call shape [`evtag_peek_length`](../../docs/core_catalog/bindings/net.lm2#L13160):**

  ```lm2
  net\event\libevent\evtag_peek_length(input_evbuf input_plength)
  ```

  **C implementation:** [event_tagging.c:407](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent_tagging.c&lang=en#line-407)

  Source: [tag.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Ftag.h&lang=en#line-119) · [LMX adapter: net.lm2:13147](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-13147)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_ac889936f575ba73).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evtag_unmarshal`](../../docs/core_catalog/bindings/net.lm2#L13194)

  Reads the data type from an event buffer

  **Call shape [`evtag_unmarshal`](../../docs/core_catalog/bindings/net.lm2#L13194):**

  ```lm2
  net\event\libevent\evtag_unmarshal(input_src input_ptag input_dst)
  ```

  **C implementation:** [event_tagging.c:472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent_tagging.c&lang=en#line-472)

  Source: [event_tagging.c:469](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent_tagging.c&lang=en#line-469) · [tag.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Ftag.h&lang=en#line-114) · [LMX adapter: net.lm2:13184](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-13184)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_7ed65270cfd88c85).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evtag_unmarshal_fixed`](../../docs/core_catalog/bindings/net.lm2#L12813)

  Unmarshal a fixed length tag

  **Call shape [`evtag_unmarshal_fixed`](../../docs/core_catalog/bindings/net.lm2#L12813):**

  ```lm2
  net\event\libevent\evtag_unmarshal_fixed(input_src input_need_tag input_data input_len)
  ```

  **C implementation:** [event_tagging.c:544](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent_tagging.c&lang=en#line-544)

  Source: [event_tagging.c:541](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent_tagging.c&lang=en#line-541) · [tag.h:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Ftag.h&lang=en#line-133) · [LMX adapter: net.lm2:12801](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-12801)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_aaa3fafd20049ab4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evtag_unmarshal_header`](../../docs/core_catalog/bindings/net.lm2#L13179)

  Unmarshals the header and returns the length of the payload

  **Result:** -1 on failure or the number of bytes in the remaining payload.

  **Call shape [`evtag_unmarshal_header`](../../docs/core_catalog/bindings/net.lm2#L13179):**

  ```lm2
  net\event\libevent\evtag_unmarshal_header(input_evbuf input_ptag)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Returns an error if the payload length is above INT_MAX.

  just unmarshals the header and returns the length of the remaining data

  </details>

  **C implementation:** [event_tagging.c:443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent_tagging.c&lang=en#line-443)

  Source: [event_tagging.c:440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent_tagging.c&lang=en#line-440) · [tag.h:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Ftag.h&lang=en#line-64) · [LMX adapter: net.lm2:13164](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-13164)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_6362a3562a053ec0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evtag_unmarshal_int`](../../docs/core_catalog/bindings/net.lm2#L12828)

  Marshaling for integers

  **Call shape [`evtag_unmarshal_int`](../../docs/core_catalog/bindings/net.lm2#L12828):**

  ```lm2
  net\event\libevent\evtag_unmarshal_int(input_evbuf input_need_tag input_pinteger)
  ```

  **C implementation:** [event_tagging.c:490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent_tagging.c&lang=en#line-490)

  Source: [event_tagging.c:487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent_tagging.c&lang=en#line-487) · [tag.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Ftag.h&lang=en#line-126) · [LMX adapter: net.lm2:12818](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-12818)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_a2d7f8083964ed9e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evtag_unmarshal_int64`](../../docs/core_catalog/bindings/net.lm2#L12842)

  **Call shape [`evtag_unmarshal_int64`](../../docs/core_catalog/bindings/net.lm2#L12842):**

  ```lm2
  net\event\libevent\evtag_unmarshal_int64(input_evbuf input_need_tag input_pinteger)
  ```

  **C implementation:** [event_tagging.c:516](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent_tagging.c&lang=en#line-516)

  Source: [tag.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Ftag.h&lang=en#line-129) · [LMX adapter: net.lm2:12833](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-12833)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_a43c772f8437fa95).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evtag_unmarshal_string`](../../docs/core_catalog/bindings/net.lm2#L12856)

  **Call shape [`evtag_unmarshal_string`](../../docs/core_catalog/bindings/net.lm2#L12856):**

  ```lm2
  net\event\libevent\evtag_unmarshal_string(input_evbuf input_need_tag input_pstring)
  ```

  **C implementation:** [event_tagging.c:563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent_tagging.c&lang=en#line-563)

  Source: [tag.h:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Ftag.h&lang=en#line-137) · [LMX adapter: net.lm2:12847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-12847)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_2abf4d6ab3cef78f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evthread_enable_lock_debugging`](../../docs/core_catalog/bindings/net.lm2#L15627)

  Enable debugging wrappers around the current lock callbacks. If Libevent makes one of several common locking errors, exit with an assertion failure.

  **Call shape [`evthread_enable_lock_debugging`](../../docs/core_catalog/bindings/net.lm2#L15627):**

  ```lm2
  net\event\libevent\evthread_enable_lock_debugging()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If you're going to call this function, you must do so before any locks are
  allocated.

  </details>

  **C implementation:** [evthread.c:318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevthread.c&lang=en#line-318)

  Source: [thread.h:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fthread.h&lang=en#line-221) · [LMX adapter: net.lm2:15600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15600) · [thread.h:228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fthread.h&lang=en#line-228) · [LMX adapter: net.lm2:15600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15600)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_8b61b0d604a29379).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evthread_enable_lock_debuging`](../../docs/core_catalog/bindings/net.lm2#L15633)

  Old (misspelled) version: This is deprecated; use evthread_enable_log_debugging instead.

  **Call shape [`evthread_enable_lock_debuging`](../../docs/core_catalog/bindings/net.lm2#L15633):**

  ```lm2
  net\event\libevent\evthread_enable_lock_debuging()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  misspelled version for backward compatibility

  </details>

  **C implementation:** [evthread.c:312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevthread.c&lang=en#line-312)

  Source: [evthread.c:310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevthread.c&lang=en#line-310) · [thread.h:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fthread.h&lang=en#line-230) · [LMX adapter: net.lm2:15600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15600)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_47e9edb4d787db76).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evthread_make_base_notifiable`](../../docs/core_catalog/bindings/net.lm2#L16538)

  Make sure it's safe to tell an event base to wake up from another thread or a signal handler.

  **Result:** 0 on success, -1 on failure.

  **Call shape [`evthread_make_base_notifiable`](../../docs/core_catalog/bindings/net.lm2#L16538):**

  ```lm2
  net\event\libevent\evthread_make_base_notifiable(input_base)
  ```

  <a id="worked-capi_8fbd39dd6cbf1134"></a>
  **LMX example · `evthread_make_base_notifiable`**

  Check whether `evthread_make_base_notifiable` succeeded.

  ```lm2
  int:
      status := net\event\libevent\evthread_make_base_notifiable(base)
      succeeded := status = 0
  ```

  Success gives 1. On failure `status` retains the original diagnostic code.

  <details>
  <summary>Details from the library documentation</summary>

  You shouldn't need to call this by hand; configuring the base with thread
  support should be necessary and sufficient.

  </details>

  **C implementation:** [event.c:3632](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=en#line-3632)

  Source: [thread.h:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fthread.h&lang=en#line-238) · [LMX adapter: net.lm2:16524](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16524) · [thread.h:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fthread.h&lang=en#line-247) · [LMX adapter: net.lm2:16524](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16524)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_8fbd39dd6cbf1134).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evthread_set_condition_callbacks`](../../docs/core_catalog/bindings/net.lm2#L15918)

  Sets a group of functions that Libevent should use for condition variables. For full information on the required callback API, see the documentation for the individual members of evthread_condition_callbacks.

  **Call shape [`evthread_set_condition_callbacks`](../../docs/core_catalog/bindings/net.lm2#L15918):**

  ```lm2
  net\event\libevent\evthread_set_condition_callbacks(input_arg1)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Note that if you're using Windows or the Pthreads threading library, you
  probably shouldn't call this function; instead, use
  evthread_use_windows_threads() or evthread_use_pthreads() if you can.

  </details>

  **C implementation:** [evthread.c:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevthread.c&lang=en#line-136)

  Source: [thread.h:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fthread.h&lang=en#line-172) · [LMX adapter: net.lm2:15910](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15910) · [thread.h:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fthread.h&lang=en#line-181) · [LMX adapter: net.lm2:15910](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15910)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_a556fca136a85654).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evthread_set_id_callback`](../../docs/core_catalog/bindings/net.lm2#L11337)

  Sets the function for determining the thread id.

  **Call shape [`evthread_set_id_callback`](../../docs/core_catalog/bindings/net.lm2#L11337):**

  ```lm2
  net\event\libevent\evthread_set_id_callback(input_id_fn)
  ```

  **C implementation:** [evthread.c:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevthread.c&lang=en#line-72)

  Source: [thread.h:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fthread.h&lang=en#line-184) · [LMX adapter: net.lm2:11331](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11331) · [thread.h:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fthread.h&lang=en#line-192) · [LMX adapter: net.lm2:11331](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11331)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_709ef3674d9f9dea).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evthread_set_lock_callbacks`](../../docs/core_catalog/bindings/net.lm2#L15931)

  Sets a group of functions that Libevent should use for locking. For full information on the required callback API, see the documentation for the individual members of evthread_lock_callbacks.

  **Call shape [`evthread_set_lock_callbacks`](../../docs/core_catalog/bindings/net.lm2#L15931):**

  ```lm2
  net\event\libevent\evthread_set_lock_callbacks(input_arg1)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Note that if you're using Windows or the Pthreads threading library, you
  probably shouldn't call this function; instead, use
  evthread_use_windows_threads() or evthread_use_posix_threads() if you can.

  </details>

  **C implementation:** [evthread.c:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevthread.c&lang=en#line-93)

  Source: [thread.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fthread.h&lang=en#line-121) · [LMX adapter: net.lm2:15923](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15923) · [thread.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fthread.h&lang=en#line-130) · [LMX adapter: net.lm2:15923](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15923)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_2d81d102dbff6eb1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evthread_use_pthreads`](../../docs/core_catalog/bindings/net.lm2#L15493)

  Sets up Libevent for use with Pthreads locking and thread ID functions. Unavailable if Libevent is not build for use with pthreads. Requires libraries to link against Libevent_pthreads as well as Libevent.

  **Result:** 0 on success, -1 on failure.

  **Call shape [`evthread_use_pthreads`](../../docs/core_catalog/bindings/net.lm2#L15493):**

  ```lm2
  net\event\libevent\evthread_use_pthreads()
  ```

  **C implementation:** [evthread_pthread.c:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevthread_pthread.c&lang=en#line-164)

  Source: [thread.h:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fthread.h&lang=en#line-209) · [LMX adapter: net.lm2:15446](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15446) · [thread.h:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fthread.h&lang=en#line-215) · [LMX adapter: net.lm2:15446](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15446)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_092cf97bd2a20bdf).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evthread_use_windows_threads`](../../docs/core_catalog/bindings/net.lm2#L15501)

  Sets up Libevent for use with Windows builtin locking and thread ID functions. Unavailable if Libevent is not built for Windows.

  **Result:** 0 on success, -1 on failure.

  **Call shape [`evthread_use_windows_threads`](../../docs/core_catalog/bindings/net.lm2#L15501):**

  ```lm2
  net\event\libevent\evthread_use_windows_threads()
  ```

  **C implementation:** [evthread_win32.c:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevthread_win32.c&lang=en#line-300)

  Source: [thread.h:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fthread.h&lang=en#line-196) · [LMX adapter: net.lm2:15446](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15446) · [thread.h:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fthread.h&lang=en#line-201) · [LMX adapter: net.lm2:15446](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15446)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_4dbe4e7338806cf5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evutil_ascii_strcasecmp`](../../docs/core_catalog/bindings/net.lm2#L10393)

  As strcasecmp, but always compares the characters in locale-independent ASCII. That's useful if you're handling data in ASCII-based protocols.

  **Call shape [`evutil_ascii_strcasecmp`](../../docs/core_catalog/bindings/net.lm2#L10393):**

  ```lm2
  net\event\libevent\evutil_ascii_strcasecmp(input_str1 input_str2)
  ```

  **C implementation:** [evutil.c:2394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevutil.c&lang=en#line-2394)

  Source: [util.h:658](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Futil.h&lang=en#line-658) · [LMX adapter: net.lm2:10385](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-10385) · [util.h:662](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Futil.h&lang=en#line-662) · [LMX adapter: net.lm2:10385](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-10385)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_7a38afe9be0d1fcf).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evutil_ascii_strncasecmp`](../../docs/core_catalog/bindings/net.lm2#L11512)

  As strncasecmp, but always compares the characters in locale-independent ASCII. That's useful if you're handling data in ASCII-based protocols.

  **Call shape [`evutil_ascii_strncasecmp`](../../docs/core_catalog/bindings/net.lm2#L11512):**

  ```lm2
  net\event\libevent\evutil_ascii_strncasecmp(input_str1 input_str2 input_n)
  ```

  **C implementation:** [evutil.c:2408](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevutil.c&lang=en#line-2408)

  Source: [util.h:663](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Futil.h&lang=en#line-663) · [LMX adapter: net.lm2:11502](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11502) · [util.h:667](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Futil.h&lang=en#line-667) · [LMX adapter: net.lm2:11502](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11502)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_83d0fce86cd0ec42).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evutil_date_rfc1123`](../../docs/core_catalog/bindings/net.lm2#L11975)

  Format a date string using RFC 1123 format (used in HTTP). If `tm` is NULL, current system's time will be used. The number of characters written will be returned. One should check if the return value is smaller than `datelen` to check if the result is truncated or not.

  **Call shape [`evutil_date_rfc1123`](../../docs/core_catalog/bindings/net.lm2#L11975):**

  ```lm2
  net\event\libevent\evutil_date_rfc1123(input_date input_datelen input_tm)
  ```

  **C implementation:** [evutil_time.c:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevutil_time.c&lang=en#line-184)

  Source: [util.h:334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Futil.h&lang=en#line-334) · [LMX adapter: net.lm2:11963](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11963) · [util.h:341](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Futil.h&lang=en#line-341) · [LMX adapter: net.lm2:11963](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11963)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_91ea42019e662938).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evutil_gai_strerror`](../../docs/core_catalog/bindings/net.lm2#L11444)

  **Call shape [`evutil_gai_strerror`](../../docs/core_catalog/bindings/net.lm2#L11444):**

  ```lm2
  net\event\libevent\evutil_gai_strerror(input_err)
  ```

  **C implementation:** [evutil.c:1640](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevutil.c&lang=en#line-1640)

  Source: [util.h:816](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Futil.h&lang=en#line-816) · [LMX adapter: net.lm2:11432](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11432)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_6270ba290809579f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evutil_snprintf`](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_ea967dcaf7a05d6e)

  Replacement for snprintf to get consistent behavior on platforms for which the return value of snprintf does not conform to C99.

  **Call form `evutil_snprintf`:** variadic arguments require a finite typed specialization

  **C implementation:** [evutil.c:1859](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevutil.c&lang=en#line-1859)

  Source: [util.h:593](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Futil.h&lang=en#line-593) · [LMX description: network_extra_libevent.lmx:629](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnetwork_extra_libevent.lmx&lang=en#line-629) · [util.h:597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Futil.h&lang=en#line-597) · [LMX description: network_extra_libevent.lmx:629](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnetwork_extra_libevent.lmx&lang=en#line-629)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_ea967dcaf7a05d6e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evutil_strtoll`](../../docs/core_catalog/bindings/net.lm2#L11615)

  Parse a 64-bit value from a string. Arguments are as for strtol.

  **Call shape [`evutil_strtoll`](../../docs/core_catalog/bindings/net.lm2#L11615):**

  ```lm2
  net\event\libevent\evutil_strtoll(input_s input_endptr input_base)
  ```

  **C implementation:** [evutil.c:465](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevutil.c&lang=en#line-465)

  Source: [util.h:580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Futil.h&lang=en#line-580) · [LMX adapter: net.lm2:11605](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11605) · [util.h:582](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Futil.h&lang=en#line-582) · [LMX adapter: net.lm2:11605](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11605)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_b0a116c36fc022a4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evutil_vsnprintf`](../../docs/core_catalog/bindings/net.lm2#L11993)

  Replacement for vsnprintf to get consistent behavior on platforms for which the return value of snprintf does not conform to C99.

  **Call shape [`evutil_vsnprintf`](../../docs/core_catalog/bindings/net.lm2#L11993):**

  ```lm2
  net\event\libevent\evutil_vsnprintf(input_buf input_buflen input_format input_ap)
  ```

  **C implementation:** [evutil.c:1870](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevutil.c&lang=en#line-1870)

  Source: [util.h:602](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Futil.h&lang=en#line-602) · [LMX adapter: net.lm2:11980](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11980) · [util.h:606](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Futil.h&lang=en#line-606) · [LMX adapter: net.lm2:11980](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11980)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_b363b678e23e8c46).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

### Timers and time

A timer schedules handling after an interval; time queries help determine the next step.

| Arguments | Purpose and use |
| --- | --- |
| `timer`, `flags` | Timer is the monotonic-clock object; flags selects the requested time-source behavior. |
| `tv`, `tz` | Gettimeofday writes the current time into tv; pass NULL for tz. |

- [`net\event\evutil_configure_monotonic_time`](../../docs/core_catalog/bindings/net.lm2#L15338)

  Set up a struct evutil_monotonic_timer; flags can include EV_MONOT_PRECISE and EV_MONOT_FALLBACK.

  **Call shape [`evutil_configure_monotonic_time`](../../docs/core_catalog/bindings/net.lm2#L15338):**

  ```lm2
  net\event\libevent\evutil_configure_monotonic_time(input_timer input_flags)
  ```

  <a id="worked-capi_bce747e11186a060"></a>
  **LMX example · `evutil_configure_monotonic_time`**

  Compare the result of `evutil_configure_monotonic_time` with a reference value `expected` of the same type.

  ```lm2
  int:
      observed := net\event\libevent\evutil_configure_monotonic_time(timer flags)
      matches := observed = expected
  ```

  The call runs once. On a mismatch both the actual and expected values remain available.

  <details>
  <summary>Details from the library documentation</summary>

  Set up a struct evutil_monotonic_timer for initial use

  </details>

  **C implementation:** [evutil_time.c:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevutil_time.c&lang=en#line-279)

  Source: [evutil_time.c:275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevutil_time.c&lang=en#line-275) · [util.h:357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Futil.h&lang=en#line-357) · [LMX adapter: net.lm2:15329](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15329)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_bce747e11186a060).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evutil_gettimeofday`](../../docs/core_catalog/bindings/net.lm2#L15367)

  **Call shape [`evutil_gettimeofday`](../../docs/core_catalog/bindings/net.lm2#L15367):**

  ```lm2
  net\event\libevent\evutil_gettimeofday(input_tv input_tz)
  ```

  **C implementation:** [evutil_time.c:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevutil_time.c&lang=en#line-72)

  Source: [util.h:590](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Futil.h&lang=en#line-590) · [LMX adapter: net.lm2:15360](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15360)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_c6c93794ab16fb9c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

### Connection and its state

Creation, address binding and connect or listen prepare a connection for communication.

| Arguments | Purpose and use |
| --- | --- |
| `af`, `src`, `dst`, `len`, `indexp` | Ntop reads binary src and writes text into dst with len-byte capacity. Pton does the reverse; af selects IPv4/IPv6. Pton_scope also returns the interface index through indexp. |
| `str`, `out`, `outlen`, `sa1`, `sa2`, `include_port` | Parse_sockaddr_port reads str and fills out; outlen supplies capacity and receives the address size. Compare compares sa1/sa2, including the port when include_port is set. |

- [`net\event\evutil_inet_ntop`](../../docs/core_catalog/bindings/net.lm2#L11830)

  Replacement for inet_ntop for platforms which lack it.

  **Call shape [`evutil_inet_ntop`](../../docs/core_catalog/bindings/net.lm2#L11830):**

  ```lm2
  net\event\libevent\evutil_inet_ntop(input_af input_src input_dst input_len)
  ```

  **C implementation:** [evutil.c:1897](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevutil.c&lang=en#line-1897)

  Source: [util.h:612](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Futil.h&lang=en#line-612) · [LMX adapter: net.lm2:11818](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11818) · [util.h:614](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Futil.h&lang=en#line-614) · [LMX adapter: net.lm2:11818](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11818)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_83122e5f5e694a8f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evutil_inet_pton`](../../docs/core_catalog/bindings/net.lm2#L11796)

  Replacement for inet_pton for platforms which lack it.

  **Call shape [`evutil_inet_pton`](../../docs/core_catalog/bindings/net.lm2#L11796):**

  ```lm2
  net\event\libevent\evutil_inet_pton(input_af input_src input_dst)
  ```

  **C implementation:** [evutil.c:2029](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevutil.c&lang=en#line-2029)

  Source: [util.h:621](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Futil.h&lang=en#line-621) · [LMX adapter: net.lm2:11786](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11786) · [util.h:623](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Futil.h&lang=en#line-623) · [LMX adapter: net.lm2:11786](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11786)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_0f48d0187b6062ec).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evutil_inet_pton_scope`](../../docs/core_catalog/bindings/net.lm2#L11813)

  Variation of inet_pton that also parses IPv6 scopes. Public for unit tests. No reason to call this directly.

  **Call shape [`evutil_inet_pton_scope`](../../docs/core_catalog/bindings/net.lm2#L11813):**

  ```lm2
  net\event\libevent\evutil_inet_pton_scope(input_af input_src input_dst input_indexp)
  ```

  **C implementation:** [evutil.c:1993](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevutil.c&lang=en#line-1993)

  Source: [util.h:615](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Futil.h&lang=en#line-615) · [LMX adapter: net.lm2:11801](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11801) · [util.h:619](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Futil.h&lang=en#line-619) · [LMX adapter: net.lm2:11801](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11801)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_8b3421b0ba1e7d23).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evutil_parse_sockaddr_port`](../../docs/core_catalog/bindings/net.lm2#L11656)

  Parse an IPv4 or IPv6 address, with optional port, from a string.

  **Result:** -1 if the address is not well-formed, if the port is out of range,
  or if out is not large enough to hold the result.  Otherwise returns
  0 on success.

  **Call shape [`evutil_parse_sockaddr_port`](../../docs/core_catalog/bindings/net.lm2#L11656):**

  ```lm2
  net\event\libevent\evutil_parse_sockaddr_port(input_str input_out input_outlen)
  ```

  <a id="worked-capi_581fac0b0e0521b3"></a>
  **LMX example · `evutil_parse_sockaddr_port`**

  Check whether `evutil_parse_sockaddr_port` succeeded.

  ```lm2
  int:
      status := net\event\libevent\evutil_parse_sockaddr_port(str givenOut outlen)
      succeeded := status = 0
  ```

  Success gives 1. On failure `status` retains the original diagnostic code.

  <details>
  <summary>Details from the library documentation</summary>

  Recognized formats are:
  - [IPv6Address]:port
  - [IPv6Address]
  - IPv6Address
  - IPv4Address:port
  - IPv4Address

  If no port is specified, the port in the output is set to 0.

  </details>

  **C implementation:** [evutil.c:2141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevutil.c&lang=en#line-2141)

  Source: [util.h:626](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Futil.h&lang=en#line-626) · [LMX adapter: net.lm2:11642](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11642) · [util.h:647](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Futil.h&lang=en#line-647) · [LMX adapter: net.lm2:11642](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11642)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_581fac0b0e0521b3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evutil_sockaddr_cmp`](../../docs/core_catalog/bindings/net.lm2#L12098)

  Compare two sockaddrs; return 0 if they are equal, or less than 0 if sa1 preceeds sa2, or greater than 0 if sa1 follows sa2. If include_port is true, consider the port as well as the address. Only implemented for AF_INET and AF_INET6 addresses. The ordering is not guaranteed to remain the same between Libevent versions.

  **Call shape [`evutil_sockaddr_cmp`](../../docs/core_catalog/bindings/net.lm2#L12098):**

  ```lm2
  net\event\libevent\evutil_sockaddr_cmp(input_sa1 input_sa2 input_include_port)
  ```

  **C implementation:** [evutil.c:2277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevutil.c&lang=en#line-2277)

  Source: [util.h:649](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Futil.h&lang=en#line-649) · [LMX adapter: net.lm2:12087](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-12087) · [util.h:655](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Futil.h&lang=en#line-655) · [LMX adapter: net.lm2:12087](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-12087)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_24c991a7dcfeb968).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

### Settings and callbacks

Settings control subsequent work; a callback connects an event to an application handler.

`dat`, `datlen`, `buf`, `n`, `fname` — Add_bytes mixes datlen input bytes from dat. Get_bytes fills buf with n random bytes. Fname selects the randomness-source file.

- [`net\event\evutil_secure_rng_add_bytes`](../../docs/core_catalog/bindings/net.lm2#L11668)

  Seed the random number generator with extra random bytes.

  **Call shape [`evutil_secure_rng_add_bytes`](../../docs/core_catalog/bindings/net.lm2#L11668):**

  ```lm2
  net\event\libevent\evutil_secure_rng_add_bytes(input_dat input_datlen)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  You should almost never need to call this function; it should be
  sufficient to invoke evutil_secure_rng_init(), or let Libevent take
  care of calling evutil_secure_rng_init() on its own.

  If you call this function as a _replacement_ for the regular
  entropy sources, then you need to be sure that your input
  contains a fairly large amount of strong entropy.  Doing so is
  notoriously hard: most people who try get it wrong.  Watch out!

  </details>

  **C implementation:** [evutil_rand.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevutil_rand.c&lang=en#line-195)

  Source: [util.h:866](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Futil.h&lang=en#line-866) · [LMX adapter: net.lm2:11661](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11661) · [util.h:881](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Futil.h&lang=en#line-881) · [LMX adapter: net.lm2:11661](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11661)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_2d53deee1c94b84f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evutil_secure_rng_get_bytes`](../../docs/core_catalog/bindings/net.lm2#L11958)

  Generate n bytes of secure pseudorandom data, and store them in buf.

  **Call shape [`evutil_secure_rng_get_bytes`](../../docs/core_catalog/bindings/net.lm2#L11958):**

  ```lm2
  net\event\libevent\evutil_secure_rng_get_bytes(input_buf input_n)
  ```

  <a id="worked-capi_7ea7fc027bff4e9c"></a>
  **LMX example · `evutil_secure_rng_get_bytes`**

  Count calls to `evutil_secure_rng_get_bytes` while processing the next item.

  ```lm2
  if: hasItem
      net\event\libevent\evutil_secure_rng_get_bytes(buf n)
      calls += 1
  ```

  Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

  <details>
  <summary>Details from the library documentation</summary>

  Current versions of Libevent use an ARC4-based random number generator,
  seeded using the platform's entropy source (/dev/urandom on Unix-like
  systems; CryptGenRandom on Windows).  This is not actually as secure as it
  should be: ARC4 is a pretty lousy cipher, and the current implementation
  provides only rudimentary prediction- and backtracking-resistance.  Don't
  use this for serious cryptographic applications.

  </details>

  **C implementation:** [evutil_rand.c:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevutil_rand.c&lang=en#line-188)

  Source: [util.h:818](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Futil.h&lang=en#line-818) · [LMX adapter: net.lm2:11951](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11951) · [util.h:828](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Futil.h&lang=en#line-828) · [LMX adapter: net.lm2:11951](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11951)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_7ea7fc027bff4e9c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evutil_secure_rng_init`](../../docs/core_catalog/bindings/net.lm2#L15507)

  Seed the secure random number generator if needed, and return 0 on success or -1 on failure.

  **Call shape [`evutil_secure_rng_init`](../../docs/core_catalog/bindings/net.lm2#L15507):**

  ```lm2
  net\event\libevent\evutil_secure_rng_init()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  It is okay to call this function more than once; it will still return
  0 if the RNG has been successfully seeded and -1 if it can't be
  seeded.

  Ordinarily you don't need to call this function from your own code;
  Libevent will seed the RNG itself the first time it needs good random
  numbers.  You only need to call it if (a) you want to double-check
  that one of the seeding methods did succeed, or (b) you plan to drop
  the capability to seed (by chrooting, or dropping capabilities, or
  whatever), and you want to make sure that seeding happens before your
  program loses the ability to do it.

  </details>

  **C implementation — source variants:** [evutil_rand.c:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevutil_rand.c&lang=en#line-53) · [evutil_rand.c:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevutil_rand.c&lang=en#line-169)

  Source: [util.h:830](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Futil.h&lang=en#line-830) · [LMX adapter: net.lm2:15446](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15446) · [util.h:847](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Futil.h&lang=en#line-847) · [LMX adapter: net.lm2:15446](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15446)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_6ce38afd1989eccb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evutil_secure_rng_set_urandom_device_file`](../../docs/core_catalog/bindings/net.lm2#L15662)

  Set a filename to use in place of /dev/urandom for seeding the secure PRNG. Return 0 on success, -1 on failure.

  **Call shape [`evutil_secure_rng_set_urandom_device_file`](../../docs/core_catalog/bindings/net.lm2#L15662):**

  ```lm2
  net\event\libevent\evutil_secure_rng_set_urandom_device_file(input_fname)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Call this function BEFORE calling any other initialization or RNG
  functions.

  (This string will _NOT_ be copied internally. Do not free it while any
  user of the secure RNG might be running. Don't pass anything other than a
  real /dev/...random device file here, or you might lose security.)

  This API is unstable, and might change in a future libevent version.

  This file has our secure PRNG code.  On platforms that have arc4random(),
  we just use that.  Otherwise, we include arc4random.c as a bunch of static
  functions, and wrap it lightly.  We don't expose the arc4random*() APIs
  because A) they aren't in our namespace, and B) it's not nice to name your
  APIs after their implementations.  We keep them in a separate file
  so that other people can rip it out and use it for whatever.

  </details>

  **C implementation — source variants:** [evutil_rand.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevutil_rand.c&lang=en#line-47) · [evutil_rand.c:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevutil_rand.c&lang=en#line-158)

  Source: [evutil_rand.c:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevutil_rand.c&lang=en#line-27) · [util.h:849](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Futil.h&lang=en#line-849) · [LMX adapter: net.lm2:15656](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15656)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_57a86b6e7f97c3ea).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

[All operator groups](../operators.en.md) · [Network events](net-event.en.md)
