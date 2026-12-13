# DNS name resolution

DNS name resolution — the c-ares library.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `net\dns`.

DNS resolves names to addresses and returns other domain records. Create a resolver with its settings, submit a query and service sockets and timers until its callback. Parse the response by record type, then release the returned data.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| c-ares | [Help](../../docs/core_catalog/bindings/network_extra_cares.help.lm2) · [Example](../../docs/core_catalog/bindings/help/network_extra_cares.md#example) | [Adapters](../../docs/core_catalog/bindings/net.lm2#L5440) | Perform asynchronous DNS queries and related address conversions; this example only parses local text. |

## Contents

- [DNS queries](#purpose-queries)
- [DNS replies and records](#purpose-answers)
- [Addresses and names](#purpose-addresses)
- [Resolver, events and options](#purpose-resolver)

<a id="purpose-queries"></a>
## DNS queries

A query selects a name, class and record type; its callback receives the outcome.

### Building a DNS query

Supply the domain in `name`, the class in `dnsclass` and the record type in `recordType`. Ask for an A record to look up an IPv4 address. Use `id` to match the reply to the query. Set `rd` to 1 to request recursive resolution.

The method builds the packet in memory. The library writes its address through `buf` and its length through `buflen`. The `max_udp_size` parameter tells the server how large a UDP reply you can receive. Send the resulting packet separately.

- [`net\dns\cares\ares_create_query`](../../docs/core_catalog/bindings/typed/net.lm2#L19)

  Encodes a DNS query for the given name and record type, returning the packet buffer and its length in bytes.

  **Call shape [`ares_create_query`](../../docs/core_catalog/bindings/typed/net.lm2#L19):**

  ```lm2
  net\dns\cares\ares_create_query(input_name input_dnsclass input_recordType input_id input_rd input_buf input_buflen input_max_udp_size)
  ```

  <a id="worked-capi_d3385e7b78e22336"></a>
  **LMX example · `ares_create_query`**

  Prepare an IPv4 address query for the C string name containing example.com. Class Internet and record type A both have code 1. Use identifier 42 to match the reply.

  ```lm2
  int: dnsClass := 1
  int: recordType := 1
  ushort: queryId := 42
  @uchar: packet
  int: length := 0
  int: status := net\dns\cares\ares_create_query(name dnsClass recordType queryId 1, @packet, @length, 0)
  ```

  Status 0 yields a 29-byte packet. The final zero omits extension fields. Release the packet with ares_free_string when done.

  **C implementation** [ares_create_query.c:66 (ares_create_query)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Flegacy%2Fares_create_query.c&lang=en#line-66)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_d3385e7b78e22336).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

### Operations on working state

The following methods operate on the selected family’s state and data.

| Arguments | Purpose and use |
| --- | --- |
| `channel`, `dnsrec`, `name`, `qtype`, `qclass`, `dnsclass`, `type`, `id`, `rd` | Channel services the query. Name/type/class defines the question; query_add appends it to dnsrec. Mkquery also takes id and recursion flag rd. |
| `buf`, `buflen`, `qbuf`, `qlen` | Mkquery returns an allocated packet and byte length through buf/buflen. Send reads qlen bytes of a prepared packet at qbuf. |
| `callback`, `arg`, `qid` | Callback receives the response and supplied arg when the query completes. Qid receives the assigned query ID. |

- [`net\dns\ares_dns_record_query_add`](../../docs/core_catalog/bindings/net.lm2#L6453)

  Add a query to the DNS Record. Typically a record will have only 1 query. Most DNS servers will reject queries with more than 1 question.

  **Result:** ARES_SUCCESS on success

  **Call shape [`ares_dns_record_query_add`](../../docs/core_catalog/bindings/net.lm2#L6453):**

  ```lm2
  net\dns\cares\ares_dns_record_query_add(input_dnsrec input_name input_qtype input_qclass)
  ```

  **C implementation:** [ares_dns_record.c:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=en#line-252)

  Source: [ares_dns_record.h:640](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-640) · [LMX adapter: net.lm2:6439](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6439) · [ares_dns_record.h:649](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-649) · [LMX adapter: net.lm2:6439](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6439)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_8f93739099bd771c).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_dns_record_query_cnt`](../../docs/core_catalog/bindings/net.lm2#L7206)

  Get the count of queries in the DNS Record

  **Result:** count of queries

  **Call shape [`ares_dns_record_query_cnt`](../../docs/core_catalog/bindings/net.lm2#L7206):**

  ```lm2
  net\dns\cares\ares_dns_record_query_cnt(input_dnsrec)
  ```

  <a id="worked-capi_4218afbeac84ae3a"></a>
  **LMX example · `ares_dns_record_query_cnt`**

  Compare the result of `ares_dns_record_query_cnt` with a reference value `expected` of the same type.

  ```lm2
  size_t: observed := net\dns\cares\ares_dns_record_query_cnt(dnsrec)
  int: matches := observed = expected
  ```

  The call runs once. On a mismatch both the actual and expected values remain available.

  **C implementation:** [ares_dns_record.c:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=en#line-244)

  Source: [ares_dns_record.h:680](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-680) · [LMX adapter: net.lm2:7199](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-7199) · [ares_dns_record.h:685](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-685) · [LMX adapter: net.lm2:7199](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-7199)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_4218afbeac84ae3a).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_mkquery`](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_34f55336748dadb8)

  **Call form `ares_mkquery`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  **C implementation:** [ares_create_query.c:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Flegacy%2Fares_create_query.c&lang=en#line-74)

  Source: [ares.h:969](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=en#line-969) · [LMX description: network_extra_cares.lmx:214](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnetwork_extra_cares.lmx&lang=en#line-214)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_34f55336748dadb8).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_query`](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_53cf74c128c6a1db)

  **Call form `ares_query`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  **C implementation:** [ares_query.c:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_query.c&lang=en#line-138)

  Source: [ares.h:844](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=en#line-844) · [LMX description: network_extra_cares.lmx:233](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnetwork_extra_cares.lmx&lang=en#line-233)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_53cf74c128c6a1db).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_query_dnsrec`](../../docs/core_catalog/bindings/net.lm2#L6176)

  Perform a DNS query with a callback containing the parsed DNS record.

  **Result:** One of the c-ares status codes.

  **Call shape [`ares_query_dnsrec`](../../docs/core_catalog/bindings/net.lm2#L6176):**

  ```lm2
  net\dns\cares\ares_query_dnsrec(input_channel input_name input_dnsclass input_type input_callback input_arg input_qid)
  ```

  **C implementation:** [ares_query.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_query.c&lang=en#line-115)

  Source: [ares.h:848](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=en#line-848) · [LMX adapter: net.lm2:6156](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6156) · [ares.h:860](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=en#line-860) · [LMX adapter: net.lm2:6156](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6156)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_11409c9d5a38c999).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_search`](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_1e5f90fa5f6dcce2)

  Search for a DNS name with given class and type. Wrapper around ares_search_int() where the DNS record to search is first constructed.

  **Call form `ares_search`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  **C implementation:** [ares_search.c:431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_search.c&lang=en#line-431)

  Source: [ares_search.c:428](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_search.c&lang=en#line-428) · [ares.h:867](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=en#line-867) · [LMX description: network_extra_cares.lmx:239](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnetwork_extra_cares.lmx&lang=en#line-239)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_1e5f90fa5f6dcce2).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_search_dnsrec`](../../docs/core_catalog/bindings/net.lm2#L6301)

  Search for a complete DNS message.

  **Result:** One of the c-ares status codes.  In all cases, except
  ARES_EFORMERR due to misuse, this error code will also be sent
  to the provided callback.

  **Call shape [`ares_search_dnsrec`](../../docs/core_catalog/bindings/net.lm2#L6301):**

  ```lm2
  net\dns\cares\ares_search_dnsrec(input_channel input_dnsrec input_callback input_arg)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Search for a DNS record. Wrapper around ares_search_int().

  </details>

  **C implementation:** [ares_search.c:478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_search.c&lang=en#line-478)

  Source: [ares_search.c:477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_search.c&lang=en#line-477) · [ares.h:871](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=en#line-871) · [LMX adapter: net.lm2:6286](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6286)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_02347021975fa015).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_send`](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_46361b7488313b91)

  **Call form `ares_send`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  **C implementation:** [ares_send.c:318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_send.c&lang=en#line-318)

  Source: [ares.h:824](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=en#line-824) · [LMX description: network_extra_cares.lmx:241](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnetwork_extra_cares.lmx&lang=en#line-241)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_46361b7488313b91).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_send_dnsrec`](../../docs/core_catalog/bindings/net.lm2#L6281)

  Send a DNS query as an ares_dns_record_t with a callback containing the parsed DNS record.

  **Result:** One of the c-ares status codes.

  **Call shape [`ares_send_dnsrec`](../../docs/core_catalog/bindings/net.lm2#L6281):**

  ```lm2
  net\dns\cares\ares_send_dnsrec(input_channel input_dnsrec input_callback input_arg input_qid)
  ```

  **C implementation:** [ares_send.c:293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_send.c&lang=en#line-293)

  Source: [ares.h:828](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=en#line-828) · [LMX adapter: net.lm2:6265](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6265) · [ares.h:839](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=en#line-839) · [LMX adapter: net.lm2:6265](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6265)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_fe47db7a87993a61).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

### State and parameter queries

Queries return properties of an existing object, sizes and results of earlier work.

| Arguments | Purpose and use |
| --- | --- |
| `dnsrec`, `idx`, `name`, `qtype`, `qclass` | Idx selects a question in dnsrec. Query_get returns its name, type, and class through output pointers; set_name reads a new name. |
| `channel`, `node`, `service`, `addr`, `addrlen`, `family`, `sa`, `salen`, `flags` | Channel performs lookup by node/name, service, or address addr/sa. Family selects the address family; addrlen/salen gives the address size in bytes. Flags controls getnameinfo. |
| `hints`, `callback`, `arg`, `host` | Hints constrains getaddrinfo results. Callback receives the asynchronous result with arg; gethostbyname_file returns host directly through a pointer. |

- [`net\dns\ares_dns_record_query_get`](../../docs/core_catalog/bindings/net.lm2#L6781)

  Get the data about the query at the provided index.

  **Result:** ARES_SUCCESS on success

  **Call shape [`ares_dns_record_query_get`](../../docs/core_catalog/bindings/net.lm2#L6781):**

  ```lm2
  net\dns\cares\ares_dns_record_query_get(input_dnsrec input_idx input_name input_qtype input_qclass)
  ```

  **C implementation:** [ares_dns_record.c:323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=en#line-323)

  Source: [ares_dns_record.h:687](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-687) · [LMX adapter: net.lm2:6765](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6765) · [ares_dns_record.h:698](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-698) · [LMX adapter: net.lm2:6765](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6765)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_feb5df27859f4cd1).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_dns_record_query_set_name`](../../docs/core_catalog/bindings/net.lm2#L6486)

  Replace the question name with a new name. This may be used when performing a search with aliases.

  **Result:** ARES_SUCCESS on success

  **Call shape [`ares_dns_record_query_set_name`](../../docs/core_catalog/bindings/net.lm2#L6486):**

  ```lm2
  net\dns\cares\ares_dns_record_query_set_name(input_dnsrec input_idx input_name)
  ```

  <a id="worked-capi_7b3036322d12205c"></a>
  **LMX example · `ares_dns_record_query_set_name`**

  Call `ares_dns_record_query_set_name` once and compare the status with the one expected for this case.

  ```lm2
  net\dns\cares\ares_status_t: observed := net\dns\cares\ares_dns_record_query_set_name(dnsrec idx name)
  int: matched := observed = expectedStatus
  ```

  Let `expectedStatus` hold the expected code of the same type. A match gives 1, including when testing an expected failure.

  <details>
  <summary>Details from the library documentation</summary>

  Note that this will invalidate the name pointer returned from
  ares_dns_record_query_get().

  </details>

  **C implementation:** [ares_dns_record.c:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=en#line-283)

  Source: [ares_dns_record.h:654](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-654) · [LMX adapter: net.lm2:6475](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6475) · [ares_dns_record.h:665](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-665) · [LMX adapter: net.lm2:6475](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6475)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_7b3036322d12205c).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_getaddrinfo`](../../docs/core_catalog/bindings/net.lm2#L6197)

  **Call shape [`ares_getaddrinfo`](../../docs/core_catalog/bindings/net.lm2#L6197):**

  ```lm2
  net\dns\cares\ares_getaddrinfo(input_channel input_node input_service input_hints input_callback input_arg)
  ```

  **C implementation:** [ares_getaddrinfo.c:756](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_getaddrinfo.c&lang=en#line-756)

  Source: [ares.h:551](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=en#line-551) · [LMX adapter: net.lm2:6181](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6181)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_15f3c8db47e42d04).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_gethostbyaddr`](../../docs/core_catalog/bindings/net.lm2#L6245)

  **Call shape [`ares_gethostbyaddr`](../../docs/core_catalog/bindings/net.lm2#L6245):**

  ```lm2
  net\dns\cares\ares_gethostbyaddr(input_channel input_addr input_addrlen input_family input_callback input_arg)
  ```

  **C implementation:** [ares_gethostbyaddr.c:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_gethostbyaddr.c&lang=en#line-108)

  Source: [ares.h:895](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=en#line-895) · [LMX adapter: net.lm2:6230](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6230)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_89577fdb87e71175).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_gethostbyname`](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_8b4dcaf574db13d7)

  **Call form `ares_gethostbyname`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  **C implementation:** [ares_gethostbyname.c:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_gethostbyname.c&lang=en#line-99)

  Source: [ares.h:887](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=en#line-887) · [LMX description: network_extra_cares.lmx:198](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnetwork_extra_cares.lmx&lang=en#line-198)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_8b4dcaf574db13d7).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_gethostbyname_file`](../../docs/core_catalog/bindings/net.lm2#L6213)

  **Call shape [`ares_gethostbyname_file`](../../docs/core_catalog/bindings/net.lm2#L6213):**

  ```lm2
  net\dns\cares\ares_gethostbyname_file(input_channel input_name input_family input_host)
  ```

  **C implementation:** [ares_gethostbyname.c:329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_gethostbyname.c&lang=en#line-329)

  Source: [ares.h:891](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=en#line-891) · [LMX adapter: net.lm2:6202](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6202)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_029ba1da4ebb3bdf).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_getnameinfo`](../../docs/core_catalog/bindings/net.lm2#L6362)

  **Call shape [`ares_getnameinfo`](../../docs/core_catalog/bindings/net.lm2#L6362):**

  ```lm2
  net\dns\cares\ares_getnameinfo(input_channel input_sa input_salen input_flags input_callback input_arg)
  ```

  **C implementation:** [ares_getnameinfo.c:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_getnameinfo.c&lang=en#line-188)

  Source: [ares.h:899](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=en#line-899) · [LMX adapter: net.lm2:6347](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6347)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_e9c711fad2fb8f29).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

### Settings and callbacks

Settings control subsequent work; a callback connects an event to an application handler.

`dnsrec` is the DNS record; `idx` selects a question in its array, and `qtype` sets that question’s new type.

- [`net\dns\ares_dns_record_query_set_type`](../../docs/core_catalog/bindings/net.lm2#L6470)

  Replace the question type with a different type. This may be used when needing to query more than one address class (e.g. A and AAAA)

  **Result:** ARES_SUCCESS on success

  **Call shape [`ares_dns_record_query_set_type`](../../docs/core_catalog/bindings/net.lm2#L6470):**

  ```lm2
  net\dns\cares\ares_dns_record_query_set_type(input_dnsrec input_idx input_qtype)
  ```

  <a id="worked-capi_e1adc67dd016803f"></a>
  **LMX example · `ares_dns_record_query_set_type`**

  Call `ares_dns_record_query_set_type` once and compare the status with the one expected for this case.

  ```lm2
  net\dns\cares\ares_status_t: observed := net\dns\cares\ares_dns_record_query_set_type(dnsrec idx qtype)
  int: matched := observed = expectedStatus
  ```

  Let `expectedStatus` hold the expected code of the same type. A match gives 1, including when testing an expected failure.

  **C implementation:** [ares_dns_record.c:306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=en#line-306)

  Source: [ares_dns_record.h:669](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-669) · [LMX adapter: net.lm2:6458](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6458) · [ares_dns_record.h:677](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-677) · [LMX adapter: net.lm2:6458](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6458)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_e1adc67dd016803f).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

<a id="purpose-answers"></a>
## DNS replies and records

Parse a response with the method for its record type, then release the allocated response data.

### Operations on working state

The following methods operate on the selected family’s state and data.

| Arguments | Purpose and use |
| --- | --- |
| `buf`, `buf_len`, `abuf`, `alen`, `flags`, `dnsrec` | Parse reads a DNS packet at buf/abuf with the specified byte length and returns dnsrec; flags controls parsing. Write reads dnsrec and returns an allocated buf with length buf_len. |
| `dns_rr`, `rr_out`, `sect`, `idx`, `key`, `opt`, `name`, `type`, `rclass`, `ttl` | Rr_add creates name/type/rclass in section sect, sets TTL in seconds, and returns rr_out. Idx selects the record/element to remove, key selects a record field, and opt identifies an option. |
| `val`, `len` | Add_abin appends the input span val of len bytes to array field key. |
| `ipaddr`, `addr`, `out_len`, `addrlen`, `family` | Pton reads ipaddr text, fills addr, and returns the binary address length through out_len. Addr_to_ptr reads an address. Parse_ptr_reply takes the original addr with addrlen and family. |
| `host`, `addrttls`, `naddrttls`, `caa_out`, `mx_out`, `naptr_out`, `soa_out`, `srv_out`, `txt_out`, `uri_out` | Parse_*_reply returns the decoded response through its corresponding output. Naddrttls supplies addrttls capacity in entries and receives the count of addresses with TTL written. |
| `qclass`, `str`, `opcode`, `rcode`, `qtype`, `section` | Fromstr reads str and writes enum qclass/qtype. Tostr converts the supplied class/type/opcode/rcode/section/key to text. |

- [`net\dns\ares_dns_addr_to_ptr`](../../docs/core_catalog/bindings/net.lm2#L7281)

  Convert an ip address into the PTR format for in-addr.arpa or in6.arpa

  **Result:** String representing PTR, use ares_free_string() to free

  **Call shape [`ares_dns_addr_to_ptr`](../../docs/core_catalog/bindings/net.lm2#L7281):**

  ```lm2
  net\dns\cares\ares_dns_addr_to_ptr(input_addr)
  ```

  **C implementation:** [ares_dns_record.c:1496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=en#line-1496)

  Source: [ares_dns_record.h:500](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-500) · [LMX adapter: net.lm2:7274](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-7274) · [ares_dns_record.h:505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-505) · [LMX adapter: net.lm2:7274](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-7274)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_95809b6660a7f8f9).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_dns_class_fromstr`](../../docs/core_catalog/bindings/net.lm2#L6389)

  Convert DNS class name as string to ares_dns_class_t

  **Result:** ARES_TRUE on success

  **Call shape [`ares_dns_class_fromstr`](../../docs/core_catalog/bindings/net.lm2#L6389):**

  ```lm2
  net\dns\cares\ares_dns_class_fromstr(input_qclass input_str)
  ```

  **C implementation:** [ares_dns_mapping.c:678](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_mapping.c&lang=en#line-678)

  Source: [ares_dns_record.h:461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-461) · [LMX adapter: net.lm2:6380](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6380) · [ares_dns_record.h:467](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-467) · [LMX adapter: net.lm2:6380](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6380)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_61f2a9a5a248f604).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_dns_class_tostr`](../../docs/core_catalog/bindings/net.lm2#L5520)

  String representation of DNS Class

  **Result:** string

  **Call shape [`ares_dns_class_tostr`](../../docs/core_catalog/bindings/net.lm2#L5520):**

  ```lm2
  net\dns\cares\ares_dns_class_tostr(input_qclass)
  ```

  <a id="worked-capi_879a54335204b2d6"></a>
  **LMX example · `ares_dns_class_tostr`**

  Save the address returned by `ares_dns_class_tostr` and check it before accessing the data.

  ```lm2
  const: @char: address := net\dns\cares\ares_dns_class_tostr(qclass)
  int: hasAddress := address != 0
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  **C implementation:** [ares_dns_mapping.c:251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_mapping.c&lang=en#line-251)

  Source: [ares_dns_record.h:433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-433) · [LMX adapter: net.lm2:5513](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5513) · [ares_dns_record.h:438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-438) · [LMX adapter: net.lm2:5513](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5513)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_879a54335204b2d6).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_dns_opcode_tostr`](../../docs/core_catalog/bindings/net.lm2#L5552)

  String representation of DNS OpCode

  **Result:** string

  **Call shape [`ares_dns_opcode_tostr`](../../docs/core_catalog/bindings/net.lm2#L5552):**

  ```lm2
  net\dns\cares\ares_dns_opcode_tostr(input_opcode)
  ```

  **C implementation:** [ares_dns_mapping.c:268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_mapping.c&lang=en#line-268)

  Source: [ares_dns_record.h:440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-440) · [LMX adapter: net.lm2:5545](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5545) · [ares_dns_record.h:445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-445) · [LMX adapter: net.lm2:5545](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5545)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_98de33338fcca3e0).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_dns_parse`](../../docs/core_catalog/bindings/net.lm2#L5988)

  Parse a complete DNS message.

  **Result:** ARES_SUCCESS on success

  **Call shape [`ares_dns_parse`](../../docs/core_catalog/bindings/net.lm2#L5988):**

  ```lm2
  net\dns\cares\ares_dns_parse(input_buf input_buf_len input_flags input_dnsrec)
  ```

  **C implementation:** [ares_dns_parse.c:1338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_parse.c&lang=en#line-1338)

  Source: [ares_dns_record.h:1079](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-1079) · [LMX adapter: net.lm2:5974](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5974) · [ares_dns_record.h:1088](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-1088) · [LMX adapter: net.lm2:5974](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5974)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_9b15b418c478e2b5).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_dns_pton`](../../docs/core_catalog/bindings/net.lm2#L5931)

  Convert any valid ip address (ipv4 or ipv6) into struct ares_addr and return the starting pointer of the network byte order address and the length of the address (4 or 16).

  **Result:** Pointer to start of binary address or NULL on error.

  **Call shape [`ares_dns_pton`](../../docs/core_catalog/bindings/net.lm2#L5931):**

  ```lm2
  net\dns\cares\ares_dns_pton(input_ipaddr input_addr input_out_len)
  ```

  **C implementation:** [ares_hosts_file.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_hosts_file.c&lang=en#line-103)

  Source: [ares_dns_record.h:487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-487) · [LMX adapter: net.lm2:5919](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5919) · [ares_dns_record.h:497](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-497) · [LMX adapter: net.lm2:5919](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5919)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_96d1bd314071e312).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_dns_rcode_tostr`](../../docs/core_catalog/bindings/net.lm2#L5584)

  Convert DNS response code as string to from ares_dns_rcode_t

  **Result:** ARES_TRUE on success

  **Call shape [`ares_dns_rcode_tostr`](../../docs/core_catalog/bindings/net.lm2#L5584):**

  ```lm2
  net\dns\cares\ares_dns_rcode_tostr(input_rcode)
  ```

  **C implementation:** [ares_dns_mapping.c:917](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_mapping.c&lang=en#line-917)

  Source: [ares_dns_record.h:480](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-480) · [LMX adapter: net.lm2:5577](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5577) · [ares_dns_record.h:485](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-485) · [LMX adapter: net.lm2:5577](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5577)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_1ad890c4da890955).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_dns_rec_type_fromstr`](../../docs/core_catalog/bindings/net.lm2#L6403)

  Convert DNS record type as string to ares_dns_rec_type_t

  **Result:** ARES_TRUE on success

  **Call shape [`ares_dns_rec_type_fromstr`](../../docs/core_catalog/bindings/net.lm2#L6403):**

  ```lm2
  net\dns\cares\ares_dns_rec_type_fromstr(input_qtype input_str)
  ```

  **C implementation:** [ares_dns_mapping.c:707](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_mapping.c&lang=en#line-707)

  Source: [ares_dns_record.h:470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-470) · [LMX adapter: net.lm2:6394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6394) · [ares_dns_record.h:476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-476) · [LMX adapter: net.lm2:6394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6394)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_b3d075c874774e31).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_dns_rec_type_tostr`](../../docs/core_catalog/bindings/net.lm2#L5606)

  String representation of DNS Record Type

  **Result:** string

  **Call shape [`ares_dns_rec_type_tostr`](../../docs/core_catalog/bindings/net.lm2#L5606):**

  ```lm2
  net\dns\cares\ares_dns_rec_type_tostr(input_type)
  ```

  **C implementation:** [ares_dns_mapping.c:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_mapping.c&lang=en#line-204)

  Source: [ares_dns_record.h:426](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-426) · [LMX adapter: net.lm2:5599](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5599) · [ares_dns_record.h:431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-431) · [LMX adapter: net.lm2:5599](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5599)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_49cb5484744d2db5).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_dns_record_duplicate`](../../docs/core_catalog/bindings/net.lm2#L7195)

  Duplicate a complete DNS message. This does not copy internal members (such as the ttl decrement capability).

  **Result:** duplicated DNS record object, or NULL on out of memory.

  **Call shape [`ares_dns_record_duplicate`](../../docs/core_catalog/bindings/net.lm2#L7195):**

  ```lm2
  net\dns\cares\ares_dns_record_duplicate(input_dnsrec)
  ```

  **C implementation:** [ares_dns_record.c:1695](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=en#line-1695)

  Source: [ares_dns_record.h:1104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-1104) · [LMX adapter: net.lm2:7188](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-7188) · [ares_dns_record.h:1111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-1111) · [LMX adapter: net.lm2:7188](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-7188)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_e2c34a778b222905).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_dns_record_rr_add`](../../docs/core_catalog/bindings/net.lm2#L7038)

  Add a Resource Record to the DNS Record.

  **Result:** ARES_SUCCESS on success

  **Call shape [`ares_dns_record_rr_add`](../../docs/core_catalog/bindings/net.lm2#L7038):**

  ```lm2
  net\dns\cares\ares_dns_record_rr_add(input_rr_out input_dnsrec input_sect input_name input_type input_rclass input_ttl)
  ```

  **C implementation:** [ares_dns_record.c:396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=en#line-396)

  Source: [ares_dns_record.h:712](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-712) · [LMX adapter: net.lm2:7018](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-7018) · [ares_dns_record.h:725](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-725) · [LMX adapter: net.lm2:7018](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-7018)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_78cd562107992c9e).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_dns_record_rr_cnt`](../../docs/core_catalog/bindings/net.lm2#L6727)

  Get the count of Resource Records in the provided section

  **Result:** count of resource records.

  **Call shape [`ares_dns_record_rr_cnt`](../../docs/core_catalog/bindings/net.lm2#L6727):**

  ```lm2
  net\dns\cares\ares_dns_record_rr_cnt(input_dnsrec input_sect)
  ```

  **C implementation:** [ares_dns_record.c:349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=en#line-349)

  Source: [ares_dns_record.h:702](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-702) · [LMX adapter: net.lm2:6718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6718) · [ares_dns_record.h:708](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-708) · [LMX adapter: net.lm2:6718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6718)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_93fa1976bf4969f0).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_dns_record_rr_del`](../../docs/core_catalog/bindings/net.lm2#L6419)

  Remove the resource record based on the section and index

  **Result:** ARES_SUCCESS on success, otherwise an error code.

  **Call shape [`ares_dns_record_rr_del`](../../docs/core_catalog/bindings/net.lm2#L6419):**

  ```lm2
  net\dns\cares\ares_dns_record_rr_del(input_dnsrec input_sect input_idx)
  ```

  **C implementation:** [ares_dns_record.c:450](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=en#line-450)

  Source: [ares_dns_record.h:753](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-753) · [LMX adapter: net.lm2:6408](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6408) · [ares_dns_record.h:760](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-760) · [LMX adapter: net.lm2:6408](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6408)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_358a6f7ab279bd96).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_dns_rr_add_abin`](../../docs/core_catalog/bindings/net.lm2#L6536)

  Add binary array value (ABINP) data for specified resource record and key. Can only be used on keys with datatype ARES_DATATYPE_ABINP. The value will Be added as the last element in the array.

  **Result:** ARES_SUCCESS on success

  **Call shape [`ares_dns_rr_add_abin`](../../docs/core_catalog/bindings/net.lm2#L6536):**

  ```lm2
  net\dns\cares\ares_dns_rr_add_abin(input_dns_rr input_key input_val input_len)
  ```

  **C implementation:** [ares_dns_record.c:925](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=en#line-925)

  Source: [ares_dns_record.h:879](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-879) · [LMX adapter: net.lm2:6522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6522) · [ares_dns_record.h:889](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-889) · [LMX adapter: net.lm2:6522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6522)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_6da5cbfe3dd8e37a).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_dns_rr_del_abin`](../../docs/core_catalog/bindings/net.lm2#L6598)

  Delete binary array value (ABINP) data for specified resource record and key by specified index. Can only be used on keys with datatype ARES_DATATYPE_ABINP. The value at the index will be deleted.

  **Result:** ARES_SUCCESS on success

  **Call shape [`ares_dns_rr_del_abin`](../../docs/core_catalog/bindings/net.lm2#L6598):**

  ```lm2
  net\dns\cares\ares_dns_rr_del_abin(input_dns_rr input_key input_idx)
  ```

  **C implementation:** [ares_dns_record.c:908](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=en#line-908)

  Source: [ares_dns_record.h:894](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-894) · [LMX adapter: net.lm2:6586](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6586) · [ares_dns_record.h:903](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-903) · [LMX adapter: net.lm2:6586](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6586)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_a4e765215250b1c0).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_dns_rr_del_opt_byid`](../../docs/core_catalog/bindings/net.lm2#L6648)

  Delete the option for the RR by id

  **Result:** ARES_SUCCESS if removed, ARES_ENOTFOUND if not found

  **Call shape [`ares_dns_rr_del_opt_byid`](../../docs/core_catalog/bindings/net.lm2#L6648):**

  ```lm2
  net\dns\cares\ares_dns_rr_del_opt_byid(input_dns_rr input_key input_opt)
  ```

  **C implementation:** [ares_dns_record.c:1459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=en#line-1459)

  Source: [ares_dns_record.h:922](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-922) · [LMX adapter: net.lm2:6637](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6637) · [ares_dns_record.h:929](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-929) · [LMX adapter: net.lm2:6637](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6637)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_777c43a0f5fc5d04).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_dns_rr_key_datatype`](../../docs/core_catalog/bindings/net.lm2#L5638)

  Retrieve the datatype associated with a Resource Record key.

  **Result:** datatype

  **Call shape [`ares_dns_rr_key_datatype`](../../docs/core_catalog/bindings/net.lm2#L5638):**

  ```lm2
  net\dns\cares\ares_dns_rr_key_datatype(input_key)
  ```

  **C implementation:** [ares_dns_mapping.c:466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_mapping.c&lang=en#line-466)

  Source: [ares_dns_record.h:540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-540) · [LMX adapter: net.lm2:5631](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5631) · [ares_dns_record.h:546](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-546) · [LMX adapter: net.lm2:5631](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5631)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_f99422192939846c).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_dns_rr_key_to_rec_type`](../../docs/core_catalog/bindings/net.lm2#L5649)

  Retrieve the DNS Resource Record type associated with a Resource Record key.

  **Result:** DNS Resource Record Type

  **Call shape [`ares_dns_rr_key_to_rec_type`](../../docs/core_catalog/bindings/net.lm2#L5649):**

  ```lm2
  net\dns\cares\ares_dns_rr_key_to_rec_type(input_key)
  ```

  **C implementation:** [ares_dns_mapping.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_mapping.c&lang=en#line-191)

  Source: [ares_dns_record.h:548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-548) · [LMX adapter: net.lm2:5642](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5642) · [ares_dns_record.h:554](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-554) · [LMX adapter: net.lm2:5642](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5642)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_e0cb70d9a0b6cc87).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_dns_rr_key_tostr`](../../docs/core_catalog/bindings/net.lm2#L5660)

  String representation of DNS Resource Record Parameter

  **Result:** string

  **Call shape [`ares_dns_rr_key_tostr`](../../docs/core_catalog/bindings/net.lm2#L5660):**

  ```lm2
  net\dns\cares\ares_dns_rr_key_tostr(input_key)
  ```

  **C implementation:** [ares_dns_mapping.c:285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_mapping.c&lang=en#line-285)

  Source: [ares_dns_record.h:447](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-447) · [LMX adapter: net.lm2:5653](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5653) · [ares_dns_record.h:452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-452) · [LMX adapter: net.lm2:5653](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5653)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_c128aed7d890fa57).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_dns_section_tostr`](../../docs/core_catalog/bindings/net.lm2#L5692)

  String representation of DNS Resource Record section

  **Result:** string

  **Call shape [`ares_dns_section_tostr`](../../docs/core_catalog/bindings/net.lm2#L5692):**

  ```lm2
  net\dns\cares\ares_dns_section_tostr(input_section)
  ```

  **C implementation:** [ares_dns_mapping.c:752](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_mapping.c&lang=en#line-752)

  Source: [ares_dns_record.h:454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-454) · [LMX adapter: net.lm2:5685](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5685) · [ares_dns_record.h:459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-459) · [LMX adapter: net.lm2:5685](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5685)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_a83a786e726ddfe5).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_dns_write`](../../docs/core_catalog/bindings/net.lm2#L6760)

  Write a complete DNS message

  **Result:** ARES_SUCCESS on success

  **Call shape [`ares_dns_write`](../../docs/core_catalog/bindings/net.lm2#L6760):**

  ```lm2
  net\dns\cares\ares_dns_write(input_dnsrec input_buf input_buf_len)
  ```

  **C implementation:** [ares_dns_write.c:1201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_write.c&lang=en#line-1201)

  Source: [ares_dns_record.h:1092](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-1092) · [LMX adapter: net.lm2:6748](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6748) · [ares_dns_record.h:1100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-1100) · [LMX adapter: net.lm2:6748](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6748)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_9ee4bebf729fdf66).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_parse_a_reply`](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_444979bf6982a56c)

  * Parse the buffer, starting at *abuf and of length alen bytes, previously * obtained from an ares_search call. Put the results in *host, if nonnull. * Also, if addrttls is nonnull, put up to *naddrttls IPv4 addresses along with * their TTLs in that array, and set *naddrttls to the number of addresses * so written.

  **Call form `ares_parse_a_reply`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  **C implementation:** [ares_parse_a_reply.c:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Flegacy%2Fares_parse_a_reply.c&lang=en#line-48)

  Source: [ares.h:1098](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=en#line-1098) · [LMX description: network_extra_cares.lmx:216](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnetwork_extra_cares.lmx&lang=en#line-216) · [ares.h:1106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=en#line-1106) · [LMX description: network_extra_cares.lmx:216](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnetwork_extra_cares.lmx&lang=en#line-216)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_444979bf6982a56c).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_parse_aaaa_reply`](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_ff85b05e2a514ba7)

  **Call form `ares_parse_aaaa_reply`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  **C implementation:** [ares_parse_aaaa_reply.c:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Flegacy%2Fares_parse_aaaa_reply.c&lang=en#line-51)

  Source: [ares.h:1110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=en#line-1110) · [LMX description: network_extra_cares.lmx:217](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnetwork_extra_cares.lmx&lang=en#line-217)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_ff85b05e2a514ba7).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_parse_caa_reply`](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_4e93763143f1ac53)

  **Call form `ares_parse_caa_reply`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  **C implementation:** [ares_parse_caa_reply.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Flegacy%2Fares_parse_caa_reply.c&lang=en#line-30)

  Source: [ares.h:1114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=en#line-1114) · [LMX description: network_extra_cares.lmx:218](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnetwork_extra_cares.lmx&lang=en#line-218)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_4e93763143f1ac53).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_parse_mx_reply`](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_2d2e1fe3150272c1)

  **Call form `ares_parse_mx_reply`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  **C implementation:** [ares_parse_mx_reply.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Flegacy%2Fares_parse_mx_reply.c&lang=en#line-30)

  Source: [ares.h:1127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=en#line-1127) · [LMX description: network_extra_cares.lmx:219](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnetwork_extra_cares.lmx&lang=en#line-219)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_2d2e1fe3150272c1).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_parse_naptr_reply`](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_865b1ce5110a50f5)

  **Call form `ares_parse_naptr_reply`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  **C implementation:** [ares_parse_naptr_reply.c:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Flegacy%2Fares_parse_naptr_reply.c&lang=en#line-29)

  Source: [ares.h:1136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=en#line-1136) · [LMX description: network_extra_cares.lmx:220](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnetwork_extra_cares.lmx&lang=en#line-220)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_865b1ce5110a50f5).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_parse_ns_reply`](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_d8c54d3ac76afb16)

  **Call form `ares_parse_ns_reply`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  **C implementation:** [ares_parse_ns_reply.c:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Flegacy%2Fares_parse_ns_reply.c&lang=en#line-39)

  Source: [ares.h:1121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=en#line-1121) · [LMX description: network_extra_cares.lmx:221](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnetwork_extra_cares.lmx&lang=en#line-221)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_d8c54d3ac76afb16).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_parse_ptr_reply`](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_b7ade3b482baad48)

  **Call form `ares_parse_ptr_reply`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  **C implementation:** [ares_parse_ptr_reply.c:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Flegacy%2Fares_parse_ptr_reply.c&lang=en#line-186)

  Source: [ares.h:1117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=en#line-1117) · [LMX description: network_extra_cares.lmx:222](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnetwork_extra_cares.lmx&lang=en#line-222)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_b7ade3b482baad48).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_parse_soa_reply`](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_fc4340bd09fcf4f5)

  **Call form `ares_parse_soa_reply`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  **C implementation:** [ares_parse_soa_reply.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Flegacy%2Fares_parse_soa_reply.c&lang=en#line-30)

  Source: [ares.h:1139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=en#line-1139) · [LMX description: network_extra_cares.lmx:223](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnetwork_extra_cares.lmx&lang=en#line-223)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_fc4340bd09fcf4f5).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_parse_srv_reply`](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_944c47b59f462df1)

  **Call form `ares_parse_srv_reply`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  **C implementation:** [ares_parse_srv_reply.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Flegacy%2Fares_parse_srv_reply.c&lang=en#line-30)

  Source: [ares.h:1124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=en#line-1124) · [LMX description: network_extra_cares.lmx:224](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnetwork_extra_cares.lmx&lang=en#line-224)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_944c47b59f462df1).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_parse_txt_reply`](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_905a01a7abffc3f0)

  **Call form `ares_parse_txt_reply`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  **C implementation:** [ares_parse_txt_reply.c:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Flegacy%2Fares_parse_txt_reply.c&lang=en#line-126)

  Source: [ares.h:1130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=en#line-1130) · [LMX description: network_extra_cares.lmx:225](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnetwork_extra_cares.lmx&lang=en#line-225)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_905a01a7abffc3f0).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_parse_txt_reply_ext`](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_5731d24b8dfd6562)

  **Call form `ares_parse_txt_reply_ext`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  **C implementation:** [ares_parse_txt_reply.c:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Flegacy%2Fares_parse_txt_reply.c&lang=en#line-136)

  Source: [ares.h:1133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=en#line-1133) · [LMX description: network_extra_cares.lmx:226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnetwork_extra_cares.lmx&lang=en#line-226)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_5731d24b8dfd6562).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_parse_uri_reply`](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_c9145241c3e6e291)

  **Call form `ares_parse_uri_reply`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  **C implementation:** [ares_parse_uri_reply.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Flegacy%2Fares_parse_uri_reply.c&lang=en#line-30)

  Source: [ares.h:1142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=en#line-1142) · [LMX description: network_extra_cares.lmx:227](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnetwork_extra_cares.lmx&lang=en#line-227)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_c9145241c3e6e291).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

### State and parameter queries

Queries return properties of an existing object, sizes and results of earlier work.

| Arguments | Purpose and use |
| --- | --- |
| `dnsrec`, `dns_rr`, `rr`, `sect`, `idx`, `key`, `opt`, `type` | Dnsrec holds a message, dns_rr/rr an individual record. Sect/idx selects a record, key a field; opt or idx selects a field option. Type selects the record type whose keys are queried. |
| `len`, `val`, `val_len`, `cnt` | Len/val_len receives the binary value’s byte size; val receives the option-data pointer. Cnt receives the key count returned by get_keys. Getter data belongs to the record. |

- [`net\dns\ares_dns_opt_get_datatype`](../../docs/core_catalog/bindings/net.lm2#L5900)

  The options/parameters extensions to some RRs can be somewhat opaque, this is a helper to return the best match for a datatype for interpreting the option record.

  **Result:** Datatype

  **Call shape [`ares_dns_opt_get_datatype`](../../docs/core_catalog/bindings/net.lm2#L5900):**

  ```lm2
  net\dns\cares\ares_dns_opt_get_datatype(input_key input_opt)
  ```

  **C implementation:** [ares_dns_mapping.c:830](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_mapping.c&lang=en#line-830)

  Source: [ares_dns_record.h:508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-508) · [LMX adapter: net.lm2:5890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5890) · [ares_dns_record.h:517](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-517) · [LMX adapter: net.lm2:5890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5890)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_5e31b73e9347383e).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_dns_opt_get_name`](../../docs/core_catalog/bindings/net.lm2#L5914)

  The options/parameters extensions to some RRs can be somewhat opaque, this is a helper to return the name if the option is known.

  **Result:** name, or NULL if not known.

  **Call shape [`ares_dns_opt_get_name`](../../docs/core_catalog/bindings/net.lm2#L5914):**

  ```lm2
  net\dns\cares\ares_dns_opt_get_name(input_key input_opt)
  ```

  **C implementation:** [ares_dns_mapping.c:903](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_mapping.c&lang=en#line-903)

  Source: [ares_dns_record.h:519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-519) · [LMX adapter: net.lm2:5904](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5904) · [ares_dns_record.h:526](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-526) · [LMX adapter: net.lm2:5904](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5904)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_540c65abe4f2515c).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_dns_record_get_flags`](../../docs/core_catalog/bindings/net.lm2#L7217)

  Get the DNS Record Flags

  **Result:** One or more \ares_dns_flags_t

  **Call shape [`ares_dns_record_get_flags`](../../docs/core_catalog/bindings/net.lm2#L7217):**

  ```lm2
  net\dns\cares\ares_dns_record_get_flags(input_dnsrec)
  ```

  **C implementation:** [ares_dns_record.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=en#line-109)

  Source: [ares_dns_record.h:616](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-616) · [LMX adapter: net.lm2:7210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-7210) · [ares_dns_record.h:622](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-622) · [LMX adapter: net.lm2:7210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-7210)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_2d64466ec580d39c).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_dns_record_get_id`](../../docs/core_catalog/bindings/net.lm2#L7224)

  Get the DNS Query ID

  **Result:** DNS query id

  **Call shape [`ares_dns_record_get_id`](../../docs/core_catalog/bindings/net.lm2#L7224):**

  ```lm2
  net\dns\cares\ares_dns_record_get_id(input_dnsrec)
  ```

  **C implementation:** [ares_dns_record.c:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=en#line-92)

  Source: [ares_dns_record.h:599](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-599) · [LMX adapter: net.lm2:7210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-7210) · [ares_dns_record.h:605](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-605) · [LMX adapter: net.lm2:7210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-7210)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_fbe2e96ca80ea351).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_dns_record_get_opcode`](../../docs/core_catalog/bindings/net.lm2#L7173)

  Get the DNS Record OpCode

  **Result:** opcode

  **Call shape [`ares_dns_record_get_opcode`](../../docs/core_catalog/bindings/net.lm2#L7173):**

  ```lm2
  net\dns\cares\ares_dns_record_get_opcode(input_dnsrec)
  ```

  **C implementation:** [ares_dns_record.c:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=en#line-117)

  Source: [ares_dns_record.h:624](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-624) · [LMX adapter: net.lm2:7166](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-7166) · [ares_dns_record.h:630](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-630) · [LMX adapter: net.lm2:7166](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-7166)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_25afe6be428f43fe).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_dns_record_get_rcode`](../../docs/core_catalog/bindings/net.lm2#L7184)

  Get the DNS Record RCode

  **Result:** rcode

  **Call shape [`ares_dns_record_get_rcode`](../../docs/core_catalog/bindings/net.lm2#L7184):**

  ```lm2
  net\dns\cares\ares_dns_record_get_rcode(input_dnsrec)
  ```

  **C implementation:** [ares_dns_record.c:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=en#line-125)

  Source: [ares_dns_record.h:632](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-632) · [LMX adapter: net.lm2:7177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-7177) · [ares_dns_record.h:638](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-638) · [LMX adapter: net.lm2:7177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-7177)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_11b9d00c9dbfb9d6).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_dns_record_rr_get`](../../docs/core_catalog/bindings/net.lm2#L6434)

  Fetch a writable resource record based on the section and index.

  **Result:** NULL on misuse, otherwise a writable pointer to the resource record

  **Call shape [`ares_dns_record_rr_get`](../../docs/core_catalog/bindings/net.lm2#L6434):**

  ```lm2
  net\dns\cares\ares_dns_record_rr_get(input_dnsrec input_sect input_idx)
  ```

  **C implementation:** [ares_dns_record.c:474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=en#line-474)

  Source: [ares_dns_record.h:730](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-730) · [LMX adapter: net.lm2:6423](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6423) · [ares_dns_record.h:737](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-737) · [LMX adapter: net.lm2:6423](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6423)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_7945c9ae1a81faf1).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_dns_record_rr_get_const`](../../docs/core_catalog/bindings/net.lm2#L6743)

  Fetch a non-writeable resource record based on the section and index.

  **Result:** NULL on misuse, otherwise a const pointer to the resource record

  **Call shape [`ares_dns_record_rr_get_const`](../../docs/core_catalog/bindings/net.lm2#L6743):**

  ```lm2
  net\dns\cares\ares_dns_record_rr_get_const(input_dnsrec input_sect input_idx)
  ```

  **C implementation:** [ares_dns_record.c:499](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=en#line-499)

  Source: [ares_dns_record.h:741](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-741) · [LMX adapter: net.lm2:6732](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6732) · [ares_dns_record.h:749](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-749) · [LMX adapter: net.lm2:6732](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6732)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_c2cd2732de18ff7f).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_dns_rr_get_abin`](../../docs/core_catalog/bindings/net.lm2#L6942)

  Retrieve a pointer to the binary array data from the specified index. Can only be used on keys with datatype ARES_DATATYPE_ABINP. If ABINP, the data is guaranteed to have a NULL terminator which is NOT included in the length. If want all array membersconcatenated, may use ares_dns_rr_get_bin() instead.

  **Result:** pointer binary data or NULL on error

  **Call shape [`ares_dns_rr_get_abin`](../../docs/core_catalog/bindings/net.lm2#L6942):**

  ```lm2
  net\dns\cares\ares_dns_rr_get_abin(input_dns_rr input_key input_idx input_len)
  ```

  **C implementation:** [ares_dns_record.c:890](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=en#line-890)

  Source: [ares_dns_record.h:1017](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-1017) · [LMX adapter: net.lm2:6927](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6927) · [ares_dns_record.h:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-1030) · [LMX adapter: net.lm2:6927](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6927)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_8fbd989b9fbc671a).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_dns_rr_get_abin_cnt`](../../docs/core_catalog/bindings/net.lm2#L6836)

  Retrieve the count of the array of stored binary values. Can only be used on keys with datatype ARES_DATATYPE_ABINP.

  **Result:** count of values

  **Call shape [`ares_dns_rr_get_abin_cnt`](../../docs/core_catalog/bindings/net.lm2#L6836):**

  ```lm2
  net\dns\cares\ares_dns_rr_get_abin_cnt(input_dns_rr input_key)
  ```

  **C implementation:** [ares_dns_record.c:873](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=en#line-873)

  Source: [ares_dns_record.h:1007](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-1007) · [LMX adapter: net.lm2:6826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6826) · [ares_dns_record.h:1014](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-1014) · [LMX adapter: net.lm2:6826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6826)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_8a052f9607f2f9ec).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_dns_rr_get_addr`](../../docs/core_catalog/bindings/net.lm2#L6822)

  Retrieve a pointer to the ipv4 address. Can only be used on keys with datatype ARES_DATATYPE_INADDR.

  **Result:** pointer to ipv4 address or NULL on error

  **Call shape [`ares_dns_rr_get_addr`](../../docs/core_catalog/bindings/net.lm2#L6822):**

  ```lm2
  net\dns\cares\ares_dns_rr_get_addr(input_dns_rr input_key)
  ```

  **C implementation:** [ares_dns_record.c:748](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=en#line-748)

  Source: [ares_dns_record.h:933](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-933) · [LMX adapter: net.lm2:6813](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6813) · [ares_dns_record.h:941](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-941) · [LMX adapter: net.lm2:6813](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6813)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_2204be01d024ac10).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_dns_rr_get_addr6`](../../docs/core_catalog/bindings/net.lm2#L6809)

  Retrieve a pointer to the ipv6 address. Can only be used on keys with datatype ARES_DATATYPE_INADDR6.

  **Result:** pointer to ipv6 address or NULL on error

  **Call shape [`ares_dns_rr_get_addr6`](../../docs/core_catalog/bindings/net.lm2#L6809):**

  ```lm2
  net\dns\cares\ares_dns_rr_get_addr6(input_dns_rr input_key)
  ```

  **C implementation:** [ares_dns_record.c:765](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=en#line-765)

  Source: [ares_dns_record.h:943](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-943) · [LMX adapter: net.lm2:6800](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6800) · [ares_dns_record.h:951](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-951) · [LMX adapter: net.lm2:6800](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6800)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_d0a7c50d45265781).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_dns_rr_get_bin`](../../docs/core_catalog/bindings/net.lm2#L6901)

  Retrieve a pointer to the binary data. Can only be used on keys with datatype ARES_DATATYPE_BIN, ARES_DATATYPE_BINP, or ARES_DATATYPE_ABINP. If BINP or ABINP, the data is guaranteed to have a NULL terminator which is NOT included in the length.

  **Result:** pointer binary data or NULL on error

  **Call shape [`ares_dns_rr_get_bin`](../../docs/core_catalog/bindings/net.lm2#L6901):**

  ```lm2
  net\dns\cares\ares_dns_rr_get_bin(input_dns_rr input_key input_len)
  ```

  **C implementation:** [ares_dns_record.c:833](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=en#line-833)

  Source: [ares_dns_record.h:993](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-993) · [LMX adapter: net.lm2:6888](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6888) · [ares_dns_record.h:1004](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-1004) · [LMX adapter: net.lm2:6888](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6888)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_c8514c8a7bc40dc7).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_dns_rr_get_class`](../../docs/core_catalog/bindings/net.lm2#L7236)

  Retrieve the resource record class

  **Result:** class

  **Call shape [`ares_dns_rr_get_class`](../../docs/core_catalog/bindings/net.lm2#L7236):**

  ```lm2
  net\dns\cares\ares_dns_rr_get_class(input_rr)
  ```

  **C implementation:** [ares_dns_record.c:521](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=en#line-521)

  Source: [ares_dns_record.h:779](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-779) · [LMX adapter: net.lm2:7229](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-7229) · [ares_dns_record.h:784](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-784) · [LMX adapter: net.lm2:7229](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-7229)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_1a51fa52f61f403b).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_dns_rr_get_keys`](../../docs/core_catalog/bindings/net.lm2#L5885)

  Retrieve a list of Resource Record keys that can be set or retrieved for the Resource record type.

  **Result:** array of keys associated with Resource Record

  **Call shape [`ares_dns_rr_get_keys`](../../docs/core_catalog/bindings/net.lm2#L5885):**

  ```lm2
  net\dns\cares\ares_dns_rr_get_keys(input_type input_cnt)
  ```

  **C implementation:** [ares_dns_mapping.c:603](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_mapping.c&lang=en#line-603)

  Source: [ares_dns_record.h:530](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-530) · [LMX adapter: net.lm2:5876](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5876) · [ares_dns_record.h:538](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-538) · [LMX adapter: net.lm2:5876](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5876)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_85f538d133a7931c).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_dns_rr_get_name`](../../docs/core_catalog/bindings/net.lm2#L7258)

  Retrieve the resource record Name/Hostname

  **Result:** Name

  **Call shape [`ares_dns_rr_get_name`](../../docs/core_catalog/bindings/net.lm2#L7258):**

  ```lm2
  net\dns\cares\ares_dns_rr_get_name(input_rr)
  ```

  **C implementation:** [ares_dns_record.c:505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=en#line-505)

  Source: [ares_dns_record.h:765](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-765) · [LMX adapter: net.lm2:7251](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-7251) · [ares_dns_record.h:770](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-770) · [LMX adapter: net.lm2:7251](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-7251)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_4868370ad7e232c1).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_dns_rr_get_opt`](../../docs/core_catalog/bindings/net.lm2#L6922)

  Retrieve the option for the RR by index.

  **Result:** option key/id on success, 65535 on misuse.

  **Call shape [`ares_dns_rr_get_opt`](../../docs/core_catalog/bindings/net.lm2#L6922):**

  ```lm2
  net\dns\cares\ares_dns_rr_get_opt(input_dns_rr input_key input_idx input_val input_val_len)
  ```

  **C implementation:** [ares_dns_record.c:1018](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=en#line-1018)

  Source: [ares_dns_record.h:1043](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-1043) · [LMX adapter: net.lm2:6906](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6906) · [ares_dns_record.h:1057](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-1057) · [LMX adapter: net.lm2:6906](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6906)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_f9aed0058419a873).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_dns_rr_get_opt_byid`](../../docs/core_catalog/bindings/net.lm2#L6963)

  Retrieve the option for the RR by the option key/id.

  **Result:** ARES_TRUE on success, ARES_FALSE on misuse.

  **Call shape [`ares_dns_rr_get_opt_byid`](../../docs/core_catalog/bindings/net.lm2#L6963):**

  ```lm2
  net\dns\cares\ares_dns_rr_get_opt_byid(input_dns_rr input_key input_opt input_val input_val_len)
  ```

  **C implementation:** [ares_dns_record.c:1056](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=en#line-1056)

  Source: [ares_dns_record.h:1060](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-1060) · [LMX adapter: net.lm2:6947](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6947) · [ares_dns_record.h:1073](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-1073) · [LMX adapter: net.lm2:6947](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6947)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_68caaf0ae8f9f305).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_dns_rr_get_opt_cnt`](../../docs/core_catalog/bindings/net.lm2#L6844)

  Retrieve the number of options stored for the RR.

  **Result:** count, or 0 if none.

  **Call shape [`ares_dns_rr_get_opt_cnt`](../../docs/core_catalog/bindings/net.lm2#L6844):**

  ```lm2
  net\dns\cares\ares_dns_rr_get_opt_cnt(input_dns_rr input_key)
  ```

  **C implementation:** [ares_dns_record.c:1001](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=en#line-1001)

  Source: [ares_dns_record.h:1034](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-1034) · [LMX adapter: net.lm2:6826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6826) · [ares_dns_record.h:1040](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-1040) · [LMX adapter: net.lm2:6826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6826)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_70f991f790b56231).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_dns_rr_get_str`](../../docs/core_catalog/bindings/net.lm2#L6796)

  Retrieve a pointer to the string. Can only be used on keys with datatype ARES_DATATYPE_STR and ARES_DATATYPE_NAME.

  **Result:** pointer string or NULL on error

  **Call shape [`ares_dns_rr_get_str`](../../docs/core_catalog/bindings/net.lm2#L6796):**

  ```lm2
  net\dns\cares\ares_dns_rr_get_str(input_dns_rr input_key)
  ```

  **C implementation:** [ares_dns_record.c:983](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=en#line-983)

  Source: [ares_dns_record.h:953](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-953) · [LMX adapter: net.lm2:6786](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6786) · [ares_dns_record.h:960](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-960) · [LMX adapter: net.lm2:6786](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6786)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_a4adb4b74aeb9a31).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_dns_rr_get_ttl`](../../docs/core_catalog/bindings/net.lm2#L7269)

  Retrieve the resource record TTL

  **Result:** TTL

  **Call shape [`ares_dns_rr_get_ttl`](../../docs/core_catalog/bindings/net.lm2#L7269):**

  ```lm2
  net\dns\cares\ares_dns_rr_get_ttl(input_rr)
  ```

  <a id="worked-capi_4226932c0c050588"></a>
  **LMX example · `ares_dns_rr_get_ttl`**

  Compare the result of `ares_dns_rr_get_ttl` with a reference value `expected` of the same type.

  ```lm2
  uint: observed := net\dns\cares\ares_dns_rr_get_ttl(rr)
  int: matches := observed = expected
  ```

  The call runs once. On a mismatch both the actual and expected values remain available.

  **C implementation:** [ares_dns_record.c:529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=en#line-529)

  Source: [ares_dns_record.h:786](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-786) · [LMX adapter: net.lm2:7262](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-7262) · [ares_dns_record.h:791](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-791) · [LMX adapter: net.lm2:7262](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-7262)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_4226932c0c050588).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_dns_rr_get_type`](../../docs/core_catalog/bindings/net.lm2#L7247)

  Retrieve the resource record type

  **Result:** type

  **Call shape [`ares_dns_rr_get_type`](../../docs/core_catalog/bindings/net.lm2#L7247):**

  ```lm2
  net\dns\cares\ares_dns_rr_get_type(input_rr)
  ```

  **C implementation:** [ares_dns_record.c:513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=en#line-513)

  Source: [ares_dns_record.h:772](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-772) · [LMX adapter: net.lm2:7240](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-7240) · [ares_dns_record.h:777](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-777) · [LMX adapter: net.lm2:7240](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-7240)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_f70f85b99395bb80).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_dns_rr_get_u16`](../../docs/core_catalog/bindings/net.lm2#L6883)

  Retrieve an 16bit unsigned integer. Can only be used on keys with datatype ARES_DATATYPE_U16.

  **Result:** 16bit unsigned integer

  **Call shape [`ares_dns_rr_get_u16`](../../docs/core_catalog/bindings/net.lm2#L6883):**

  ```lm2
  net\dns\cares\ares_dns_rr_get_u16(input_dns_rr input_key)
  ```

  **C implementation:** [ares_dns_record.c:799](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=en#line-799)

  Source: [ares_dns_record.h:973](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-973) · [LMX adapter: net.lm2:6874](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6874) · [ares_dns_record.h:980](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-980) · [LMX adapter: net.lm2:6874](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6874)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_68cb4a1d8764fbf1).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_dns_rr_get_u32`](../../docs/core_catalog/bindings/net.lm2#L6870)

  Retrieve an 32bit unsigned integer. Can only be used on keys with datatype ARES_DATATYPE_U32.

  **Result:** 32bit unsigned integer

  **Call shape [`ares_dns_rr_get_u32`](../../docs/core_catalog/bindings/net.lm2#L6870):**

  ```lm2
  net\dns\cares\ares_dns_rr_get_u32(input_dns_rr input_key)
  ```

  **C implementation:** [ares_dns_record.c:816](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=en#line-816)

  Source: [ares_dns_record.h:983](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-983) · [LMX adapter: net.lm2:6861](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6861) · [ares_dns_record.h:990](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-990) · [LMX adapter: net.lm2:6861](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6861)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_93ce5fc85bf98ea8).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_dns_rr_get_u8`](../../docs/core_catalog/bindings/net.lm2#L6857)

  Retrieve an 8bit unsigned integer. Can only be used on keys with datatype ARES_DATATYPE_U8.

  **Result:** 8bit unsigned integer

  **Call shape [`ares_dns_rr_get_u8`](../../docs/core_catalog/bindings/net.lm2#L6857):**

  ```lm2
  net\dns\cares\ares_dns_rr_get_u8(input_dns_rr input_key)
  ```

  **C implementation:** [ares_dns_record.c:782](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=en#line-782)

  Source: [ares_dns_record.h:963](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-963) · [LMX adapter: net.lm2:6848](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6848) · [ares_dns_record.h:970](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-970) · [LMX adapter: net.lm2:6848](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6848)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_4fdc58ba6fd48bd9).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

### State preparation and reset

Creation and initialization prepare working state; reset returns it to the starting point of the selected protocol.

`dnsrec`, `id`, `flags`, `opcode`, `rcode` — Dnsrec receives a new DNS message. Id, flags, opcode, and rcode sets its header: identifier, flags, operation, and response code.

- [`net\dns\ares_dns_record_create`](../../docs/core_catalog/bindings/net.lm2#L7013)

  Create a new DNS record object

  **Result:** ARES_SUCCESS on success

  **Call shape [`ares_dns_record_create`](../../docs/core_catalog/bindings/net.lm2#L7013):**

  ```lm2
  net\dns\cares\ares_dns_record_create(input_dnsrec input_id input_flags input_opcode input_rcode)
  ```

  <a id="worked-capi_d7c7020a8feffb51"></a>
  **LMX example · `ares_dns_record_create`**

  Call `ares_dns_record_create` once and compare the status with the one expected for this case.

  ```lm2
  net\dns\cares\ares_status_t: observed := net\dns\cares\ares_dns_record_create(dnsrec id flags opcode rcode)
  int: matched := observed = expectedStatus
  ```

  Let `expectedStatus` hold the expected code of the same type. A match gives 1, including when testing an expected failure.

  **C implementation:** [ares_dns_record.c:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=en#line-52)

  Source: [ares_dns_record.h:575](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-575) · [LMX adapter: net.lm2:6996](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6996) · [ares_dns_record.h:587](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-587) · [LMX adapter: net.lm2:6996](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6996)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_d7c7020a8feffb51).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

### Completion and release

Completion operations close an exchange or release resources owned by an object.

`dnsrec` is the DNS record that destroy releases along with its owned data.

- [`net\dns\ares_dns_record_destroy`](../../docs/core_catalog/bindings/net.lm2#L7139)

  Destroy a DNS record object

  **Call shape [`ares_dns_record_destroy`](../../docs/core_catalog/bindings/net.lm2#L7139):**

  ```lm2
  net\dns\cares\ares_dns_record_destroy(input_dnsrec)
  ```

  <a id="worked-capi_3a08efdb6d63d01c"></a>
  **LMX example · `ares_dns_record_destroy`**

  Finish using the resource once, even when control reaches this code repeatedly.

  ```lm2
  if: releasePending
      net\dns\cares\ares_dns_record_destroy(dnsrec)
      releasePending := 0
  ```

  The owner sets `releasePending` after acquiring the resource. A second pass with the flag cleared skips `ares_dns_record_destroy`.

  **C implementation:** [ares_dns_record.c:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=en#line-223)

  Source: [ares_dns_record.h:593](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-593) · [LMX adapter: net.lm2:7134](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-7134) · [ares_dns_record.h:597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-597) · [LMX adapter: net.lm2:7134](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-7134)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_3a08efdb6d63d01c).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

### Settings and callbacks

Settings control subsequent work; a callback connects an event to an application handler.

| Arguments | Purpose and use |
| --- | --- |
| `dnsrec`, `id`, `dns_rr`, `key`, `opt` | Set_id changes the dnsrec message ID. Other setters select key in dns_rr; set_opt also selects option ID opt. |
| `addr`, `val`, `len`, `val_len` | Addr/val is the new field value: an address, string, number, or binary data. Len/val_len specifies the binary-data length in bytes. |

- [`net\dns\ares_dns_record_set_id`](../../docs/core_catalog/bindings/net.lm2#L6500)

  Overwrite the DNS query id

  **Result:** ARES_TRUE on success, ARES_FALSE on usage error

  **Call shape [`ares_dns_record_set_id`](../../docs/core_catalog/bindings/net.lm2#L6500):**

  ```lm2
  net\dns\cares\ares_dns_record_set_id(input_dnsrec input_id)
  ```

  <a id="worked-capi_94a9d522015c7d62"></a>
  **LMX example · `ares_dns_record_set_id`**

  Collect the inputs of `ares_dns_record_set_id` in one method description.

  ```lm2
  ReadAresDnsRecordSetId:
      @net\dns\cares\ares_dns_record_t: dnsrec
      ushort: id
      return: net\dns\cares\ares_bool_t
      run:
          return: net\dns\cares\ares_dns_record_set_id(dnsrec id)
  ```

  Calling `run` yields a `ares_bool_t` value that another method of the same input type can receive.

  **C implementation:** [ares_dns_record.c:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=en#line-100)

  Source: [ares_dns_record.h:607](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-607) · [LMX adapter: net.lm2:6491](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6491) · [ares_dns_record.h:613](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-613) · [LMX adapter: net.lm2:6491](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6491)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_94a9d522015c7d62).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_dns_rr_set_addr`](../../docs/core_catalog/bindings/net.lm2#L6581)

  Set ipv4 address data type for specified resource record and key. Can only be used on keys with datatype ARES_DATATYPE_INADDR

  **Result:** ARES_SUCCESS on success

  **Call shape [`ares_dns_rr_set_addr`](../../docs/core_catalog/bindings/net.lm2#L6581):**

  ```lm2
  net\dns\cares\ares_dns_rr_set_addr(input_dns_rr input_key input_addr)
  ```

  **C implementation:** [ares_dns_record.c:1105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=en#line-1105)

  Source: [ares_dns_record.h:793](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-793) · [LMX adapter: net.lm2:6569](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6569) · [ares_dns_record.h:801](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-801) · [LMX adapter: net.lm2:6569](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6569)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_ea14c86843b97f38).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_dns_rr_set_addr6`](../../docs/core_catalog/bindings/net.lm2#L6564)

  Set ipv6 address data type for specified resource record and key. Can only be used on keys with datatype ARES_DATATYPE_INADDR6

  **Result:** ARES_SUCCESS on success

  **Call shape [`ares_dns_rr_set_addr6`](../../docs/core_catalog/bindings/net.lm2#L6564):**

  ```lm2
  net\dns\cares\ares_dns_rr_set_addr6(input_dns_rr input_key input_addr)
  ```

  **C implementation:** [ares_dns_record.c:1123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=en#line-1123)

  Source: [ares_dns_record.h:805](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-805) · [LMX adapter: net.lm2:6552](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6552) · [ares_dns_record.h:814](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-814) · [LMX adapter: net.lm2:6552](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6552)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_e8a43ab044c688a9).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_dns_rr_set_bin`](../../docs/core_catalog/bindings/net.lm2#L6547)

  Set binary (BIN or BINP) data for specified resource record and key. Can only be used on keys with datatype ARES_DATATYPE_BIN or ARES_DATATYPE_BINP.

  **Result:** ARES_SUCCESS on success

  **Call shape [`ares_dns_rr_set_bin`](../../docs/core_catalog/bindings/net.lm2#L6547):**

  ```lm2
  net\dns\cares\ares_dns_rr_set_bin(input_dns_rr input_key input_val input_len)
  ```

  **C implementation:** [ares_dns_record.c:1242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=en#line-1242)

  Source: [ares_dns_record.h:865](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-865) · [LMX adapter: net.lm2:6522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6522) · [ares_dns_record.h:874](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-874) · [LMX adapter: net.lm2:6522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6522)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_6ff1a0624ffafe35).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_dns_rr_set_opt`](../../docs/core_catalog/bindings/net.lm2#L6684)

  Set the option for the RR

  **Result:** ARES_SUCCESS on success

  **Call shape [`ares_dns_rr_set_opt`](../../docs/core_catalog/bindings/net.lm2#L6684):**

  ```lm2
  net\dns\cares\ares_dns_rr_set_opt(input_dns_rr input_key input_opt input_val input_val_len)
  ```

  **C implementation:** [ares_dns_record.c:1424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=en#line-1424)

  Source: [ares_dns_record.h:907](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-907) · [LMX adapter: net.lm2:6669](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6669) · [ares_dns_record.h:916](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-916) · [LMX adapter: net.lm2:6669](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6669)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_2f32d2f215d6b02f).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_dns_rr_set_str`](../../docs/core_catalog/bindings/net.lm2#L6517)

  Set string data for specified resource record and key. Can only be used on keys with datatype ARES_DATATYPE_STR or ARES_DATATYPE_NAME.

  **Result:** ARES_SUCCESS on success

  **Call shape [`ares_dns_rr_set_str`](../../docs/core_catalog/bindings/net.lm2#L6517):**

  ```lm2
  net\dns\cares\ares_dns_rr_set_str(input_dns_rr input_key input_val)
  ```

  **C implementation:** [ares_dns_record.c:1314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=en#line-1314)

  Source: [ares_dns_record.h:817](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-817) · [LMX adapter: net.lm2:6505](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6505) · [ares_dns_record.h:825](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-825) · [LMX adapter: net.lm2:6505](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6505)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_8c8b5e2d0478c77e).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_dns_rr_set_u16`](../../docs/core_catalog/bindings/net.lm2#L6664)

  Set 16bit unsigned integer for specified resource record and key. Can only be used on keys with datatype ARES_DATATYPE_U16

  **Result:** ARES_SUCCESS on success

  **Call shape [`ares_dns_rr_set_u16`](../../docs/core_catalog/bindings/net.lm2#L6664):**

  ```lm2
  net\dns\cares\ares_dns_rr_set_u16(input_dns_rr input_key input_val)
  ```

  **C implementation:** [ares_dns_record.c:1160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=en#line-1160)

  Source: [ares_dns_record.h:841](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-841) · [LMX adapter: net.lm2:6652](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6652) · [ares_dns_record.h:849](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-849) · [LMX adapter: net.lm2:6652](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6652)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_f1f3015036ab5d79).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_dns_rr_set_u32`](../../docs/core_catalog/bindings/net.lm2#L6632)

  Set 32bit unsigned integer for specified resource record and key. Can only be used on keys with datatype ARES_DATATYPE_U32

  **Result:** ARES_SUCCESS on success

  **Call shape [`ares_dns_rr_set_u32`](../../docs/core_catalog/bindings/net.lm2#L6632):**

  ```lm2
  net\dns\cares\ares_dns_rr_set_u32(input_dns_rr input_key input_val)
  ```

  **C implementation:** [ares_dns_record.c:1178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=en#line-1178)

  Source: [ares_dns_record.h:853](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-853) · [LMX adapter: net.lm2:6620](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6620) · [ares_dns_record.h:861](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-861) · [LMX adapter: net.lm2:6620](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6620)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_1d710394ee00f7a6).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_dns_rr_set_u8`](../../docs/core_catalog/bindings/net.lm2#L6615)

  Set 8bit unsigned integer for specified resource record and key. Can only be used on keys with datatype ARES_DATATYPE_U8

  **Result:** ARES_SUCCESS on success

  **Call shape [`ares_dns_rr_set_u8`](../../docs/core_catalog/bindings/net.lm2#L6615):**

  ```lm2
  net\dns\cares\ares_dns_rr_set_u8(input_dns_rr input_key input_val)
  ```

  **C implementation:** [ares_dns_record.c:1142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=en#line-1142)

  Source: [ares_dns_record.h:829](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-829) · [LMX adapter: net.lm2:6603](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6603) · [ares_dns_record.h:837](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-837) · [LMX adapter: net.lm2:6603](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6603)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_394d3770ab292d20).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

<a id="purpose-addresses"></a>
## Addresses and names

Conversions distinguish textual names, numeric addresses and structured representations.

| Arguments | Purpose and use |
| --- | --- |
| `encoded`, `abuf`, `alen`, `s`, `enclen` | Encoded points to a name/string inside DNS packet abuf of alen bytes. Expand returns an allocated string through s; enclen receives the byte length of the encoded input. |
| `af`, `src`, `dst`, `size` | Ntop reads binary src and writes text into dst with size-byte capacity. Pton reads text src and writes binary dst; af selects IPv4/IPv6. |
| `host`, `ai` | The hostent or addrinfo object to release with its matching function. |

- [`net\dns\ares_expand_name`](../../docs/core_catalog/bindings/net.lm2#L5950)

  **Call shape [`ares_expand_name`](../../docs/core_catalog/bindings/net.lm2#L5950):**

  ```lm2
  net\dns\cares\ares_expand_name(input_encoded input_abuf input_alen input_s input_enclen)
  ```

  **C implementation:** [ares_expand_name.c:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Flegacy%2Fares_expand_name.c&lang=en#line-84)

  Source: [ares.h:973](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=en#line-973) · [LMX adapter: net.lm2:5936](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5936)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_cdc4f4f22f9795a8).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_expand_string`](../../docs/core_catalog/bindings/net.lm2#L5969)

  **Call shape [`ares_expand_string`](../../docs/core_catalog/bindings/net.lm2#L5969):**

  ```lm2
  net\dns\cares\ares_expand_string(input_encoded input_abuf input_alen input_s input_enclen)
  ```

  **C implementation:** [ares_expand_string.c:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Flegacy%2Fares_expand_string.c&lang=en#line-93)

  Source: [ares.h:977](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=en#line-977) · [LMX adapter: net.lm2:5955](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5955)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_c486dcf8191f6586).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_free_hostent`](../../docs/core_catalog/bindings/net.lm2#L7319)

  **Call shape [`ares_free_hostent`](../../docs/core_catalog/bindings/net.lm2#L7319):**

  ```lm2
  net\dns\cares\ares_free_hostent(input_host)
  ```

  **C implementation:** [ares_free_hostent.c:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_free_hostent.c&lang=en#line-33)

  Source: [ares.h:1147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=en#line-1147) · [LMX adapter: net.lm2:7315](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-7315)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_68fdf2dc52c98222).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_freeaddrinfo`](../../docs/core_catalog/bindings/net.lm2#L7300)

  **Call shape [`ares_freeaddrinfo`](../../docs/core_catalog/bindings/net.lm2#L7300):**

  ```lm2
  net\dns\cares\ares_freeaddrinfo(input_ai)
  ```

  **C implementation:** [ares_freeaddrinfo.c:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_freeaddrinfo.c&lang=en#line-57)

  Source: [ares.h:556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=en#line-556) · [LMX adapter: net.lm2:7296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-7296)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_5f018e78b7c0d450).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_inet_ntop`](../../docs/core_catalog/bindings/net.lm2#L6041)

  char * inet_ntop(af, src, dst, size) convert a network format address to presentation format.

  **Result:** pointer to presentation format address (`dst'), or NULL (see errno).
  author:
  Paul Vixie, 1996.

  **Call shape [`ares_inet_ntop`](../../docs/core_catalog/bindings/net.lm2#L6041):**

  ```lm2
  net\dns\cares\ares_inet_ntop(input_af input_src input_dst input_size)
  ```

  <a id="worked-capi_2a1d5121729b5dcd"></a>
  **LMX example · `ares_inet_ntop`**

  Save the address returned by `ares_inet_ntop` and check it before accessing the data.

  ```lm2
  const: @char: address := net\dns\cares\ares_inet_ntop(af src dst size)
  int: hasAddress := address != 0
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  **C implementation:** [inet_ntop.c:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Finet_ntop.c&lang=en#line-64)

  Source: [inet_ntop.c:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Finet_ntop.c&lang=en#line-56) · [ares.h:1199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=en#line-1199) · [LMX adapter: net.lm2:6028](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6028)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_2a1d5121729b5dcd).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_inet_pton`](../../docs/core_catalog/bindings/net.lm2#L6023)

  int inet_pton(af, src, dst) convert an address (not a network) from presentation to network format, like POSIX inet_pton(). A "/bits" prefix length denotes a prefix, not an address (RFC 4291 Section 2.3 vs. the address text forms of Section 2.2), and is rejected; dst is always fully written on success (4 bytes for AF_INET, 16 bytes for AF_INET6). For a network with a prefix length, use ares_inet_net_pton().

  **Result:** 1 on success, 0 if src is not a valid address for af (as POSIX
  inet_pton() does for any unparsable input), or -1 with errno set to
  EAFNOSUPPORT if af is not supported.

  **Call shape [`ares_inet_pton`](../../docs/core_catalog/bindings/net.lm2#L6023):**

  ```lm2
  net\dns\cares\ares_inet_pton(input_af input_src input_dst)
  ```

  **C implementation:** [inet_net_pton.c:443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Finet_net_pton.c&lang=en#line-443)

  Source: [inet_net_pton.c:429](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Finet_net_pton.c&lang=en#line-429) · [ares.h:1202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=en#line-1202) · [LMX adapter: net.lm2:6009](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6009)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_fff5ee4c01044ed1).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

<a id="example-capi_fff5ee4c01044ed1"></a>
### LMX example · `ares_inet_pton`

Take the platform’s `AF_INET` value for IPv4. Supply C string `127.0.0.1` and four writable bytes.

```lm2
ParseLoopback:
    int: family
    const: @char: address
    @: bytes
    return: int
    run:
        return: net\dns\cares\ares_inet_pton(family address bytes)
```

A return value of 1 leaves bytes `[127, 0, 0, 1]` in network order.

[`ares_inet_pton`](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_fff5ee4c01044ed1) · [Reference inputs](../../docs/core_catalog/bindings/network_extra_cares.help.lm2#L63) · [Call check](../../docs/core_catalog/bindings/network_extra_cares.help.lm2#L102)

**Practical examples**

- [Serialize and parse a DNS question offline](../../docs/core_catalog/bindings/help/network_extra_cares.md#scenario-more_systems_cares_dns_packet)

<a id="purpose-resolver"></a>
## Resolver, events and options

A resolver retains servers, options and active queries; service its sockets and timers until work completes.

### Operations on working state

The following methods operate on the selected family’s state and data.

| Arguments | Purpose and use |
| --- | --- |
| `channel`, `dest`, `src` | Channel is the resolver to service. Dup reads src and returns a new channel through dest. |
| `read_fds`, `write_fds`, `read_fd`, `write_fd`, `events`, `nevents`, `flags` | Fds fills sets to wait on; process reads ready sets/descriptors. Process_fds takes nevents entries in events; flags controls their processing. |
| `timeout_ms`, `maxtv`, `tv` | Queue_wait_empty waits at most timeout_ms milliseconds. Timeout compares the resolver’s next deadline with maxtv and writes the selected wait into tv when needed. |
| `options`, `optmask`, `code` | Save_options writes settings into options and their mask into optmask. Code selects the strerror message. |

- [`net\dns\ares_cancel`](../../docs/core_catalog/bindings/net.lm2#L7119)

  ares_cancel() cancels all ongoing requests/resolves that might be going on on the given channel. It does NOT kill the channel, use ares_destroy() for that.

  **Call shape [`ares_cancel`](../../docs/core_catalog/bindings/net.lm2#L7119):**

  ```lm2
  net\dns\cares\ares_cancel(input_channel)
  ```

  **C implementation:** [ares_cancel.c:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_cancel.c&lang=en#line-34)

  Source: [ares_cancel.c:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_cancel.c&lang=en#line-29) · [ares.h:513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=en#line-513) · [LMX adapter: net.lm2:7113](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-7113)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_83856ee6421bfdc5).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_dup`](../../docs/core_catalog/bindings/net.lm2#L6976)

  ares_dup() duplicates a channel handle with all its options and returns a new channel handle

  **Call shape [`ares_dup`](../../docs/core_catalog/bindings/net.lm2#L6976):**

  ```lm2
  net\dns\cares\ares_dup(input_dest input_src)
  ```

  **C implementation:** [ares_init.c:473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_init.c&lang=en#line-473)

  Source: [ares_init.c:471](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_init.c&lang=en#line-471) · [ares.h:507](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=en#line-507) · [LMX adapter: net.lm2:6968](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6968)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_15b5ce8c9d6d8513).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_fds`](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_a0a0c8239d43796e)

  **Call form `ares_fds`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  **C implementation:** [ares_fds.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Flegacy%2Fares_fds.c&lang=en#line-30)

  Source: [ares.h:906](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=en#line-906) · [LMX description: network_extra_cares.lmx:188](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnetwork_extra_cares.lmx&lang=en#line-188)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_a0a0c8239d43796e).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_process`](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_86dbe5150ff40109)

  Something interesting happened on the wire, or there was a timeout. See what's up and respond accordingly.

  **Call form `ares_process`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  **C implementation:** [ares_process.c:409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_process.c&lang=en#line-409)

  Source: [ares_process.c:406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_process.c&lang=en#line-406) · [ares.h:918](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=en#line-918) · [LMX description: network_extra_cares.lmx:229](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnetwork_extra_cares.lmx&lang=en#line-229)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_86dbe5150ff40109).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_process_fd`](../../docs/core_catalog/bindings/net.lm2#L6110)

  **Call shape [`ares_process_fd`](../../docs/core_catalog/bindings/net.lm2#L6110):**

  ```lm2
  net\dns\cares\ares_process_fd(input_channel input_read_fd input_write_fd)
  ```

  **C implementation:** [ares_process.c:342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_process.c&lang=en#line-342)

  Source: [ares.h:961](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=en#line-961) · [LMX adapter: net.lm2:6102](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6102)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_3a37d80311d6830f).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_process_fds`](../../docs/core_catalog/bindings/net.lm2#L6323)

  Process events on multiple file descriptors based on the event mask associated with each file descriptor. Recommended over calling ares_process_fd() multiple times since it would trigger additional logic such as timeout processing on each call.

  **Result:** ARES_ENOMEM on out of memory, ARES_EFORMERR on misuse,
  otherwise ARES_SUCCESS

  **Call shape [`ares_process_fds`](../../docs/core_catalog/bindings/net.lm2#L6323):**

  ```lm2
  net\dns\cares\ares_process_fds(input_channel input_events input_nevents input_flags)
  ```

  **C implementation:** [ares_process.c:326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_process.c&lang=en#line-326)

  Source: [ares.h:943](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=en#line-943) · [LMX adapter: net.lm2:6306](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6306) · [ares.h:957](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=en#line-957) · [LMX adapter: net.lm2:6306](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6306)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_b34497ee63110d14).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_process_pending_write`](../../docs/core_catalog/bindings/net.lm2#L7129)

  **Call shape [`ares_process_pending_write`](../../docs/core_catalog/bindings/net.lm2#L7129):**

  ```lm2
  net\dns\cares\ares_process_pending_write(input_channel)
  ```

  **C implementation:** [ares_process.c:483](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_process.c&lang=en#line-483)

  Source: [ares.h:546](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=en#line-546) · [LMX adapter: net.lm2:7113](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-7113)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_43e22a64386cf964).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_queue_active_queries`](../../docs/core_catalog/bindings/net.lm2#L7161)

  Retrieve the total number of active queries pending answers from servers. Some c-ares requests may spawn multiple queries, such as ares_getaddrinfo() when using AF_UNSPEC, which will be reflected in this number.

  **Result:** Number of active queries to servers

  **Call shape [`ares_queue_active_queries`](../../docs/core_catalog/bindings/net.lm2#L7161):**

  ```lm2
  net\dns\cares\ares_queue_active_queries(input_channel)
  ```

  **C implementation:** [ares_send.c:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_send.c&lang=en#line-356)

  Source: [ares.h:1224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=en#line-1224) · [LMX adapter: net.lm2:7153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-7153) · [ares.h:1231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=en#line-1231) · [LMX adapter: net.lm2:7153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-7153)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_699c3c3096d1aba2).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_queue_wait_empty`](../../docs/core_catalog/bindings/net.lm2#L6260)

  Block until notified that there are no longer any queries in queue, or the specified timeout has expired.

  **Result:** ARES_ENOTIMP if not built with threading support, ARES_ETIMEOUT
  if requested timeout expires, ARES_SUCCESS when queue is empty.

  **Call shape [`ares_queue_wait_empty`](../../docs/core_catalog/bindings/net.lm2#L6260):**

  ```lm2
  net\dns\cares\ares_queue_wait_empty(input_channel input_timeout_ms)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Must not be holding a channel lock already, public function only

  </details>

  **C implementation:** [ares_threads.c:551](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Futil%2Fares_threads.c&lang=en#line-551)

  Source: [ares_threads.c:550](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Futil%2Fares_threads.c&lang=en#line-550) · [ares.h:1211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=en#line-1211) · [LMX adapter: net.lm2:6250](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6250)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_71af72266a23225e).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_save_options`](../../docs/core_catalog/bindings/net.lm2#L6699)

  **Call shape [`ares_save_options`](../../docs/core_catalog/bindings/net.lm2#L6699):**

  ```lm2
  net\dns\cares\ares_save_options(input_channel input_options input_optmask)
  ```

  **C implementation:** [ares_options.c:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_options.c&lang=en#line-249)

  Source: [ares.h:502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=en#line-502) · [LMX adapter: net.lm2:6689](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6689)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_7ebe9fafc20a6270).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_strerror`](../../docs/core_catalog/bindings/net.lm2#L5842)

  **Call shape [`ares_strerror`](../../docs/core_catalog/bindings/net.lm2#L5842):**

  ```lm2
  net\dns\cares\ares_strerror(input_code)
  ```

  **C implementation:** [ares_strerror.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_strerror.c&lang=en#line-30)

  Source: [ares.h:1151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=en#line-1151) · [LMX adapter: net.lm2:5837](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5837)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_62a605ecb60b1bde).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_threadsafety`](../../docs/core_catalog/bindings/net.lm2#L7049)

  Whether or not the c-ares library was built with threadsafety

  **Result:** ARES_TRUE if built with threadsafety, ARES_FALSE if not

  **Call shape [`ares_threadsafety`](../../docs/core_catalog/bindings/net.lm2#L7049):**

  ```lm2
  net\dns\cares\ares_threadsafety()
  ```

  <a id="worked-capi_a168d376a044b0de"></a>
  **LMX example · `ares_threadsafety`**

  Collect the inputs of `ares_threadsafety` in one method description.

  ```lm2
  ReadAresThreadsafety:
      return: net\dns\cares\ares_bool_t
      run:
          return: net\dns\cares\ares_threadsafety()
  ```

  Calling `run` yields a `ares_bool_t` value that another method of the same input type can receive.

  **C implementation — source variants:** [ares_threads.c:415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Futil%2Fares_threads.c&lang=en#line-415) · [ares_threads.c:497](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Futil%2Fares_threads.c&lang=en#line-497)

  Source: [ares.h:1204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=en#line-1204) · [LMX adapter: net.lm2:7042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-7042) · [ares.h:1208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=en#line-1208) · [LMX adapter: net.lm2:7042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-7042)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_a168d376a044b0de).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_timeout`](../../docs/core_catalog/bindings/net.lm2#L6713)

  **Call shape [`ares_timeout`](../../docs/core_catalog/bindings/net.lm2#L6713):**

  ```lm2
  net\dns\cares\ares_timeout(input_channel input_maxtv input_tv)
  ```

  **C implementation:** [ares_timeout.c:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_timeout.c&lang=en#line-146)

  Source: [ares.h:914](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=en#line-914) · [LMX adapter: net.lm2:6704](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6704)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_aba9e7c6d99a1a4c).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

### Completion and release

Completion operations close an exchange or release resources owned by an object.

`channel`, `options`, `dataptr`, `str` — Destroy releases channel; destroy_options releases saved options. Free_data/free_string releases a c-ares result of the corresponding kind through dataptr/str. Library_cleanup takes no arguments.

- [`net\dns\ares_destroy`](../../docs/core_catalog/bindings/net.lm2#L7124)

  **Call shape [`ares_destroy`](../../docs/core_catalog/bindings/net.lm2#L7124):**

  ```lm2
  net\dns\cares\ares_destroy(input_channel)
  ```

  <a id="worked-capi_792ff55d21c6ae27"></a>
  **LMX example · `ares_destroy`**

  Finish using the resource once, even when control reaches this code repeatedly.

  ```lm2
  if: releasePending
      net\dns\cares\ares_destroy(channel)
      releasePending := 0
  ```

  The owner sets `releasePending` after acquiring the resource. A second pass with the flag cleared skips `ares_destroy`.

  **C implementation:** [ares_destroy.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_destroy.c&lang=en#line-32)

  Source: [ares.h:511](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=en#line-511) · [LMX adapter: net.lm2:7113](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-7113)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_792ff55d21c6ae27).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_destroy_options`](../../docs/core_catalog/bindings/net.lm2#L7310)

  **Call shape [`ares_destroy_options`](../../docs/core_catalog/bindings/net.lm2#L7310):**

  ```lm2
  net\dns\cares\ares_destroy_options(input_options)
  ```

  **C implementation:** [ares_options.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_options.c&lang=en#line-37)

  Source: [ares.h:505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=en#line-505) · [LMX adapter: net.lm2:7305](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-7305)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_091731932eef1916).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_free_data`](../../docs/core_catalog/bindings/net.lm2#L7082)

  * ares_free_data() - c-ares external API function. * * This function must be used by the application to free data memory that * has been internally allocated by some c-ares function and for which a * pointer has already been returned to the calling application. The list * of c-ares functions returning pointers that must be free'ed using this * function is: * * ares_get_servers() * ares_parse_srv_reply() * ares_parse_txt_reply()

  **Call shape [`ares_free_data`](../../docs/core_catalog/bindings/net.lm2#L7082):**

  ```lm2
  net\dns\cares\ares_free_data(input_dataptr)
  ```

  **C implementation:** [ares_data.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_data.c&lang=en#line-46)

  Source: [ares_data.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_data.c&lang=en#line-32) · [ares.h:1149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=en#line-1149) · [LMX adapter: net.lm2:7074](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-7074)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_b1064b31d55f5f3a).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_free_string`](../../docs/core_catalog/bindings/net.lm2#L7090)

  **Call shape [`ares_free_string`](../../docs/core_catalog/bindings/net.lm2#L7090):**

  ```lm2
  net\dns\cares\ares_free_string(input_str)
  ```

  **C implementation:** [ares_free_string.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_free_string.c&lang=en#line-30)

  Source: [ares.h:1145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=en#line-1145) · [LMX adapter: net.lm2:7086](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-7086)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_c49114d93684ea26).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_library_cleanup`](../../docs/core_catalog/bindings/net.lm2#L7069)

  **Call shape [`ares_library_cleanup`](../../docs/core_catalog/bindings/net.lm2#L7069):**

  ```lm2
  net\dns\cares\ares_library_cleanup()
  ```

  **C implementation:** [ares_library_init.c:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_library_init.c&lang=en#line-158)

  Source: [ares.h:491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=en#line-491) · [LMX adapter: net.lm2:7065](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-7065)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_d80d92fb038d9e2e).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

### State and parameter queries

Queries return properties of an existing object, sizes and results of earlier work.

| Arguments | Purpose and use |
| --- | --- |
| `channel`, `servers` | Channel is the resolver whose DNS servers are queried. Servers receives an allocated address list; get_servers_csv returns a string directly. |
| `socks`, `numsocks`, `version` | Getsock fills socks with capacity numsocks entries and returns a readiness-interest mask. Version receives the numeric version; the function returns its text. |

- [`net\dns\ares_get_servers`](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_3a76d772a579a006)

  **Call form `ares_get_servers`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  **C implementation:** [ares_update_servers.c:1153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_update_servers.c&lang=en#line-1153)

  Source: [ares.h:1191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=en#line-1191) · [LMX description: network_extra_cares.lmx:193](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnetwork_extra_cares.lmx&lang=en#line-193)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_3a76d772a579a006).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_get_servers_csv`](../../docs/core_catalog/bindings/net.lm2#L7149)

  **Call shape [`ares_get_servers_csv`](../../docs/core_catalog/bindings/net.lm2#L7149):**

  ```lm2
  net\dns\cares\ares_get_servers_csv(input_channel)
  ```

  **C implementation:** [ares_update_servers.c:1358](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_update_servers.c&lang=en#line-1358)

  Source: [ares.h:1189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=en#line-1189) · [LMX adapter: net.lm2:7144](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-7144)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_d9e2d1f368565667).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_get_servers_ports`](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_de6cfc047109d74b)

  **Call form `ares_get_servers_ports`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  **C implementation:** [ares_update_servers.c:1208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_update_servers.c&lang=en#line-1208)

  Source: [ares.h:1196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=en#line-1196) · [LMX description: network_extra_cares.lmx:195](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnetwork_extra_cares.lmx&lang=en#line-195)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_de6cfc047109d74b).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_getsock`](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_288ca4cd988aecea)

  **Call form `ares_getsock`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  **C implementation:** [ares_getsock.c:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Flegacy%2Fares_getsock.c&lang=en#line-29)

  Source: [ares.h:911](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=en#line-911) · [LMX description: network_extra_cares.lmx:201](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnetwork_extra_cares.lmx&lang=en#line-201)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_288ca4cd988aecea).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_version`](../../docs/core_catalog/bindings/net.lm2#L7291)

  **Call shape [`ares_version`](../../docs/core_catalog/bindings/net.lm2#L7291):**

  ```lm2
  net\dns\cares\ares_version(input_version)
  ```

  <a id="worked-capi_c3ac82fe01cec1dd"></a>
  **LMX example · `ares_version`**

  Save the address returned by `ares_version` and check it before accessing the data.

  ```lm2
  const: @char: address := net\dns\cares\ares_version(version)
  int: hasAddress := address != 0
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  **C implementation:** [ares_version.c:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_version.c&lang=en#line-29)

  Source: [ares.h:493](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=en#line-493) · [LMX adapter: net.lm2:7286](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-7286)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_c3ac82fe01cec1dd).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

### State preparation and reset

Creation and initialization prepare working state; reset returns it to the starting point of the selected protocol.

| Arguments | Purpose and use |
| --- | --- |
| `channelptr`, `options`, `optmask`, `channel`, `flags` | Init returns a new resolver through channelptr; options supplies settings selected by optmask. Reinit refreshes channel. Flags selects global library initialization. |
| `connectivity_manager`, `jvm`, `amalloc`, `afree`, `arealloc` | Connectivity_manager and jvm connect Android system name resolution. Amalloc/afree/arealloc replaces memory-management functions. |

- [`net\dns\ares_init`](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_59e2ba490163eff2)

  From the Bionic sources

  **Call form `ares_init`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  **C implementation:** [ares_init.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_init.c&lang=en#line-67)

  Source: [ares_init.c:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_init.c&lang=en#line-51) · [ares.h:495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=en#line-495) · [LMX description: network_extra_cares.lmx:205](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnetwork_extra_cares.lmx&lang=en#line-205)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_59e2ba490163eff2).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_init_options`](../../docs/core_catalog/bindings/net.lm2#L6991)

  **Call shape [`ares_init_options`](../../docs/core_catalog/bindings/net.lm2#L6991):**

  ```lm2
  net\dns\cares\ares_init_options(input_channelptr input_options input_optmask)
  ```

  **C implementation:** [ares_init.c:256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_init.c&lang=en#line-256)

  Source: [ares.h:498](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=en#line-498) · [LMX adapter: net.lm2:6981](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6981)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_991c18a082ed5e40).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_library_android_initialized`](../../docs/core_catalog/bindings/net.lm2#L7057)

  **Call shape [`ares_library_android_initialized`](../../docs/core_catalog/bindings/net.lm2#L7057):**

  ```lm2
  net\dns\cares\ares_library_android_initialized()
  ```

  **C implementation:** [ares_android.c:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_android.c&lang=en#line-234)

  Source: [ares.h:483](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=en#line-483) · [LMX adapter: net.lm2:7052](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-7052)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_e8addecd50cc7713).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_library_init`](../../docs/core_catalog/bindings/net.lm2#L5851)

  **Call shape [`ares_library_init`](../../docs/core_catalog/bindings/net.lm2#L5851):**

  ```lm2
  net\dns\cares\ares_library_init(input_flags)
  ```

  <a id="worked-capi_3a55036aae11e3df"></a>
  **LMX example · `ares_library_init`**

  Compare the result of `ares_library_init` with a reference value `expected` of the same type.

  ```lm2
  int: observed := net\dns\cares\ares_library_init(flags)
  int: matches := observed = expected
  ```

  The call runs once. On a mismatch both the actual and expected values remain available.

  **C implementation:** [ares_library_init.c:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_library_init.c&lang=en#line-128)

  Source: [ares.h:473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=en#line-473) · [LMX adapter: net.lm2:5846](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5846)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_3a55036aae11e3df).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

  <a id="scenario-more_systems_cares_dns_packet"></a>
  **Serialize and parse a DNS question offline**

  Create a DNS question of type A for sensor.local with ID 0x1234. Type A asks for an IPv4 address; serializing does not send the packet.

  ```lm3
  include: "../bindings/net.lm2"
  include: "../bindings/standard.lm2"
  include: "../bindings/extensions/network_extra_cares.lm2"

  MoreSystemsCaresDnsPacket:
      return: int
      run:
          Standard\assert(net\dns\cares\ares_library_init(CaresNative\ARES_LIB_INIT_ALL()) = CaresNative\ARES_SUCCESS())
          @net\dns\cares\ares_dns_record_t: query := 0
          @net\dns\cares\ares_dns_record_t: parsed := 0
          Standard\assert(net\dns\cares\ares_dns_record_create(@query 0x1234 CaresNative\ARES_FLAG_RD() CaresNative\ARES_OPCODE_QUERY() CaresNative\ARES_RCODE_NOERROR()) = CaresNative\ARES_SUCCESS())
          Standard\assert(net\dns\cares\ares_dns_record_query_add(query "sensor.local" CaresNative\ARES_REC_TYPE_A() CaresNative\ARES_CLASS_IN()) = CaresNative\ARES_SUCCESS())
          @uchar: wire := 0
          size_t: size := 0
          Standard\assert(net\dns\cares\ares_dns_write(query @wire @size) = CaresNative\ARES_SUCCESS() && size > 12)
          Standard\assert(net\dns\cares\ares_dns_parse(wire size 0 @parsed) = CaresNative\ARES_SUCCESS())
          Standard\assert(net\dns\cares\ares_dns_record_get_id(parsed) = 0x1234 && net\dns\cares\ares_dns_record_query_cnt(parsed) = 1)
          @char: name := 0
          net\dns\cares\ares_dns_rec_type_t: type
          net\dns\cares\ares_dns_class_t: category
          Standard\assert(net\dns\cares\ares_dns_record_query_get(parsed 0 @name @type @category) = CaresNative\ARES_SUCCESS())
          Standard\assert(Standard\strcmp(name "sensor.local") = 0 && type = CaresNative\ARES_REC_TYPE_A() && category = CaresNative\ARES_CLASS_IN())
          net\dns\cares\ares_dns_record_destroy(parsed)
          net\dns\cares\ares_free_string(wire)
          net\dns\cares\ares_dns_record_destroy(query)
          net\dns\cares\ares_library_cleanup()
          Standard\puts("DNS: sensor.local A IN, ID = 0x1234")
          return: 0
  ```

  Parsing preserves the ID, name, type and IN class. Release both message objects and the allocated wire buffer separately.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_cares_dns_packet.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_cares_dns_packet.lm3&lang=en&ref=main#line-1)

- [`net\dns\ares_library_init_android`](../../docs/core_catalog/bindings/net.lm2#L5871)

  **Call shape [`ares_library_init_android`](../../docs/core_catalog/bindings/net.lm2#L5871):**

  ```lm2
  net\dns\cares\ares_library_init_android(input_connectivity_manager)
  ```

  **C implementation:** [ares_android.c:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_android.c&lang=en#line-107)

  Source: [ares.h:482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=en#line-482) · [LMX adapter: net.lm2:5866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5866)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_6baf33201308c6cb).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_library_init_jvm`](../../docs/core_catalog/bindings/net.lm2#L7099)

  **Call shape [`ares_library_init_jvm`](../../docs/core_catalog/bindings/net.lm2#L7099):**

  ```lm2
  net\dns\cares\ares_library_init_jvm(input_jvm)
  ```

  **C implementation:** [ares_android.c:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_android.c&lang=en#line-102)

  Source: [ares.h:481](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=en#line-481) · [LMX adapter: net.lm2:7095](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-7095)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_698a5eec775b2fb5).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_library_init_mem`](../../docs/core_catalog/bindings/net.lm2#L6004)

  **Call shape [`ares_library_init_mem`](../../docs/core_catalog/bindings/net.lm2#L6004):**

  ```lm2
  net\dns\cares\ares_library_init_mem(input_flags input_amalloc input_afree input_arealloc)
  ```

  **C implementation:** [ares_library_init.c:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_library_init.c&lang=en#line-142)

  Source: [ares.h:475](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=en#line-475) · [LMX adapter: net.lm2:5993](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5993)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_fc92568cc42f1100).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_library_initialized`](../../docs/core_catalog/bindings/net.lm2#L7062)

  **Call shape [`ares_library_initialized`](../../docs/core_catalog/bindings/net.lm2#L7062):**

  ```lm2
  net\dns\cares\ares_library_initialized()
  ```

  **C implementation:** [ares_library_init.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_library_init.c&lang=en#line-179)

  Source: [ares.h:489](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=en#line-489) · [LMX adapter: net.lm2:7052](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-7052)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_cd8b686efdaccac9).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_reinit`](../../docs/core_catalog/bindings/net.lm2#L7109)

  **Call shape [`ares_reinit`](../../docs/core_catalog/bindings/net.lm2#L7109):**

  ```lm2
  net\dns\cares\ares_reinit(input_channel)
  ```

  **C implementation:** [ares_init.c:425](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_init.c&lang=en#line-425)

  Source: [ares.h:509](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=en#line-509) · [LMX adapter: net.lm2:7104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-7104)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_741974da32c24070).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

### Settings and callbacks

Settings control subsequent work; a callback connects an event to an application handler.

| Arguments | Purpose and use |
| --- | --- |
| `channel`, `local_dev_name`, `local_ip`, `local_ip6` | Channel is the resolver to configure. Local_dev_name selects a network interface; local_ip/local_ip6 supplies the local IPv4/IPv6 address for its sockets. |
| `servers`, `sortstr` | Servers supplies DNS servers as an address list or CSV string. Sortstr specifies result-address ordering by network. |
| `callback`, `user_data`, `funcs` | Callback with user_data handles socket creation/configuration, server-state changes, or pending writes, as selected by the setter. Funcs supplies socket functions with the same user_data. |

- [`net\dns\ares_set_local_dev`](../../docs/core_catalog/bindings/net.lm2#L6122)

  local_dev_name should be null terminated.

  **Call shape [`ares_set_local_dev`](../../docs/core_catalog/bindings/net.lm2#L6122):**

  ```lm2
  net\dns\cares\ares_set_local_dev(input_channel input_local_dev_name)
  ```

  **C implementation:** [ares_init.c:596](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_init.c&lang=en#line-596)

  Source: [ares_init.c:595](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_init.c&lang=en#line-595) · [ares.h:526](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=en#line-526) · [LMX adapter: net.lm2:6115](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6115)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_14f8ddbc0fe0c1be).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_set_local_ip4`](../../docs/core_catalog/bindings/net.lm2#L6375)

  These next 3 configure local binding for the out-going socket connection. Use these to specify source IP and/or network device on multi-homed systems.

  **Call shape [`ares_set_local_ip4`](../../docs/core_catalog/bindings/net.lm2#L6375):**

  ```lm2
  net\dns\cares\ares_set_local_ip4(input_channel input_local_ip)
  ```

  **C implementation:** [ares_init.c:574](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_init.c&lang=en#line-574)

  Source: [ares.h:515](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=en#line-515) · [LMX adapter: net.lm2:6367](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6367) · [ares.h:519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=en#line-519) · [LMX adapter: net.lm2:6367](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6367)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_c5996966a624fd1e).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_set_local_ip6`](../../docs/core_catalog/bindings/net.lm2#L6225)

  local_ip6 should be 16 bytes in length

  **Call shape [`ares_set_local_ip6`](../../docs/core_catalog/bindings/net.lm2#L6225):**

  ```lm2
  net\dns\cares\ares_set_local_ip6(input_channel input_local_ip6)
  ```

  **C implementation:** [ares_init.c:585](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_init.c&lang=en#line-585)

  Source: [ares_init.c:584](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_init.c&lang=en#line-584) · [ares.h:522](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=en#line-522) · [LMX adapter: net.lm2:6218](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6218)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_5a81d39361521666).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_set_pending_write_cb`](../../docs/core_catalog/bindings/net.lm2#L6055)

  **Call shape [`ares_set_pending_write_cb`](../../docs/core_catalog/bindings/net.lm2#L6055):**

  ```lm2
  net\dns\cares\ares_set_pending_write_cb(input_channel input_callback input_user_data)
  ```

  **C implementation:** [ares_socket.c:445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_socket.c&lang=en#line-445)

  Source: [ares.h:542](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=en#line-542) · [LMX adapter: net.lm2:6046](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6046)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_95ed920f8fd47384).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_set_server_state_callback`](../../docs/core_catalog/bindings/net.lm2#L6069)

  **Call shape [`ares_set_server_state_callback`](../../docs/core_catalog/bindings/net.lm2#L6069):**

  ```lm2
  net\dns\cares\ares_set_server_state_callback(input_channel input_callback input_user_data)
  ```

  **C implementation:** [ares_update_servers.c:1398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_update_servers.c&lang=en#line-1398)

  Source: [ares.h:538](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=en#line-538) · [LMX adapter: net.lm2:6060](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6060)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_b75362b8fd7ff0dd).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_set_servers`](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_b1ad1ac624ed6bd5)

  **Call form `ares_set_servers`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  **C implementation:** [ares_update_servers.c:1265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_update_servers.c&lang=en#line-1265)

  Source: [ares.h:1176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=en#line-1176) · [LMX description: network_extra_cares.lmx:249](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnetwork_extra_cares.lmx&lang=en#line-249)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_b1ad1ac624ed6bd5).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_set_servers_csv`](../../docs/core_catalog/bindings/net.lm2#L6134)

  Incoming string format: host[:port][,host[:port]]...

  **Call shape [`ares_set_servers_csv`](../../docs/core_catalog/bindings/net.lm2#L6134):**

  ```lm2
  net\dns\cares\ares_set_servers_csv(input_channel input_servers)
  ```

  <a id="worked-capi_715108815d0e7412"></a>
  **LMX example · `ares_set_servers_csv`**

  Compare the result of `ares_set_servers_csv` with a reference value `expected` of the same type.

  ```lm2
  int: observed := net\dns\cares\ares_set_servers_csv(channel servers)
  int: matches := observed = expected
  ```

  The call runs once. On a mismatch both the actual and expected values remain available.

  <details>
  <summary>Details from the library documentation</summary>

  We'll go ahead and honor ports anyhow

  </details>

  **C implementation:** [ares_update_servers.c:1348](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_update_servers.c&lang=en#line-1348)

  Source: [ares_update_servers.c:1347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_update_servers.c&lang=en#line-1347) · [ares.h:1184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=en#line-1184) · [LMX adapter: net.lm2:6126](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6126)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_715108815d0e7412).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_set_servers_ports`](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_9e7d233b6a4276af)

  **Call form `ares_set_servers_ports`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  **C implementation:** [ares_update_servers.c:1289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_update_servers.c&lang=en#line-1289)

  Source: [ares.h:1181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=en#line-1181) · [LMX description: network_extra_cares.lmx:251](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnetwork_extra_cares.lmx&lang=en#line-251)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_9e7d233b6a4276af).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_set_servers_ports_csv`](../../docs/core_catalog/bindings/net.lm2#L6140)

  **Call shape [`ares_set_servers_ports_csv`](../../docs/core_catalog/bindings/net.lm2#L6140):**

  ```lm2
  net\dns\cares\ares_set_servers_ports_csv(input_channel input_servers)
  ```

  **C implementation:** [ares_update_servers.c:1353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_update_servers.c&lang=en#line-1353)

  Source: [ares.h:1187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=en#line-1187) · [LMX adapter: net.lm2:6126](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6126)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_25b6328d8178cc30).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_set_socket_callback`](../../docs/core_catalog/bindings/net.lm2#L6097)

  **Call shape [`ares_set_socket_callback`](../../docs/core_catalog/bindings/net.lm2#L6097):**

  ```lm2
  net\dns\cares\ares_set_socket_callback(input_channel input_callback input_user_data)
  ```

  **C implementation:** [ares_socket.c:424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_socket.c&lang=en#line-424)

  Source: [ares.h:530](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=en#line-530) · [LMX adapter: net.lm2:6088](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6088)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_8fdfc5ebc0e98255).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_set_socket_configure_callback`](../../docs/core_catalog/bindings/net.lm2#L6083)

  **Call shape [`ares_set_socket_configure_callback`](../../docs/core_catalog/bindings/net.lm2#L6083):**

  ```lm2
  net\dns\cares\ares_set_socket_configure_callback(input_channel input_callback input_user_data)
  ```

  **C implementation:** [ares_socket.c:434](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_socket.c&lang=en#line-434)

  Source: [ares.h:534](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=en#line-534) · [LMX adapter: net.lm2:6074](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6074)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_e8f5e9ed10e6718d).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_set_socket_functions`](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_6d43c933f0fe6dc6)

  **Call form `ares_set_socket_functions`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  **C implementation:** [ares_set_socket_functions.c:579](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_set_socket_functions.c&lang=en#line-579)

  Source: [ares.h:579](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=en#line-579) · [LMX description: network_extra_cares.lmx:255](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnetwork_extra_cares.lmx&lang=en#line-255)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_6d43c933f0fe6dc6).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_set_socket_functions_ex`](../../docs/core_catalog/bindings/net.lm2#L6342)

  Override the native socket functions for the OS with the provided set. An optional user data thunk may be specified which will be passed to each registered callback. Replaces ares_set_socket_functions().

  **Result:** ARES_SUCCESS on success, or another error code such as ARES_EFORMERR
  on misuse.

  **Call shape [`ares_set_socket_functions_ex`](../../docs/core_catalog/bindings/net.lm2#L6342):**

  ```lm2
  net\dns\cares\ares_set_socket_functions_ex(input_channel input_funcs input_user_data)
  ```

  **C implementation:** [ares_set_socket_functions.c:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_set_socket_functions.c&lang=en#line-89)

  Source: [ares.h:805](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=en#line-805) · [LMX adapter: net.lm2:6328](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6328) · [ares.h:819](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=en#line-819) · [LMX adapter: net.lm2:6328](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6328)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_8ed3763acd42b9f5).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_set_sortlist`](../../docs/core_catalog/bindings/net.lm2#L6151)

  **Call shape [`ares_set_sortlist`](../../docs/core_catalog/bindings/net.lm2#L6151):**

  ```lm2
  net\dns\cares\ares_set_sortlist(input_channel input_sortstr)
  ```

  **C implementation:** [ares_init.c:609](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_init.c&lang=en#line-609)

  Source: [ares.h:548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=en#line-548) · [LMX adapter: net.lm2:6144](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6144)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_2d16246768afc03b).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

[All operator groups](../operators.en.md)
