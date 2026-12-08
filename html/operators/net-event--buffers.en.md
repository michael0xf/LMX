# Buffers and stream I/O

Buffers and stream I/O — the Libevent library.

[All operator groups](../operators.en.md) · [Network events](net-event.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `net\event`.

An evbuffer stores a byte sequence, while a bufferevent connects input and output buffers to communication events. Consume input from its buffer and queue output in its buffer; watermarks and rate limits control pending work.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| Libevent | [Help](../../docs/core_catalog/bindings/network_extra_libevent.help.lm2) | [Adapters](../../docs/core_catalog/bindings/net.lm2#L9942) | Portable event dispatch and buffered I/O. |

<a id="purpose-buffers"></a>
## Buffers and stream I/O

### Watermarks and rate limits

A watermark controls when notification occurs; a rate limit controls transfer volume over time.

| Arguments | Purpose and use |
| --- | --- |
| `bev`, `bufev`, `g`, `grp`, `base`, `cfg` | Bev/bufev is the connection; g/grp is a shared rate-limit group. Base services the group; cfg configures its token bucket; set_cfg/set_rate_limit reads that configuration. |
| `events`, `lowmark`, `highmark` | Events selects reading/writing. Setwatermark reads byte thresholds; getwatermark returns them through lowmark/highmark. |
| `read_rate`, `write_rate`, `read_burst`, `write_burst`, `tick_len`, `share`, `decr` | Rate gives bytes per tick_len; burst gives bucket capacity in bytes. Share is the group’s minimum byte share. Decr subtracts bytes from the available limit; a negative value increases it. |
| `total_read_out`, `total_written_out` | Output totals of bytes read and written by the group. |

- [`net\event\bufferevent_add_to_rate_limit_group`](../../docs/core_catalog/bindings/net.lm2#L12066)

  Add 'bev' to the list of bufferevents whose aggregate reading and writing is restricted by 'g'. If 'g' is NULL, remove 'bev' from its current group.

  **Call shape [`bufferevent_add_to_rate_limit_group`](../../docs/core_catalog/bindings/net.lm2#L12066):**

  ```lm2
  net\event\libevent\bufferevent_add_to_rate_limit_group(input_bev input_g)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bufferevent_ratelim.c:735](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_ratelim.c&lang=en#line-735)

  Source: [bufferevent.h:869](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L869) · [bufferevent.h:880](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L880)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_4df48167934c523d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\bufferevent_decrement_read_limit`](../../docs/core_catalog/bindings/net.lm2#L11867)

  **Call shape [`bufferevent_decrement_read_limit`](../../docs/core_catalog/bindings/net.lm2#L11867):**

  ```lm2
  net\event\libevent\bufferevent_decrement_read_limit(input_bev input_decr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bufferevent_ratelim.c:969](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_ratelim.c&lang=en#line-969)

  Source: [bufferevent.h:957](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L957) · [bufferevent.h:972](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L972)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_e0a4b18718b9785b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\bufferevent_decrement_write_limit`](../../docs/core_catalog/bindings/net.lm2#L11873)

  **Call shape [`bufferevent_decrement_write_limit`](../../docs/core_catalog/bindings/net.lm2#L11873):**

  ```lm2
  net\event\libevent\bufferevent_decrement_write_limit(input_bev input_decr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bufferevent_ratelim.c:996](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_ratelim.c&lang=en#line-996)

  Source: [bufferevent.h:974](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L974)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_d4cf0fa02e4a793e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\bufferevent_get_read_limit`](../../docs/core_catalog/bindings/net.lm2#L15680)

  Mostly you don't want to use this function from inside libevent; bufferevent_get_read_max_() is more likely what you want

  **Call shape [`bufferevent_get_read_limit`](../../docs/core_catalog/bindings/net.lm2#L15680):**

  ```lm2
  net\event\libevent\bufferevent_get_read_limit(input_bev)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bufferevent_ratelim.c:819](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_ratelim.c&lang=en#line-819)

  Source: [bufferevent_ratelim.c:816](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/bufferevent_ratelim.c#L816) · [bufferevent.h:915](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L915)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_9dfc9d9b9482b5f5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\bufferevent_get_token_bucket_cfg`](../../docs/core_catalog/bindings/net.lm2#L15368)

  **Call shape [`bufferevent_get_token_bucket_cfg`](../../docs/core_catalog/bindings/net.lm2#L15368):**

  ```lm2
  net\event\libevent\bufferevent_get_token_bucket_cfg(input_bev)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bufferevent_ratelim.c:925](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_ratelim.c&lang=en#line-925)

  Source: [bufferevent.h:938](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L938)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_18aef42f2e592723).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\bufferevent_get_write_limit`](../../docs/core_catalog/bindings/net.lm2#L15687)

  Mostly you don't want to use this function from inside libevent; bufferevent_get_write_max_() is more likely what you want

  **Call shape [`bufferevent_get_write_limit`](../../docs/core_catalog/bindings/net.lm2#L15687):**

  ```lm2
  net\event\libevent\bufferevent_get_write_limit(input_bev)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bufferevent_ratelim.c:838](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_ratelim.c&lang=en#line-838)

  Source: [bufferevent_ratelim.c:835](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/bufferevent_ratelim.c#L835) · [bufferevent.h:929](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L929)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_f8bf0b727d8709ac).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\bufferevent_getwatermark`](../../docs/core_catalog/bindings/net.lm2#L12207)

  Retrieves the watermarks for read or write events. Returns non-zero if events contains not only EV_READ or EV_WRITE. Returns zero if events equal EV_READ or EV_WRITE

  **Call shape [`bufferevent_getwatermark`](../../docs/core_catalog/bindings/net.lm2#L12207):**

  ```lm2
  net\event\libevent\bufferevent_getwatermark(input_bufev input_events input_lowmark input_highmark)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bufferevent.c:641](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent.c&lang=en#line-641)

  Source: [bufferevent.h:540](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L540) · [bufferevent.h:551](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L551)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_abf062d82d39df6d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\bufferevent_rate_limit_group_decrement_read`](../../docs/core_catalog/bindings/net.lm2#L11936)

  **Call shape [`bufferevent_rate_limit_group_decrement_read`](../../docs/core_catalog/bindings/net.lm2#L11936):**

  ```lm2
  net\event\libevent\bufferevent_rate_limit_group_decrement_read(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bufferevent_ratelim.c:1025](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_ratelim.c&lang=en#line-1025)

  Source: [bufferevent.h:977](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L977) · [bufferevent.h:991](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L991)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_ba3dba401b5d422a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\bufferevent_rate_limit_group_decrement_write`](../../docs/core_catalog/bindings/net.lm2#L11942)

  **Call shape [`bufferevent_rate_limit_group_decrement_write`](../../docs/core_catalog/bindings/net.lm2#L11942):**

  ```lm2
  net\event\libevent\bufferevent_rate_limit_group_decrement_write(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bufferevent_ratelim.c:1045](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_ratelim.c&lang=en#line-1045)

  Source: [bufferevent.h:994](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L994) · [bufferevent_ratelim.c:1045](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/bufferevent_ratelim.c#L1045)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_9855b531485b6d51).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\bufferevent_rate_limit_group_free`](../../docs/core_catalog/bindings/net.lm2#L15864)

  Free a rate-limiting group. The group must have no members when this function is called.

  **Call shape [`bufferevent_rate_limit_group_free`](../../docs/core_catalog/bindings/net.lm2#L15864):**

  ```lm2
  net\event\libevent\bufferevent_rate_limit_group_free(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bufferevent_ratelim.c:724](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_ratelim.c&lang=en#line-724)

  Source: [bufferevent.h:862](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L862) · [bufferevent.h:867](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L867)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_d2ba573208e512e2).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\bufferevent_rate_limit_group_get_read_limit`](../../docs/core_catalog/bindings/net.lm2#L15848)

  Mostly you don't want to use this function from inside libevent; bufferevent_get_read_max_() is more likely what you want

  **Call shape [`bufferevent_rate_limit_group_get_read_limit`](../../docs/core_catalog/bindings/net.lm2#L15848):**

  ```lm2
  net\event\libevent\bufferevent_rate_limit_group_get_read_limit(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bufferevent_ratelim.c:945](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_ratelim.c&lang=en#line-945)

  Source: [bufferevent_ratelim.c:942](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/bufferevent_ratelim.c#L942) · [bufferevent.h:940](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L940)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_2988151a202248ce).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\bufferevent_rate_limit_group_get_totals`](../../docs/core_catalog/bindings/net.lm2#L11969)

  Inspect the total bytes read/written on a group.

  **Call shape [`bufferevent_rate_limit_group_get_totals`](../../docs/core_catalog/bindings/net.lm2#L11969):**

  ```lm2
  net\event\libevent\bufferevent_rate_limit_group_get_totals(input_grp input_total_read_out input_total_written_out)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bufferevent_ratelim.c:1065](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_ratelim.c&lang=en#line-1065)

  Source: [bufferevent.h:999](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L999) · [bufferevent.h:1006](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L1006)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_2d1d8f3645de34db).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\bufferevent_rate_limit_group_get_write_limit`](../../docs/core_catalog/bindings/net.lm2#L15855)

  Mostly you don't want to use this function from inside libevent; bufferevent_get_write_max_() is more likely what you want.

  **Call shape [`bufferevent_rate_limit_group_get_write_limit`](../../docs/core_catalog/bindings/net.lm2#L15855):**

  ```lm2
  net\event\libevent\bufferevent_rate_limit_group_get_write_limit(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bufferevent_ratelim.c:958](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_ratelim.c&lang=en#line-958)

  Source: [bufferevent_ratelim.c:955](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/bufferevent_ratelim.c#L955) · [bufferevent.h:953](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L953)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_98dcb7b8fada4f17).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\bufferevent_rate_limit_group_new`](../../docs/core_catalog/bindings/net.lm2#L13774)

  Create a new rate-limit group for bufferevents. A rate-limit group constrains the maximum number of bytes sent and received, in toto, by all of its bufferevents.

  **Call shape [`bufferevent_rate_limit_group_new`](../../docs/core_catalog/bindings/net.lm2#L13774):**

  ```lm2
  net\event\libevent\bufferevent_rate_limit_group_new(input_base input_cfg)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bufferevent_ratelim.c:638](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_ratelim.c&lang=en#line-638)

  Source: [bufferevent.h:811](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L811) · [bufferevent.h:829](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L829)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_9b173be54831dae7).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\bufferevent_rate_limit_group_reset_totals`](../../docs/core_catalog/bindings/net.lm2#L15873)

  Reset the total bytes read/written on a group.

  **Call shape [`bufferevent_rate_limit_group_reset_totals`](../../docs/core_catalog/bindings/net.lm2#L15873):**

  ```lm2
  net\event\libevent\bufferevent_rate_limit_group_reset_totals(input_grp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bufferevent_ratelim.c:1076](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_ratelim.c&lang=en#line-1076)

  Source: [bufferevent.h:1010](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L1010) · [bufferevent.h:1017](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L1017)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_9a7bf1a6e7778e83).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\bufferevent_rate_limit_group_set_cfg`](../../docs/core_catalog/bindings/net.lm2#L11955)

  Change the rate-limiting settings for a given rate-limiting group.

  **Call shape [`bufferevent_rate_limit_group_set_cfg`](../../docs/core_catalog/bindings/net.lm2#L11955):**

  ```lm2
  net\event\libevent\bufferevent_rate_limit_group_set_cfg(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bufferevent_ratelim.c:672](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_ratelim.c&lang=en#line-672)

  Source: [bufferevent.h:832](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L832) · [bufferevent.h:838](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L838)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_410138064b821df8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\bufferevent_rate_limit_group_set_min_share`](../../docs/core_catalog/bindings/net.lm2#L11983)

  Change the smallest quantum we're willing to allocate to any single bufferevent in a group for reading or writing at a time.

  **Call shape [`bufferevent_rate_limit_group_set_min_share`](../../docs/core_catalog/bindings/net.lm2#L11983):**

  ```lm2
  net\event\libevent\bufferevent_rate_limit_group_set_min_share(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bufferevent_ratelim.c:703](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_ratelim.c&lang=en#line-703)

  Source: [bufferevent.h:842](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L842) · [bufferevent.h:859](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L859)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_9ac10ff53b989e93).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\bufferevent_remove_from_rate_limit_group`](../../docs/core_catalog/bindings/net.lm2#L15703)

  Remove 'bev' from its current rate-limit group (if any).

  **Call shape [`bufferevent_remove_from_rate_limit_group`](../../docs/core_catalog/bindings/net.lm2#L15703):**

  ```lm2
  net\event\libevent\bufferevent_remove_from_rate_limit_group(input_bev)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bufferevent_ratelim.c:781](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_ratelim.c&lang=en#line-781)

  Source: [bufferevent.h:883](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L883) · [bufferevent.h:885](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L885)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_6b6df8553b0a1abe).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\bufferevent_set_rate_limit`](../../docs/core_catalog/bindings/net.lm2#L12080)

  Set the rate-limit of a the bufferevent 'bev' to the one specified in 'cfg'. If 'cfg' is NULL, disable any per-bufferevent rate-limiting on 'bev'.

  **Call shape [`bufferevent_set_rate_limit`](../../docs/core_catalog/bindings/net.lm2#L12080):**

  ```lm2
  net\event\libevent\bufferevent_set_rate_limit(input_bev input_cfg)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bufferevent_ratelim.c:560](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_ratelim.c&lang=en#line-560)

  Source: [bufferevent.h:796](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L796) · [bufferevent.h:808](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L808)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_4cf86460fae63aa9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\bufferevent_setwatermark`](../../docs/core_catalog/bindings/net.lm2#L12223)

  Sets the watermarks for read and write events.

  **Call shape [`bufferevent_setwatermark`](../../docs/core_catalog/bindings/net.lm2#L12223):**

  ```lm2
  net\event\libevent\bufferevent_setwatermark(input_bufev input_events input_lowmark input_highmark)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bufferevent.c:594](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent.c&lang=en#line-594)

  Source: [bufferevent.c:589](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/bufferevent.c#L589) · [bufferevent.h:515](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L515)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_8544342c0102e0ac).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\ev_token_bucket_cfg_free`](../../docs/core_catalog/bindings/net.lm2#L15883)

  Free all storage held in 'cfg'.

  **Call shape [`ev_token_bucket_cfg_free`](../../docs/core_catalog/bindings/net.lm2#L15883):**

  ```lm2
  net\event\libevent\ev_token_bucket_cfg_free(input_cfg)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bufferevent_ratelim.c:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_ratelim.c&lang=en#line-176)

  Source: [bufferevent.h:788](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L788) · [bufferevent.h:794](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L794)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_2634b817fef112ed).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\ev_token_bucket_cfg_new`](../../docs/core_catalog/bindings/net.lm2#L15081)

  Initialize and return a new object to configure the rate-limiting behavior of bufferevents.

  **Call shape [`ev_token_bucket_cfg_new`](../../docs/core_catalog/bindings/net.lm2#L15081):**

  ```lm2
  net\event\libevent\ev_token_bucket_cfg_new(input_read_rate input_read_burst input_write_rate input_write_burst input_tick_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bufferevent_ratelim.c:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_ratelim.c&lang=en#line-143)

  Source: [bufferevent.h:766](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L766) · [bufferevent.h:783](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L783)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_f0f94c534d83c796).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

### Buffered communication

Input and output buffers are serviced through readiness events and callbacks.

| Arguments | Purpose and use |
| --- | --- |
| `bufev`, `bev`, `base`, `fd`, `underlying`, `options`, `pair` | Bufev/bev is the buffered connection; base/fd is its loop/socket. Underlying is a filter’s underlying connection; options selects behavior. Pair receives two connected bufferevents. |
| `readcb`, `writecb`, `eventcb`, `errorcb`, `cbarg`, `readcb_ptr`, `writecb_ptr`, `eventcb_ptr`, `cbarg_ptr` | Setcb/new installs read, write, and event callbacks with cbarg. Getcb returns callbacks and their argument through the corresponding *_ptr outputs. |
| `input_filter`, `output_filter`, `free_context`, `ctx` | Filters transform incoming and outgoing streams; ctx is passed to them, and free_context releases it. |
| `data`, `size`, `buf` | Write reads size bytes from data; read writes at most size bytes into data. Write_buffer moves buf data into the output queue; read_buffer moves received data into buf. Set_max_single_* limits one operation to size bytes. |
| `event`, `iotype`, `mode`, `what`, `pri`, `timeout_read`, `timeout_write` | Event/iotype selects EV_READ/EV_WRITE; mode controls flush, what selects trigger_event, and pri is the priority. Set_timeouts takes timeval; settimeout takes integer seconds. |
| `sa`, `socklen`, `evdns_base`, `family`, `hostname`, `port` | Connect reads address sa of socklen bytes. Connect_hostname uses resolver evdns_base and family for hostname/port. |
| `ssl`, `state`, `allow_dirty_shutdown` | Ssl is the TLS object; state selects connecting/accepting/open. Allow_dirty_shutdown determines whether EOF without TLS close_notify counts as normal shutdown. |

- [`net\event\bufferevent_base_set`](../../docs/core_catalog/bindings/net.lm2#L13814)

  Assign a bufferevent to a specific event_base.

  **Result:** 0 if successful, or -1 if an error occurred

  **Call shape [`bufferevent_base_set`](../../docs/core_catalog/bindings/net.lm2#L13814):**

  ```lm2
  net\event\libevent\bufferevent_base_set(input_base input_bufev)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bufferevent_sock.c:678](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_sock.c&lang=en#line-678)

  Source: [bufferevent_sock.c:676](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/bufferevent_sock.c#L676) · [bufferevent.h:256](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L256)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_63079a6cc73f92cf).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\bufferevent_decref`](../../docs/core_catalog/bindings/net.lm2#L15769)

  Public interface to manually decrement the reference count of a bufferevent

  **Result:** 1 if the bufferevent was freed, otherwise 0 (still referenced)

  **Call shape [`bufferevent_decref`](../../docs/core_catalog/bindings/net.lm2#L15769):**

  ```lm2
  net\event\libevent\bufferevent_decref(input_bufev)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bufferevent.c:799](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent.c&lang=en#line-799)

  Source: [bufferevent.h:580](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L580) · [bufferevent.h:592](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L592)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_231dd8c497b2bede).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\bufferevent_disable`](../../docs/core_catalog/bindings/net.lm2#L12138)

  Disable a bufferevent.

  **Result:** 0 if successful, or -1 if an error occurred

  **Call shape [`bufferevent_disable`](../../docs/core_catalog/bindings/net.lm2#L12138):**

  ```lm2
  net\event\libevent\bufferevent_disable(input_bufev input_event)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bufferevent.c:573](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent.c&lang=en#line-573)

  Source: [bufferevent.h:465](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L465) · [bufferevent.h:474](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L474)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_eb21bc36692ce9ad).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\bufferevent_enable`](../../docs/core_catalog/bindings/net.lm2#L12146)

  Enable a bufferevent.

  **Result:** 0 if successful, or -1 if an error occurred

  **Call shape [`bufferevent_enable`](../../docs/core_catalog/bindings/net.lm2#L12146):**

  ```lm2
  net\event\libevent\bufferevent_enable(input_bufev input_event)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bufferevent.c:482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent.c&lang=en#line-482)

  Source: [bufferevent.h:454](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L454) · [bufferevent.h:463](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L463)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_5235980c9a2d842b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\bufferevent_filter_new`](../../docs/core_catalog/bindings/net.lm2#L11839)

  Allocate a new filtering bufferevent on top of an existing bufferevent.

  **Call shape [`bufferevent_filter_new`](../../docs/core_catalog/bindings/net.lm2#L11839):**

  ```lm2
  net\event\libevent\bufferevent_filter_new(input_underlying input_input_filter input_output_filter input_options input_free_context input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bufferevent_filter.c:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_filter.c&lang=en#line-170)

  Source: [bufferevent.h:707](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L707) · [bufferevent.h:722](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L722)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_9bead9ae0eb671e6).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\bufferevent_flush`](../../docs/core_catalog/bindings/net.lm2#L12162)

  Triggers the bufferevent to produce more data if possible.

  **Result:** -1 on failure, 0 if no data was produces, 1 if data was produced

  **Call shape [`bufferevent_flush`](../../docs/core_catalog/bindings/net.lm2#L12162):**

  ```lm2
  net\event\libevent\bufferevent_flush(input_bufev input_iotype input_mode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bufferevent.c:667](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent.c&lang=en#line-667)

  Source: [bufferevent.h:609](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L609) · [bufferevent.h:618](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L618)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_d603913774b76fe3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\bufferevent_free`](../../docs/core_catalog/bindings/net.lm2#L15817)

  Deallocate the storage associated with a bufferevent structure.

  **Call shape [`bufferevent_free`](../../docs/core_catalog/bindings/net.lm2#L15817):**

  ```lm2
  net\event\libevent\bufferevent_free(input_bufev)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bufferevent.c:806](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent.c&lang=en#line-806)

  Source: [bufferevent.h:296](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L296) · [bufferevent.h:305](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L305)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_c775bc31b21defff).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\bufferevent_get_base`](../../docs/core_catalog/bindings/net.lm2#L15726)

  Return the event_base used by a bufferevent

  **Call shape [`bufferevent_get_base`](../../docs/core_catalog/bindings/net.lm2#L15726):**

  ```lm2
  net\event\libevent\bufferevent_get_base(input_bev)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bufferevent.c:436](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent.c&lang=en#line-436)

  Source: [bufferevent.h:270](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L270) · [bufferevent.h:274](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L274)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_b0b92b2fa37a2319).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\bufferevent_get_enabled`](../../docs/core_catalog/bindings/net.lm2#L15808)

  Return the events that are enabled on a given bufferevent.

  **Result:** A combination of EV_READ | EV_WRITE

  **Call shape [`bufferevent_get_enabled`](../../docs/core_catalog/bindings/net.lm2#L15808):**

  ```lm2
  net\event\libevent\bufferevent_get_enabled(input_bufev)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bufferevent.c:919](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent.c&lang=en#line-919)

  Source: [bufferevent.h:476](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L476) · [bufferevent.h:483](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L483)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_09ca7f1d93ba06fa).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\bufferevent_get_input`](../../docs/core_catalog/bindings/net.lm2#L15780)

  Returns the input buffer.

  **Result:** the evbuffer object for the input buffer

  **Call shape [`bufferevent_get_input`](../../docs/core_catalog/bindings/net.lm2#L15780):**

  ```lm2
  net\event\libevent\bufferevent_get_input(input_bufev)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bufferevent.c:424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent.c&lang=en#line-424)

  Source: [bufferevent.h:427](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L427) · [bufferevent.h:437](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L437)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_145f0c07779ef50b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\bufferevent_get_max_single_read`](../../docs/core_catalog/bindings/net.lm2#L15657)

  Get the current size limit for single read operation.

  **Call shape [`bufferevent_get_max_single_read`](../../docs/core_catalog/bindings/net.lm2#L15657):**

  ```lm2
  net\event\libevent\bufferevent_get_max_single_read(input_bev)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bufferevent_ratelim.c:883](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_ratelim.c&lang=en#line-883)

  Source: [bufferevent.h:907](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L907) · [bufferevent.h:909](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L909)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_9ad3412f6cb97319).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\bufferevent_get_max_single_write`](../../docs/core_catalog/bindings/net.lm2#L15663)

  Get the current size limit for single write operation.

  **Call shape [`bufferevent_get_max_single_write`](../../docs/core_catalog/bindings/net.lm2#L15663):**

  ```lm2
  net\event\libevent\bufferevent_get_max_single_write(input_bev)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bufferevent_ratelim.c:894](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_ratelim.c&lang=en#line-894)

  Source: [bufferevent.h:911](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L911) · [bufferevent.h:913](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L913)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_cc42169eb1ca6d58).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\bufferevent_get_max_to_read`](../../docs/core_catalog/bindings/net.lm2#L15668)

  **Call shape [`bufferevent_get_max_to_read`](../../docs/core_catalog/bindings/net.lm2#L15668):**

  ```lm2
  net\event\libevent\bufferevent_get_max_to_read(input_bev)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bufferevent_ratelim.c:905](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_ratelim.c&lang=en#line-905)

  Source: [bufferevent.h:933](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L933)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_288c3718784a0513).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\bufferevent_get_max_to_write`](../../docs/core_catalog/bindings/net.lm2#L15673)

  **Call shape [`bufferevent_get_max_to_write`](../../docs/core_catalog/bindings/net.lm2#L15673):**

  ```lm2
  net\event\libevent\bufferevent_get_max_to_write(input_bev)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bufferevent_ratelim.c:915](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_ratelim.c&lang=en#line-915)

  Source: [bufferevent.h:935](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L935)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_2cc847475b14e168).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\bufferevent_get_openssl_error`](../../docs/core_catalog/bindings/net.lm2#L15736)

  Return the most recent OpenSSL error reported on an SSL bufferevent.

  **Call shape [`bufferevent_get_openssl_error`](../../docs/core_catalog/bindings/net.lm2#L15736):**

  ```lm2
  net\event\libevent\bufferevent_get_openssl_error(input_bev)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bufferevent_ssl.h:124](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent_ssl.h#L124) · [bufferevent_ssl.h:126](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent_ssl.h#L126)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_6e5f080e43b1b99a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\bufferevent_get_output`](../../docs/core_catalog/bindings/net.lm2#L15787)

  Returns the output buffer.

  **Result:** the evbuffer object for the output buffer

  **Call shape [`bufferevent_get_output`](../../docs/core_catalog/bindings/net.lm2#L15787):**

  ```lm2
  net\event\libevent\bufferevent_get_output(input_bufev)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bufferevent.c:430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent.c&lang=en#line-430)

  Source: [bufferevent.h:439](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L439) · [bufferevent.h:452](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L452)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_c8f682a6417e9807).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\bufferevent_get_priority`](../../docs/core_catalog/bindings/net.lm2#L15378)

  Return the priority of a bufferevent.

  **Call shape [`bufferevent_get_priority`](../../docs/core_catalog/bindings/net.lm2#L15378):**

  ```lm2
  net\event\libevent\bufferevent_get_priority(input_bufev)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bufferevent.c:442](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent.c&lang=en#line-442)

  Source: [bufferevent.h:288](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L288) · [bufferevent.h:294](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L294)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_938ebc88556700c2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\bufferevent_get_underlying`](../../docs/core_catalog/bindings/net.lm2#L15747)

  Returns the underlying bufferevent associated with a bufferevent (if the bufferevent is a wrapper), or NULL if there is no underlying bufferevent.

  **Call shape [`bufferevent_get_underlying`](../../docs/core_catalog/bindings/net.lm2#L15747):**

  ```lm2
  net\event\libevent\bufferevent_get_underlying(input_bufev)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bufferevent.c:929](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent.c&lang=en#line-929)

  Source: [bufferevent.h:365](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L365) · [bufferevent.h:370](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L370)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_8c88fb34c150bcf1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\bufferevent_getcb`](../../docs/core_catalog/bindings/net.lm2#L12021)

  Retrieves the callbacks for a bufferevent.

  **Call shape [`bufferevent_getcb`](../../docs/core_catalog/bindings/net.lm2#L12021):**

  ```lm2
  net\event\libevent\bufferevent_getcb(input_bufev input_readcb_ptr input_writecb_ptr input_eventcb_ptr input_cbarg_ptr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bufferevent.c:404](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent.c&lang=en#line-404)

  Source: [bufferevent.h:327](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L327) · [bufferevent.h:342](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L342)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_ffccff559e52d5d3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\bufferevent_getfd`](../../docs/core_catalog/bindings/net.lm2#L15758)

  Returns the file descriptor associated with a bufferevent, or -1 if no file descriptor is associated with the bufferevent.

  **Call shape [`bufferevent_getfd`](../../docs/core_catalog/bindings/net.lm2#L15758):**

  ```lm2
  net\event\libevent\bufferevent_getfd(input_bufev)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bufferevent.c:880](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent.c&lang=en#line-880)

  Source: [bufferevent.h:358](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L358) · [bufferevent.h:363](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L363)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_3f7450a88cd6114f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\bufferevent_incref`](../../docs/core_catalog/bindings/net.lm2#L15824)

  Public interface to manually increase the reference count of a bufferevent this is useful in situations where a user may reference the bufferevent somewhere else (unknown to libevent)

  **Call shape [`bufferevent_incref`](../../docs/core_catalog/bindings/net.lm2#L15824):**

  ```lm2
  net\event\libevent\bufferevent_incref(input_bufev)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bufferevent.c:815](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent.c&lang=en#line-815)

  Source: [bufferevent.h:569](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L569) · [bufferevent.h:578](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L578)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_c0ec99ec19cb6454).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\bufferevent_lock`](../../docs/core_catalog/bindings/net.lm2#L15830)

  Acquire the lock on a bufferevent. Has no effect if locking was not enabled with BEV_OPT_THREADSAFE.

  **Call shape [`bufferevent_lock`](../../docs/core_catalog/bindings/net.lm2#L15830):**

  ```lm2
  net\event\libevent\bufferevent_lock(input_bufev)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bufferevent.c:1027](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent.c&lang=en#line-1027)

  Source: [bufferevent.c:1024](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/bufferevent.c#L1024) · [bufferevent.h:554](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L554)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_f2aca39eb986df91).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\bufferevent_new`](../../docs/core_catalog/bindings/net.lm2#L11425)

  Create a new bufferevent for an fd.

  **Result:** a pointer to a newly allocated bufferevent struct, or NULL if an
  error occurred

  **Call shape [`bufferevent_new`](../../docs/core_catalog/bindings/net.lm2#L11425):**

  ```lm2
  net\event\libevent\bufferevent_new(input_fd input_readcb input_writecb input_errorcb input_cbarg)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bufferevent_sock.c:559](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_sock.c&lang=en#line-559)

  Source: [bufferevent_compat.h:36](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent_compat.h#L36) · [bufferevent_compat.h:78](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent_compat.h#L78)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_b5c49ff44eb2cf5e).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\bufferevent_openssl_filter_new`](../../docs/core_catalog/bindings/net.lm2#L13835)

  Create a new SSL bufferevent to send its data over another bufferevent.

  **Result:** A new bufferevent on success, or NULL on failure

  **Call shape [`bufferevent_openssl_filter_new`](../../docs/core_catalog/bindings/net.lm2#L13835):**

  ```lm2
  net\event\libevent\bufferevent_openssl_filter_new(input_base input_underlying input_ssl input_state input_options)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bufferevent_ssl.h:56](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent_ssl.h#L56) · [bufferevent_ssl.h:69](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent_ssl.h#L69)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_b4b139712bbbdbb8).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\bufferevent_openssl_get_allow_dirty_shutdown`](../../docs/core_catalog/bindings/net.lm2#L15697)

  Control how to report dirty SSL shutdowns.

  **Call shape [`bufferevent_openssl_get_allow_dirty_shutdown`](../../docs/core_catalog/bindings/net.lm2#L15697):**

  ```lm2
  net\event\libevent\bufferevent_openssl_get_allow_dirty_shutdown(input_bev)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bufferevent_ssl.h:93](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent_ssl.h#L93) · [bufferevent_ssl.h:110](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent_ssl.h#L110)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_39a3f257e34dbd57).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\bufferevent_openssl_get_ssl`](../../docs/core_catalog/bindings/net.lm2#L15797)

  Return the underlying openssl SSL * object for an SSL bufferevent.

  **Call shape [`bufferevent_openssl_get_ssl`](../../docs/core_catalog/bindings/net.lm2#L15797):**

  ```lm2
  net\event\libevent\bufferevent_openssl_get_ssl(input_bufev)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bufferevent_ssl.h:115](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent_ssl.h#L115) · [bufferevent_ssl.h:118](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent_ssl.h#L118)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_cb8dd7f1d0e8c25e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\bufferevent_openssl_set_allow_dirty_shutdown`](../../docs/core_catalog/bindings/net.lm2#L11897)

  **Call shape [`bufferevent_openssl_set_allow_dirty_shutdown`](../../docs/core_catalog/bindings/net.lm2#L11897):**

  ```lm2
  net\event\libevent\bufferevent_openssl_set_allow_dirty_shutdown(input_bev input_allow_dirty_shutdown)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bufferevent_ssl.h:112](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent_ssl.h#L112)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_706283a598bf318c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\bufferevent_openssl_socket_new`](../../docs/core_catalog/bindings/net.lm2#L13625)

  Create a new SSL bufferevent to send its data over an SSL * on a socket.

  **Result:** A new bufferevent on success, or NULL on failure.

  **Call shape [`bufferevent_openssl_socket_new`](../../docs/core_catalog/bindings/net.lm2#L13625):**

  ```lm2
  net\event\libevent\bufferevent_openssl_socket_new(input_base input_fd input_ssl input_state input_options)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bufferevent_ssl.h:75](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent_ssl.h#L75) · [bufferevent_ssl.h:87](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent_ssl.h#L87)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_f7092a1ab731d29a).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Network socket](https://en.wikipedia.org/wiki/Network_socket) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\bufferevent_pair_get_partner`](../../docs/core_catalog/bindings/net.lm2#L15647)

  Given one bufferevent returned by bufferevent_pair_new(), returns the other one if it still exists. Otherwise returns NULL.

  **Call shape [`bufferevent_pair_get_partner`](../../docs/core_catalog/bindings/net.lm2#L15647):**

  ```lm2
  net\event\libevent\bufferevent_pair_get_partner(input_bev)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bufferevent_pair.c:340](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_pair.c&lang=en#line-340)

  Source: [bufferevent.h:744](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L744) · [bufferevent.h:749](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L749)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_6736d7c14271b3c2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\bufferevent_pair_new`](../../docs/core_catalog/bindings/net.lm2#L13744)

  Allocate a pair of linked bufferevents. The bufferevents behave as would two bufferevent_sock instances connected to opposite ends of a socketpair(), except that no internal socketpair is allocated.

  **Result:** 0 on success, -1 on failure.

  **Call shape [`bufferevent_pair_new`](../../docs/core_catalog/bindings/net.lm2#L13744):**

  ```lm2
  net\event\libevent\bufferevent_pair_new(input_base input_options input_pair)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bufferevent_pair.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_pair.c&lang=en#line-115)

  Source: [bufferevent.h:730](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L730) · [bufferevent.h:741](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L741)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_d20dd404394b1e79).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\bufferevent_priority_set`](../../docs/core_catalog/bindings/net.lm2#L11910)

  Assign a priority to a bufferevent.

  **Result:** 0 if successful, or -1 if an error occurred

  **Call shape [`bufferevent_priority_set`](../../docs/core_catalog/bindings/net.lm2#L11910):**

  ```lm2
  net\event\libevent\bufferevent_priority_set(input_bufev input_pri)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bufferevent_sock.c:654](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_sock.c&lang=en#line-654)

  Source: [bufferevent_sock.c:652](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/bufferevent_sock.c#L652) · [bufferevent.h:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L276)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_eeec07cfb0a8e9e3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\bufferevent_read`](../../docs/core_catalog/bindings/net.lm2#L11999)

  Read data from a bufferevent buffer.

  **Result:** the amount of data read, in bytes.

  **Call shape [`bufferevent_read`](../../docs/core_catalog/bindings/net.lm2#L11999):**

  ```lm2
  net\event\libevent\bufferevent_read(input_bufev input_data input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bufferevent.c:470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent.c&lang=en#line-470)

  Source: [bufferevent.h:403](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L403) · [bufferevent.h:414](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L414)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_32316a48b363b8eb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\bufferevent_read_buffer`](../../docs/core_catalog/bindings/net.lm2#L12094)

  Read data from a bufferevent buffer into an evbuffer. This avoids memory copies.

  **Result:** 0 if successful, or -1 if an error occurred.

  **Call shape [`bufferevent_read_buffer`](../../docs/core_catalog/bindings/net.lm2#L12094):**

  ```lm2
  net\event\libevent\bufferevent_read_buffer(input_bufev input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bufferevent.c:476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent.c&lang=en#line-476)

  Source: [bufferevent.h:416](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L416) · [bufferevent.h:425](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L425)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_5065598a6f4c2f37).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\bufferevent_set_max_single_read`](../../docs/core_catalog/bindings/net.lm2#L12236)

  Set the size limit for single read operation.

  **Call shape [`bufferevent_set_max_single_read`](../../docs/core_catalog/bindings/net.lm2#L12236):**

  ```lm2
  net\event\libevent\bufferevent_set_max_single_read(input_bev input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bufferevent_ratelim.c:855](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_ratelim.c&lang=en#line-855)

  Source: [bufferevent.h:887](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L887) · [bufferevent.h:895](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L895)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_52506e8a1ad8b7a1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\bufferevent_set_max_single_write`](../../docs/core_catalog/bindings/net.lm2#L12243)

  Set the size limit for single write operation.

  **Call shape [`bufferevent_set_max_single_write`](../../docs/core_catalog/bindings/net.lm2#L12243):**

  ```lm2
  net\event\libevent\bufferevent_set_max_single_write(input_bev input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bufferevent_ratelim.c:869](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_ratelim.c&lang=en#line-869)

  Source: [bufferevent.h:897](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L897) · [bufferevent.h:905](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L905)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_30e01e461c606b03).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\bufferevent_set_timeouts`](../../docs/core_catalog/bindings/net.lm2#L12052)

  Set the read and write timeout for a bufferevent.

  **Call shape [`bufferevent_set_timeouts`](../../docs/core_catalog/bindings/net.lm2#L12052):**

  ```lm2
  net\event\libevent\bufferevent_set_timeouts(input_bufev input_timeout_read input_timeout_write)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bufferevent.c:506](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent.c&lang=en#line-506)

  Source: [bufferevent.h:485](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L485) · [bufferevent.h:512](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L512)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_d86936f97c63cd68).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\bufferevent_setcb`](../../docs/core_catalog/bindings/net.lm2#L11817)

  Changes the callbacks for a bufferevent.

  **Call shape [`bufferevent_setcb`](../../docs/core_catalog/bindings/net.lm2#L11817):**

  ```lm2
  net\event\libevent\bufferevent_setcb(input_bufev input_readcb input_writecb input_eventcb input_cbarg)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bufferevent.c:389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent.c&lang=en#line-389)

  Source: [bufferevent.h:308](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L308) · [bufferevent.h:323](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L323)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_e2ca9b661a28719e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\bufferevent_setfd`](../../docs/core_catalog/bindings/net.lm2#L11886)

  Changes the file descriptor on which the bufferevent operates. Not supported for all bufferevent types.

  **Call shape [`bufferevent_setfd`](../../docs/core_catalog/bindings/net.lm2#L11886):**

  ```lm2
  net\event\libevent\bufferevent_setfd(input_bufev input_fd)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bufferevent.c:865](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent.c&lang=en#line-865)

  Source: [bufferevent.h:348](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L348) · [bufferevent.h:356](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L356)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_5075b5a423cec1ec).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\bufferevent_settimeout`](../../docs/core_catalog/bindings/net.lm2#L11924)

  Set the read and write timeout for a buffered event.

  **Call shape [`bufferevent_settimeout`](../../docs/core_catalog/bindings/net.lm2#L11924):**

  ```lm2
  net\event\libevent\bufferevent_settimeout(input_bufev input_timeout_read input_timeout_write)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bufferevent.c:533](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent.c&lang=en#line-533)

  Source: [bufferevent.c:531](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/bufferevent.c#L531) · [bufferevent_compat.h:82](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent_compat.h#L82)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_257869a5b452b88e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\bufferevent_socket_connect`](../../docs/core_catalog/bindings/net.lm2#L12037)

  Launch a connect() attempt with a socket-based bufferevent.

  **Result:** 0 on success, -1 on failure.

  **Call shape [`bufferevent_socket_connect`](../../docs/core_catalog/bindings/net.lm2#L12037):**

  ```lm2
  net\event\libevent\bufferevent_socket_connect(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bufferevent_sock.c:384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_sock.c&lang=en#line-384)

  Source: [bufferevent.h:192](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L192) · [bufferevent.h:212](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L212)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_8e11c81fc875ce47).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Network socket](https://en.wikipedia.org/wiki/Network_socket) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\bufferevent_socket_connect_hostname`](../../docs/core_catalog/bindings/net.lm2#L12124)

  Resolve the hostname 'hostname' and connect to it as with bufferevent_socket_connect().

  **Result:** 0 if successful, -1 on failure.

  Recognized hostname formats are:

  www.example.com	(hostname)
  1.2.3.4		(ipv4address)
  ::1		(ipv6address)
  [::1]		([ipv6address])

  Performance note: If you do not provide an evdns_base, this function
  may block while it waits for a DNS response.	 This is probably not
  what you want.

  **Call shape [`bufferevent_socket_connect_hostname`](../../docs/core_catalog/bindings/net.lm2#L12124):**

  ```lm2
  net\event\libevent\bufferevent_socket_connect_hostname(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bufferevent_sock.c:501](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_sock.c&lang=en#line-501)

  Source: [bufferevent.h:215](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L215) · [bufferevent.h:242](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L242)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_af1c99d06144c004).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Network socket](https://en.wikipedia.org/wiki/Network_socket) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\bufferevent_socket_new`](../../docs/core_catalog/bindings/net.lm2#L13585)

  Create a new socket bufferevent over an existing socket.

  **Result:** a pointer to a newly allocated bufferevent struct, or NULL if an
  error occurred

  **Call shape [`bufferevent_socket_new`](../../docs/core_catalog/bindings/net.lm2#L13585):**

  ```lm2
  net\event\libevent\bufferevent_socket_new(input_base input_fd input_options)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bufferevent_sock.c:348](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_sock.c&lang=en#line-348)

  Source: [bufferevent.h:176](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L176) · [bufferevent.h:190](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L190)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_51690e70e7eca968).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Network socket](https://en.wikipedia.org/wiki/Network_socket) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\bufferevent_ssl_renegotiate`](../../docs/core_catalog/bindings/net.lm2#L15716)

  Tells a bufferevent to begin SSL renegotiation.

  **Call shape [`bufferevent_ssl_renegotiate`](../../docs/core_catalog/bindings/net.lm2#L15716):**

  ```lm2
  net\event\libevent\bufferevent_ssl_renegotiate(input_bev)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bufferevent_ssl.h:120](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent_ssl.h#L120) · [bufferevent_ssl.h:122](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent_ssl.h#L122)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_4c97194268e08c2e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\bufferevent_trigger`](../../docs/core_catalog/bindings/net.lm2#L12176)

  Triggers bufferevent data callbacks.

  **Call shape [`bufferevent_trigger`](../../docs/core_catalog/bindings/net.lm2#L12176):**

  ```lm2
  net\event\libevent\bufferevent_trigger(input_bufev input_iotype input_options)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bufferevent.c:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent.c&lang=en#line-277)

  Source: [bufferevent.h:637](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L637) · [bufferevent.h:649](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L649)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_142aef84ecf6949d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\bufferevent_trigger_event`](../../docs/core_catalog/bindings/net.lm2#L12189)

  Triggers the bufferevent event callback.

  **Call shape [`bufferevent_trigger_event`](../../docs/core_catalog/bindings/net.lm2#L12189):**

  ```lm2
  net\event\libevent\bufferevent_trigger_event(input_bufev input_what input_options)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bufferevent.c:301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent.c&lang=en#line-301)

  Source: [bufferevent.h:652](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L652) · [bufferevent.h:662](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L662)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_492b387935babc8f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\bufferevent_unlock`](../../docs/core_catalog/bindings/net.lm2#L15836)

  Release the lock on a bufferevent. Has no effect if locking was not enabled with BEV_OPT_THREADSAFE.

  **Call shape [`bufferevent_unlock`](../../docs/core_catalog/bindings/net.lm2#L15836):**

  ```lm2
  net\event\libevent\bufferevent_unlock(input_bufev)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bufferevent.c:1033](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent.c&lang=en#line-1033)

  Source: [bufferevent.h:561](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L561) · [bufferevent.h:566](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L566)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_47ed4d90ae9b532c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\bufferevent_write`](../../docs/core_catalog/bindings/net.lm2#L11855)

  Write data to a bufferevent buffer.

  **Result:** 0 if successful, or -1 if an error occurred

  **Call shape [`bufferevent_write`](../../docs/core_catalog/bindings/net.lm2#L11855):**

  ```lm2
  net\event\libevent\bufferevent_write(input_bufev input_data input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bufferevent.c:452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent.c&lang=en#line-452)

  Source: [bufferevent.h:372](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L372) · [bufferevent.h:386](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L386)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_764036394060779f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\bufferevent_write_buffer`](../../docs/core_catalog/bindings/net.lm2#L12102)

  Write data from an evbuffer to a bufferevent buffer. The evbuffer is being drained as a result.

  **Result:** 0 if successful, or -1 if an error occurred

  **Call shape [`bufferevent_write_buffer`](../../docs/core_catalog/bindings/net.lm2#L12102):**

  ```lm2
  net\event\libevent\bufferevent_write_buffer(input_bufev input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bufferevent.c:461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent.c&lang=en#line-461)

  Source: [bufferevent.h:390](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L390) · [bufferevent.h:400](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L400)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_34adc39941e45758).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

### Byte buffers

Data is appended and consumed from the front; some operations use accessible regions without an intermediate copy.

| Arguments | Purpose and use |
| --- | --- |
| `buf`, `buffer`, `outbuf`, `inbuf`, `dst`, `src`, `evbuf` | The destination buffer receives added bytes. Add_buffer/prepend_buffer/remove_buffer moves source data; add_buffer_reference retains a reference to inbuf data. |
| `data`, `data_out`, `datlen`, `len`, `size`, `what` | Add/prepend reads data; remove writes data and consumes it, while copyout writes data_out without consuming. What is a search pattern. Lengths/sizes are byte counts; pullup makes the first size bytes contiguous. |
| `vec`, `vec_out`, `n_vec`, `n_vecs`, `start_at` | Reserve_space returns writable spans in vec with n_vec-entry capacity. After filling them, commit_space reads n_vecs entries with actual iov_len values. Peek returns readable spans in vec_out; add_iovec reads its input vec. |
| `fd`, `seg`, `offset`, `length`, `howmuch` | Read appends data from fd; write sends to fd; howmuch bounds the byte count. File/segment adds span offset/length; add_file takes ownership of fd and closes it after use. |
| `cb`, `cbarg`, `cleanupfn`, `cleanupfn_arg`, `ent`, `arg`, `base`, `flags`, `lock` | Cb with cbarg tracks buffer changes; ent selects a registered callback. Reference retains external data until cleanupfn with cleanupfn_arg. Segment cleanup receives arg. Base defers callbacks; flags/lock selects behavior and synchronization. |
| `pos`, `ptr`, `position`, `how`, `start`, `end`, `at_front` | Pos/start/end bounds search or copying. Ptr_set adjusts ptr by position bytes according to how. At_front selects the front or back for freeze/unfreeze. |
| `n_read_out`, `eol_len_out`, `eol_style`, `fmt`, `varargs`, `ap`, `tag` | Readln returns line length through n_read_out; search_eol returns terminator length through eol_len_out. Eol_style selects line endings. Fmt and its arguments specify text; tag labels the serialized data buffer. |

- [`net\event\evbuffer_add`](../../docs/core_catalog/bindings/net.lm2#L12333)

  Append data to the end of an evbuffer.

  **Result:** 0 on success, -1 on failure.

  **Call shape [`evbuffer_add`](../../docs/core_catalog/bindings/net.lm2#L12333):**

  ```lm2
  net\event\libevent\evbuffer_add(input_buf input_data input_datlen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [buffer.c:1735](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=en#line-1735)

  Source: [buffer.c:1732](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/buffer.c#L1732) · [buffer.h:327](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L327)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_b0e425fd988ccb6a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evbuffer_add_buffer`](../../docs/core_catalog/bindings/net.lm2#L15951)

  Move all data from one evbuffer into another evbuffer.

  **Result:** 0 if successful, or -1 if an error occurred

  **Call shape [`evbuffer_add_buffer`](../../docs/core_catalog/bindings/net.lm2#L15951):**

  ```lm2
  net\event\libevent\evbuffer_add_buffer(input_outbuf input_inbuf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [buffer.c:966](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=en#line-966)

  Source: [buffer.h:441](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L441) · [buffer.h:454](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L454)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_7802a076827cbab9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evbuffer_add_buffer_reference`](../../docs/core_catalog/bindings/net.lm2#L15959)

  Copy data from one evbuffer into another evbuffer.

  **Result:** 0 if successful, or -1 if an error occurred

  **Call shape [`evbuffer_add_buffer_reference`](../../docs/core_catalog/bindings/net.lm2#L15959):**

  ```lm2
  net\event\libevent\evbuffer_add_buffer_reference(input_outbuf input_inbuf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [buffer.c:1012](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=en#line-1012)

  Source: [buffer.h:456](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L456) · [buffer.h:470](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L470)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_2d9b4a1cbd5ad969).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evbuffer_add_cb`](../../docs/core_catalog/bindings/net.lm2#L12660)

  Add a new callback to an evbuffer.

  **Result:** a handle to the callback on success, or NULL on failure.

  **Call shape [`evbuffer_add_cb`](../../docs/core_catalog/bindings/net.lm2#L12660):**

  ```lm2
  net\event\libevent\evbuffer_add_cb(input_buffer input_cb input_cbarg)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [buffer.c:3339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=en#line-3339)

  Source: [buffer.h:895](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L895) · [buffer.h:907](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L907)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_1d1e1a9cfb4eee91).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evbuffer_add_file`](../../docs/core_catalog/bindings/net.lm2#L12780)

  Copy data from a file into the evbuffer for writing to a socket.

  **Result:** 0 if successful, or -1 if an error occurred

  **Call shape [`evbuffer_add_file`](../../docs/core_catalog/bindings/net.lm2#L12780):**

  ```lm2
  net\event\libevent\evbuffer_add_file(input_outbuf input_fd input_offset input_length)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [buffer.c:3301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=en#line-3301)

  Source: [buffer.h:502](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L502) · [buffer.h:527](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L527)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_624540f1d381286f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evbuffer_add_file_segment`](../../docs/core_catalog/bindings/net.lm2#L12969)

  Insert some or all of an evbuffer_file_segment at the end of an evbuffer

  **Result:** 0 on success, -1 on failure.

  **Call shape [`evbuffer_add_file_segment`](../../docs/core_catalog/bindings/net.lm2#L12969):**

  ```lm2
  net\event\libevent\evbuffer_add_file_segment(input_buf input_seg input_offset input_length)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [buffer.c:3199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=en#line-3199)

  Source: [buffer.h:623](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L623) · [buffer.h:646](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L646)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_f66bed401731c3e7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evbuffer_add_iovec`](../../docs/core_catalog/bindings/net.lm2#L13000)

  Append data from 1 or more iovec's to an evbuffer

  **Result:** the number of bytes successfully written to the output buffer.

  **Call shape [`evbuffer_add_iovec`](../../docs/core_catalog/bindings/net.lm2#L13000):**

  ```lm2
  net\event\libevent\evbuffer_add_iovec(input_buffer input_vec input_n_vec)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [buffer.c:635](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=en#line-635)

  Source: [buffer.h:1057](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L1057) · [buffer.h:1071](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L1071)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_4847650a7e057a14).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evbuffer_add_printf`](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_c35aa7a491da2b58)

  Append a formatted string to the end of an evbuffer.

  **Result:** The number of bytes added if successful, or -1 if an error occurred.

  **Call form `evbuffer_add_printf`:** variadic arguments require a finite typed specialization

  **C implementation:** [buffer.c:2913](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=en#line-2913)

  Source: [buffer.h:649](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L649) · [buffer.h:662](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L662)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_c35aa7a491da2b58).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evbuffer_add_reference`](../../docs/core_catalog/bindings/net.lm2#L12369)

  Reference memory into an evbuffer without copying.

  **Result:** 0 if successful, or -1 if an error occurred

  **Call shape [`evbuffer_add_reference`](../../docs/core_catalog/bindings/net.lm2#L12369):**

  ```lm2
  net\event\libevent\evbuffer_add_reference(input_outbuf input_data input_datlen input_cleanupfn input_cleanupfn_arg)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [buffer.c:2926](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=en#line-2926)

  Source: [buffer.h:482](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L482) · [buffer.h:498](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L498)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_705c425142cd951b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evbuffer_add_vprintf`](../../docs/core_catalog/bindings/net.lm2#L12301)

  Append a va_list formatted string to the end of an evbuffer.

  **Result:** The number of bytes added if successful, or -1 if an error occurred.

  **Call shape [`evbuffer_add_vprintf`](../../docs/core_catalog/bindings/net.lm2#L12301):**

  ```lm2
  net\event\libevent\evbuffer_add_vprintf(input_buf input_fmt input_ap)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [buffer.c:2849](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=en#line-2849)

  Source: [buffer.h:668](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L668) · [buffer.h:677](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L677)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_b99905c032e28617).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evbuffer_cb_clear_flags`](../../docs/core_catalog/bindings/net.lm2#L12942)

  Change the flags that are set for a callback on a buffer by removing some

  **Result:** 0 on success, -1 on failure.

  **Call shape [`evbuffer_cb_clear_flags`](../../docs/core_catalog/bindings/net.lm2#L12942):**

  ```lm2
  net\event\libevent\evbuffer_cb_clear_flags(input_buffer input_cb input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [buffer.c:3394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=en#line-3394)

  Source: [buffer.h:948](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L948) · [buffer.h:956](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L956)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_b8017abb69869fec).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evbuffer_cb_set_flags`](../../docs/core_catalog/bindings/net.lm2#L12951)

  Change the flags that are set for a callback on a buffer by adding more.

  **Result:** 0 on success, -1 on failure.

  **Call shape [`evbuffer_cb_set_flags`](../../docs/core_catalog/bindings/net.lm2#L12951):**

  ```lm2
  net\event\libevent\evbuffer_cb_set_flags(input_buffer input_cb input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [buffer.c:3382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=en#line-3382)

  Source: [buffer.h:937](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L937) · [buffer.h:945](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L945)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_0f0d9298e468b4eb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evbuffer_clear_flags`](../../docs/core_catalog/bindings/net.lm2#L12610)

  Change the flags that are set for an evbuffer by removing some.

  **Result:** 0 on success, -1 on failure.

  **Call shape [`evbuffer_clear_flags`](../../docs/core_catalog/bindings/net.lm2#L12610):**

  ```lm2
  net\event\libevent\evbuffer_clear_flags(input_buf input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [buffer.c:387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=en#line-387)

  Source: [buffer.h:217](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L217) · [buffer.h:225](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L225)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_8c934c0bbb0246b6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evbuffer_commit_space`](../../docs/core_catalog/bindings/net.lm2#L12985)

  Commits previously reserved space.

  **Result:** 0 on success, -1 on error

  **Call shape [`evbuffer_commit_space`](../../docs/core_catalog/bindings/net.lm2#L12985):**

  ```lm2
  net\event\libevent\evbuffer_commit_space(input_buf input_vec input_n_vecs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [buffer.c:724](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=en#line-724)

  Source: [buffer.h:302](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L302) · [buffer.h:324](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L324)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_1237d10fcae842ab).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evbuffer_copyout`](../../docs/core_catalog/bindings/net.lm2#L12825)

  Read data from an evbuffer, and leave the buffer unchanged.

  **Result:** the number of bytes read, or -1 if we can't drain the buffer.

  **Call shape [`evbuffer_copyout`](../../docs/core_catalog/bindings/net.lm2#L12825):**

  ```lm2
  net\event\libevent\evbuffer_copyout(input_buf input_data_out input_datlen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [buffer.c:1189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=en#line-1189)

  Source: [buffer.h:353](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L353) · [buffer.h:365](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L365)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_028e2337c95b04e3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evbuffer_copyout_from`](../../docs/core_catalog/bindings/net.lm2#L12843)

  Read data from the middle of an evbuffer, and leave the buffer unchanged.

  **Result:** the number of bytes read, or -1 if we can't drain the buffer.

  **Call shape [`evbuffer_copyout_from`](../../docs/core_catalog/bindings/net.lm2#L12843):**

  ```lm2
  net\event\libevent\evbuffer_copyout_from(input_buf input_pos input_data_out input_datlen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [buffer.c:1195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=en#line-1195)

  Source: [buffer.h:367](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L367) · [buffer.h:380](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L380)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_2f8e510e096b3774).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evbuffer_defer_callbacks`](../../docs/core_catalog/bindings/net.lm2#L13068)

  Force all the callbacks on an evbuffer to be run, not immediately after the evbuffer is altered, but instead from inside the event loop.

  **Call shape [`evbuffer_defer_callbacks`](../../docs/core_catalog/bindings/net.lm2#L13068):**

  ```lm2
  net\event\libevent\evbuffer_defer_callbacks(input_buffer input_base)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [buffer.c:411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=en#line-411)

  Source: [buffer.h:1047](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L1047) · [buffer.h:1055](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L1055)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_d63eb49f4194c8ef).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evbuffer_drain`](../../docs/core_catalog/bindings/net.lm2#L13095)

  Remove a specified number of bytes data from the beginning of an evbuffer.

  **Result:** 0 on success, -1 on failure.

  **Call shape [`evbuffer_drain`](../../docs/core_catalog/bindings/net.lm2#L13095):**

  ```lm2
  net\event\libevent\evbuffer_drain(input_buf input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [buffer.c:1106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=en#line-1106)

  Source: [buffer.h:684](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L684) · [buffer.h:692](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L692)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_4b059911dfbbe405).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evbuffer_enable_locking`](../../docs/core_catalog/bindings/net.lm2#L12794)

  Enable locking on an evbuffer so that it can safely be used by multiple threads at the same time.

  **Result:** 0 on success, -1 on failure.

  **Call shape [`evbuffer_enable_locking`](../../docs/core_catalog/bindings/net.lm2#L12794):**

  ```lm2
  net\event\libevent\evbuffer_enable_locking(input_buf input_lock)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [buffer.c:424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=en#line-424)

  Source: [buffer.h:161](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L161) · [buffer.h:174](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L174)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_c44610cd7f8a0f1d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evbuffer_expand`](../../docs/core_catalog/bindings/net.lm2#L13082)

  Expands the available space in an evbuffer.

  **Result:** 0 if successful, or -1 if an error occurred

  **Call shape [`evbuffer_expand`](../../docs/core_catalog/bindings/net.lm2#L13082):**

  ```lm2
  net\event\libevent\evbuffer_expand(input_buf input_datlen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [buffer.c:2166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=en#line-2166)

  Source: [buffer.h:251](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L251) · [buffer.h:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L262)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_0389714bb2b23d99).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evbuffer_file_segment_add_cleanup_cb`](../../docs/core_catalog/bindings/net.lm2#L12738)

  Add cleanup callback and argument for the callback to an evbuffer_file_segment.

  **Call shape [`evbuffer_file_segment_add_cleanup_cb`](../../docs/core_catalog/bindings/net.lm2#L12738):**

  ```lm2
  net\event\libevent\evbuffer_file_segment_add_cleanup_cb(input_seg input_cb input_arg)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [buffer.c:3151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=en#line-3151)

  Source: [buffer.h:612](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L612) · [buffer.h:620](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L620)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_ae09cfaa3780e092).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evbuffer_file_segment_free`](../../docs/core_catalog/bindings/net.lm2#L15969)

  Free an evbuffer_file_segment

  **Call shape [`evbuffer_file_segment_free`](../../docs/core_catalog/bindings/net.lm2#L15969):**

  ```lm2
  net\event\libevent\evbuffer_file_segment_free(input_seg)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [buffer.c:3160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=en#line-3160)

  Source: [buffer.h:602](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L602) · [buffer.h:610](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L610)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_6ded1e3a9fff4faf).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evbuffer_file_segment_new`](../../docs/core_catalog/bindings/net.lm2#L11543)

  Create and return a new evbuffer_file_segment for reading data from a file and sending it out via an evbuffer.

  **Result:** a new evbuffer_file_segment, or NULL on failure.

  **Call shape [`evbuffer_file_segment_new`](../../docs/core_catalog/bindings/net.lm2#L11543):**

  ```lm2
  net\event\libevent\evbuffer_file_segment_new(input_fd input_offset input_length input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [buffer.c:2969](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=en#line-2969)

  Source: [buffer.c:2965](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/buffer.c#L2965) · [buffer.h:576](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L576)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_7cbec1fceb92412f).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evbuffer_find`](../../docs/core_catalog/bindings/net.lm2#L12317)

  Find a string within an evbuffer.

  **Result:** a pointer to the beginning of the search string, or NULL if the search failed.

  **Call shape [`evbuffer_find`](../../docs/core_catalog/bindings/net.lm2#L12317):**

  ```lm2
  net\event\libevent\evbuffer_find(input_buffer input_what input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [buffer.c:2583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=en#line-2583)

  Source: [buffer_compat.h:99](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer_compat.h#L99) · [buffer_compat.h:108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer_compat.h#L108)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_643d7c7ed8f34ea6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evbuffer_free`](../../docs/core_catalog/bindings/net.lm2#L15893)

  Deallocate storage for an evbuffer.

  **Call shape [`evbuffer_free`](../../docs/core_catalog/bindings/net.lm2#L15893):**

  ```lm2
  net\event\libevent\evbuffer_free(input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [buffer.c:588](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=en#line-588)

  Source: [buffer.h:153](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L153) · [buffer.h:159](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L159)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_11158103da0a59d2).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evbuffer_freeze`](../../docs/core_catalog/bindings/net.lm2#L12753)

  Prevent calls that modify an evbuffer from succeeding. A buffer may frozen at the front, at the back, or at both the front and the back.

  **Result:** 0 on success, -1 on failure.

  **Call shape [`evbuffer_freeze`](../../docs/core_catalog/bindings/net.lm2#L12753):**

  ```lm2
  net\event\libevent\evbuffer_freeze(input_buf input_at_front)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [buffer.c:3406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=en#line-3406)

  Source: [buffer.h:1019](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L1019) · [buffer.h:1034](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L1034)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_e943363c3a6fc5d9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evbuffer_get_contiguous_space`](../../docs/core_catalog/bindings/net.lm2#L15390)

  Returns the number of contiguous available bytes in the first buffer chain.

  **Result:** 0 if no data is available, otherwise the number of available bytes
  in the first buffer chain.

  **Call shape [`evbuffer_get_contiguous_space`](../../docs/core_catalog/bindings/net.lm2#L15390):**

  ```lm2
  net\event\libevent\evbuffer_get_contiguous_space(input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [buffer.c:621](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=en#line-621)

  Source: [buffer.h:236](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L236) · [buffer.h:249](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L249)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_b4d4af7d8f99346d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evbuffer_get_length`](../../docs/core_catalog/bindings/net.lm2#L15397)

  Returns the total number of bytes stored in the evbuffer

  **Result:** the number of bytes stored in the evbuffer

  **Call shape [`evbuffer_get_length`](../../docs/core_catalog/bindings/net.lm2#L15397):**

  ```lm2
  net\event\libevent\evbuffer_get_length(input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [buffer.c:607](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=en#line-607)

  Source: [buffer.h:227](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L227) · [buffer.h:234](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L234)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_72cf4e02aeee7df6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evbuffer_lock`](../../docs/core_catalog/bindings/net.lm2#L15899)

  Acquire the lock on an evbuffer. Has no effect if locking was not enabled with evbuffer_enable_locking.

  **Call shape [`evbuffer_lock`](../../docs/core_catalog/bindings/net.lm2#L15899):**

  ```lm2
  net\event\libevent\evbuffer_lock(input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [buffer.c:595](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=en#line-595)

  Source: [buffer.h:176](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L176) · [buffer.h:181](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L181)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_ab5f7f8fca590f64).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evbuffer_new`](../../docs/core_catalog/bindings/net.lm2#L15229)

  Allocate storage for a new evbuffer.

  **Result:** a pointer to a newly allocated evbuffer struct, or NULL if an error
  occurred

  **Call shape [`evbuffer_new`](../../docs/core_catalog/bindings/net.lm2#L15229):**

  ```lm2
  net\event\libevent\evbuffer_new()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [buffer.c:362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=en#line-362)

  Source: [buffer.h:145](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L145) · [buffer.h:152](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L152)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_a3988625fe2c8b6e).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evbuffer_peek`](../../docs/core_catalog/bindings/net.lm2#L12429)

  Function to peek at data inside an evbuffer without removing it or copying it out.

  **Result:** The number of extents needed.  This may be less than n_vec
  if we didn't need all the evbuffer_iovecs we were given, or more
  than n_vec if we would need more to return all the data that was
  requested.

  **Call shape [`evbuffer_peek`](../../docs/core_catalog/bindings/net.lm2#L12429):**

  ```lm2
  net\event\libevent\evbuffer_peek(input_buffer input_len input_start_at input_vec_out input_n_vec)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [buffer.c:2790](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=en#line-2790)

  Source: [buffer.h:825](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L825) · [buffer.h:854](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L854)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_5660f15d3f8efe3e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evbuffer_prepend`](../../docs/core_catalog/bindings/net.lm2#L12348)

  Prepends data to the beginning of the evbuffer

  **Result:** 0 if successful, or -1 otherwise

  **Call shape [`evbuffer_prepend`](../../docs/core_catalog/bindings/net.lm2#L12348):**

  ```lm2
  net\event\libevent\evbuffer_prepend(input_buf input_data input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [buffer.c:1832](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=en#line-1832)

  Source: [buffer.h:996](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L996) · [buffer.h:1006](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L1006)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_648ced87792f0757).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evbuffer_prepend_buffer`](../../docs/core_catalog/bindings/net.lm2#L15929)

  Prepends all data from the src evbuffer to the beginning of the dst evbuffer.

  **Result:** 0 if successful, or -1 otherwise

  **Call shape [`evbuffer_prepend_buffer`](../../docs/core_catalog/bindings/net.lm2#L15929):**

  ```lm2
  net\event\libevent\evbuffer_prepend_buffer(input_dst input_src)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [buffer.c:1060](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=en#line-1060)

  Source: [buffer.h:1008](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L1008) · [buffer.h:1017](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L1017)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_34e127f50a504c0d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evbuffer_ptr_set`](../../docs/core_catalog/bindings/net.lm2#L13037)

  Sets the search pointer in the buffer to position.

  **Result:** 0 on success or -1 otherwise

  **Call shape [`evbuffer_ptr_set`](../../docs/core_catalog/bindings/net.lm2#L13037):**

  ```lm2
  net\event\libevent\evbuffer_ptr_set(input_buffer input_ptr input_position input_how)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [buffer.c:2628](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=en#line-2628)

  Source: [buffer.h:780](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L780) · [buffer.h:803](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L803)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_5c1392d6294477ea).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evbuffer_pullup`](../../docs/core_catalog/bindings/net.lm2#L12384)

  Makes the data at the beginning of an evbuffer contiguous.

  **Result:** a pointer to the contiguous memory array, or NULL if param size
  requested more data than is present in the buffer.

  **Call shape [`evbuffer_pullup`](../../docs/core_catalog/bindings/net.lm2#L12384):**

  ```lm2
  net\event\libevent\evbuffer_pullup(input_buf input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [buffer.c:1355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=en#line-1355)

  Source: [buffer.h:983](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L983) · [buffer.h:994](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L994)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_0a56f3c7e1d0dd23).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evbuffer_read`](../../docs/core_catalog/bindings/net.lm2#L12724)

  Read from a file descriptor and store the result in an evbuffer.

  **Result:** the number of bytes read, or -1 if an error occurred

  **Call shape [`evbuffer_read`](../../docs/core_catalog/bindings/net.lm2#L12724):**

  ```lm2
  net\event\libevent\evbuffer_read(input_buffer input_fd input_howmuch)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [buffer.c:2289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=en#line-2289)

  Source: [buffer.c:2286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/buffer.c#L2286) · [buffer.h:724](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L724)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_949c8ef7e4a95156).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evbuffer_readline`](../../docs/core_catalog/bindings/net.lm2#L15916)

  Obsolete alias for evbuffer_readln(buffer, NULL, EVBUFFER_EOL_ANY).

  **Result:** pointer to a single line, or NULL if an error occurred

  **Call shape [`evbuffer_readline`](../../docs/core_catalog/bindings/net.lm2#L15916):**

  ```lm2
  net\event\libevent\evbuffer_readline(input_buffer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [buffer.c:1473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=en#line-1473)

  Source: [buffer.c:1468](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/buffer.c#L1468) · [buffer_compat.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer_compat.h#L39)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_86c5f9075ffbefcc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evbuffer_readln`](../../docs/core_catalog/bindings/net.lm2#L12912)

  Read a single line from an evbuffer.

  **Result:** pointer to a single line, or NULL if an error occurred

  **Call shape [`evbuffer_readln`](../../docs/core_catalog/bindings/net.lm2#L12912):**

  ```lm2
  net\event\libevent\evbuffer_readln(input_buffer input_n_read_out input_eol_style)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [buffer.c:1692](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=en#line-1692)

  Source: [buffer.h:423](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L423) · [buffer.h:438](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L438)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_ba96eb7180da3634).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evbuffer_remove`](../../docs/core_catalog/bindings/net.lm2#L12810)

  Read data from an evbuffer and drain the bytes read.

  **Result:** the number of bytes read, or -1 if we can't drain the buffer.

  **Call shape [`evbuffer_remove`](../../docs/core_catalog/bindings/net.lm2#L12810):**

  ```lm2
  net\event\libevent\evbuffer_remove(input_buf input_data input_datlen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [buffer.c:1175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=en#line-1175)

  Source: [buffer.c:1173](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/buffer.c#L1173) · [buffer.h:339](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L339)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_c4b2d2df298741c6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evbuffer_remove_buffer`](../../docs/core_catalog/bindings/net.lm2#L13054)

  Read data from an evbuffer into another evbuffer, draining the bytes from the source buffer. This function avoids copy operations to the extent possible.

  **Result:** the number of bytes read

  **Call shape [`evbuffer_remove_buffer`](../../docs/core_catalog/bindings/net.lm2#L13054):**

  ```lm2
  net\event\libevent\evbuffer_remove_buffer(input_src input_dst input_datlen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [buffer.c:1265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=en#line-1265)

  Source: [buffer.c:1263](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/buffer.c#L1263) · [buffer.h:382](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L382)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_814884cfe44fb79e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evbuffer_remove_cb`](../../docs/core_catalog/bindings/net.lm2#L12644)

  Remove a callback from an evbuffer, given the function and argument used to add it.

  **Result:** 0 if a callback was removed, or -1 if no matching callback was
  found.

  **Call shape [`evbuffer_remove_cb`](../../docs/core_catalog/bindings/net.lm2#L12644):**

  ```lm2
  net\event\libevent\evbuffer_remove_cb(input_buffer input_cb input_cbarg)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [buffer.c:3365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=en#line-3365)

  Source: [buffer.h:921](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L921) · [buffer.h:928](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L928)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_d842805fe012271c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evbuffer_remove_cb_entry`](../../docs/core_catalog/bindings/net.lm2#L12926)

  Remove a callback from an evbuffer, given a handle returned from evbuffer_add_cb.

  **Result:** 0 if a callback was removed, or -1 if no matching callback was
  found.

  **Call shape [`evbuffer_remove_cb_entry`](../../docs/core_catalog/bindings/net.lm2#L12926):**

  ```lm2
  net\event\libevent\evbuffer_remove_cb_entry(input_buffer input_ent)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [buffer.c:3354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=en#line-3354)

  Source: [buffer.h:909](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L909) · [buffer.h:918](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L918)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_9e885280a6afc133).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evbuffer_reserve_space`](../../docs/core_catalog/bindings/net.lm2#L12404)

  Reserves space in the last chain or chains of an evbuffer.

  **Result:** the number of provided extents, or -1 on error.

  **Call shape [`evbuffer_reserve_space`](../../docs/core_catalog/bindings/net.lm2#L12404):**

  ```lm2
  net\event\libevent\evbuffer_reserve_space(input_buf input_size input_vec input_n_vec)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [buffer.c:671](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=en#line-671)

  Source: [buffer.h:264](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L264) · [buffer.h:299](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L299)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_6dc354419e0f524e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evbuffer_search`](../../docs/core_catalog/bindings/net.lm2#L12285)

  Search for a string within an evbuffer.

  **Result:** a struct evbuffer_ptr whose 'pos' field has the offset of the
  first occurrence of the string in the buffer after 'start'.  The 'pos'
  field of the result is -1 if the string was not found.

  **Call shape [`evbuffer_search`](../../docs/core_catalog/bindings/net.lm2#L12285):**

  ```lm2
  net\event\libevent\evbuffer_search(input_buffer input_what input_len input_start)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [buffer.c:2720](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=en#line-2720)

  Source: [buffer.h:737](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L737) · [buffer.h:749](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L749)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_c0a03c7647626e96).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evbuffer_search_eol`](../../docs/core_catalog/bindings/net.lm2#L13019)

  Search for an end-of-line string within an evbuffer.

  **Result:** a struct evbuffer_ptr whose 'pos' field has the offset of the
  first occurrence EOL in the buffer after 'start'.  The 'pos'
  field of the result is -1 if the string was not found.

  **Call shape [`evbuffer_search_eol`](../../docs/core_catalog/bindings/net.lm2#L13019):**

  ```lm2
  net\event\libevent\evbuffer_search_eol(input_buffer input_start input_eol_len_out input_eol_style)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [buffer.c:1602](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=en#line-1602)

  Source: [buffer.h:806](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L806) · [buffer.h:821](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L821)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_d1d5fe817e5b8610).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evbuffer_search_range`](../../docs/core_catalog/bindings/net.lm2#L12266)

  Search for a string within part of an evbuffer.

  **Result:** a struct evbuffer_ptr whose 'pos' field has the offset of the
  first occurrence of the string in the buffer after 'start'.  The 'pos'
  field of the result is -1 if the string was not found.

  **Call shape [`evbuffer_search_range`](../../docs/core_catalog/bindings/net.lm2#L12266):**

  ```lm2
  net\event\libevent\evbuffer_search_range(input_buffer input_what input_len input_start input_end)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [buffer.c:2726](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=en#line-2726)

  Source: [buffer.h:751](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L751) · [buffer.h:766](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L766)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_eed07744eba6205b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evbuffer_set_flags`](../../docs/core_catalog/bindings/net.lm2#L12618)

  Change the flags that are set for an evbuffer by adding more.

  **Result:** 0 on success, -1 on failure.

  **Call shape [`evbuffer_set_flags`](../../docs/core_catalog/bindings/net.lm2#L12618):**

  ```lm2
  net\event\libevent\evbuffer_set_flags(input_buf input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [buffer.c:378](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=en#line-378)

  Source: [buffer.h:208](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L208) · [buffer.h:216](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L216)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_e02238133067da18).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evbuffer_setcb`](../../docs/core_catalog/bindings/net.lm2#L12677)

  Replace all callbacks on an evbuffer with a single new callback, or remove them.

  **Result:** 0 if successful, or -1 on error

  **Call shape [`evbuffer_setcb`](../../docs/core_catalog/bindings/net.lm2#L12677):**

  ```lm2
  net\event\libevent\evbuffer_setcb(input_buffer input_cb input_cbarg)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [buffer.c:3317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=en#line-3317)

  Source: [buffer_compat.h:75](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer_compat.h#L75) · [buffer_compat.h:96](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer_compat.h#L96)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_c3661f1613d8897d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evbuffer_unfreeze`](../../docs/core_catalog/bindings/net.lm2#L12761)

  Re-enable calls that modify an evbuffer.

  **Result:** 0 on success, -1 on failure.

  **Call shape [`evbuffer_unfreeze`](../../docs/core_catalog/bindings/net.lm2#L12761):**

  ```lm2
  net\event\libevent\evbuffer_unfreeze(input_buf input_at_front)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [buffer.c:3418](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=en#line-3418)

  Source: [buffer.h:1035](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L1035) · [buffer.h:1044](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L1044)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_c21ce1dd972764a5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evbuffer_unlock`](../../docs/core_catalog/bindings/net.lm2#L15905)

  Release the lock on an evbuffer. Has no effect if locking was not enabled with evbuffer_enable_locking.

  **Call shape [`evbuffer_unlock`](../../docs/core_catalog/bindings/net.lm2#L15905):**

  ```lm2
  net\event\libevent\evbuffer_unlock(input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [buffer.c:601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=en#line-601)

  Source: [buffer.h:183](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L183) · [buffer.h:188](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L188)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_63bb26fa61d84ce3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evbuffer_write`](../../docs/core_catalog/bindings/net.lm2#L12691)

  Write the contents of an evbuffer to a file descriptor.

  **Result:** the number of bytes written, or -1 if an error occurred

  **Call shape [`evbuffer_write`](../../docs/core_catalog/bindings/net.lm2#L12691):**

  ```lm2
  net\event\libevent\evbuffer_write(input_buffer input_fd)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [buffer.c:2577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=en#line-2577)

  Source: [buffer.h:695](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L695) · [buffer.h:706](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L706)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_592aa37cf267c117).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evbuffer_write_atmost`](../../docs/core_catalog/bindings/net.lm2#L12707)

  Write some of the contents of an evbuffer to a file descriptor.

  **Result:** the number of bytes written, or -1 if an error occurred

  **Call shape [`evbuffer_write_atmost`](../../docs/core_catalog/bindings/net.lm2#L12707):**

  ```lm2
  net\event\libevent\evbuffer_write_atmost(input_buffer input_fd input_howmuch)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [buffer.c:2529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=en#line-2529)

  Source: [buffer.h:708](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L708) · [buffer.h:721](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L721)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_5fc51324cb92d00d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evtag_marshal_buffer`](../../docs/core_catalog/bindings/net.lm2#L12570)

  **Call shape [`evtag_marshal_buffer`](../../docs/core_catalog/bindings/net.lm2#L12570):**

  ```lm2
  net\event\libevent\evtag_marshal_buffer(input_evbuf input_tag input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [event_tagging.c:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent_tagging.c&lang=en#line-271)

  Source: [tag.h:80](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/tag.h#L80)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_405e2b7e9a581187).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

<a id="example-capi_72cf4e02aeee7df6"></a>
#### Call template: `net\event\evbuffer_get_length`

Count three bytes queued in an evbuffer without opening a network connection.

The caller supplies the initialized DATA described below. This template uses existing native resources and buffers, kept alive for the call.

```lm2
Examples:
    usage:
        @net\event\libevent\const_struct_evbuffer: buf
        return: size_t
        run:
            return: net\event\evbuffer_get_length(buf)
```

Native inputs of this example:

| Argument | Value and meaning |
| --- | --- |
| `buf` | A live evbuffer created by evbuffer_new, then populated by a successful evbuffer_add with the three bytes LMX. |

Conditions of this example:

- The fixture checks allocation and evbuffer_add before calling the accessor; no event loop is running on this buffer.
- The fixture owns the evbuffer and releases it with evbuffer_free after the accessor returns; the call borrows it.

The check expects the native result: `3`.

[LMX example](../../docs/core_catalog/bindings/network_extra_libevent.help.lm2#L48) · [LMX test](../../docs/core_catalog/bindings/network_extra_libevent.help.lm2#L61)

Test execution status: `NOT_RUN`.
