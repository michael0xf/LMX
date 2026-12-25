# Buffers and stream I/O

Buffers and stream I/O — the Libevent library.

[All operator groups](../operators.en.md) · [Network events](net-event.en.md)

An **adapter** is an LMX method that passes arguments to an external library function. Tables use that function's parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `net.event`.

An evbuffer stores a byte sequence, while a bufferevent connects input and output buffers to communication events. Consume input from its buffer and queue output in its buffer; watermarks and rate limits control pending work.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| Libevent | [Help](../../docs/core_catalog/bindings/network_extra_libevent.help.lm2) · [Example](../../docs/core_catalog/bindings/help/network_extra_libevent.md#example) | [Adapters](../../docs/core_catalog/bindings/net.lm2#L9892) | Portable event dispatch and buffered I/O. |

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

- [`net.event\bufferevent_add_to_rate_limit_group`](../../docs/core_catalog/bindings/net.lm2#L11120)

  Add 'bev' to the list of bufferevents whose aggregate reading and writing is restricted by 'g'. If 'g' is NULL, remove 'bev' from its current group.

  **Call shape [`bufferevent_add_to_rate_limit_group`](../../docs/core_catalog/bindings/net.lm2#L11120):**

  ```lm2
  net.event\libevent\bufferevent_add_to_rate_limit_group(input_bev input_g)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  A bufferevent may belong to no more than one rate-limit group at a time.
  If 'bev' is already a member of a group, it will be removed from its old
  group before being added to 'g'.

  Return 0 on success and -1 on failure.

  </details>

  **C implementation:** [bufferevent_ratelim.c:735](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_ratelim.c&lang=en#line-735)

  Source: [bufferevent.h:869](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-869) · [LMX adapter: net.lm2:11110](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11110) · [bufferevent.h:880](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-880) · [LMX adapter: net.lm2:11110](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11110)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_4df48167934c523d).

  <a id="reading-method-capi_4df48167934c523d"></a>

  [Explore: How event loops keep programs responsive while operations wait](../read.html?doc=html/reading/events-async.en.md&lang=en)

- [`net.event\bufferevent_decrement_read_limit`](../../docs/core_catalog/bindings/net.lm2#L10918)

  **Call shape [`bufferevent_decrement_read_limit`](../../docs/core_catalog/bindings/net.lm2#L10918):**

  ```lm2
  net.event\libevent\bufferevent_decrement_read_limit(input_bev input_decr)
  ```

  **C implementation:** [bufferevent_ratelim.c:969](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_ratelim.c&lang=en#line-969)

  Source: [bufferevent.h:957](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-957) · [LMX adapter: net.lm2:10911](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-10911) · [bufferevent.h:972](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-972) · [LMX adapter: net.lm2:10911](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-10911)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_e0a4b18718b9785b).

  <a id="reading-method-capi_e0a4b18718b9785b"></a>

  [Explore: How event loops keep programs responsive while operations wait](../read.html?doc=html/reading/events-async.en.md&lang=en)

- [`net.event\bufferevent_decrement_write_limit`](../../docs/core_catalog/bindings/net.lm2#L10924)

  **Call shape [`bufferevent_decrement_write_limit`](../../docs/core_catalog/bindings/net.lm2#L10924):**

  ```lm2
  net.event\libevent\bufferevent_decrement_write_limit(input_bev input_decr)
  ```

  **C implementation:** [bufferevent_ratelim.c:996](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_ratelim.c&lang=en#line-996)

  Source: [bufferevent.h:974](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-974) · [LMX adapter: net.lm2:10911](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-10911)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_d4cf0fa02e4a793e).

  <a id="reading-method-capi_d4cf0fa02e4a793e"></a>

  [Explore: How event loops keep programs responsive while operations wait](../read.html?doc=html/reading/events-async.en.md&lang=en)

- [`net.event\bufferevent_get_read_limit`](../../docs/core_catalog/bindings/net.lm2#L14740)

  Mostly you don't want to use this function from inside libevent; bufferevent_get_read_max_() is more likely what you want

  **Call shape [`bufferevent_get_read_limit`](../../docs/core_catalog/bindings/net.lm2#L14740):**

  ```lm2
  net.event\libevent\bufferevent_get_read_limit(input_bev)
  ```

  <a id="worked-capi_9dfc9d9b9482b5f5"></a>
  **LMX example · `bufferevent_get_read_limit`**

  Collect the inputs of `bufferevent_get_read_limit` in one method description.

  ```lm2
  ReadBuffereventGetReadLimit:
      bev :@net.event\libevent\struct_bufferevent
      return: net.event\libevent\ev_ssize_t
      run:
          return: net.event\libevent\bufferevent_get_read_limit(bev)
  ```

  Calling `run` yields a `ev_ssize_t` value that another method of the same input type can receive.

  **C implementation:** [bufferevent_ratelim.c:819](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_ratelim.c&lang=en#line-819)

  Source: [bufferevent_ratelim.c:816](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_ratelim.c&lang=en#line-816) · [bufferevent.h:915](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-915) · [LMX adapter: net.lm2:14711](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14711)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_9dfc9d9b9482b5f5).

  <a id="reading-method-capi_9dfc9d9b9482b5f5"></a>

  [Explore: How event loops keep programs responsive while operations wait](../read.html?doc=html/reading/events-async.en.md&lang=en)

- [`net.event\bufferevent_get_token_bucket_cfg`](../../docs/core_catalog/bindings/net.lm2#L14424)

  **Call shape [`bufferevent_get_token_bucket_cfg`](../../docs/core_catalog/bindings/net.lm2#L14424):**

  ```lm2
  net.event\libevent\bufferevent_get_token_bucket_cfg(input_bev)
  ```

  **C implementation:** [bufferevent_ratelim.c:925](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_ratelim.c&lang=en#line-925)

  Source: [bufferevent.h:938](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-938) · [LMX adapter: net.lm2:14419](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14419)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_18aef42f2e592723).

  <a id="reading-method-capi_18aef42f2e592723"></a>

  [Explore: How event loops keep programs responsive while operations wait](../read.html?doc=html/reading/events-async.en.md&lang=en)

- [`net.event\bufferevent_get_write_limit`](../../docs/core_catalog/bindings/net.lm2#L14747)

  Mostly you don't want to use this function from inside libevent; bufferevent_get_write_max_() is more likely what you want

  **Call shape [`bufferevent_get_write_limit`](../../docs/core_catalog/bindings/net.lm2#L14747):**

  ```lm2
  net.event\libevent\bufferevent_get_write_limit(input_bev)
  ```

  **C implementation:** [bufferevent_ratelim.c:838](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_ratelim.c&lang=en#line-838)

  Source: [bufferevent_ratelim.c:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_ratelim.c&lang=en#line-835) · [bufferevent.h:929](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-929) · [LMX adapter: net.lm2:14711](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14711)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_f8bf0b727d8709ac).

  <a id="reading-method-capi_f8bf0b727d8709ac"></a>

  [Explore: How event loops keep programs responsive while operations wait](../read.html?doc=html/reading/events-async.en.md&lang=en)

- [`net.event\bufferevent_getwatermark`](../../docs/core_catalog/bindings/net.lm2#L11261)

  Retrieves the watermarks for read or write events. Returns non-zero if events contains not only EV_READ or EV_WRITE. Returns zero if events equal EV_READ or EV_WRITE

  **Call shape [`bufferevent_getwatermark`](../../docs/core_catalog/bindings/net.lm2#L11261):**

  ```lm2
  net.event\libevent\bufferevent_getwatermark(input_bufev input_events input_lowmark input_highmark)
  ```

  **C implementation:** [bufferevent.c:641](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent.c&lang=en#line-641)

  Source: [bufferevent.h:540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-540) · [LMX adapter: net.lm2:11249](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11249) · [bufferevent.h:551](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-551) · [LMX adapter: net.lm2:11249](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11249)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_abf062d82d39df6d).

  <a id="reading-method-capi_abf062d82d39df6d"></a>

  [Explore: How event loops keep programs responsive while operations wait](../read.html?doc=html/reading/events-async.en.md&lang=en)

- [`net.event\bufferevent_rate_limit_group_decrement_read`](../../docs/core_catalog/bindings/net.lm2#L10987)

  **Call shape [`bufferevent_rate_limit_group_decrement_read`](../../docs/core_catalog/bindings/net.lm2#L10987):**

  ```lm2
  net.event\libevent\bufferevent_rate_limit_group_decrement_read(input_arg1 input_arg2)
  ```

  **C implementation:** [bufferevent_ratelim.c:1025](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_ratelim.c&lang=en#line-1025)

  Source: [bufferevent.h:977](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-977) · [LMX adapter: net.lm2:10979](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-10979) · [bufferevent.h:991](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-991) · [LMX adapter: net.lm2:10979](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-10979)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_ba3dba401b5d422a).

  <a id="reading-method-capi_ba3dba401b5d422a"></a>

  [Explore: How event loops keep programs responsive while operations wait](../read.html?doc=html/reading/events-async.en.md&lang=en)

- [`net.event\bufferevent_rate_limit_group_decrement_write`](../../docs/core_catalog/bindings/net.lm2#L10994)

  **Call shape [`bufferevent_rate_limit_group_decrement_write`](../../docs/core_catalog/bindings/net.lm2#L10994):**

  ```lm2
  net.event\libevent\bufferevent_rate_limit_group_decrement_write(input_arg1 input_arg2)
  ```

  **C implementation:** [bufferevent_ratelim.c:1045](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_ratelim.c&lang=en#line-1045)

  Source: [bufferevent.h:994](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-994) · [LMX adapter: net.lm2:10979](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-10979) · [bufferevent_ratelim.c:1045](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_ratelim.c&lang=en#line-1045)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_9855b531485b6d51).

  <a id="reading-method-capi_9855b531485b6d51"></a>

  [Explore: How event loops keep programs responsive while operations wait](../read.html?doc=html/reading/events-async.en.md&lang=en)

- [`net.event\bufferevent_rate_limit_group_free`](../../docs/core_catalog/bindings/net.lm2#L14927)

  Free a rate-limiting group. The group must have no members when this function is called.

  **Call shape [`bufferevent_rate_limit_group_free`](../../docs/core_catalog/bindings/net.lm2#L14927):**

  ```lm2
  net.event\libevent\bufferevent_rate_limit_group_free(input_arg1)
  ```

  **C implementation:** [bufferevent_ratelim.c:724](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_ratelim.c&lang=en#line-724)

  Source: [bufferevent.h:862](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-862) · [LMX adapter: net.lm2:14921](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14921) · [bufferevent.h:867](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-867) · [LMX adapter: net.lm2:14921](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14921)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_d2ba573208e512e2).

  <a id="reading-method-capi_d2ba573208e512e2"></a>

  [Explore: How event loops keep programs responsive while operations wait](../read.html?doc=html/reading/events-async.en.md&lang=en)

- [`net.event\bufferevent_rate_limit_group_get_read_limit`](../../docs/core_catalog/bindings/net.lm2#L14909)

  Mostly you don't want to use this function from inside libevent; bufferevent_get_read_max_() is more likely what you want

  **Call shape [`bufferevent_rate_limit_group_get_read_limit`](../../docs/core_catalog/bindings/net.lm2#L14909):**

  ```lm2
  net.event\libevent\bufferevent_rate_limit_group_get_read_limit(input_arg1)
  ```

  **C implementation:** [bufferevent_ratelim.c:945](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_ratelim.c&lang=en#line-945)

  Source: [bufferevent_ratelim.c:942](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_ratelim.c&lang=en#line-942) · [bufferevent.h:940](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-940) · [LMX adapter: net.lm2:14901](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14901)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_2988151a202248ce).

  <a id="reading-method-capi_2988151a202248ce"></a>

  [Explore: How event loops keep programs responsive while operations wait](../read.html?doc=html/reading/events-async.en.md&lang=en)

- [`net.event\bufferevent_rate_limit_group_get_totals`](../../docs/core_catalog/bindings/net.lm2#L11023)

  Inspect the total bytes read/written on a group.

  **Call shape [`bufferevent_rate_limit_group_get_totals`](../../docs/core_catalog/bindings/net.lm2#L11023):**

  ```lm2
  net.event\libevent\bufferevent_rate_limit_group_get_totals(input_grp input_total_read_out input_total_written_out)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Set the variable pointed to by total_read_out to the total number of bytes
  ever read on grp, and the variable pointed to by total_written_out to the
  total number of bytes ever written on grp.

  </details>

  **C implementation:** [bufferevent_ratelim.c:1065](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_ratelim.c&lang=en#line-1065)

  Source: [bufferevent.h:999](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-999) · [LMX adapter: net.lm2:11014](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11014) · [bufferevent.h:1006](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-1006) · [LMX adapter: net.lm2:11014](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11014)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_2d1d8f3645de34db).

  <a id="reading-method-capi_2d1d8f3645de34db"></a>

  [Explore: How event loops keep programs responsive while operations wait](../read.html?doc=html/reading/events-async.en.md&lang=en)

- [`net.event\bufferevent_rate_limit_group_get_write_limit`](../../docs/core_catalog/bindings/net.lm2#L14917)

  Mostly you don't want to use this function from inside libevent; bufferevent_get_write_max_() is more likely what you want.

  **Call shape [`bufferevent_rate_limit_group_get_write_limit`](../../docs/core_catalog/bindings/net.lm2#L14917):**

  ```lm2
  net.event\libevent\bufferevent_rate_limit_group_get_write_limit(input_arg1)
  ```

  **C implementation:** [bufferevent_ratelim.c:958](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_ratelim.c&lang=en#line-958)

  Source: [bufferevent_ratelim.c:955](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_ratelim.c&lang=en#line-955) · [bufferevent.h:953](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-953) · [LMX adapter: net.lm2:14901](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14901)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_98dcb7b8fada4f17).

  <a id="reading-method-capi_98dcb7b8fada4f17"></a>

  [Explore: How event loops keep programs responsive while operations wait](../read.html?doc=html/reading/events-async.en.md&lang=en)

- [`net.event\bufferevent_rate_limit_group_new`](../../docs/core_catalog/bindings/net.lm2#L12816)

  Create a new rate-limit group for bufferevents. A rate-limit group constrains the maximum number of bytes sent and received, in toto, by all of its bufferevents.

  **Call shape [`bufferevent_rate_limit_group_new`](../../docs/core_catalog/bindings/net.lm2#L12816):**

  ```lm2
  net.event\libevent\bufferevent_rate_limit_group_new(input_base input_cfg)
  ```

  **C implementation:** [bufferevent_ratelim.c:638](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_ratelim.c&lang=en#line-638)

  Source: [bufferevent.h:811](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-811) · [LMX adapter: net.lm2:12803](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-12803) · [bufferevent.h:829](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-829) · [LMX adapter: net.lm2:12803](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-12803)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_9b173be54831dae7).

  <a id="reading-method-capi_9b173be54831dae7"></a>

  [Explore: How event loops keep programs responsive while operations wait](../read.html?doc=html/reading/events-async.en.md&lang=en)

- [`net.event\bufferevent_rate_limit_group_reset_totals`](../../docs/core_catalog/bindings/net.lm2#L14937)

  Reset the total bytes read/written on a group.

  **Call shape [`bufferevent_rate_limit_group_reset_totals`](../../docs/core_catalog/bindings/net.lm2#L14937):**

  ```lm2
  net.event\libevent\bufferevent_rate_limit_group_reset_totals(input_grp)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Reset the number of bytes read or written on grp as given by
  bufferevent_rate_limit_group_reset_totals().

  </details>

  **C implementation:** [bufferevent_ratelim.c:1076](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_ratelim.c&lang=en#line-1076)

  Source: [bufferevent.h:1010](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-1010) · [LMX adapter: net.lm2:14931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14931) · [bufferevent.h:1017](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-1017) · [LMX adapter: net.lm2:14931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14931)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_9a7bf1a6e7778e83).

  <a id="reading-method-capi_9a7bf1a6e7778e83"></a>

  [Explore: How event loops keep programs responsive while operations wait](../read.html?doc=html/reading/events-async.en.md&lang=en)

- [`net.event\bufferevent_rate_limit_group_set_cfg`](../../docs/core_catalog/bindings/net.lm2#L11009)

  Change the rate-limiting settings for a given rate-limiting group.

  **Call shape [`bufferevent_rate_limit_group_set_cfg`](../../docs/core_catalog/bindings/net.lm2#L11009):**

  ```lm2
  net.event\libevent\bufferevent_rate_limit_group_set_cfg(input_arg1 input_arg2)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Return 0 on success, -1 on failure.

  </details>

  **C implementation:** [bufferevent_ratelim.c:672](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_ratelim.c&lang=en#line-672)

  Source: [bufferevent.h:832](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-832) · [LMX adapter: net.lm2:10999](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-10999) · [bufferevent.h:838](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-838) · [LMX adapter: net.lm2:10999](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-10999)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_410138064b821df8).

  <a id="reading-method-capi_410138064b821df8"></a>

  [Explore: How event loops keep programs responsive while operations wait](../read.html?doc=html/reading/events-async.en.md&lang=en)

- [`net.event\bufferevent_rate_limit_group_set_min_share`](../../docs/core_catalog/bindings/net.lm2#L11038)

  Change the smallest quantum we're willing to allocate to any single bufferevent in a group for reading or writing at a time.

  **Call shape [`bufferevent_rate_limit_group_set_min_share`](../../docs/core_catalog/bindings/net.lm2#L11038):**

  ```lm2
  net.event\libevent\bufferevent_rate_limit_group_set_min_share(input_arg1 input_arg2)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The rationale is that, because of TCP/IP protocol overheads and kernel
  behavior, if a rate-limiting group is so tight on bandwidth that you're
  only willing to send 1 byte per tick per bufferevent, you might instead
  want to batch up the reads and writes so that you send N bytes per
  1/N of the bufferevents (chosen at random) each tick, so you still wind
  up send 1 byte per tick per bufferevent on average, but you don't send
  so many tiny packets.

  The default min-share is currently 64 bytes.

  Returns 0 on success, -1 on failure.

  </details>

  **C implementation:** [bufferevent_ratelim.c:703](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_ratelim.c&lang=en#line-703)

  Source: [bufferevent.h:842](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-842) · [LMX adapter: net.lm2:11028](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11028) · [bufferevent.h:859](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-859) · [LMX adapter: net.lm2:11028](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11028)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_9ac10ff53b989e93).

  <a id="reading-method-capi_9ac10ff53b989e93"></a>

  [Explore: How event loops keep programs responsive while operations wait](../read.html?doc=html/reading/events-async.en.md&lang=en)

- [`net.event\bufferevent_remove_from_rate_limit_group`](../../docs/core_catalog/bindings/net.lm2#L14763)

  Remove 'bev' from its current rate-limit group (if any).

  **Call shape [`bufferevent_remove_from_rate_limit_group`](../../docs/core_catalog/bindings/net.lm2#L14763):**

  ```lm2
  net.event\libevent\bufferevent_remove_from_rate_limit_group(input_bev)
  ```

  **C implementation:** [bufferevent_ratelim.c:781](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_ratelim.c&lang=en#line-781)

  Source: [bufferevent.h:883](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-883) · [LMX adapter: net.lm2:14751](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14751) · [bufferevent.h:885](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-885) · [LMX adapter: net.lm2:14751](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14751)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_6b6df8553b0a1abe).

  <a id="reading-method-capi_6b6df8553b0a1abe"></a>

  [Explore: How event loops keep programs responsive while operations wait](../read.html?doc=html/reading/events-async.en.md&lang=en)

- [`net.event\bufferevent_set_rate_limit`](../../docs/core_catalog/bindings/net.lm2#L11135)

  Set the rate-limit of a the bufferevent 'bev' to the one specified in 'cfg'. If 'cfg' is NULL, disable any per-bufferevent rate-limiting on 'bev'.

  **Call shape [`bufferevent_set_rate_limit`](../../docs/core_catalog/bindings/net.lm2#L11135):**

  ```lm2
  net.event\libevent\bufferevent_set_rate_limit(input_bev input_cfg)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Note that only some bufferevent types currently respect rate-limiting.
  They are: socket-based bufferevents (normal and IOCP-based), and SSL-based
  bufferevents.

  Return 0 on success, -1 on failure.

  </details>

  **C implementation:** [bufferevent_ratelim.c:560](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_ratelim.c&lang=en#line-560)

  Source: [bufferevent.h:796](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-796) · [LMX adapter: net.lm2:11125](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11125) · [bufferevent.h:808](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-808) · [LMX adapter: net.lm2:11125](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11125)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_4cf86460fae63aa9).

  <a id="reading-method-capi_4cf86460fae63aa9"></a>

  [Explore: How event loops keep programs responsive while operations wait](../read.html?doc=html/reading/events-async.en.md&lang=en)

- [`net.event\bufferevent_setwatermark`](../../docs/core_catalog/bindings/net.lm2#L11276)

  Sets the watermarks for read and write events.

  **Call shape [`bufferevent_setwatermark`](../../docs/core_catalog/bindings/net.lm2#L11276):**

  ```lm2
  net.event\libevent\bufferevent_setwatermark(input_bufev input_events input_lowmark input_highmark)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  On input, a bufferevent does not invoke the user read callback unless
  there is at least low watermark data in the buffer.	If the read buffer
  is beyond the high watermark, the bufferevent stops reading from the network.
  But be aware that bufferevent input/read buffer can overrun high watermark
  limit (typical example is openssl bufferevent), so you should not relay in
  this.

  On output, the user write callback is invoked whenever the buffered data
  falls below the low watermark.  Filters that write to this bufev will try
  not to write more bytes to this buffer than the high watermark would allow,
  except when flushing.

  Sets the water marks

  </details>

  **C implementation:** [bufferevent.c:594](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent.c&lang=en#line-594)

  Source: [bufferevent.c:589](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent.c&lang=en#line-589) · [bufferevent.h:515](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-515) · [LMX adapter: net.lm2:11266](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11266)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_8544342c0102e0ac).

  <a id="reading-method-capi_8544342c0102e0ac"></a>

  [Explore: How event loops keep programs responsive while operations wait](../read.html?doc=html/reading/events-async.en.md&lang=en)

- [`net.event\ev_token_bucket_cfg_free`](../../docs/core_catalog/bindings/net.lm2#L14948)

  Free all storage held in 'cfg'.

  **Call shape [`ev_token_bucket_cfg_free`](../../docs/core_catalog/bindings/net.lm2#L14948):**

  ```lm2
  net.event\libevent\ev_token_bucket_cfg_free(input_cfg)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Note: 'cfg' is not currently reference-counted; it is not safe to free it
  until no bufferevent is using it.

  </details>

  **C implementation:** [bufferevent_ratelim.c:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_ratelim.c&lang=en#line-176)

  Source: [bufferevent.h:788](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-788) · [LMX adapter: net.lm2:14942](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14942) · [bufferevent.h:794](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-794) · [LMX adapter: net.lm2:14942](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14942)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_2634b817fef112ed).

  <a id="reading-method-capi_2634b817fef112ed"></a>

  [Explore: How event loops keep programs responsive while operations wait](../read.html?doc=html/reading/events-async.en.md&lang=en)

- [`net.event\ev_token_bucket_cfg_new`](../../docs/core_catalog/bindings/net.lm2#L14137)

  Initialize and return a new object to configure the rate-limiting behavior of bufferevents.

  **Call shape [`ev_token_bucket_cfg_new`](../../docs/core_catalog/bindings/net.lm2#L14137):**

  ```lm2
  net.event\libevent\ev_token_bucket_cfg_new(input_read_rate input_read_burst input_write_rate input_write_burst input_tick_len)
  ```

  **C implementation:** [bufferevent_ratelim.c:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_ratelim.c&lang=en#line-143)

  Source: [bufferevent.h:766](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-766) · [LMX adapter: net.lm2:14124](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14124) · [bufferevent.h:783](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-783) · [LMX adapter: net.lm2:14124](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14124)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_f0f94c534d83c796).

  <a id="reading-method-capi_f0f94c534d83c796"></a>

  [Explore: How event loops keep programs responsive while operations wait](../read.html?doc=html/reading/events-async.en.md&lang=en)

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

- [`net.event\bufferevent_base_set`](../../docs/core_catalog/bindings/net.lm2#L12857)

  Assign a bufferevent to a specific event_base.

  **Result:** 0 if successful, or -1 if an error occurred

  **Call shape [`bufferevent_base_set`](../../docs/core_catalog/bindings/net.lm2#L12857):**

  ```lm2
  net.event\libevent\bufferevent_base_set(input_base input_bufev)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  NOTE that only socket bufferevents support this function.

  XXXX Should non-socket bufferevents support this?

  see: bufferevent_new()

  </details>

  **C implementation:** [bufferevent_sock.c:678](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_sock.c&lang=en#line-678)

  Source: [bufferevent_sock.c:676](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_sock.c&lang=en#line-676) · [bufferevent.h:256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-256) · [LMX adapter: net.lm2:12848](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-12848)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_63079a6cc73f92cf).

  <a id="reading-method-capi_63079a6cc73f92cf"></a>

  [Explore: How event loops keep programs responsive while operations wait](../read.html?doc=html/reading/events-async.en.md&lang=en)

- [`net.event\bufferevent_decref`](../../docs/core_catalog/bindings/net.lm2#L14829)

  Public interface to manually decrement the reference count of a bufferevent

  **Result:** 1 if the bufferevent was freed, otherwise 0 (still referenced)

  **Call shape [`bufferevent_decref`](../../docs/core_catalog/bindings/net.lm2#L14829):**

  ```lm2
  net.event\libevent\bufferevent_decref(input_bufev)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Warning: make sure you know what you're doing. This is mainly used in
  conjunction with bufferevent_incref(). This will free up all data associated
  with a bufferevent if the reference count hits 0.

  </details>

  **C implementation:** [bufferevent.c:799](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent.c&lang=en#line-799)

  Source: [bufferevent.h:580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-580) · [LMX adapter: net.lm2:14822](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14822) · [bufferevent.h:592](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-592) · [LMX adapter: net.lm2:14822](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14822)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_231dd8c497b2bede).

  <a id="reading-method-capi_231dd8c497b2bede"></a>

  [Explore: How event loops keep programs responsive while operations wait](../read.html?doc=html/reading/events-async.en.md&lang=en)

- [`net.event\bufferevent_disable`](../../docs/core_catalog/bindings/net.lm2#L11193)

  Disable a bufferevent.

  **Result:** 0 if successful, or -1 if an error occurred

  **Call shape [`bufferevent_disable`](../../docs/core_catalog/bindings/net.lm2#L11193):**

  ```lm2
  net.event\libevent\bufferevent_disable(input_bufev input_event)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  see: bufferevent_enable()

  </details>

  **C implementation:** [bufferevent.c:573](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent.c&lang=en#line-573)

  Source: [bufferevent.h:465](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-465) · [LMX adapter: net.lm2:11184](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11184) · [bufferevent.h:474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-474) · [LMX adapter: net.lm2:11184](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11184)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_eb21bc36692ce9ad).

  <a id="reading-method-capi_eb21bc36692ce9ad"></a>

  [Explore: How event loops keep programs responsive while operations wait](../read.html?doc=html/reading/events-async.en.md&lang=en)

- [`net.event\bufferevent_enable`](../../docs/core_catalog/bindings/net.lm2#L11201)

  Enable a bufferevent.

  **Result:** 0 if successful, or -1 if an error occurred

  **Call shape [`bufferevent_enable`](../../docs/core_catalog/bindings/net.lm2#L11201):**

  ```lm2
  net.event\libevent\bufferevent_enable(input_bufev input_event)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  see: bufferevent_disable()

  </details>

  **C implementation:** [bufferevent.c:482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent.c&lang=en#line-482)

  Source: [bufferevent.h:454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-454) · [LMX adapter: net.lm2:11184](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11184) · [bufferevent.h:463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-463) · [LMX adapter: net.lm2:11184](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11184)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_5235980c9a2d842b).

  <a id="reading-method-capi_5235980c9a2d842b"></a>

  [Explore: How event loops keep programs responsive while operations wait](../read.html?doc=html/reading/events-async.en.md&lang=en)

- [`net.event\bufferevent_filter_new`](../../docs/core_catalog/bindings/net.lm2#L10890)

  Allocate a new filtering bufferevent on top of an existing bufferevent.

  **Call shape [`bufferevent_filter_new`](../../docs/core_catalog/bindings/net.lm2#L10890):**

  ```lm2
  net.event\libevent\bufferevent_filter_new(input_underlying input_input_filter input_output_filter input_options input_free_context input_ctx)
  ```

  **C implementation:** [bufferevent_filter.c:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_filter.c&lang=en#line-170)

  Source: [bufferevent.h:707](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-707) · [LMX adapter: net.lm2:10874](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-10874) · [bufferevent.h:722](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-722) · [LMX adapter: net.lm2:10874](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-10874)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_9bead9ae0eb671e6).

  <a id="reading-method-capi_9bead9ae0eb671e6"></a>

  [Explore: How event loops keep programs responsive while operations wait](../read.html?doc=html/reading/events-async.en.md&lang=en)

- [`net.event\bufferevent_flush`](../../docs/core_catalog/bindings/net.lm2#L11217)

  Triggers the bufferevent to produce more data if possible.

  **Result:** -1 on failure, 0 if no data was produces, 1 if data was produced

  **Call shape [`bufferevent_flush`](../../docs/core_catalog/bindings/net.lm2#L11217):**

  ```lm2
  net.event\libevent\bufferevent_flush(input_bufev input_iotype input_mode)
  ```

  **C implementation:** [bufferevent.c:667](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent.c&lang=en#line-667)

  Source: [bufferevent.h:609](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-609) · [LMX adapter: net.lm2:11206](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11206) · [bufferevent.h:618](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-618) · [LMX adapter: net.lm2:11206](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11206)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_d603913774b76fe3).

  <a id="reading-method-capi_d603913774b76fe3"></a>

  [Explore: How event loops keep programs responsive while operations wait](../read.html?doc=html/reading/events-async.en.md&lang=en)

- [`net.event\bufferevent_free`](../../docs/core_catalog/bindings/net.lm2#L14877)

  Deallocate the storage associated with a bufferevent structure.

  **Call shape [`bufferevent_free`](../../docs/core_catalog/bindings/net.lm2#L14877):**

  ```lm2
  net.event\libevent\bufferevent_free(input_bufev)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If there is pending data to write on the bufferevent, it probably won't be
  flushed before the bufferevent is freed.

  </details>

  **C implementation:** [bufferevent.c:806](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent.c&lang=en#line-806)

  Source: [bufferevent.h:296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-296) · [LMX adapter: net.lm2:14872](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14872) · [bufferevent.h:305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-305) · [LMX adapter: net.lm2:14872](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14872)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_c775bc31b21defff).

  <a id="reading-method-capi_c775bc31b21defff"></a>

  [Explore: How event loops keep programs responsive while operations wait](../read.html?doc=html/reading/events-async.en.md&lang=en)

- [`net.event\bufferevent_get_base`](../../docs/core_catalog/bindings/net.lm2#L14786)

  Return the event_base used by a bufferevent

  **Call shape [`bufferevent_get_base`](../../docs/core_catalog/bindings/net.lm2#L14786):**

  ```lm2
  net.event\libevent\bufferevent_get_base(input_bev)
  ```

  **C implementation:** [bufferevent.c:436](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent.c&lang=en#line-436)

  Source: [bufferevent.h:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-270) · [LMX adapter: net.lm2:14780](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14780) · [bufferevent.h:274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-274) · [LMX adapter: net.lm2:14780](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14780)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_b0b92b2fa37a2319).

  <a id="reading-method-capi_b0b92b2fa37a2319"></a>

  [Explore: How event loops keep programs responsive while operations wait](../read.html?doc=html/reading/events-async.en.md&lang=en)

- [`net.event\bufferevent_get_enabled`](../../docs/core_catalog/bindings/net.lm2#L14868)

  Return the events that are enabled on a given bufferevent.

  **Result:** A combination of EV_READ | EV_WRITE

  **Call shape [`bufferevent_get_enabled`](../../docs/core_catalog/bindings/net.lm2#L14868):**

  ```lm2
  net.event\libevent\bufferevent_get_enabled(input_bufev)
  ```

  **C implementation:** [bufferevent.c:919](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent.c&lang=en#line-919)

  Source: [bufferevent.h:476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-476) · [LMX adapter: net.lm2:14861](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14861) · [bufferevent.h:483](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-483) · [LMX adapter: net.lm2:14861](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14861)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_09ca7f1d93ba06fa).

  <a id="reading-method-capi_09ca7f1d93ba06fa"></a>

  [Explore: How event loops keep programs responsive while operations wait](../read.html?doc=html/reading/events-async.en.md&lang=en)

- [`net.event\bufferevent_get_input`](../../docs/core_catalog/bindings/net.lm2#L14840)

  Returns the input buffer.

  **Result:** the evbuffer object for the input buffer

  **Call shape [`bufferevent_get_input`](../../docs/core_catalog/bindings/net.lm2#L14840):**

  ```lm2
  net.event\libevent\bufferevent_get_input(input_bufev)
  ```

  <a id="worked-capi_145f0c07779ef50b"></a>
  **LMX example · `bufferevent_get_input`**

  Save the address returned by `bufferevent_get_input` and check it before accessing the data.

  ```lm2
  address :@net.event\libevent\struct_evbuffer net.event\libevent\bufferevent_get_input(bufev)
  hasAddress :int (address != 0)
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  <details>
  <summary>Details from the library documentation</summary>

  The user MUST NOT set the callback on this buffer.

  </details>

  **C implementation:** [bufferevent.c:424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent.c&lang=en#line-424)

  Source: [bufferevent.h:427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-427) · [LMX adapter: net.lm2:14833](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14833) · [bufferevent.h:437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-437) · [LMX adapter: net.lm2:14833](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14833)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_145f0c07779ef50b).

  <a id="reading-method-capi_145f0c07779ef50b"></a>

  [Explore: How event loops keep programs responsive while operations wait](../read.html?doc=html/reading/events-async.en.md&lang=en)

- [`net.event\bufferevent_get_max_single_read`](../../docs/core_catalog/bindings/net.lm2#L14717)

  Get the current size limit for single read operation.

  **Call shape [`bufferevent_get_max_single_read`](../../docs/core_catalog/bindings/net.lm2#L14717):**

  ```lm2
  net.event\libevent\bufferevent_get_max_single_read(input_bev)
  ```

  **C implementation:** [bufferevent_ratelim.c:883](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_ratelim.c&lang=en#line-883)

  Source: [bufferevent.h:907](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-907) · [LMX adapter: net.lm2:14711](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14711) · [bufferevent.h:909](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-909) · [LMX adapter: net.lm2:14711](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14711)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_9ad3412f6cb97319).

  <a id="reading-method-capi_9ad3412f6cb97319"></a>

  [Explore: How event loops keep programs responsive while operations wait](../read.html?doc=html/reading/events-async.en.md&lang=en)

- [`net.event\bufferevent_get_max_single_write`](../../docs/core_catalog/bindings/net.lm2#L14723)

  Get the current size limit for single write operation.

  **Call shape [`bufferevent_get_max_single_write`](../../docs/core_catalog/bindings/net.lm2#L14723):**

  ```lm2
  net.event\libevent\bufferevent_get_max_single_write(input_bev)
  ```

  **C implementation:** [bufferevent_ratelim.c:894](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_ratelim.c&lang=en#line-894)

  Source: [bufferevent.h:911](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-911) · [LMX adapter: net.lm2:14711](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14711) · [bufferevent.h:913](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-913) · [LMX adapter: net.lm2:14711](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14711)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_cc42169eb1ca6d58).

  <a id="reading-method-capi_cc42169eb1ca6d58"></a>

  [Explore: How event loops keep programs responsive while operations wait](../read.html?doc=html/reading/events-async.en.md&lang=en)

- [`net.event\bufferevent_get_max_to_read`](../../docs/core_catalog/bindings/net.lm2#L14728)

  **Call shape [`bufferevent_get_max_to_read`](../../docs/core_catalog/bindings/net.lm2#L14728):**

  ```lm2
  net.event\libevent\bufferevent_get_max_to_read(input_bev)
  ```

  **C implementation:** [bufferevent_ratelim.c:905](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_ratelim.c&lang=en#line-905)

  Source: [bufferevent.h:933](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-933) · [LMX adapter: net.lm2:14711](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14711)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_288c3718784a0513).

  <a id="reading-method-capi_288c3718784a0513"></a>

  [Explore: How event loops keep programs responsive while operations wait](../read.html?doc=html/reading/events-async.en.md&lang=en)

- [`net.event\bufferevent_get_max_to_write`](../../docs/core_catalog/bindings/net.lm2#L14733)

  **Call shape [`bufferevent_get_max_to_write`](../../docs/core_catalog/bindings/net.lm2#L14733):**

  ```lm2
  net.event\libevent\bufferevent_get_max_to_write(input_bev)
  ```

  **C implementation:** [bufferevent_ratelim.c:915](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_ratelim.c&lang=en#line-915)

  Source: [bufferevent.h:935](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-935) · [LMX adapter: net.lm2:14711](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14711)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_2cc847475b14e168).

  <a id="reading-method-capi_2cc847475b14e168"></a>

  [Explore: How event loops keep programs responsive while operations wait](../read.html?doc=html/reading/events-async.en.md&lang=en)

- [`net.event\bufferevent_get_openssl_error`](../../docs/core_catalog/bindings/net.lm2#L14796)

  Return the most recent OpenSSL error reported on an SSL bufferevent.

  **Call shape [`bufferevent_get_openssl_error`](../../docs/core_catalog/bindings/net.lm2#L14796):**

  ```lm2
  net.event\libevent\bufferevent_get_openssl_error(input_bev)
  ```

  Source: [bufferevent_ssl.h:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent_ssl.h&lang=en#line-124) · [LMX adapter: net.lm2:14790](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14790) · [bufferevent_ssl.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent_ssl.h&lang=en#line-126) · [LMX adapter: net.lm2:14790](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14790)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_6e5f080e43b1b99a).

  <a id="reading-method-capi_6e5f080e43b1b99a"></a>

  [Explore: How event loops keep programs responsive while operations wait](../read.html?doc=html/reading/events-async.en.md&lang=en)

- [`net.event\bufferevent_get_output`](../../docs/core_catalog/bindings/net.lm2#L14847)

  Returns the output buffer.

  **Result:** the evbuffer object for the output buffer

  **Call shape [`bufferevent_get_output`](../../docs/core_catalog/bindings/net.lm2#L14847):**

  ```lm2
  net.event\libevent\bufferevent_get_output(input_bufev)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The user MUST NOT set the callback on this buffer.

  When filters are being used, the filters need to be manually
  triggered if the output buffer was manipulated.

  </details>

  **C implementation:** [bufferevent.c:430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent.c&lang=en#line-430)

  Source: [bufferevent.h:439](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-439) · [LMX adapter: net.lm2:14833](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14833) · [bufferevent.h:452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-452) · [LMX adapter: net.lm2:14833](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14833)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_c8f682a6417e9807).

  <a id="reading-method-capi_c8f682a6417e9807"></a>

  [Explore: How event loops keep programs responsive while operations wait](../read.html?doc=html/reading/events-async.en.md&lang=en)

- [`net.event\bufferevent_get_priority`](../../docs/core_catalog/bindings/net.lm2#L14434)

  Return the priority of a bufferevent.

  **Call shape [`bufferevent_get_priority`](../../docs/core_catalog/bindings/net.lm2#L14434):**

  ```lm2
  net.event\libevent\bufferevent_get_priority(input_bufev)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Only supported for socket bufferevents

  </details>

  **C implementation:** [bufferevent.c:442](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent.c&lang=en#line-442)

  Source: [bufferevent.h:288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-288) · [LMX adapter: net.lm2:14428](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14428) · [bufferevent.h:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-294) · [LMX adapter: net.lm2:14428](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14428)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_938ebc88556700c2).

  <a id="reading-method-capi_938ebc88556700c2"></a>

  [Explore: How event loops keep programs responsive while operations wait](../read.html?doc=html/reading/events-async.en.md&lang=en)

- [`net.event\bufferevent_get_underlying`](../../docs/core_catalog/bindings/net.lm2#L14807)

  Returns the underlying bufferevent associated with a bufferevent (if the bufferevent is a wrapper), or NULL if there is no underlying bufferevent.

  **Call shape [`bufferevent_get_underlying`](../../docs/core_catalog/bindings/net.lm2#L14807):**

  ```lm2
  net.event\libevent\bufferevent_get_underlying(input_bufev)
  ```

  **C implementation:** [bufferevent.c:929](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent.c&lang=en#line-929)

  Source: [bufferevent.h:365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-365) · [LMX adapter: net.lm2:14800](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14800) · [bufferevent.h:370](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-370) · [LMX adapter: net.lm2:14800](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14800)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_8c88fb34c150bcf1).

  <a id="reading-method-capi_8c88fb34c150bcf1"></a>

  [Explore: How event loops keep programs responsive while operations wait](../read.html?doc=html/reading/events-async.en.md&lang=en)

- [`net.event\bufferevent_getcb`](../../docs/core_catalog/bindings/net.lm2#L11075)

  Retrieves the callbacks for a bufferevent.

  **Call shape [`bufferevent_getcb`](../../docs/core_catalog/bindings/net.lm2#L11075):**

  ```lm2
  net.event\libevent\bufferevent_getcb(input_bufev input_readcb_ptr input_writecb_ptr input_eventcb_ptr input_cbarg_ptr)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  see: buffervent_setcb()

  </details>

  **C implementation:** [bufferevent.c:404](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent.c&lang=en#line-404)

  Source: [bufferevent.h:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-327) · [LMX adapter: net.lm2:11059](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11059) · [bufferevent.h:342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-342) · [LMX adapter: net.lm2:11059](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11059)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_ffccff559e52d5d3).

  <a id="reading-method-capi_ffccff559e52d5d3"></a>

  [Explore: How event loops keep programs responsive while operations wait](../read.html?doc=html/reading/events-async.en.md&lang=en)

- [`net.event\bufferevent_getfd`](../../docs/core_catalog/bindings/net.lm2#L14818)

  Returns the file descriptor associated with a bufferevent, or -1 if no file descriptor is associated with the bufferevent.

  **Call shape [`bufferevent_getfd`](../../docs/core_catalog/bindings/net.lm2#L14818):**

  ```lm2
  net.event\libevent\bufferevent_getfd(input_bufev)
  ```

  **C implementation:** [bufferevent.c:880](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent.c&lang=en#line-880)

  Source: [bufferevent.h:358](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-358) · [LMX adapter: net.lm2:14811](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14811) · [bufferevent.h:363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-363) · [LMX adapter: net.lm2:14811](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14811)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_3f7450a88cd6114f).

  <a id="reading-method-capi_3f7450a88cd6114f"></a>

  [Explore: How event loops keep programs responsive while operations wait](../read.html?doc=html/reading/events-async.en.md&lang=en)

- [`net.event\bufferevent_incref`](../../docs/core_catalog/bindings/net.lm2#L14884)

  Public interface to manually increase the reference count of a bufferevent this is useful in situations where a user may reference the bufferevent somewhere else (unknown to libevent)

  **Call shape [`bufferevent_incref`](../../docs/core_catalog/bindings/net.lm2#L14884):**

  ```lm2
  net.event\libevent\bufferevent_incref(input_bufev)
  ```

  **C implementation:** [bufferevent.c:815](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent.c&lang=en#line-815)

  Source: [bufferevent.h:569](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-569) · [LMX adapter: net.lm2:14872](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14872) · [bufferevent.h:578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-578) · [LMX adapter: net.lm2:14872](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14872)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_c0ec99ec19cb6454).

  <a id="reading-method-capi_c0ec99ec19cb6454"></a>

  [Explore: How event loops keep programs responsive while operations wait](../read.html?doc=html/reading/events-async.en.md&lang=en)

- [`net.event\bufferevent_lock`](../../docs/core_catalog/bindings/net.lm2#L14890)

  Acquire the lock on a bufferevent. Has no effect if locking was not enabled with BEV_OPT_THREADSAFE.

  **Call shape [`bufferevent_lock`](../../docs/core_catalog/bindings/net.lm2#L14890):**

  ```lm2
  net.event\libevent\bufferevent_lock(input_bufev)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  For use by user programs only; internally, we should be calling
  either bufferevent_incref_and_lock_(), or BEV_LOCK.

  </details>

  **C implementation:** [bufferevent.c:1027](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent.c&lang=en#line-1027)

  Source: [bufferevent.c:1024](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent.c&lang=en#line-1024) · [bufferevent.h:554](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-554) · [LMX adapter: net.lm2:14872](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14872)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_f2aca39eb986df91).

  <a id="reading-method-capi_f2aca39eb986df91"></a>

  [Explore: How event loops keep programs responsive while operations wait](../read.html?doc=html/reading/events-async.en.md&lang=en)

- [`net.event\bufferevent_new`](../../docs/core_catalog/bindings/net.lm2#L10483)

  Create a new bufferevent for an fd.

  **Result:** a pointer to a newly allocated bufferevent struct, or NULL if an
  error occurred

  **Call shape [`bufferevent_new`](../../docs/core_catalog/bindings/net.lm2#L10483):**

  ```lm2
  net.event\libevent\bufferevent_new(input_fd input_readcb input_writecb input_errorcb input_cbarg)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function is deprecated.  Use bufferevent_socket_new and
  bufferevent_set_callbacks instead.

  Libevent provides an abstraction on top of the regular event callbacks.
  This abstraction is called a buffered event.  A buffered event provides
  input and output buffers that get filled and drained automatically.  The
  user of a buffered event no longer deals directly with the I/O, but
  instead is reading from input and writing to output buffers.

  Once initialized, the bufferevent structure can be used repeatedly with
  bufferevent_enable() and bufferevent_disable().

  When read enabled the bufferevent will try to read from the file descriptor
  and call the read callback.  The write callback is executed whenever the
  output buffer is drained below the write low watermark, which is 0 by
  default.

  If multiple bases are in use, bufferevent_base_set() must be called before
  enabling the bufferevent for the first time.

  deprecated: This function is deprecated because it uses the current
  event base, and as such can be error prone for multithreaded programs.
  Use bufferevent_socket_new() instead.

  see: bufferevent_base_set(), bufferevent_free()

  </details>

  **C implementation:** [bufferevent_sock.c:559](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_sock.c&lang=en#line-559)

  Source: [bufferevent_compat.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent_compat.h&lang=en#line-36) · [LMX adapter: net.lm2:10467](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-10467) · [bufferevent_compat.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent_compat.h&lang=en#line-78) · [LMX adapter: net.lm2:10467](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-10467)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_b5c49ff44eb2cf5e).

  <a id="reading-method-capi_b5c49ff44eb2cf5e"></a>

  [Explore: How event loops keep programs responsive while operations wait](../read.html?doc=html/reading/events-async.en.md&lang=en)

- [`net.event\bufferevent_openssl_filter_new`](../../docs/core_catalog/bindings/net.lm2#L12878)

  Create a new SSL bufferevent to send its data over another bufferevent.

  **Result:** A new bufferevent on success, or NULL on failure

  **Call shape [`bufferevent_openssl_filter_new`](../../docs/core_catalog/bindings/net.lm2#L12878):**

  ```lm2
  net.event\libevent\bufferevent_openssl_filter_new(input_base input_underlying input_ssl input_state input_options)
  ```

  Source: [bufferevent_ssl.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent_ssl.h&lang=en#line-56) · [LMX adapter: net.lm2:12862](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-12862) · [bufferevent_ssl.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent_ssl.h&lang=en#line-69) · [LMX adapter: net.lm2:12862](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-12862)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_b4b139712bbbdbb8).

  <a id="reading-method-capi_b4b139712bbbdbb8"></a>

  [Explore: How event loops keep programs responsive while operations wait](../read.html?doc=html/reading/events-async.en.md&lang=en)

- [`net.event\bufferevent_openssl_get_allow_dirty_shutdown`](../../docs/core_catalog/bindings/net.lm2#L14757)

  Control how to report dirty SSL shutdowns.

  **Call shape [`bufferevent_openssl_get_allow_dirty_shutdown`](../../docs/core_catalog/bindings/net.lm2#L14757):**

  ```lm2
  net.event\libevent\bufferevent_openssl_get_allow_dirty_shutdown(input_bev)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If the peer (or the network, or an attacker) closes the TCP
  connection before closing the SSL channel, and the protocol is SSL >= v3,
  this is a "dirty" shutdown.  If allow_dirty_shutdown is 0 (default),
  this is reported as BEV_EVENT_ERROR.

  If instead allow_dirty_shutdown=1, a dirty shutdown is reported as
  BEV_EVENT_EOF.

  (Note that if the protocol is < SSLv3, you will always receive
  BEV_EVENT_EOF, since SSL 2 and earlier cannot distinguish a secure
  connection close from a dirty one.  This is one reason (among many)
  not to use SSL 2.)

  </details>

  Source: [bufferevent_ssl.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent_ssl.h&lang=en#line-93) · [LMX adapter: net.lm2:14751](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14751) · [bufferevent_ssl.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent_ssl.h&lang=en#line-110) · [LMX adapter: net.lm2:14751](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14751)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_39a3f257e34dbd57).

  <a id="reading-method-capi_39a3f257e34dbd57"></a>

  [Explore: How event loops keep programs responsive while operations wait](../read.html?doc=html/reading/events-async.en.md&lang=en)

- [`net.event\bufferevent_openssl_get_ssl`](../../docs/core_catalog/bindings/net.lm2#L14857)

  Return the underlying openssl SSL * object for an SSL bufferevent.

  **Call shape [`bufferevent_openssl_get_ssl`](../../docs/core_catalog/bindings/net.lm2#L14857):**

  ```lm2
  net.event\libevent\bufferevent_openssl_get_ssl(input_bufev)
  ```

  Source: [bufferevent_ssl.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent_ssl.h&lang=en#line-115) · [LMX adapter: net.lm2:14851](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14851) · [bufferevent_ssl.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent_ssl.h&lang=en#line-118) · [LMX adapter: net.lm2:14851](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14851)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_cb8dd7f1d0e8c25e).

  <a id="reading-method-capi_cb8dd7f1d0e8c25e"></a>

  [Explore: How event loops keep programs responsive while operations wait](../read.html?doc=html/reading/events-async.en.md&lang=en)

- [`net.event\bufferevent_openssl_set_allow_dirty_shutdown`](../../docs/core_catalog/bindings/net.lm2#L10948)

  **Call shape [`bufferevent_openssl_set_allow_dirty_shutdown`](../../docs/core_catalog/bindings/net.lm2#L10948):**

  ```lm2
  net.event\libevent\bufferevent_openssl_set_allow_dirty_shutdown(input_bev input_allow_dirty_shutdown)
  ```

  Source: [bufferevent_ssl.h:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent_ssl.h&lang=en#line-112) · [LMX adapter: net.lm2:10942](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-10942)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_706283a598bf318c).

  <a id="reading-method-capi_706283a598bf318c"></a>

  [Explore: How event loops keep programs responsive while operations wait](../read.html?doc=html/reading/events-async.en.md&lang=en)

- [`net.event\bufferevent_openssl_socket_new`](../../docs/core_catalog/bindings/net.lm2#L12667)

  Create a new SSL bufferevent to send its data over an SSL * on a socket.

  **Result:** A new bufferevent on success, or NULL on failure.

  **Call shape [`bufferevent_openssl_socket_new`](../../docs/core_catalog/bindings/net.lm2#L12667):**

  ```lm2
  net.event\libevent\bufferevent_openssl_socket_new(input_base input_fd input_ssl input_state input_options)
  ```

  Source: [bufferevent_ssl.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent_ssl.h&lang=en#line-75) · [LMX adapter: net.lm2:12652](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-12652) · [bufferevent_ssl.h:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent_ssl.h&lang=en#line-87) · [LMX adapter: net.lm2:12652](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-12652)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_f7092a1ab731d29a).

  <a id="reading-method-capi_f7092a1ab731d29a"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.event\bufferevent_pair_get_partner`](../../docs/core_catalog/bindings/net.lm2#L14707)

  Given one bufferevent returned by bufferevent_pair_new(), returns the other one if it still exists. Otherwise returns NULL.

  **Call shape [`bufferevent_pair_get_partner`](../../docs/core_catalog/bindings/net.lm2#L14707):**

  ```lm2
  net.event\libevent\bufferevent_pair_get_partner(input_bev)
  ```

  **C implementation:** [bufferevent_pair.c:340](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_pair.c&lang=en#line-340)

  Source: [bufferevent.h:744](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-744) · [LMX adapter: net.lm2:14700](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14700) · [bufferevent.h:749](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-749) · [LMX adapter: net.lm2:14700](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14700)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_6736d7c14271b3c2).

  <a id="reading-method-capi_6736d7c14271b3c2"></a>

  [Explore: How event loops keep programs responsive while operations wait](../read.html?doc=html/reading/events-async.en.md&lang=en)

- [`net.event\bufferevent_pair_new`](../../docs/core_catalog/bindings/net.lm2#L12786)

  Allocate a pair of linked bufferevents. The bufferevents behave as would two bufferevent_sock instances connected to opposite ends of a socketpair(), except that no internal socketpair is allocated.

  **Result:** 0 on success, -1 on failure.

  **Call shape [`bufferevent_pair_new`](../../docs/core_catalog/bindings/net.lm2#L12786):**

  ```lm2
  net.event\libevent\bufferevent_pair_new(input_base input_options input_pair)
  ```

  **C implementation:** [bufferevent_pair.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_pair.c&lang=en#line-115)

  Source: [bufferevent.h:730](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-730) · [LMX adapter: net.lm2:12774](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-12774) · [bufferevent.h:741](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-741) · [LMX adapter: net.lm2:12774](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-12774)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_d20dd404394b1e79).

  <a id="reading-method-capi_d20dd404394b1e79"></a>

  [Explore: How event loops keep programs responsive while operations wait](../read.html?doc=html/reading/events-async.en.md&lang=en)

- [`net.event\bufferevent_priority_set`](../../docs/core_catalog/bindings/net.lm2#L10961)

  Assign a priority to a bufferevent.

  **Result:** 0 if successful, or -1 if an error occurred

  **Call shape [`bufferevent_priority_set`](../../docs/core_catalog/bindings/net.lm2#L10961):**

  ```lm2
  net.event\libevent\bufferevent_priority_set(input_bufev input_pri)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Only supported for socket bufferevents.

  XXXX Should non-socket bufferevents support this?

  </details>

  **C implementation:** [bufferevent_sock.c:654](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_sock.c&lang=en#line-654)

  Source: [bufferevent_sock.c:652](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_sock.c&lang=en#line-652) · [bufferevent.h:276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-276) · [LMX adapter: net.lm2:10952](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-10952)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_eeec07cfb0a8e9e3).

  <a id="reading-method-capi_eeec07cfb0a8e9e3"></a>

  [Explore: How event loops keep programs responsive while operations wait](../read.html?doc=html/reading/events-async.en.md&lang=en)

- [`net.event\bufferevent_read`](../../docs/core_catalog/bindings/net.lm2#L11054)

  Read data from a bufferevent buffer.

  **Result:** the amount of data read, in bytes.

  **Call shape [`bufferevent_read`](../../docs/core_catalog/bindings/net.lm2#L11054):**

  ```lm2
  net.event\libevent\bufferevent_read(input_bufev input_data input_size)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The bufferevent_read() function is used to read data from the input buffer.

  </details>

  **C implementation:** [bufferevent.c:470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent.c&lang=en#line-470)

  Source: [bufferevent.h:403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-403) · [LMX adapter: net.lm2:11043](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11043) · [bufferevent.h:414](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-414) · [LMX adapter: net.lm2:11043](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11043)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_32316a48b363b8eb).

  <a id="reading-method-capi_32316a48b363b8eb"></a>

  [Explore: How event loops keep programs responsive while operations wait](../read.html?doc=html/reading/events-async.en.md&lang=en)

- [`net.event\bufferevent_read_buffer`](../../docs/core_catalog/bindings/net.lm2#L11149)

  Read data from a bufferevent buffer into an evbuffer. This avoids memory copies.

  **Result:** 0 if successful, or -1 if an error occurred.

  **Call shape [`bufferevent_read_buffer`](../../docs/core_catalog/bindings/net.lm2#L11149):**

  ```lm2
  net.event\libevent\bufferevent_read_buffer(input_bufev input_buf)
  ```

  **C implementation:** [bufferevent.c:476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent.c&lang=en#line-476)

  Source: [bufferevent.h:416](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-416) · [LMX adapter: net.lm2:11140](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11140) · [bufferevent.h:425](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-425) · [LMX adapter: net.lm2:11140](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11140)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_5065598a6f4c2f37).

  <a id="reading-method-capi_5065598a6f4c2f37"></a>

  [Explore: How event loops keep programs responsive while operations wait](../read.html?doc=html/reading/events-async.en.md&lang=en)

- [`net.event\bufferevent_set_max_single_read`](../../docs/core_catalog/bindings/net.lm2#L11289)

  Set the size limit for single read operation.

  **Call shape [`bufferevent_set_max_single_read`](../../docs/core_catalog/bindings/net.lm2#L11289):**

  ```lm2
  net.event\libevent\bufferevent_set_max_single_read(input_bev input_size)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Set to 0 for a reasonable default.

  Return 0 on success and -1 on failure.

  </details>

  **C implementation:** [bufferevent_ratelim.c:855](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_ratelim.c&lang=en#line-855)

  Source: [bufferevent.h:887](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-887) · [LMX adapter: net.lm2:11281](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11281) · [bufferevent.h:895](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-895) · [LMX adapter: net.lm2:11281](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11281)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_52506e8a1ad8b7a1).

  <a id="reading-method-capi_52506e8a1ad8b7a1"></a>

  [Explore: How event loops keep programs responsive while operations wait](../read.html?doc=html/reading/events-async.en.md&lang=en)

- [`net.event\bufferevent_set_max_single_write`](../../docs/core_catalog/bindings/net.lm2#L11296)

  Set the size limit for single write operation.

  **Call shape [`bufferevent_set_max_single_write`](../../docs/core_catalog/bindings/net.lm2#L11296):**

  ```lm2
  net.event\libevent\bufferevent_set_max_single_write(input_bev input_size)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Set to 0 for a reasonable default.

  Return 0 on success and -1 on failure.

  </details>

  **C implementation:** [bufferevent_ratelim.c:869](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_ratelim.c&lang=en#line-869)

  Source: [bufferevent.h:897](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-897) · [LMX adapter: net.lm2:11281](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11281) · [bufferevent.h:905](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-905) · [LMX adapter: net.lm2:11281](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11281)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_30e01e461c606b03).

  <a id="reading-method-capi_30e01e461c606b03"></a>

  [Explore: How event loops keep programs responsive while operations wait](../read.html?doc=html/reading/events-async.en.md&lang=en)

- [`net.event\bufferevent_set_timeouts`](../../docs/core_catalog/bindings/net.lm2#L11105)

  Set the read and write timeout for a bufferevent.

  **Call shape [`bufferevent_set_timeouts`](../../docs/core_catalog/bindings/net.lm2#L11105):**

  ```lm2
  net.event\libevent\bufferevent_set_timeouts(input_bufev input_timeout_read input_timeout_write)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  A bufferevent's timeout will fire the first time that the indicated
  amount of time has elapsed since a successful read or write operation,
  during which the bufferevent was trying to read or write.

  (In other words, if reading or writing is disabled, or if the
  bufferevent's read or write operation has been suspended because
  there's no data to write, or not enough bandwidth, or so on, the
  timeout isn't active.  The timeout only becomes active when we we're
  willing to actually read or write.)

  Calling bufferevent_enable or setting a timeout for a bufferevent
  whose timeout is already pending resets its timeout.

  If the timeout elapses, the corresponding operation (EV_READ or
  EV_WRITE) becomes disabled until you re-enable it again.  The
  bufferevent's event callback is called with the
  BEV_EVENT_TIMEOUT|BEV_EVENT_READING or
  BEV_EVENT_TIMEOUT|BEV_EVENT_WRITING.

  </details>

  **C implementation:** [bufferevent.c:506](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent.c&lang=en#line-506)

  Source: [bufferevent.h:485](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-485) · [LMX adapter: net.lm2:11096](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11096) · [bufferevent.h:512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-512) · [LMX adapter: net.lm2:11096](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11096)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_d86936f97c63cd68).

  <a id="reading-method-capi_d86936f97c63cd68"></a>

  [Explore: How event loops keep programs responsive while operations wait](../read.html?doc=html/reading/events-async.en.md&lang=en)

- [`net.event\bufferevent_setcb`](../../docs/core_catalog/bindings/net.lm2#L10869)

  Changes the callbacks for a bufferevent.

  **Call shape [`bufferevent_setcb`](../../docs/core_catalog/bindings/net.lm2#L10869):**

  ```lm2
  net.event\libevent\bufferevent_setcb(input_bufev input_readcb input_writecb input_eventcb input_cbarg)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  see: bufferevent_new()

  </details>

  **C implementation:** [bufferevent.c:389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent.c&lang=en#line-389)

  Source: [bufferevent.h:308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-308) · [LMX adapter: net.lm2:10855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-10855) · [bufferevent.h:323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-323) · [LMX adapter: net.lm2:10855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-10855)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_e2ca9b661a28719e).

  <a id="reading-method-capi_e2ca9b661a28719e"></a>

  [Explore: How event loops keep programs responsive while operations wait](../read.html?doc=html/reading/events-async.en.md&lang=en)

- [`net.event\bufferevent_setfd`](../../docs/core_catalog/bindings/net.lm2#L10937)

  Changes the file descriptor on which the bufferevent operates. Not supported for all bufferevent types.

  **Call shape [`bufferevent_setfd`](../../docs/core_catalog/bindings/net.lm2#L10937):**

  ```lm2
  net.event\libevent\bufferevent_setfd(input_bufev input_fd)
  ```

  **C implementation:** [bufferevent.c:865](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent.c&lang=en#line-865)

  Source: [bufferevent.h:348](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-348) · [LMX adapter: net.lm2:10929](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-10929) · [bufferevent.h:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-356) · [LMX adapter: net.lm2:10929](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-10929)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_5075b5a423cec1ec).

  <a id="reading-method-capi_5075b5a423cec1ec"></a>

  [Explore: How event loops keep programs responsive while operations wait](../read.html?doc=html/reading/events-async.en.md&lang=en)

- [`net.event\bufferevent_settimeout`](../../docs/core_catalog/bindings/net.lm2#L10974)

  Set the read and write timeout for a buffered event.

  **Call shape [`bufferevent_settimeout`](../../docs/core_catalog/bindings/net.lm2#L10974):**

  ```lm2
  net.event\libevent\bufferevent_settimeout(input_bufev input_timeout_read input_timeout_write)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Obsolete; use bufferevent_set_timeouts

  </details>

  **C implementation:** [bufferevent.c:533](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent.c&lang=en#line-533)

  Source: [bufferevent.c:531](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent.c&lang=en#line-531) · [bufferevent_compat.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent_compat.h&lang=en#line-82) · [LMX adapter: net.lm2:10966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-10966)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_257869a5b452b88e).

  <a id="reading-method-capi_257869a5b452b88e"></a>

  [Explore: How event loops keep programs responsive while operations wait](../read.html?doc=html/reading/events-async.en.md&lang=en)

- [`net.event\bufferevent_socket_connect`](../../docs/core_catalog/bindings/net.lm2#L11091)

  Launch a connect() attempt with a socket-based bufferevent.

  **Result:** 0 on success, -1 on failure.

  **Call shape [`bufferevent_socket_connect`](../../docs/core_catalog/bindings/net.lm2#L11091):**

  ```lm2
  net.event\libevent\bufferevent_socket_connect(input_arg1 input_arg2 input_arg3)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  When the connect succeeds, the eventcb will be invoked with
  BEV_EVENT_CONNECTED set.

  If the bufferevent does not already have a socket set, we allocate a new
  socket here and make it nonblocking before we begin.

  If no address is provided, we assume that the socket is already connecting,
  and configure the bufferevent so that a BEV_EVENT_CONNECTED event will be
  yielded when it is done connecting.

  </details>

  **C implementation:** [bufferevent_sock.c:384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_sock.c&lang=en#line-384)

  Source: [bufferevent.h:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-192) · [LMX adapter: net.lm2:11080](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11080) · [bufferevent.h:212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-212) · [LMX adapter: net.lm2:11080](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11080)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_8e11c81fc875ce47).

  <a id="reading-method-capi_8e11c81fc875ce47"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.event\bufferevent_socket_connect_hostname`](../../docs/core_catalog/bindings/net.lm2#L11179)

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

  **Call shape [`bufferevent_socket_connect_hostname`](../../docs/core_catalog/bindings/net.lm2#L11179):**

  ```lm2
  net.event\libevent\bufferevent_socket_connect_hostname(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5)
  ```

  **C implementation:** [bufferevent_sock.c:501](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_sock.c&lang=en#line-501)

  Source: [bufferevent.h:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-215) · [LMX adapter: net.lm2:11162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11162) · [bufferevent.h:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-242) · [LMX adapter: net.lm2:11162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11162)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_af1c99d06144c004).

  <a id="reading-method-capi_af1c99d06144c004"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.event\bufferevent_socket_new`](../../docs/core_catalog/bindings/net.lm2#L12627)

  Create a new socket bufferevent over an existing socket.

  **Result:** a pointer to a newly allocated bufferevent struct, or NULL if an
  error occurred

  **Call shape [`bufferevent_socket_new`](../../docs/core_catalog/bindings/net.lm2#L12627):**

  ```lm2
  net.event\libevent\bufferevent_socket_new(input_base input_fd input_options)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  see: bufferevent_free()

  </details>

  **C implementation:** [bufferevent_sock.c:348](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_sock.c&lang=en#line-348)

  Source: [bufferevent.h:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-176) · [LMX adapter: net.lm2:12614](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-12614) · [bufferevent.h:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-190) · [LMX adapter: net.lm2:12614](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-12614)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_51690e70e7eca968).

  <a id="reading-method-capi_51690e70e7eca968"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.event\bufferevent_ssl_renegotiate`](../../docs/core_catalog/bindings/net.lm2#L14776)

  Tells a bufferevent to begin SSL renegotiation.

  **Call shape [`bufferevent_ssl_renegotiate`](../../docs/core_catalog/bindings/net.lm2#L14776):**

  ```lm2
  net.event\libevent\bufferevent_ssl_renegotiate(input_bev)
  ```

  Source: [bufferevent_ssl.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent_ssl.h&lang=en#line-120) · [LMX adapter: net.lm2:14751](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14751) · [bufferevent_ssl.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent_ssl.h&lang=en#line-122) · [LMX adapter: net.lm2:14751](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14751)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_4c97194268e08c2e).

  <a id="reading-method-capi_4c97194268e08c2e"></a>

  [Explore: How event loops keep programs responsive while operations wait](../read.html?doc=html/reading/events-async.en.md&lang=en)

- [`net.event\bufferevent_trigger`](../../docs/core_catalog/bindings/net.lm2#L11231)

  Triggers bufferevent data callbacks.

  **Call shape [`bufferevent_trigger`](../../docs/core_catalog/bindings/net.lm2#L11231):**

  ```lm2
  net.event\libevent\bufferevent_trigger(input_bufev input_iotype input_options)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The function will honor watermarks unless options contain
  BEV_TRIG_IGNORE_WATERMARKS. If the options contain BEV_OPT_DEFER_CALLBACKS,
  the callbacks are deferred.

  </details>

  **C implementation:** [bufferevent.c:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent.c&lang=en#line-277)

  Source: [bufferevent.h:637](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-637) · [LMX adapter: net.lm2:11222](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11222) · [bufferevent.h:649](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-649) · [LMX adapter: net.lm2:11222](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11222)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_142aef84ecf6949d).

  <a id="reading-method-capi_142aef84ecf6949d"></a>

  [Explore: How event loops keep programs responsive while operations wait](../read.html?doc=html/reading/events-async.en.md&lang=en)

- [`net.event\bufferevent_trigger_event`](../../docs/core_catalog/bindings/net.lm2#L11244)

  Triggers the bufferevent event callback.

  **Call shape [`bufferevent_trigger_event`](../../docs/core_catalog/bindings/net.lm2#L11244):**

  ```lm2
  net.event\libevent\bufferevent_trigger_event(input_bufev input_what input_options)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If the options contain BEV_OPT_DEFER_CALLBACKS, the callbacks are deferred.

  </details>

  **C implementation:** [bufferevent.c:301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent.c&lang=en#line-301)

  Source: [bufferevent.h:652](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-652) · [LMX adapter: net.lm2:11235](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11235) · [bufferevent.h:662](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-662) · [LMX adapter: net.lm2:11235](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11235)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_492b387935babc8f).

  <a id="reading-method-capi_492b387935babc8f"></a>

  [Explore: How event loops keep programs responsive while operations wait](../read.html?doc=html/reading/events-async.en.md&lang=en)

- [`net.event\bufferevent_unlock`](../../docs/core_catalog/bindings/net.lm2#L14896)

  Release the lock on a bufferevent. Has no effect if locking was not enabled with BEV_OPT_THREADSAFE.

  **Call shape [`bufferevent_unlock`](../../docs/core_catalog/bindings/net.lm2#L14896):**

  ```lm2
  net.event\libevent\bufferevent_unlock(input_bufev)
  ```

  **C implementation:** [bufferevent.c:1033](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent.c&lang=en#line-1033)

  Source: [bufferevent.h:561](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-561) · [LMX adapter: net.lm2:14872](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14872) · [bufferevent.h:566](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-566) · [LMX adapter: net.lm2:14872](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14872)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_47ed4d90ae9b532c).

  <a id="reading-method-capi_47ed4d90ae9b532c"></a>

  [Explore: How event loops keep programs responsive while operations wait](../read.html?doc=html/reading/events-async.en.md&lang=en)

- [`net.event\bufferevent_write`](../../docs/core_catalog/bindings/net.lm2#L10906)

  Write data to a bufferevent buffer.

  **Result:** 0 if successful, or -1 if an error occurred

  **Call shape [`bufferevent_write`](../../docs/core_catalog/bindings/net.lm2#L10906):**

  ```lm2
  net.event\libevent\bufferevent_write(input_bufev input_data input_size)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The bufferevent_write() function can be used to write data to the file
  descriptor.  The data is appended to the output buffer and written to the
  descriptor automatically as it becomes available for writing.

  see: bufferevent_write_buffer()

  </details>

  **C implementation:** [bufferevent.c:452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent.c&lang=en#line-452)

  Source: [bufferevent.h:372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-372) · [LMX adapter: net.lm2:10895](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-10895) · [bufferevent.h:386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-386) · [LMX adapter: net.lm2:10895](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-10895)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_764036394060779f).

  <a id="reading-method-capi_764036394060779f"></a>

  [Explore: How event loops keep programs responsive while operations wait](../read.html?doc=html/reading/events-async.en.md&lang=en)

- [`net.event\bufferevent_write_buffer`](../../docs/core_catalog/bindings/net.lm2#L11157)

  Write data from an evbuffer to a bufferevent buffer. The evbuffer is being drained as a result.

  **Result:** 0 if successful, or -1 if an error occurred

  **Call shape [`bufferevent_write_buffer`](../../docs/core_catalog/bindings/net.lm2#L11157):**

  ```lm2
  net.event\libevent\bufferevent_write_buffer(input_bufev input_buf)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  see: bufferevent_write()

  </details>

  **C implementation:** [bufferevent.c:461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent.c&lang=en#line-461)

  Source: [bufferevent.h:390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-390) · [LMX adapter: net.lm2:11140](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11140) · [bufferevent.h:400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-400) · [LMX adapter: net.lm2:11140](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11140)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_34adc39941e45758).

  <a id="reading-method-capi_34adc39941e45758"></a>

  [Explore: How event loops keep programs responsive while operations wait](../read.html?doc=html/reading/events-async.en.md&lang=en)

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

- [`net.event\evbuffer_add`](../../docs/core_catalog/bindings/net.lm2#L11385)

  Append data to the end of an evbuffer.

  **Result:** 0 on success, -1 on failure.

  **Call shape [`evbuffer_add`](../../docs/core_catalog/bindings/net.lm2#L11385):**

  ```lm2
  net.event\libevent\evbuffer_add(input_buf input_data input_datlen)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Adds data to an event buffer

  </details>

  **C implementation:** [buffer.c:1735](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=en#line-1735)

  Source: [buffer.c:1732](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=en#line-1732) · [buffer.h:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=en#line-327) · [LMX adapter: net.lm2:11374](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11374)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_b0e425fd988ccb6a).

  <a id="reading-method-capi_b0e425fd988ccb6a"></a>

  [Explore: How event loops keep programs responsive while operations wait](../read.html?doc=html/reading/events-async.en.md&lang=en)

- [`net.event\evbuffer_add_buffer`](../../docs/core_catalog/bindings/net.lm2#L15014)

  Move all data from one evbuffer into another evbuffer.

  **Result:** 0 if successful, or -1 if an error occurred

  **Call shape [`evbuffer_add_buffer`](../../docs/core_catalog/bindings/net.lm2#L15014):**

  ```lm2
  net.event\libevent\evbuffer_add_buffer(input_outbuf input_inbuf)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This is a destructive add.  The data from one buffer moves into
  the other buffer.  However, no unnecessary memory copies occur.

  see: evbuffer_remove_buffer()

  </details>

  **C implementation:** [buffer.c:966](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=en#line-966)

  Source: [buffer.h:441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=en#line-441) · [LMX adapter: net.lm2:15006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15006) · [buffer.h:454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=en#line-454) · [LMX adapter: net.lm2:15006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15006)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_7802a076827cbab9).

  <a id="reading-method-capi_7802a076827cbab9"></a>

  [Explore: How event loops keep programs responsive while operations wait](../read.html?doc=html/reading/events-async.en.md&lang=en)

- [`net.event\evbuffer_add_buffer_reference`](../../docs/core_catalog/bindings/net.lm2#L15022)

  Copy data from one evbuffer into another evbuffer.

  **Result:** 0 if successful, or -1 if an error occurred

  **Call shape [`evbuffer_add_buffer_reference`](../../docs/core_catalog/bindings/net.lm2#L15022):**

  ```lm2
  net.event\libevent\evbuffer_add_buffer_reference(input_outbuf input_inbuf)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This is a non-destructive add.  The data from one buffer is copied
  into the other buffer.  However, no unnecessary memory copies occur.

  Note that buffers already containing buffer references can't be added
  to other buffers.

  </details>

  **C implementation:** [buffer.c:1012](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=en#line-1012)

  Source: [buffer.h:456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=en#line-456) · [LMX adapter: net.lm2:15006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15006) · [buffer.h:470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=en#line-470) · [LMX adapter: net.lm2:15006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15006)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_2d9b4a1cbd5ad969).

  <a id="reading-method-capi_2d9b4a1cbd5ad969"></a>

  [Explore: How event loops keep programs responsive while operations wait](../read.html?doc=html/reading/events-async.en.md&lang=en)

- [`net.event\evbuffer_add_cb`](../../docs/core_catalog/bindings/net.lm2#L11711)

  Add a new callback to an evbuffer.

  **Result:** a handle to the callback on success, or NULL on failure.

  **Call shape [`evbuffer_add_cb`](../../docs/core_catalog/bindings/net.lm2#L11711):**

  ```lm2
  net.event\libevent\evbuffer_add_cb(input_buffer input_cb input_cbarg)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Subsequent calls to evbuffer_add_cb() add new callbacks.  To remove this
  callback, call evbuffer_remove_cb or evbuffer_remove_cb_entry.

  </details>

  **C implementation:** [buffer.c:3339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=en#line-3339)

  Source: [buffer.h:895](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=en#line-895) · [LMX adapter: net.lm2:11699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11699) · [buffer.h:907](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=en#line-907) · [LMX adapter: net.lm2:11699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11699)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_1d1e1a9cfb4eee91).

  <a id="reading-method-capi_1d1e1a9cfb4eee91"></a>

  [Explore: How event loops keep programs responsive while operations wait](../read.html?doc=html/reading/events-async.en.md&lang=en)

- [`net.event\evbuffer_add_file`](../../docs/core_catalog/bindings/net.lm2#L11831)

  Copy data from a file into the evbuffer for writing to a socket.

  **Result:** 0 if successful, or -1 if an error occurred

  **Call shape [`evbuffer_add_file`](../../docs/core_catalog/bindings/net.lm2#L11831):**

  ```lm2
  net.event\libevent\evbuffer_add_file(input_outbuf input_fd input_offset input_length)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function avoids unnecessary data copies between userland and
  kernel.  If sendfile is available and the EVBUFFER_FLAG_DRAINS_TO_FD
  flag is set, it uses those functions.  Otherwise, it tries to use
  mmap (or CreateFileMapping on Windows).

  The function owns the resulting file descriptor and will close it
  when finished transferring data.

  The results of using evbuffer_remove() or evbuffer_pullup() on
  evbuffers whose data was added using this function are undefined.

  For more fine-grained control, use evbuffer_add_file_segment.

  </details>

  **C implementation:** [buffer.c:3301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=en#line-3301)

  Source: [buffer.h:502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=en#line-502) · [LMX adapter: net.lm2:11818](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11818) · [buffer.h:527](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=en#line-527) · [LMX adapter: net.lm2:11818](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11818)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_624540f1d381286f).

  <a id="reading-method-capi_624540f1d381286f"></a>

  [Explore: How event loops keep programs responsive while operations wait](../read.html?doc=html/reading/events-async.en.md&lang=en)

- [`net.event\evbuffer_add_file_segment`](../../docs/core_catalog/bindings/net.lm2#L12019)

  Insert some or all of an evbuffer_file_segment at the end of an evbuffer

  **Result:** 0 on success, -1 on failure.

  **Call shape [`evbuffer_add_file_segment`](../../docs/core_catalog/bindings/net.lm2#L12019):**

  ```lm2
  net.event\libevent\evbuffer_add_file_segment(input_buf input_seg input_offset input_length)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Note that the offset and length parameters of this function have a
  different meaning from those provided to evbuffer_file_segment_new: When
  you create the segment, the offset is the offset _within the file_, and
  the length is the length _of the segment_, whereas when you add a
  segment to an evbuffer, the offset is _within the segment_ and the
  length is the length of the _part of the segment you want to use.

  In other words, if you have a 10 KiB file, and you create an
  evbuffer_file_segment for it with offset 20 and length 1000, it will
  refer to bytes 20..1019 inclusive.  If you then pass this segment to
  evbuffer_add_file_segment and specify an offset of 20 and a length of
  50, you will be adding bytes 40..99 inclusive.

  </details>

  **C implementation:** [buffer.c:3199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=en#line-3199)

  Source: [buffer.h:623](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=en#line-623) · [LMX adapter: net.lm2:12007](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-12007) · [buffer.h:646](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=en#line-646) · [LMX adapter: net.lm2:12007](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-12007)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_f66bed401731c3e7).

  <a id="reading-method-capi_f66bed401731c3e7"></a>

  [Explore: How event loops keep programs responsive while operations wait](../read.html?doc=html/reading/events-async.en.md&lang=en)

- [`net.event\evbuffer_add_iovec`](../../docs/core_catalog/bindings/net.lm2#L12050)

  Append data from 1 or more iovec's to an evbuffer

  **Result:** the number of bytes successfully written to the output buffer.

  **Call shape [`evbuffer_add_iovec`](../../docs/core_catalog/bindings/net.lm2#L12050):**

  ```lm2
  net.event\libevent\evbuffer_add_iovec(input_buffer input_vec input_n_vec)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Calculates the number of bytes needed for an iovec structure and guarantees
  all data will fit into a single chain. Can be used in lieu of functionality
  which calls evbuffer_add() constantly before being used to increase
  performance.

  </details>

  **C implementation:** [buffer.c:635](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=en#line-635)

  Source: [buffer.h:1057](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=en#line-1057) · [LMX adapter: net.lm2:12039](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-12039) · [buffer.h:1071](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=en#line-1071) · [LMX adapter: net.lm2:12039](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-12039)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_4847650a7e057a14).

  <a id="reading-method-capi_4847650a7e057a14"></a>

  [Explore: How event loops keep programs responsive while operations wait](../read.html?doc=html/reading/events-async.en.md&lang=en)

- [`net.event\evbuffer_add_printf`](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_c35aa7a491da2b58)

  Append a formatted string to the end of an evbuffer.

  **Result:** The number of bytes added if successful, or -1 if an error occurred.

  **Call form `evbuffer_add_printf`:** variadic arguments require a finite typed specialization

  <details>
  <summary>Details from the library documentation</summary>

  The string is formated as printf.

  ... arguments that will be passed to printf(3)

  see: evutil_printf(), evbuffer_add_vprintf()

  </details>

  **C implementation:** [buffer.c:2913](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=en#line-2913)

  Source: [buffer.h:649](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=en#line-649) · [LMX description: network_extra_libevent.lmx:212](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnetwork_extra_libevent.lmx&lang=en#line-212) · [buffer.h:662](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=en#line-662) · [LMX description: network_extra_libevent.lmx:212](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnetwork_extra_libevent.lmx&lang=en#line-212)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_c35aa7a491da2b58).

  <a id="reading-method-capi_c35aa7a491da2b58"></a>

  [Explore: How event loops keep programs responsive while operations wait](../read.html?doc=html/reading/events-async.en.md&lang=en)

- [`net.event\evbuffer_add_reference`](../../docs/core_catalog/bindings/net.lm2#L11421)

  Reference memory into an evbuffer without copying.

  **Result:** 0 if successful, or -1 if an error occurred

  **Call shape [`evbuffer_add_reference`](../../docs/core_catalog/bindings/net.lm2#L11421):**

  ```lm2
  net.event\libevent\evbuffer_add_reference(input_outbuf input_data input_datlen input_cleanupfn input_cleanupfn_arg)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The memory needs to remain valid until all the added data has been
  read.  This function keeps just a reference to the memory without
  actually incurring the overhead of a copy.

  </details>

  **C implementation:** [buffer.c:2926](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=en#line-2926)

  Source: [buffer.h:482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=en#line-482) · [LMX adapter: net.lm2:11405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11405) · [buffer.h:498](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=en#line-498) · [LMX adapter: net.lm2:11405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11405)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_705c425142cd951b).

  <a id="reading-method-capi_705c425142cd951b"></a>

  [Explore: How event loops keep programs responsive while operations wait](../read.html?doc=html/reading/events-async.en.md&lang=en)

- [`net.event\evbuffer_add_vprintf`](../../docs/core_catalog/bindings/net.lm2#L11353)

  Append a va_list formatted string to the end of an evbuffer.

  **Result:** The number of bytes added if successful, or -1 if an error occurred.

  **Call shape [`evbuffer_add_vprintf`](../../docs/core_catalog/bindings/net.lm2#L11353):**

  ```lm2
  net.event\libevent\evbuffer_add_vprintf(input_buf input_fmt input_ap)
  ```

  **C implementation:** [buffer.c:2849](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=en#line-2849)

  Source: [buffer.h:668](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=en#line-668) · [LMX adapter: net.lm2:11342](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11342) · [buffer.h:677](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=en#line-677) · [LMX adapter: net.lm2:11342](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11342)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_b99905c032e28617).

  <a id="reading-method-capi_b99905c032e28617"></a>

  [Explore: How event loops keep programs responsive while operations wait](../read.html?doc=html/reading/events-async.en.md&lang=en)

- [`net.event\evbuffer_cb_clear_flags`](../../docs/core_catalog/bindings/net.lm2#L11993)

  Change the flags that are set for a callback on a buffer by removing some

  **Result:** 0 on success, -1 on failure.

  **Call shape [`evbuffer_cb_clear_flags`](../../docs/core_catalog/bindings/net.lm2#L11993):**

  ```lm2
  net.event\libevent\evbuffer_cb_clear_flags(input_buffer input_cb input_flags)
  ```

  **C implementation:** [buffer.c:3394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=en#line-3394)

  Source: [buffer.h:948](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=en#line-948) · [LMX adapter: net.lm2:11982](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11982) · [buffer.h:956](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=en#line-956) · [LMX adapter: net.lm2:11982](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11982)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_b8017abb69869fec).

  <a id="reading-method-capi_b8017abb69869fec"></a>

  [Explore: How event loops keep programs responsive while operations wait](../read.html?doc=html/reading/events-async.en.md&lang=en)

- [`net.event\evbuffer_cb_set_flags`](../../docs/core_catalog/bindings/net.lm2#L12002)

  Change the flags that are set for a callback on a buffer by adding more.

  **Result:** 0 on success, -1 on failure.

  **Call shape [`evbuffer_cb_set_flags`](../../docs/core_catalog/bindings/net.lm2#L12002):**

  ```lm2
  net.event\libevent\evbuffer_cb_set_flags(input_buffer input_cb input_flags)
  ```

  **C implementation:** [buffer.c:3382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=en#line-3382)

  Source: [buffer.h:937](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=en#line-937) · [LMX adapter: net.lm2:11982](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11982) · [buffer.h:945](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=en#line-945) · [LMX adapter: net.lm2:11982](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11982)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_0f0d9298e468b4eb).

  <a id="reading-method-capi_0f0d9298e468b4eb"></a>

  [Explore: How event loops keep programs responsive while operations wait](../read.html?doc=html/reading/events-async.en.md&lang=en)

- [`net.event\evbuffer_clear_flags`](../../docs/core_catalog/bindings/net.lm2#L11661)

  Change the flags that are set for an evbuffer by removing some.

  **Result:** 0 on success, -1 on failure.

  **Call shape [`evbuffer_clear_flags`](../../docs/core_catalog/bindings/net.lm2#L11661):**

  ```lm2
  net.event\libevent\evbuffer_clear_flags(input_buf input_flags)
  ```

  **C implementation:** [buffer.c:387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=en#line-387)

  Source: [buffer.h:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=en#line-217) · [LMX adapter: net.lm2:11652](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11652) · [buffer.h:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=en#line-225) · [LMX adapter: net.lm2:11652](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11652)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_8c934c0bbb0246b6).

  <a id="reading-method-capi_8c934c0bbb0246b6"></a>

  [Explore: How event loops keep programs responsive while operations wait](../read.html?doc=html/reading/events-async.en.md&lang=en)

- [`net.event\evbuffer_commit_space`](../../docs/core_catalog/bindings/net.lm2#L12035)

  Commits previously reserved space.

  **Result:** 0 on success, -1 on error

  **Call shape [`evbuffer_commit_space`](../../docs/core_catalog/bindings/net.lm2#L12035):**

  ```lm2
  net.event\libevent\evbuffer_commit_space(input_buf input_vec input_n_vecs)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Commits some of the space previously reserved with
  evbuffer_reserve_space().  It then becomes available for reading.

  This function may return an error if the pointer in the extents do
  not match those returned from evbuffer_reserve_space, or if data
  has been added to the buffer since the space was reserved.

  If you want to commit less data than you got reserved space for,
  modify the iov_len pointer of the appropriate extent to a smaller
  value.  Note that you may have received more space than you
  requested if it was available!

  see: evbuffer_reserve_space()

  </details>

  **C implementation:** [buffer.c:724](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=en#line-724)

  Source: [buffer.h:302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=en#line-302) · [LMX adapter: net.lm2:12024](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-12024) · [buffer.h:324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=en#line-324) · [LMX adapter: net.lm2:12024](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-12024)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_1237d10fcae842ab).

  <a id="reading-method-capi_1237d10fcae842ab"></a>

  [Explore: How event loops keep programs responsive while operations wait](../read.html?doc=html/reading/events-async.en.md&lang=en)

- [`net.event\evbuffer_copyout`](../../docs/core_catalog/bindings/net.lm2#L11876)

  Read data from an evbuffer, and leave the buffer unchanged.

  **Result:** the number of bytes read, or -1 if we can't drain the buffer.

  **Call shape [`evbuffer_copyout`](../../docs/core_catalog/bindings/net.lm2#L11876):**

  ```lm2
  net.event\libevent\evbuffer_copyout(input_buf input_data_out input_datlen)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If more bytes are requested than are available in the evbuffer, we
  only extract as many bytes as were available.

  </details>

  **C implementation:** [buffer.c:1189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=en#line-1189)

  Source: [buffer.h:353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=en#line-353) · [LMX adapter: net.lm2:11865](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11865) · [buffer.h:365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=en#line-365) · [LMX adapter: net.lm2:11865](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11865)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_028e2337c95b04e3).

  <a id="reading-method-capi_028e2337c95b04e3"></a>

  [Explore: How event loops keep programs responsive while operations wait](../read.html?doc=html/reading/events-async.en.md&lang=en)

- [`net.event\evbuffer_copyout_from`](../../docs/core_catalog/bindings/net.lm2#L11894)

  Read data from the middle of an evbuffer, and leave the buffer unchanged.

  **Result:** the number of bytes read, or -1 if we can't drain the buffer.

  **Call shape [`evbuffer_copyout_from`](../../docs/core_catalog/bindings/net.lm2#L11894):**

  ```lm2
  net.event\libevent\evbuffer_copyout_from(input_buf input_pos input_data_out input_datlen)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If more bytes are requested than are available in the evbuffer, we
  only extract as many bytes as were available.

  </details>

  **C implementation:** [buffer.c:1195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=en#line-1195)

  Source: [buffer.h:367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=en#line-367) · [LMX adapter: net.lm2:11881](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11881) · [buffer.h:380](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=en#line-380) · [LMX adapter: net.lm2:11881](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11881)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_2f8e510e096b3774).

  <a id="reading-method-capi_2f8e510e096b3774"></a>

  [Explore: How event loops keep programs responsive while operations wait](../read.html?doc=html/reading/events-async.en.md&lang=en)

- [`net.event\evbuffer_defer_callbacks`](../../docs/core_catalog/bindings/net.lm2#L12117)

  Force all the callbacks on an evbuffer to be run, not immediately after the evbuffer is altered, but instead from inside the event loop.

  **Call shape [`evbuffer_defer_callbacks`](../../docs/core_catalog/bindings/net.lm2#L12117):**

  ```lm2
  net.event\libevent\evbuffer_defer_callbacks(input_buffer input_base)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This can be used to serialize all the callbacks to a single thread
  of execution.

  </details>

  **C implementation:** [buffer.c:411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=en#line-411)

  Source: [buffer.h:1047](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=en#line-1047) · [LMX adapter: net.lm2:12108](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-12108) · [buffer.h:1055](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=en#line-1055) · [LMX adapter: net.lm2:12108](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-12108)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_d63eb49f4194c8ef).

  <a id="reading-method-capi_d63eb49f4194c8ef"></a>

  [Explore: How event loops keep programs responsive while operations wait](../read.html?doc=html/reading/events-async.en.md&lang=en)

- [`net.event\evbuffer_drain`](../../docs/core_catalog/bindings/net.lm2#L12144)

  Remove a specified number of bytes data from the beginning of an evbuffer.

  **Result:** 0 on success, -1 on failure.

  **Call shape [`evbuffer_drain`](../../docs/core_catalog/bindings/net.lm2#L12144):**

  ```lm2
  net.event\libevent\evbuffer_drain(input_buf input_len)
  ```

  **C implementation:** [buffer.c:1106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=en#line-1106)

  Source: [buffer.h:684](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=en#line-684) · [LMX adapter: net.lm2:12135](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-12135) · [buffer.h:692](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=en#line-692) · [LMX adapter: net.lm2:12135](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-12135)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_4b059911dfbbe405).

  <a id="reading-method-capi_4b059911dfbbe405"></a>

  [Explore: How event loops keep programs responsive while operations wait](../read.html?doc=html/reading/events-async.en.md&lang=en)

- [`net.event\evbuffer_enable_locking`](../../docs/core_catalog/bindings/net.lm2#L11845)

  Enable locking on an evbuffer so that it can safely be used by multiple threads at the same time.

  **Result:** 0 on success, -1 on failure.

  **Call shape [`evbuffer_enable_locking`](../../docs/core_catalog/bindings/net.lm2#L11845):**

  ```lm2
  net.event\libevent\evbuffer_enable_locking(input_buf input_lock)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  NOTE: when locking is enabled, the lock will be held when callbacks are
  invoked.  This could result in deadlock if you aren't careful.  Plan
  accordingly!

  </details>

  **C implementation:** [buffer.c:424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=en#line-424)

  Source: [buffer.h:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=en#line-161) · [LMX adapter: net.lm2:11836](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11836) · [buffer.h:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=en#line-174) · [LMX adapter: net.lm2:11836](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11836)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_c44610cd7f8a0f1d).

  <a id="reading-method-capi_c44610cd7f8a0f1d"></a>

  [Explore: How event loops keep programs responsive while operations wait](../read.html?doc=html/reading/events-async.en.md&lang=en)

- [`net.event\evbuffer_expand`](../../docs/core_catalog/bindings/net.lm2#L12131)

  Expands the available space in an evbuffer.

  **Result:** 0 if successful, or -1 if an error occurred

  **Call shape [`evbuffer_expand`](../../docs/core_catalog/bindings/net.lm2#L12131):**

  ```lm2
  net.event\libevent\evbuffer_expand(input_buf input_datlen)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Expands the available space in the evbuffer to at least datlen, so that
  appending datlen additional bytes will not require any new allocations.

  </details>

  **C implementation:** [buffer.c:2166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=en#line-2166)

  Source: [buffer.h:251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=en#line-251) · [LMX adapter: net.lm2:12122](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-12122) · [buffer.h:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=en#line-262) · [LMX adapter: net.lm2:12122](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-12122)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_0389714bb2b23d99).

  <a id="reading-method-capi_0389714bb2b23d99"></a>

  [Explore: How event loops keep programs responsive while operations wait](../read.html?doc=html/reading/events-async.en.md&lang=en)

- [`net.event\evbuffer_file_segment_add_cleanup_cb`](../../docs/core_catalog/bindings/net.lm2#L11790)

  Add cleanup callback and argument for the callback to an evbuffer_file_segment.

  **Call shape [`evbuffer_file_segment_add_cleanup_cb`](../../docs/core_catalog/bindings/net.lm2#L11790):**

  ```lm2
  net.event\libevent\evbuffer_file_segment_add_cleanup_cb(input_seg input_cb input_arg)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The cleanup callback will be invoked when no more references to the
  evbuffer_file_segment exist.

  </details>

  **C implementation:** [buffer.c:3151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=en#line-3151)

  Source: [buffer.h:612](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=en#line-612) · [LMX adapter: net.lm2:11780](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11780) · [buffer.h:620](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=en#line-620) · [LMX adapter: net.lm2:11780](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11780)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_ae09cfaa3780e092).

  <a id="reading-method-capi_ae09cfaa3780e092"></a>

  [Explore: How event loops keep programs responsive while operations wait](../read.html?doc=html/reading/events-async.en.md&lang=en)

- [`net.event\evbuffer_file_segment_free`](../../docs/core_catalog/bindings/net.lm2#L15033)

  Free an evbuffer_file_segment

  **Call shape [`evbuffer_file_segment_free`](../../docs/core_catalog/bindings/net.lm2#L15033):**

  ```lm2
  net.event\libevent\evbuffer_file_segment_free(input_seg)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  It is safe to call this function even if the segment has been added to
  one or more evbuffers.  The evbuffer_file_segment will not be freed
  until no more references to it exist.

  </details>

  **C implementation:** [buffer.c:3160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=en#line-3160)

  Source: [buffer.h:602](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=en#line-602) · [LMX adapter: net.lm2:15027](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15027) · [buffer.h:610](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=en#line-610) · [LMX adapter: net.lm2:15027](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15027)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_6ded1e3a9fff4faf).

  <a id="reading-method-capi_6ded1e3a9fff4faf"></a>

  [Explore: How event loops keep programs responsive while operations wait](../read.html?doc=html/reading/events-async.en.md&lang=en)

- [`net.event\evbuffer_file_segment_new`](../../docs/core_catalog/bindings/net.lm2#L10600)

  Create and return a new evbuffer_file_segment for reading data from a file and sending it out via an evbuffer.

  **Result:** a new evbuffer_file_segment, or NULL on failure.

  **Call shape [`evbuffer_file_segment_new`](../../docs/core_catalog/bindings/net.lm2#L10600):**

  ```lm2
  net.event\libevent\evbuffer_file_segment_new(input_fd input_offset input_length input_flags)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function avoids unnecessary data copies between userland and
  kernel.  Where available, it uses sendfile or splice.

  The file descriptor must not be closed so long as any evbuffer is using
  this segment.

  The results of using evbuffer_remove() or evbuffer_pullup() or any other
  function that reads bytes from an evbuffer on any evbuffer containing
  the newly returned segment are undefined, unless you pass the
  EVBUF_FS_DISABLE_SENDFILE flag to this function.

  TODO(niels): we may want to add to automagically convert to mmap, in
  case evbuffer_remove() or evbuffer_pullup() are being used.

  </details>

  **C implementation:** [buffer.c:2969](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=en#line-2969)

  Source: [buffer.c:2965](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=en#line-2965) · [buffer.h:576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=en#line-576) · [LMX adapter: net.lm2:10587](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-10587)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_7cbec1fceb92412f).

  <a id="reading-method-capi_7cbec1fceb92412f"></a>

  [Explore: How event loops keep programs responsive while operations wait](../read.html?doc=html/reading/events-async.en.md&lang=en)

- [`net.event\evbuffer_find`](../../docs/core_catalog/bindings/net.lm2#L11369)

  Find a string within an evbuffer.

  **Result:** a pointer to the beginning of the search string, or NULL if the search failed.

  **Call shape [`evbuffer_find`](../../docs/core_catalog/bindings/net.lm2#L11369):**

  ```lm2
  net.event\libevent\evbuffer_find(input_buffer input_what input_len)
  ```

  **C implementation:** [buffer.c:2583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=en#line-2583)

  Source: [buffer_compat.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer_compat.h&lang=en#line-99) · [LMX adapter: net.lm2:11358](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11358) · [buffer_compat.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer_compat.h&lang=en#line-108) · [LMX adapter: net.lm2:11358](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11358)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_643d7c7ed8f34ea6).

  <a id="reading-method-capi_643d7c7ed8f34ea6"></a>

  [Explore: How event loops keep programs responsive while operations wait](../read.html?doc=html/reading/events-async.en.md&lang=en)

- [`net.event\evbuffer_free`](../../docs/core_catalog/bindings/net.lm2#L14958)

  Deallocate storage for an evbuffer.

  **Call shape [`evbuffer_free`](../../docs/core_catalog/bindings/net.lm2#L14958):**

  ```lm2
  net.event\libevent\evbuffer_free(input_buf)
  ```

  **C implementation:** [buffer.c:588](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=en#line-588)

  Source: [buffer.h:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=en#line-153) · [LMX adapter: net.lm2:14953](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14953) · [buffer.h:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=en#line-159) · [LMX adapter: net.lm2:14953](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14953)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_11158103da0a59d2).

  <a id="reading-method-capi_11158103da0a59d2"></a>

  [Explore: How event loops keep programs responsive while operations wait](../read.html?doc=html/reading/events-async.en.md&lang=en)

- [`net.event\evbuffer_freeze`](../../docs/core_catalog/bindings/net.lm2#L11805)

  Prevent calls that modify an evbuffer from succeeding. A buffer may frozen at the front, at the back, or at both the front and the back.

  **Result:** 0 on success, -1 on failure.

  **Call shape [`evbuffer_freeze`](../../docs/core_catalog/bindings/net.lm2#L11805):**

  ```lm2
  net.event\libevent\evbuffer_freeze(input_buf input_at_front)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If the front of a buffer is frozen, operations that drain data from
  the front of the buffer, or that prepend data to the buffer, will
  fail until it is unfrozen.   If the back a buffer is frozen, operations
  that append data from the buffer will fail until it is unfrozen.

  </details>

  **C implementation:** [buffer.c:3406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=en#line-3406)

  Source: [buffer.h:1019](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=en#line-1019) · [LMX adapter: net.lm2:11795](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11795) · [buffer.h:1034](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=en#line-1034) · [LMX adapter: net.lm2:11795](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11795)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_e943363c3a6fc5d9).

  <a id="reading-method-capi_e943363c3a6fc5d9"></a>

  [Explore: How event loops keep programs responsive while operations wait](../read.html?doc=html/reading/events-async.en.md&lang=en)

- [`net.event\evbuffer_get_contiguous_space`](../../docs/core_catalog/bindings/net.lm2#L14446)

  Returns the number of contiguous available bytes in the first buffer chain.

  **Result:** 0 if no data is available, otherwise the number of available bytes
  in the first buffer chain.

  **Call shape [`evbuffer_get_contiguous_space`](../../docs/core_catalog/bindings/net.lm2#L14446):**

  ```lm2
  net.event\libevent\evbuffer_get_contiguous_space(input_buf)
  ```

  <a id="worked-capi_b4d4af7d8f99346d"></a>
  **LMX example · `evbuffer_get_contiguous_space`**

  Compare the result of `evbuffer_get_contiguous_space` with a reference value `expected` of the same type.

  ```lm2
  observed :size_t net.event\libevent\evbuffer_get_contiguous_space(buf)
  matches :int (observed = expected)
  ```

  The call runs once. On a mismatch both the actual and expected values remain available.

  <details>
  <summary>Details from the library documentation</summary>

  This is useful when processing data that might be split into multiple
  chains, or that might all be in the first chain.  Calls to
  evbuffer_pullup() that cause reallocation and copying of data can thus be
  avoided.

  </details>

  **C implementation:** [buffer.c:621](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=en#line-621)

  Source: [buffer.h:236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=en#line-236) · [LMX adapter: net.lm2:14439](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14439) · [buffer.h:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=en#line-249) · [LMX adapter: net.lm2:14439](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14439)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_b4d4af7d8f99346d).

  <a id="reading-method-capi_b4d4af7d8f99346d"></a>

  [Explore: How event loops keep programs responsive while operations wait](../read.html?doc=html/reading/events-async.en.md&lang=en)

- [`net.event\evbuffer_get_length`](../../docs/core_catalog/bindings/net.lm2#L14453)

  Returns the total number of bytes stored in the evbuffer

  **Result:** the number of bytes stored in the evbuffer

  **Call shape [`evbuffer_get_length`](../../docs/core_catalog/bindings/net.lm2#L14453):**

  ```lm2
  net.event\libevent\evbuffer_get_length(input_buf)
  ```

  **C implementation:** [buffer.c:607](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=en#line-607)

  Source: [buffer.h:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=en#line-227) · [LMX adapter: net.lm2:14439](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14439) · [buffer.h:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=en#line-234) · [LMX adapter: net.lm2:14439](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14439)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_72cf4e02aeee7df6).

  <a id="reading-method-capi_72cf4e02aeee7df6"></a>

  [Explore: How event loops keep programs responsive while operations wait](../read.html?doc=html/reading/events-async.en.md&lang=en)

- [`net.event\evbuffer_lock`](../../docs/core_catalog/bindings/net.lm2#L14964)

  Acquire the lock on an evbuffer. Has no effect if locking was not enabled with evbuffer_enable_locking.

  **Call shape [`evbuffer_lock`](../../docs/core_catalog/bindings/net.lm2#L14964):**

  ```lm2
  net.event\libevent\evbuffer_lock(input_buf)
  ```

  **C implementation:** [buffer.c:595](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=en#line-595)

  Source: [buffer.h:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=en#line-176) · [LMX adapter: net.lm2:14953](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14953) · [buffer.h:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=en#line-181) · [LMX adapter: net.lm2:14953](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14953)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_ab5f7f8fca590f64).

  <a id="reading-method-capi_ab5f7f8fca590f64"></a>

  [Explore: How event loops keep programs responsive while operations wait](../read.html?doc=html/reading/events-async.en.md&lang=en)

- [`net.event\evbuffer_new`](../../docs/core_catalog/bindings/net.lm2#L14285)

  Allocate storage for a new evbuffer.

  **Result:** a pointer to a newly allocated evbuffer struct, or NULL if an error
  occurred

  **Call shape [`evbuffer_new`](../../docs/core_catalog/bindings/net.lm2#L14285):**

  ```lm2
  net.event\libevent\evbuffer_new()
  ```

  **C implementation:** [buffer.c:362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=en#line-362)

  Source: [buffer.h:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=en#line-145) · [LMX adapter: net.lm2:14278](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14278) · [buffer.h:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=en#line-152) · [LMX adapter: net.lm2:14278](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14278)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_a3988625fe2c8b6e).

  <a id="reading-method-capi_a3988625fe2c8b6e"></a>

  [Explore: How event loops keep programs responsive while operations wait](../read.html?doc=html/reading/events-async.en.md&lang=en)

  <a id="scenario-more_systems_event_split_lines"></a>
  **Read lines whose delimiter arrives in pieces**

  An evbuffer first receives “alpha” and a carriage return, then a line feed and “beta”. Strict CRLF mode waits for both delimiter bytes.

  ```lm3
  include: "../bindings/net.lm2"
  include: "../bindings/standard.lm2"
  include: "../bindings/extensions/network_extra_libevent.lm2"

  MoreSystemsEventSplitLines:
      return: int
      run:
          buffer :@net.event\libevent\struct_evbuffer net.event\libevent\evbuffer_new()
          standard.assert(buffer != 0)
          standard.assert(net.event\libevent\evbuffer_add(buffer "alpha\r" 6) = 0)
          length :size_t 0
          standard.assert(net.event\libevent\evbuffer_readln(buffer @length network_extra_libevent.EVBUFFER_EOL_CRLF_STRICT()) = 0)
          standard.assert(net.event\libevent\evbuffer_add(buffer "\nbeta\r\n" 7) = 0)
          line :@char net.event\libevent\evbuffer_readln(buffer @length network_extra_libevent.EVBUFFER_EOL_CRLF_STRICT())
          standard.assert(line != 0 && length = 5 && standard.strcmp(line "alpha") = 0)
          standard.free(line)
          line := net.event\libevent\evbuffer_readln(buffer @length network_extra_libevent.EVBUFFER_EOL_CRLF_STRICT())
          standard.assert(line != 0 && length = 4 && standard.strcmp(line "beta") = 0)
          standard.free(line)
          standard.assert(net.event\libevent\evbuffer_get_length(buffer) = 0)
          net.event\libevent\evbuffer_free(buffer)
          standard.puts("buffered lines = alpha, beta; remaining = 0")
          return: 0
  ```

  No complete line is available before LF arrives. The next reads return “alpha” and “beta”, leaving the buffer empty.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_event_split_lines.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_event_split_lines.lm3&lang=en&ref=main#line-1)

- [`net.event\evbuffer_peek`](../../docs/core_catalog/bindings/net.lm2#L11481)

  Function to peek at data inside an evbuffer without removing it or copying it out.

  **Result:** The number of extents needed.  This may be less than n_vec
  if we didn't need all the evbuffer_iovecs we were given, or more
  than n_vec if we would need more to return all the data that was
  requested.

  **Call shape [`evbuffer_peek`](../../docs/core_catalog/bindings/net.lm2#L11481):**

  ```lm2
  net.event\libevent\evbuffer_peek(input_buffer input_len input_start_at input_vec_out input_n_vec)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Pointers to the data are returned by filling the 'vec_out' array
  with pointers to one or more extents of data inside the buffer.

  The total data in the extents that you get back may be more than
  you requested (if there is more data last extent than you asked
  for), or less (if you do not provide enough evbuffer_iovecs, or if
  the buffer does not have as much data as you asked to see).

  </details>

  **C implementation:** [buffer.c:2790](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=en#line-2790)

  Source: [buffer.h:825](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=en#line-825) · [LMX adapter: net.lm2:11461](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11461) · [buffer.h:854](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=en#line-854) · [LMX adapter: net.lm2:11461](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11461)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_5660f15d3f8efe3e).

  <a id="reading-method-capi_5660f15d3f8efe3e"></a>

  [Explore: How event loops keep programs responsive while operations wait](../read.html?doc=html/reading/events-async.en.md&lang=en)

- [`net.event\evbuffer_prepend`](../../docs/core_catalog/bindings/net.lm2#L11400)

  Prepends data to the beginning of the evbuffer

  **Result:** 0 if successful, or -1 otherwise

  **Call shape [`evbuffer_prepend`](../../docs/core_catalog/bindings/net.lm2#L11400):**

  ```lm2
  net.event\libevent\evbuffer_prepend(input_buf input_data input_size)
  ```

  **C implementation:** [buffer.c:1832](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=en#line-1832)

  Source: [buffer.h:996](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=en#line-996) · [LMX adapter: net.lm2:11389](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11389) · [buffer.h:1006](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=en#line-1006) · [LMX adapter: net.lm2:11389](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11389)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_648ced87792f0757).

  <a id="reading-method-capi_648ced87792f0757"></a>

  [Explore: How event loops keep programs responsive while operations wait](../read.html?doc=html/reading/events-async.en.md&lang=en)

- [`net.event\evbuffer_prepend_buffer`](../../docs/core_catalog/bindings/net.lm2#L14993)

  Prepends all data from the src evbuffer to the beginning of the dst evbuffer.

  **Result:** 0 if successful, or -1 otherwise

  **Call shape [`evbuffer_prepend_buffer`](../../docs/core_catalog/bindings/net.lm2#L14993):**

  ```lm2
  net.event\libevent\evbuffer_prepend_buffer(input_dst input_src)
  ```

  **C implementation:** [buffer.c:1060](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=en#line-1060)

  Source: [buffer.h:1008](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=en#line-1008) · [LMX adapter: net.lm2:14985](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14985) · [buffer.h:1017](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=en#line-1017) · [LMX adapter: net.lm2:14985](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14985)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_34e127f50a504c0d).

  <a id="reading-method-capi_34e127f50a504c0d"></a>

  [Explore: How event loops keep programs responsive while operations wait](../read.html?doc=html/reading/events-async.en.md&lang=en)

- [`net.event\evbuffer_ptr_set`](../../docs/core_catalog/bindings/net.lm2#L12087)

  Sets the search pointer in the buffer to position.

  **Result:** 0 on success or -1 otherwise

  **Call shape [`evbuffer_ptr_set`](../../docs/core_catalog/bindings/net.lm2#L12087):**

  ```lm2
  net.event\libevent\evbuffer_ptr_set(input_buffer input_ptr input_position input_how)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  There are two ways to use this function: you can call
  evbuffer_ptr_set(buf, &pos, N, EVBUFFER_PTR_SET)
  to move 'pos' to a position 'N' bytes after the start of the buffer, or
  evbuffer_ptr_set(buf, &pos, N, EVBUFFER_PTR_ADD)
  to move 'pos' forward by 'N' bytes.

  If evbuffer_ptr is not initialized, this function can only be called
  with EVBUFFER_PTR_SET.

  An evbuffer_ptr can represent any position from the start of the buffer to
  a position immediately after the end of the buffer.

  </details>

  **C implementation:** [buffer.c:2628](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=en#line-2628)

  Source: [buffer.h:780](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=en#line-780) · [LMX adapter: net.lm2:12074](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-12074) · [buffer.h:803](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=en#line-803) · [LMX adapter: net.lm2:12074](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-12074)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_5c1392d6294477ea).

  <a id="reading-method-capi_5c1392d6294477ea"></a>

  [Explore: How event loops keep programs responsive while operations wait](../read.html?doc=html/reading/events-async.en.md&lang=en)

- [`net.event\evbuffer_pullup`](../../docs/core_catalog/bindings/net.lm2#L11436)

  Makes the data at the beginning of an evbuffer contiguous.

  **Result:** a pointer to the contiguous memory array, or NULL if param size
  requested more data than is present in the buffer.

  **Call shape [`evbuffer_pullup`](../../docs/core_catalog/bindings/net.lm2#L11436):**

  ```lm2
  net.event\libevent\evbuffer_pullup(input_buf input_size)
  ```

  **C implementation:** [buffer.c:1355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=en#line-1355)

  Source: [buffer.h:983](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=en#line-983) · [LMX adapter: net.lm2:11426](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11426) · [buffer.h:994](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=en#line-994) · [LMX adapter: net.lm2:11426](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11426)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_0a56f3c7e1d0dd23).

  <a id="reading-method-capi_0a56f3c7e1d0dd23"></a>

  [Explore: How event loops keep programs responsive while operations wait](../read.html?doc=html/reading/events-async.en.md&lang=en)

- [`net.event\evbuffer_read`](../../docs/core_catalog/bindings/net.lm2#L11775)

  Read from a file descriptor and store the result in an evbuffer.

  **Result:** the number of bytes read, or -1 if an error occurred

  **Call shape [`evbuffer_read`](../../docs/core_catalog/bindings/net.lm2#L11775):**

  ```lm2
  net.event\libevent\evbuffer_read(input_buffer input_fd input_howmuch)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  TODO(niels): should this function return ev_ssize_t and take ev_ssize_t
  as howmuch?

  see: evbuffer_write()

  </details>

  **C implementation:** [buffer.c:2289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=en#line-2289)

  Source: [buffer.c:2286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=en#line-2286) · [buffer.h:724](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=en#line-724) · [LMX adapter: net.lm2:11763](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11763)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_949c8ef7e4a95156).

  <a id="reading-method-capi_949c8ef7e4a95156"></a>

  [Explore: How event loops keep programs responsive while operations wait](../read.html?doc=html/reading/events-async.en.md&lang=en)

- [`net.event\evbuffer_readline`](../../docs/core_catalog/bindings/net.lm2#L14981)

  Obsolete alias for evbuffer_readln(buffer, NULL, EVBUFFER_EOL_ANY).

  **Result:** pointer to a single line, or NULL if an error occurred

  **Call shape [`evbuffer_readline`](../../docs/core_catalog/bindings/net.lm2#L14981):**

  ```lm2
  net.event\libevent\evbuffer_readline(input_buffer)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Reads a line terminated by either '\r\n', '\n\r' or '\r' or '\n'.
  The returned buffer needs to be freed by the called.

  deprecated: This function is deprecated because its behavior is not correct
  for almost any protocol, and also because it's wholly subsumed by
  evbuffer_readln().

  </details>

  **C implementation:** [buffer.c:1473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=en#line-1473)

  Source: [buffer.c:1468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=en#line-1468) · [buffer_compat.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer_compat.h&lang=en#line-39) · [LMX adapter: net.lm2:14974](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14974)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_86c5f9075ffbefcc).

  <a id="reading-method-capi_86c5f9075ffbefcc"></a>

  [Explore: How event loops keep programs responsive while operations wait](../read.html?doc=html/reading/events-async.en.md&lang=en)

- [`net.event\evbuffer_readln`](../../docs/core_catalog/bindings/net.lm2#L11963)

  Read a single line from an evbuffer.

  **Result:** pointer to a single line, or NULL if an error occurred

  **Call shape [`evbuffer_readln`](../../docs/core_catalog/bindings/net.lm2#L11963):**

  ```lm2
  net.event\libevent\evbuffer_readln(input_buffer input_n_read_out input_eol_style)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Reads a line terminated by an EOL as determined by the evbuffer_eol_style
  argument.  Returns a newly allocated nul-terminated string; the caller must
  free the returned value.  The EOL is not included in the returned string.

  </details>

  **C implementation:** [buffer.c:1692](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=en#line-1692)

  Source: [buffer.h:423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=en#line-423) · [LMX adapter: net.lm2:11951](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11951) · [buffer.h:438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=en#line-438) · [LMX adapter: net.lm2:11951](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11951)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_ba96eb7180da3634).

  <a id="reading-method-capi_ba96eb7180da3634"></a>

  [Explore: How event loops keep programs responsive while operations wait](../read.html?doc=html/reading/events-async.en.md&lang=en)

- [`net.event\evbuffer_remove`](../../docs/core_catalog/bindings/net.lm2#L11861)

  Read data from an evbuffer and drain the bytes read.

  **Result:** the number of bytes read, or -1 if we can't drain the buffer.

  **Call shape [`evbuffer_remove`](../../docs/core_catalog/bindings/net.lm2#L11861):**

  ```lm2
  net.event\libevent\evbuffer_remove(input_buf input_data input_datlen)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If more bytes are requested than are available in the evbuffer, we
  only extract as many bytes as were available.

  Reads data from an event buffer and drains the bytes read

  </details>

  **C implementation:** [buffer.c:1175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=en#line-1175)

  Source: [buffer.c:1173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=en#line-1173) · [buffer.h:339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=en#line-339) · [LMX adapter: net.lm2:11850](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11850)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_c4b2d2df298741c6).

  <a id="reading-method-capi_c4b2d2df298741c6"></a>

  [Explore: How event loops keep programs responsive while operations wait](../read.html?doc=html/reading/events-async.en.md&lang=en)

- [`net.event\evbuffer_remove_buffer`](../../docs/core_catalog/bindings/net.lm2#L12103)

  Read data from an evbuffer into another evbuffer, draining the bytes from the source buffer. This function avoids copy operations to the extent possible.

  **Result:** the number of bytes read

  **Call shape [`evbuffer_remove_buffer`](../../docs/core_catalog/bindings/net.lm2#L12103):**

  ```lm2
  net.event\libevent\evbuffer_remove_buffer(input_src input_dst input_datlen)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If more bytes are requested than are available in src, the src
  buffer is drained completely.

  XXXX should return ev_ssize_t

  </details>

  **C implementation:** [buffer.c:1265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=en#line-1265)

  Source: [buffer.c:1263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=en#line-1263) · [buffer.h:382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=en#line-382) · [LMX adapter: net.lm2:12092](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-12092)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_814884cfe44fb79e).

  <a id="reading-method-capi_814884cfe44fb79e"></a>

  [Explore: How event loops keep programs responsive while operations wait](../read.html?doc=html/reading/events-async.en.md&lang=en)

- [`net.event\evbuffer_remove_cb`](../../docs/core_catalog/bindings/net.lm2#L11695)

  Remove a callback from an evbuffer, given the function and argument used to add it.

  **Result:** 0 if a callback was removed, or -1 if no matching callback was
  found.

  **Call shape [`evbuffer_remove_cb`](../../docs/core_catalog/bindings/net.lm2#L11695):**

  ```lm2
  net.event\libevent\evbuffer_remove_cb(input_buffer input_cb input_cbarg)
  ```

  **C implementation:** [buffer.c:3365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=en#line-3365)

  Source: [buffer.h:921](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=en#line-921) · [LMX adapter: net.lm2:11684](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11684) · [buffer.h:928](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=en#line-928) · [LMX adapter: net.lm2:11684](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11684)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_d842805fe012271c).

  <a id="reading-method-capi_d842805fe012271c"></a>

  [Explore: How event loops keep programs responsive while operations wait](../read.html?doc=html/reading/events-async.en.md&lang=en)

- [`net.event\evbuffer_remove_cb_entry`](../../docs/core_catalog/bindings/net.lm2#L11977)

  Remove a callback from an evbuffer, given a handle returned from evbuffer_add_cb.

  **Result:** 0 if a callback was removed, or -1 if no matching callback was
  found.

  **Call shape [`evbuffer_remove_cb_entry`](../../docs/core_catalog/bindings/net.lm2#L11977):**

  ```lm2
  net.event\libevent\evbuffer_remove_cb_entry(input_buffer input_ent)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Calling this function invalidates the handle.

  </details>

  **C implementation:** [buffer.c:3354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=en#line-3354)

  Source: [buffer.h:909](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=en#line-909) · [LMX adapter: net.lm2:11968](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11968) · [buffer.h:918](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=en#line-918) · [LMX adapter: net.lm2:11968](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11968)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_9e885280a6afc133).

  <a id="reading-method-capi_9e885280a6afc133"></a>

  [Explore: How event loops keep programs responsive while operations wait](../read.html?doc=html/reading/events-async.en.md&lang=en)

- [`net.event\evbuffer_reserve_space`](../../docs/core_catalog/bindings/net.lm2#L11456)

  Reserves space in the last chain or chains of an evbuffer.

  **Result:** the number of provided extents, or -1 on error.

  **Call shape [`evbuffer_reserve_space`](../../docs/core_catalog/bindings/net.lm2#L11456):**

  ```lm2
  net.event\libevent\evbuffer_reserve_space(input_buf input_size input_vec input_n_vec)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Makes space available in the last chain or chains of an evbuffer that can
  be arbitrarily written to by a user.  The space does not become
  available for reading until it has been committed with
  evbuffer_commit_space().

  The space is made available as one or more extents, represented by
  an initial pointer and a length.  You can force the memory to be
  available as only one extent.  Allowing more extents, however, makes the
  function more efficient.

  Multiple subsequent calls to this function will make the same space
  available until evbuffer_commit_space() has been called.

  It is an error to do anything that moves around the buffer's internal
  memory structures before committing the space.

  NOTE: The code currently does not ever use more than two extents.
  This may change in future versions.

  see: evbuffer_commit_space()

  </details>

  **C implementation:** [buffer.c:671](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=en#line-671)

  Source: [buffer.h:264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=en#line-264) · [LMX adapter: net.lm2:11441](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11441) · [buffer.h:299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=en#line-299) · [LMX adapter: net.lm2:11441](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11441)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_6dc354419e0f524e).

  <a id="reading-method-capi_6dc354419e0f524e"></a>

  [Explore: How event loops keep programs responsive while operations wait](../read.html?doc=html/reading/events-async.en.md&lang=en)

- [`net.event\evbuffer_search`](../../docs/core_catalog/bindings/net.lm2#L11337)

  Search for a string within an evbuffer.

  **Result:** a struct evbuffer_ptr whose 'pos' field has the offset of the
  first occurrence of the string in the buffer after 'start'.  The 'pos'
  field of the result is -1 if the string was not found.

  **Call shape [`evbuffer_search`](../../docs/core_catalog/bindings/net.lm2#L11337):**

  ```lm2
  net.event\libevent\evbuffer_search(input_buffer input_what input_len input_start)
  ```

  **C implementation:** [buffer.c:2720](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=en#line-2720)

  Source: [buffer.h:737](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=en#line-737) · [LMX adapter: net.lm2:11323](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11323) · [buffer.h:749](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=en#line-749) · [LMX adapter: net.lm2:11323](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11323)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_c0a03c7647626e96).

  <a id="reading-method-capi_c0a03c7647626e96"></a>

  [Explore: How event loops keep programs responsive while operations wait](../read.html?doc=html/reading/events-async.en.md&lang=en)

- [`net.event\evbuffer_search_eol`](../../docs/core_catalog/bindings/net.lm2#L12069)

  Search for an end-of-line string within an evbuffer.

  **Result:** a struct evbuffer_ptr whose 'pos' field has the offset of the
  first occurrence EOL in the buffer after 'start'.  The 'pos'
  field of the result is -1 if the string was not found.

  **Call shape [`evbuffer_search_eol`](../../docs/core_catalog/bindings/net.lm2#L12069):**

  ```lm2
  net.event\libevent\evbuffer_search_eol(input_buffer input_start input_eol_len_out input_eol_style)
  ```

  **C implementation:** [buffer.c:1602](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=en#line-1602)

  Source: [buffer.h:806](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=en#line-806) · [LMX adapter: net.lm2:12055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-12055) · [buffer.h:821](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=en#line-821) · [LMX adapter: net.lm2:12055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-12055)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_d1d5fe817e5b8610).

  <a id="reading-method-capi_d1d5fe817e5b8610"></a>

  [Explore: How event loops keep programs responsive while operations wait](../read.html?doc=html/reading/events-async.en.md&lang=en)

- [`net.event\evbuffer_search_range`](../../docs/core_catalog/bindings/net.lm2#L11318)

  Search for a string within part of an evbuffer.

  **Result:** a struct evbuffer_ptr whose 'pos' field has the offset of the
  first occurrence of the string in the buffer after 'start'.  The 'pos'
  field of the result is -1 if the string was not found.

  **Call shape [`evbuffer_search_range`](../../docs/core_catalog/bindings/net.lm2#L11318):**

  ```lm2
  net.event\libevent\evbuffer_search_range(input_buffer input_what input_len input_start input_end)
  ```

  **C implementation:** [buffer.c:2726](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=en#line-2726)

  Source: [buffer.h:751](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=en#line-751) · [LMX adapter: net.lm2:11301](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11301) · [buffer.h:766](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=en#line-766) · [LMX adapter: net.lm2:11301](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11301)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_eed07744eba6205b).

  <a id="reading-method-capi_eed07744eba6205b"></a>

  [Explore: How event loops keep programs responsive while operations wait](../read.html?doc=html/reading/events-async.en.md&lang=en)

- [`net.event\evbuffer_set_flags`](../../docs/core_catalog/bindings/net.lm2#L11669)

  Change the flags that are set for an evbuffer by adding more.

  **Result:** 0 on success, -1 on failure.

  **Call shape [`evbuffer_set_flags`](../../docs/core_catalog/bindings/net.lm2#L11669):**

  ```lm2
  net.event\libevent\evbuffer_set_flags(input_buf input_flags)
  ```

  **C implementation:** [buffer.c:378](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=en#line-378)

  Source: [buffer.h:208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=en#line-208) · [LMX adapter: net.lm2:11652](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11652) · [buffer.h:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=en#line-216) · [LMX adapter: net.lm2:11652](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11652)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_e02238133067da18).

  <a id="reading-method-capi_e02238133067da18"></a>

  [Explore: How event loops keep programs responsive while operations wait](../read.html?doc=html/reading/events-async.en.md&lang=en)

- [`net.event\evbuffer_setcb`](../../docs/core_catalog/bindings/net.lm2#L11728)

  Replace all callbacks on an evbuffer with a single new callback, or remove them.

  **Result:** 0 if successful, or -1 on error

  **Call shape [`evbuffer_setcb`](../../docs/core_catalog/bindings/net.lm2#L11728):**

  ```lm2
  net.event\libevent\evbuffer_setcb(input_buffer input_cb input_cbarg)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Subsequent calls to evbuffer_setcb() replace callbacks set by previous
  calls.  Setting the callback to NULL removes any previously set callback.

  deprecated: This function is deprecated because it clears all previous
  callbacks set on the evbuffer, which can cause confusing behavior if
  multiple parts of the code all want to add their own callbacks on a
  buffer.  Instead, use evbuffer_add(), evbuffer_del(), and
  evbuffer_setflags() to manage your own evbuffer callbacks without
  interfering with callbacks set by others.

  </details>

  **C implementation:** [buffer.c:3317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=en#line-3317)

  Source: [buffer_compat.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer_compat.h&lang=en#line-75) · [LMX adapter: net.lm2:11716](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11716) · [buffer_compat.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer_compat.h&lang=en#line-96) · [LMX adapter: net.lm2:11716](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11716)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_c3661f1613d8897d).

  <a id="reading-method-capi_c3661f1613d8897d"></a>

  [Explore: How event loops keep programs responsive while operations wait](../read.html?doc=html/reading/events-async.en.md&lang=en)

- [`net.event\evbuffer_unfreeze`](../../docs/core_catalog/bindings/net.lm2#L11813)

  Re-enable calls that modify an evbuffer.

  **Result:** 0 on success, -1 on failure.

  **Call shape [`evbuffer_unfreeze`](../../docs/core_catalog/bindings/net.lm2#L11813):**

  ```lm2
  net.event\libevent\evbuffer_unfreeze(input_buf input_at_front)
  ```

  **C implementation:** [buffer.c:3418](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=en#line-3418)

  Source: [buffer.h:1035](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=en#line-1035) · [LMX adapter: net.lm2:11795](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11795) · [buffer.h:1044](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=en#line-1044) · [LMX adapter: net.lm2:11795](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11795)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_c21ce1dd972764a5).

  <a id="reading-method-capi_c21ce1dd972764a5"></a>

  [Explore: How event loops keep programs responsive while operations wait](../read.html?doc=html/reading/events-async.en.md&lang=en)

- [`net.event\evbuffer_unlock`](../../docs/core_catalog/bindings/net.lm2#L14970)

  Release the lock on an evbuffer. Has no effect if locking was not enabled with evbuffer_enable_locking.

  **Call shape [`evbuffer_unlock`](../../docs/core_catalog/bindings/net.lm2#L14970):**

  ```lm2
  net.event\libevent\evbuffer_unlock(input_buf)
  ```

  **C implementation:** [buffer.c:601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=en#line-601)

  Source: [buffer.h:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=en#line-183) · [LMX adapter: net.lm2:14953](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14953) · [buffer.h:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=en#line-188) · [LMX adapter: net.lm2:14953](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14953)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_63bb26fa61d84ce3).

  <a id="reading-method-capi_63bb26fa61d84ce3"></a>

  [Explore: How event loops keep programs responsive while operations wait](../read.html?doc=html/reading/events-async.en.md&lang=en)

- [`net.event\evbuffer_write`](../../docs/core_catalog/bindings/net.lm2#L11742)

  Write the contents of an evbuffer to a file descriptor.

  **Result:** the number of bytes written, or -1 if an error occurred

  **Call shape [`evbuffer_write`](../../docs/core_catalog/bindings/net.lm2#L11742):**

  ```lm2
  net.event\libevent\evbuffer_write(input_buffer input_fd)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The evbuffer will be drained after the bytes have been successfully written.

  see: evbuffer_read()

  </details>

  **C implementation:** [buffer.c:2577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=en#line-2577)

  Source: [buffer.h:695](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=en#line-695) · [LMX adapter: net.lm2:11733](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11733) · [buffer.h:706](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=en#line-706) · [LMX adapter: net.lm2:11733](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11733)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_592aa37cf267c117).

  <a id="reading-method-capi_592aa37cf267c117"></a>

  [Explore: How event loops keep programs responsive while operations wait](../read.html?doc=html/reading/events-async.en.md&lang=en)

- [`net.event\evbuffer_write_atmost`](../../docs/core_catalog/bindings/net.lm2#L11758)

  Write some of the contents of an evbuffer to a file descriptor.

  **Result:** the number of bytes written, or -1 if an error occurred

  **Call shape [`evbuffer_write_atmost`](../../docs/core_catalog/bindings/net.lm2#L11758):**

  ```lm2
  net.event\libevent\evbuffer_write_atmost(input_buffer input_fd input_howmuch)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The evbuffer will be drained after the bytes have been successfully written.

  see: evbuffer_read()

  </details>

  **C implementation:** [buffer.c:2529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=en#line-2529)

  Source: [buffer.h:708](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=en#line-708) · [LMX adapter: net.lm2:11747](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11747) · [buffer.h:721](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=en#line-721) · [LMX adapter: net.lm2:11747](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11747)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_5fc51324cb92d00d).

  <a id="reading-method-capi_5fc51324cb92d00d"></a>

  [Explore: How event loops keep programs responsive while operations wait](../read.html?doc=html/reading/events-async.en.md&lang=en)

- [`net.event\evtag_marshal_buffer`](../../docs/core_catalog/bindings/net.lm2#L11621)

  **Call shape [`evtag_marshal_buffer`](../../docs/core_catalog/bindings/net.lm2#L11621):**

  ```lm2
  net.event\libevent\evtag_marshal_buffer(input_evbuf input_tag input_data)
  ```

  **C implementation:** [event_tagging.c:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent_tagging.c&lang=en#line-271)

  Source: [tag.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Ftag.h&lang=en#line-80) · [LMX adapter: net.lm2:11613](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11613)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_405e2b7e9a581187).

  <a id="reading-method-capi_405e2b7e9a581187"></a>

  [Explore: How event loops keep programs responsive while operations wait](../read.html?doc=html/reading/events-async.en.md&lang=en)

<a id="example-capi_72cf4e02aeee7df6"></a>
#### LMX example · `evbuffer_get_length`

Use `evbuffer_add` to append `abc` to an empty Libevent buffer. Measure the queue before consuming any data.

```lm2
BytesQueued:
    const: queue :@net.event\libevent\struct_evbuffer
    return: size_t
    run:
        return: net.event\libevent\evbuffer_get_length(queue)
```

There are 3 bytes in the queue. Reading the length leaves them available for later use.

[`evbuffer_get_length`](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_72cf4e02aeee7df6) · [Reference inputs](../../docs/core_catalog/bindings/network_extra_libevent.help.lm2#L48) · [Call check](../../docs/core_catalog/bindings/network_extra_libevent.help.lm2#L61)

**Practical examples**

- [Read lines whose delimiter arrives in pieces](../../docs/core_catalog/bindings/help/network_extra_libevent.md#scenario-more_systems_event_split_lines)
