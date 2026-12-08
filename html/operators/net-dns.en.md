# DNS name resolution

DNS name resolution — the c-ares library.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `net\dns`.

DNS resolves names to addresses and returns other domain records. Create a resolver with its settings, submit a query and service sockets and timers until its callback. Parse the response by record type, then release the returned data.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| c-ares | [Help](../../docs/core_catalog/bindings/network_extra_cares.help.lm2) | [Adapters](../../docs/core_catalog/bindings/net.lm2#L5365) | Perform asynchronous DNS queries and related address conversions; this example only parses local text. |

## Contents

- [DNS queries](#purpose-queries)
- [DNS replies and records](#purpose-answers)
- [Addresses and names](#purpose-addresses)
- [Resolver, events and options](#purpose-resolver)

<a id="purpose-queries"></a>
## DNS queries

A query selects a name, class and record type; its callback receives the outcome.

### State preparation and reset

Creation and initialization prepare working state; reset returns it to the starting point of the selected protocol.

| Arguments | Purpose and use |
| --- | --- |
| `name`, `dnsclass`, `type`, `id`, `rd` | Name, dnsclass, and type define the DNS question; id is the query ID, and rd requests recursive resolution. |
| `buf`, `buflen`, `max_udp_size` | Buf receives the allocated DNS packet and buflen its byte length. Max_udp_size advertises the allowed UDP payload size through EDNS; zero omits this option. |

- [`net\dns\ares_create_query`](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_d3385e7b78e22336)

  **Call form `ares_create_query`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  **C implementation:** [ares_create_query.c:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Flegacy%2Fares_create_query.c&lang=en#line-66)

  Source: [ares.h:965](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L965)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_d3385e7b78e22336).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

### Operations on working state

The following methods operate on the selected family’s state and data.

| Arguments | Purpose and use |
| --- | --- |
| `channel`, `dnsrec`, `name`, `qtype`, `qclass`, `dnsclass`, `type`, `id`, `rd` | Channel services the query. Name/type/class defines the question; query_add appends it to dnsrec. Mkquery also takes id and recursion flag rd. |
| `buf`, `buflen`, `qbuf`, `qlen` | Mkquery returns an allocated packet and byte length through buf/buflen. Send reads qlen bytes of a prepared packet at qbuf. |
| `callback`, `arg`, `qid` | Callback receives the response and supplied arg when the query completes. Qid receives the assigned query ID. |

- [`net\dns\ares_dns_record_query_add`](../../docs/core_catalog/bindings/net.lm2#L6508)

  Add a query to the DNS Record. Typically a record will have only 1 query. Most DNS servers will reject queries with more than 1 question.

  **Result:** ARES_SUCCESS on success

  **Call shape [`ares_dns_record_query_add`](../../docs/core_catalog/bindings/net.lm2#L6508):**

  ```lm2
  net\dns\cares\ares_dns_record_query_add(input_dnsrec input_name input_qtype input_qclass)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ares_dns_record.c:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=en#line-252)

  Source: [ares_dns_record.h:640](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L640) · [ares_dns_record.h:649](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L649)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_8f93739099bd771c).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_dns_record_query_cnt`](../../docs/core_catalog/bindings/net.lm2#L7259)

  Get the count of queries in the DNS Record

  **Result:** count of queries

  **Call shape [`ares_dns_record_query_cnt`](../../docs/core_catalog/bindings/net.lm2#L7259):**

  ```lm2
  net\dns\cares\ares_dns_record_query_cnt(input_dnsrec)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ares_dns_record.c:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=en#line-244)

  Source: [ares_dns_record.h:680](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L680) · [ares_dns_record.h:685](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L685)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_4218afbeac84ae3a).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_mkquery`](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_34f55336748dadb8)

  **Call form `ares_mkquery`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  **C implementation:** [ares_create_query.c:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Flegacy%2Fares_create_query.c&lang=en#line-74)

  Source: [ares.h:969](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L969)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_34f55336748dadb8).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_query`](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_53cf74c128c6a1db)

  **Call form `ares_query`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  **C implementation:** [ares_query.c:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_query.c&lang=en#line-138)

  Source: [ares.h:844](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L844)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_53cf74c128c6a1db).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_query_dnsrec`](../../docs/core_catalog/bindings/net.lm2#L6235)

  Perform a DNS query with a callback containing the parsed DNS record.

  **Result:** One of the c-ares status codes.

  **Call shape [`ares_query_dnsrec`](../../docs/core_catalog/bindings/net.lm2#L6235):**

  ```lm2
  net\dns\cares\ares_query_dnsrec(input_channel input_name input_dnsclass input_type input_callback input_arg input_qid)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ares_query.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_query.c&lang=en#line-115)

  Source: [ares.h:848](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L848) · [ares.h:860](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L860)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_11409c9d5a38c999).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_search`](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_1e5f90fa5f6dcce2)

  Search for a DNS name with given class and type. Wrapper around ares_search_int() where the DNS record to search is first constructed.

  **Call form `ares_search`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  **C implementation:** [ares_search.c:431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_search.c&lang=en#line-431)

  Source: [ares_search.c:428](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/src/lib/ares_search.c#L428) · [ares.h:867](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L867)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_1e5f90fa5f6dcce2).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_search_dnsrec`](../../docs/core_catalog/bindings/net.lm2#L6357)

  Search for a complete DNS message.

  **Result:** One of the c-ares status codes.  In all cases, except
  ARES_EFORMERR due to misuse, this error code will also be sent
  to the provided callback.

  **Call shape [`ares_search_dnsrec`](../../docs/core_catalog/bindings/net.lm2#L6357):**

  ```lm2
  net\dns\cares\ares_search_dnsrec(input_channel input_dnsrec input_callback input_arg)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ares_search.c:478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_search.c&lang=en#line-478)

  Source: [ares_search.c:477](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/src/lib/ares_search.c#L477) · [ares.h:871](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L871)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_02347021975fa015).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_send`](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_46361b7488313b91)

  **Call form `ares_send`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  **C implementation:** [ares_send.c:318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_send.c&lang=en#line-318)

  Source: [ares.h:824](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L824)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_46361b7488313b91).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_send_dnsrec`](../../docs/core_catalog/bindings/net.lm2#L6337)

  Send a DNS query as an ares_dns_record_t with a callback containing the parsed DNS record.

  **Result:** One of the c-ares status codes.

  **Call shape [`ares_send_dnsrec`](../../docs/core_catalog/bindings/net.lm2#L6337):**

  ```lm2
  net\dns\cares\ares_send_dnsrec(input_channel input_dnsrec input_callback input_arg input_qid)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ares_send.c:293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_send.c&lang=en#line-293)

  Source: [ares.h:828](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L828) · [ares.h:839](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L839)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_fe47db7a87993a61).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

### State and parameter queries

Queries return properties of an existing object, sizes and results of earlier work.

| Arguments | Purpose and use |
| --- | --- |
| `dnsrec`, `idx`, `name`, `qtype`, `qclass` | Idx selects a question in dnsrec. Query_get returns its name, type, and class through output pointers; set_name reads a new name. |
| `channel`, `node`, `service`, `addr`, `addrlen`, `family`, `sa`, `salen`, `flags` | Channel performs lookup by node/name, service, or address addr/sa. Family selects the address family; addrlen/salen gives the address size in bytes. Flags controls getnameinfo. |
| `hints`, `callback`, `arg`, `host` | Hints constrains getaddrinfo results. Callback receives the asynchronous result with arg; gethostbyname_file returns host directly through a pointer. |

- [`net\dns\ares_dns_record_query_get`](../../docs/core_catalog/bindings/net.lm2#L6835)

  Get the data about the query at the provided index.

  **Result:** ARES_SUCCESS on success

  **Call shape [`ares_dns_record_query_get`](../../docs/core_catalog/bindings/net.lm2#L6835):**

  ```lm2
  net\dns\cares\ares_dns_record_query_get(input_dnsrec input_idx input_name input_qtype input_qclass)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ares_dns_record.c:323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=en#line-323)

  Source: [ares_dns_record.h:687](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L687) · [ares_dns_record.h:698](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L698)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_feb5df27859f4cd1).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_dns_record_query_set_name`](../../docs/core_catalog/bindings/net.lm2#L6541)

  Replace the question name with a new name. This may be used when performing a search with aliases.

  **Result:** ARES_SUCCESS on success

  **Call shape [`ares_dns_record_query_set_name`](../../docs/core_catalog/bindings/net.lm2#L6541):**

  ```lm2
  net\dns\cares\ares_dns_record_query_set_name(input_dnsrec input_idx input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ares_dns_record.c:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=en#line-283)

  Source: [ares_dns_record.h:654](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L654) · [ares_dns_record.h:665](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L665)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_7b3036322d12205c).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_getaddrinfo`](../../docs/core_catalog/bindings/net.lm2#L6254)

  **Call shape [`ares_getaddrinfo`](../../docs/core_catalog/bindings/net.lm2#L6254):**

  ```lm2
  net\dns\cares\ares_getaddrinfo(input_channel input_node input_service input_hints input_callback input_arg)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ares_getaddrinfo.c:756](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_getaddrinfo.c&lang=en#line-756)

  Source: [ares.h:551](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L551)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_15f3c8db47e42d04).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_gethostbyaddr`](../../docs/core_catalog/bindings/net.lm2#L6301)

  **Call shape [`ares_gethostbyaddr`](../../docs/core_catalog/bindings/net.lm2#L6301):**

  ```lm2
  net\dns\cares\ares_gethostbyaddr(input_channel input_addr input_addrlen input_family input_callback input_arg)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ares_gethostbyaddr.c:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_gethostbyaddr.c&lang=en#line-108)

  Source: [ares.h:895](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L895)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_89577fdb87e71175).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_gethostbyname`](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_8b4dcaf574db13d7)

  **Call form `ares_gethostbyname`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  **C implementation:** [ares_gethostbyname.c:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_gethostbyname.c&lang=en#line-99)

  Source: [ares.h:887](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L887)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_8b4dcaf574db13d7).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_gethostbyname_file`](../../docs/core_catalog/bindings/net.lm2#L6270)

  **Call shape [`ares_gethostbyname_file`](../../docs/core_catalog/bindings/net.lm2#L6270):**

  ```lm2
  net\dns\cares\ares_gethostbyname_file(input_channel input_name input_family input_host)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ares_gethostbyname.c:329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_gethostbyname.c&lang=en#line-329)

  Source: [ares.h:891](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L891)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_029ba1da4ebb3bdf).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_getnameinfo`](../../docs/core_catalog/bindings/net.lm2#L6417)

  **Call shape [`ares_getnameinfo`](../../docs/core_catalog/bindings/net.lm2#L6417):**

  ```lm2
  net\dns\cares\ares_getnameinfo(input_channel input_sa input_salen input_flags input_callback input_arg)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ares_getnameinfo.c:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_getnameinfo.c&lang=en#line-188)

  Source: [ares.h:899](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L899)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_e9c711fad2fb8f29).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

### Settings and callbacks

Settings control subsequent work; a callback connects an event to an application handler.

`dnsrec` is the DNS record; `idx` selects a question in its array, and `qtype` sets that question’s new type.

- [`net\dns\ares_dns_record_query_set_type`](../../docs/core_catalog/bindings/net.lm2#L6525)

  Replace the question type with a different type. This may be used when needing to query more than one address class (e.g. A and AAAA)

  **Result:** ARES_SUCCESS on success

  **Call shape [`ares_dns_record_query_set_type`](../../docs/core_catalog/bindings/net.lm2#L6525):**

  ```lm2
  net\dns\cares\ares_dns_record_query_set_type(input_dnsrec input_idx input_qtype)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ares_dns_record.c:306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=en#line-306)

  Source: [ares_dns_record.h:669](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L669) · [ares_dns_record.h:677](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L677)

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

- [`net\dns\ares_dns_addr_to_ptr`](../../docs/core_catalog/bindings/net.lm2#L7334)

  Convert an ip address into the PTR format for in-addr.arpa or in6.arpa

  **Result:** String representing PTR, use ares_free_string() to free

  **Call shape [`ares_dns_addr_to_ptr`](../../docs/core_catalog/bindings/net.lm2#L7334):**

  ```lm2
  net\dns\cares\ares_dns_addr_to_ptr(input_addr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ares_dns_record.c:1496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=en#line-1496)

  Source: [ares_dns_record.h:500](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L500) · [ares_dns_record.h:505](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L505)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_95809b6660a7f8f9).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_dns_class_fromstr`](../../docs/core_catalog/bindings/net.lm2#L6444)

  Convert DNS class name as string to ares_dns_class_t

  **Result:** ARES_TRUE on success

  **Call shape [`ares_dns_class_fromstr`](../../docs/core_catalog/bindings/net.lm2#L6444):**

  ```lm2
  net\dns\cares\ares_dns_class_fromstr(input_qclass input_str)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ares_dns_mapping.c:678](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_mapping.c&lang=en#line-678)

  Source: [ares_dns_record.h:461](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L461) · [ares_dns_record.h:467](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L467)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_61f2a9a5a248f604).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_dns_class_tostr`](../../docs/core_catalog/bindings/net.lm2#L5445)

  String representation of DNS Class

  **Result:** string

  **Call shape [`ares_dns_class_tostr`](../../docs/core_catalog/bindings/net.lm2#L5445):**

  ```lm2
  net\dns\cares\ares_dns_class_tostr(input_qclass)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ares_dns_mapping.c:251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_mapping.c&lang=en#line-251)

  Source: [ares_dns_record.h:433](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L433) · [ares_dns_record.h:438](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L438)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_879a54335204b2d6).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_dns_opcode_tostr`](../../docs/core_catalog/bindings/net.lm2#L5477)

  String representation of DNS OpCode

  **Result:** string

  **Call shape [`ares_dns_opcode_tostr`](../../docs/core_catalog/bindings/net.lm2#L5477):**

  ```lm2
  net\dns\cares\ares_dns_opcode_tostr(input_opcode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ares_dns_mapping.c:268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_mapping.c&lang=en#line-268)

  Source: [ares_dns_record.h:440](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L440) · [ares_dns_record.h:445](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L445)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_98de33338fcca3e0).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_dns_parse`](../../docs/core_catalog/bindings/net.lm2#L6051)

  Parse a complete DNS message.

  **Result:** ARES_SUCCESS on success

  **Call shape [`ares_dns_parse`](../../docs/core_catalog/bindings/net.lm2#L6051):**

  ```lm2
  net\dns\cares\ares_dns_parse(input_buf input_buf_len input_flags input_dnsrec)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ares_dns_parse.c:1338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_parse.c&lang=en#line-1338)

  Source: [ares_dns_record.h:1079](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L1079) · [ares_dns_record.h:1088](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L1088)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_9b15b418c478e2b5).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_dns_pton`](../../docs/core_catalog/bindings/net.lm2#L5996)

  Convert any valid ip address (ipv4 or ipv6) into struct ares_addr and return the starting pointer of the network byte order address and the length of the address (4 or 16).

  **Result:** Pointer to start of binary address or NULL on error.

  **Call shape [`ares_dns_pton`](../../docs/core_catalog/bindings/net.lm2#L5996):**

  ```lm2
  net\dns\cares\ares_dns_pton(input_ipaddr input_addr input_out_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ares_hosts_file.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_hosts_file.c&lang=en#line-103)

  Source: [ares_dns_record.h:487](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L487) · [ares_dns_record.h:497](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L497)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_96d1bd314071e312).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_dns_rcode_tostr`](../../docs/core_catalog/bindings/net.lm2#L5509)

  Convert DNS response code as string to from ares_dns_rcode_t

  **Result:** ARES_TRUE on success

  **Call shape [`ares_dns_rcode_tostr`](../../docs/core_catalog/bindings/net.lm2#L5509):**

  ```lm2
  net\dns\cares\ares_dns_rcode_tostr(input_rcode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ares_dns_mapping.c:917](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_mapping.c&lang=en#line-917)

  Source: [ares_dns_record.h:480](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L480) · [ares_dns_record.h:485](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L485)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_1ad890c4da890955).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_dns_rec_type_fromstr`](../../docs/core_catalog/bindings/net.lm2#L6458)

  Convert DNS record type as string to ares_dns_rec_type_t

  **Result:** ARES_TRUE on success

  **Call shape [`ares_dns_rec_type_fromstr`](../../docs/core_catalog/bindings/net.lm2#L6458):**

  ```lm2
  net\dns\cares\ares_dns_rec_type_fromstr(input_qtype input_str)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ares_dns_mapping.c:707](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_mapping.c&lang=en#line-707)

  Source: [ares_dns_record.h:470](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L470) · [ares_dns_record.h:476](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L476)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_b3d075c874774e31).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_dns_rec_type_tostr`](../../docs/core_catalog/bindings/net.lm2#L5531)

  String representation of DNS Record Type

  **Result:** string

  **Call shape [`ares_dns_rec_type_tostr`](../../docs/core_catalog/bindings/net.lm2#L5531):**

  ```lm2
  net\dns\cares\ares_dns_rec_type_tostr(input_type)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ares_dns_mapping.c:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_mapping.c&lang=en#line-204)

  Source: [ares_dns_record.h:426](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L426) · [ares_dns_record.h:431](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L431)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_49cb5484744d2db5).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_dns_record_duplicate`](../../docs/core_catalog/bindings/net.lm2#L7248)

  Duplicate a complete DNS message. This does not copy internal members (such as the ttl decrement capability).

  **Result:** duplicated DNS record object, or NULL on out of memory.

  **Call shape [`ares_dns_record_duplicate`](../../docs/core_catalog/bindings/net.lm2#L7248):**

  ```lm2
  net\dns\cares\ares_dns_record_duplicate(input_dnsrec)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ares_dns_record.c:1695](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=en#line-1695)

  Source: [ares_dns_record.h:1104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L1104) · [ares_dns_record.h:1111](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L1111)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_e2c34a778b222905).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_dns_record_rr_add`](../../docs/core_catalog/bindings/net.lm2#L7091)

  Add a Resource Record to the DNS Record.

  **Result:** ARES_SUCCESS on success

  **Call shape [`ares_dns_record_rr_add`](../../docs/core_catalog/bindings/net.lm2#L7091):**

  ```lm2
  net\dns\cares\ares_dns_record_rr_add(input_rr_out input_dnsrec input_sect input_name input_type input_rclass input_ttl)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ares_dns_record.c:396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=en#line-396)

  Source: [ares_dns_record.h:712](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L712) · [ares_dns_record.h:725](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L725)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_78cd562107992c9e).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_dns_record_rr_cnt`](../../docs/core_catalog/bindings/net.lm2#L6781)

  Get the count of Resource Records in the provided section

  **Result:** count of resource records.

  **Call shape [`ares_dns_record_rr_cnt`](../../docs/core_catalog/bindings/net.lm2#L6781):**

  ```lm2
  net\dns\cares\ares_dns_record_rr_cnt(input_dnsrec input_sect)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ares_dns_record.c:349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=en#line-349)

  Source: [ares_dns_record.h:702](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L702) · [ares_dns_record.h:708](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L708)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_93fa1976bf4969f0).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_dns_record_rr_del`](../../docs/core_catalog/bindings/net.lm2#L6474)

  Remove the resource record based on the section and index

  **Result:** ARES_SUCCESS on success, otherwise an error code.

  **Call shape [`ares_dns_record_rr_del`](../../docs/core_catalog/bindings/net.lm2#L6474):**

  ```lm2
  net\dns\cares\ares_dns_record_rr_del(input_dnsrec input_sect input_idx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ares_dns_record.c:450](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=en#line-450)

  Source: [ares_dns_record.h:753](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L753) · [ares_dns_record.h:760](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L760)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_358a6f7ab279bd96).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_dns_rr_add_abin`](../../docs/core_catalog/bindings/net.lm2#L6591)

  Add binary array value (ABINP) data for specified resource record and key. Can only be used on keys with datatype ARES_DATATYPE_ABINP. The value will Be added as the last element in the array.

  **Result:** ARES_SUCCESS on success

  **Call shape [`ares_dns_rr_add_abin`](../../docs/core_catalog/bindings/net.lm2#L6591):**

  ```lm2
  net\dns\cares\ares_dns_rr_add_abin(input_dns_rr input_key input_val input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ares_dns_record.c:925](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=en#line-925)

  Source: [ares_dns_record.h:879](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L879) · [ares_dns_record.h:889](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L889)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_6da5cbfe3dd8e37a).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_dns_rr_del_abin`](../../docs/core_catalog/bindings/net.lm2#L6653)

  Delete binary array value (ABINP) data for specified resource record and key by specified index. Can only be used on keys with datatype ARES_DATATYPE_ABINP. The value at the index will be deleted.

  **Result:** ARES_SUCCESS on success

  **Call shape [`ares_dns_rr_del_abin`](../../docs/core_catalog/bindings/net.lm2#L6653):**

  ```lm2
  net\dns\cares\ares_dns_rr_del_abin(input_dns_rr input_key input_idx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ares_dns_record.c:908](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=en#line-908)

  Source: [ares_dns_record.h:894](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L894) · [ares_dns_record.h:903](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L903)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_a4e765215250b1c0).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_dns_rr_del_opt_byid`](../../docs/core_catalog/bindings/net.lm2#L6703)

  Delete the option for the RR by id

  **Result:** ARES_SUCCESS if removed, ARES_ENOTFOUND if not found

  **Call shape [`ares_dns_rr_del_opt_byid`](../../docs/core_catalog/bindings/net.lm2#L6703):**

  ```lm2
  net\dns\cares\ares_dns_rr_del_opt_byid(input_dns_rr input_key input_opt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ares_dns_record.c:1459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=en#line-1459)

  Source: [ares_dns_record.h:922](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L922) · [ares_dns_record.h:929](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L929)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_777c43a0f5fc5d04).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_dns_rr_key_datatype`](../../docs/core_catalog/bindings/net.lm2#L5563)

  Retrieve the datatype associated with a Resource Record key.

  **Result:** datatype

  **Call shape [`ares_dns_rr_key_datatype`](../../docs/core_catalog/bindings/net.lm2#L5563):**

  ```lm2
  net\dns\cares\ares_dns_rr_key_datatype(input_key)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ares_dns_mapping.c:466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_mapping.c&lang=en#line-466)

  Source: [ares_dns_record.h:540](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L540) · [ares_dns_record.h:546](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L546)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_f99422192939846c).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_dns_rr_key_to_rec_type`](../../docs/core_catalog/bindings/net.lm2#L5574)

  Retrieve the DNS Resource Record type associated with a Resource Record key.

  **Result:** DNS Resource Record Type

  **Call shape [`ares_dns_rr_key_to_rec_type`](../../docs/core_catalog/bindings/net.lm2#L5574):**

  ```lm2
  net\dns\cares\ares_dns_rr_key_to_rec_type(input_key)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ares_dns_mapping.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_mapping.c&lang=en#line-191)

  Source: [ares_dns_record.h:548](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L548) · [ares_dns_record.h:554](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L554)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_e0cb70d9a0b6cc87).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_dns_rr_key_tostr`](../../docs/core_catalog/bindings/net.lm2#L5585)

  String representation of DNS Resource Record Parameter

  **Result:** string

  **Call shape [`ares_dns_rr_key_tostr`](../../docs/core_catalog/bindings/net.lm2#L5585):**

  ```lm2
  net\dns\cares\ares_dns_rr_key_tostr(input_key)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ares_dns_mapping.c:285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_mapping.c&lang=en#line-285)

  Source: [ares_dns_record.h:447](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L447) · [ares_dns_record.h:452](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L452)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_c128aed7d890fa57).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_dns_section_tostr`](../../docs/core_catalog/bindings/net.lm2#L5617)

  String representation of DNS Resource Record section

  **Result:** string

  **Call shape [`ares_dns_section_tostr`](../../docs/core_catalog/bindings/net.lm2#L5617):**

  ```lm2
  net\dns\cares\ares_dns_section_tostr(input_section)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ares_dns_mapping.c:752](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_mapping.c&lang=en#line-752)

  Source: [ares_dns_record.h:454](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L454) · [ares_dns_record.h:459](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L459)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_a83a786e726ddfe5).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_dns_write`](../../docs/core_catalog/bindings/net.lm2#L6814)

  Write a complete DNS message

  **Result:** ARES_SUCCESS on success

  **Call shape [`ares_dns_write`](../../docs/core_catalog/bindings/net.lm2#L6814):**

  ```lm2
  net\dns\cares\ares_dns_write(input_dnsrec input_buf input_buf_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ares_dns_write.c:1201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_write.c&lang=en#line-1201)

  Source: [ares_dns_record.h:1092](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L1092) · [ares_dns_record.h:1100](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L1100)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_9ee4bebf729fdf66).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_parse_a_reply`](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_444979bf6982a56c)

  * Parse the buffer, starting at *abuf and of length alen bytes, previously * obtained from an ares_search call. Put the results in *host, if nonnull. * Also, if addrttls is nonnull, put up to *naddrttls IPv4 addresses along with * their TTLs in that array, and set *naddrttls to the number of addresses * so written.

  **Call form `ares_parse_a_reply`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  **C implementation:** [ares_parse_a_reply.c:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Flegacy%2Fares_parse_a_reply.c&lang=en#line-48)

  Source: [ares.h:1098](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1098) · [ares.h:1106](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1106)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_444979bf6982a56c).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_parse_aaaa_reply`](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_ff85b05e2a514ba7)

  **Call form `ares_parse_aaaa_reply`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  **C implementation:** [ares_parse_aaaa_reply.c:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Flegacy%2Fares_parse_aaaa_reply.c&lang=en#line-51)

  Source: [ares.h:1110](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1110)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_ff85b05e2a514ba7).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_parse_caa_reply`](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_4e93763143f1ac53)

  **Call form `ares_parse_caa_reply`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  **C implementation:** [ares_parse_caa_reply.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Flegacy%2Fares_parse_caa_reply.c&lang=en#line-30)

  Source: [ares.h:1114](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1114)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_4e93763143f1ac53).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_parse_mx_reply`](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_2d2e1fe3150272c1)

  **Call form `ares_parse_mx_reply`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  **C implementation:** [ares_parse_mx_reply.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Flegacy%2Fares_parse_mx_reply.c&lang=en#line-30)

  Source: [ares.h:1127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1127)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_2d2e1fe3150272c1).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_parse_naptr_reply`](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_865b1ce5110a50f5)

  **Call form `ares_parse_naptr_reply`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  **C implementation:** [ares_parse_naptr_reply.c:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Flegacy%2Fares_parse_naptr_reply.c&lang=en#line-29)

  Source: [ares.h:1136](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1136)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_865b1ce5110a50f5).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_parse_ns_reply`](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_d8c54d3ac76afb16)

  **Call form `ares_parse_ns_reply`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  **C implementation:** [ares_parse_ns_reply.c:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Flegacy%2Fares_parse_ns_reply.c&lang=en#line-39)

  Source: [ares.h:1121](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1121)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_d8c54d3ac76afb16).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_parse_ptr_reply`](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_b7ade3b482baad48)

  **Call form `ares_parse_ptr_reply`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  **C implementation:** [ares_parse_ptr_reply.c:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Flegacy%2Fares_parse_ptr_reply.c&lang=en#line-186)

  Source: [ares.h:1117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1117)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_b7ade3b482baad48).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_parse_soa_reply`](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_fc4340bd09fcf4f5)

  **Call form `ares_parse_soa_reply`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  **C implementation:** [ares_parse_soa_reply.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Flegacy%2Fares_parse_soa_reply.c&lang=en#line-30)

  Source: [ares.h:1139](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1139)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_fc4340bd09fcf4f5).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_parse_srv_reply`](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_944c47b59f462df1)

  **Call form `ares_parse_srv_reply`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  **C implementation:** [ares_parse_srv_reply.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Flegacy%2Fares_parse_srv_reply.c&lang=en#line-30)

  Source: [ares.h:1124](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1124)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_944c47b59f462df1).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_parse_txt_reply`](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_905a01a7abffc3f0)

  **Call form `ares_parse_txt_reply`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  **C implementation:** [ares_parse_txt_reply.c:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Flegacy%2Fares_parse_txt_reply.c&lang=en#line-126)

  Source: [ares.h:1130](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1130)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_905a01a7abffc3f0).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_parse_txt_reply_ext`](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_5731d24b8dfd6562)

  **Call form `ares_parse_txt_reply_ext`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  **C implementation:** [ares_parse_txt_reply.c:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Flegacy%2Fares_parse_txt_reply.c&lang=en#line-136)

  Source: [ares.h:1133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1133)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_5731d24b8dfd6562).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_parse_uri_reply`](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_c9145241c3e6e291)

  **Call form `ares_parse_uri_reply`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  **C implementation:** [ares_parse_uri_reply.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Flegacy%2Fares_parse_uri_reply.c&lang=en#line-30)

  Source: [ares.h:1142](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1142)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_c9145241c3e6e291).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

### State and parameter queries

Queries return properties of an existing object, sizes and results of earlier work.

| Arguments | Purpose and use |
| --- | --- |
| `dnsrec`, `dns_rr`, `rr`, `sect`, `idx`, `key`, `opt`, `type` | Dnsrec holds a message, dns_rr/rr an individual record. Sect/idx selects a record, key a field; opt or idx selects a field option. Type selects the record type whose keys are queried. |
| `len`, `val`, `val_len`, `cnt` | Len/val_len receives the binary value’s byte size; val receives the option-data pointer. Cnt receives the key count returned by get_keys. Getter data belongs to the record. |

- [`net\dns\ares_dns_opt_get_datatype`](../../docs/core_catalog/bindings/net.lm2#L5965)

  The options/parameters extensions to some RRs can be somewhat opaque, this is a helper to return the best match for a datatype for interpreting the option record.

  **Result:** Datatype

  **Call shape [`ares_dns_opt_get_datatype`](../../docs/core_catalog/bindings/net.lm2#L5965):**

  ```lm2
  net\dns\cares\ares_dns_opt_get_datatype(input_key input_opt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ares_dns_mapping.c:830](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_mapping.c&lang=en#line-830)

  Source: [ares_dns_record.h:508](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L508) · [ares_dns_record.h:517](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L517)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_5e31b73e9347383e).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_dns_opt_get_name`](../../docs/core_catalog/bindings/net.lm2#L5979)

  The options/parameters extensions to some RRs can be somewhat opaque, this is a helper to return the name if the option is known.

  **Result:** name, or NULL if not known.

  **Call shape [`ares_dns_opt_get_name`](../../docs/core_catalog/bindings/net.lm2#L5979):**

  ```lm2
  net\dns\cares\ares_dns_opt_get_name(input_key input_opt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ares_dns_mapping.c:903](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_mapping.c&lang=en#line-903)

  Source: [ares_dns_record.h:519](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L519) · [ares_dns_record.h:526](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L526)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_540c65abe4f2515c).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_dns_record_get_flags`](../../docs/core_catalog/bindings/net.lm2#L7270)

  Get the DNS Record Flags

  **Result:** One or more \ares_dns_flags_t

  **Call shape [`ares_dns_record_get_flags`](../../docs/core_catalog/bindings/net.lm2#L7270):**

  ```lm2
  net\dns\cares\ares_dns_record_get_flags(input_dnsrec)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ares_dns_record.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=en#line-109)

  Source: [ares_dns_record.h:616](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L616) · [ares_dns_record.h:622](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L622)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_2d64466ec580d39c).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_dns_record_get_id`](../../docs/core_catalog/bindings/net.lm2#L7277)

  Get the DNS Query ID

  **Result:** DNS query id

  **Call shape [`ares_dns_record_get_id`](../../docs/core_catalog/bindings/net.lm2#L7277):**

  ```lm2
  net\dns\cares\ares_dns_record_get_id(input_dnsrec)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ares_dns_record.c:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=en#line-92)

  Source: [ares_dns_record.h:599](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L599) · [ares_dns_record.h:605](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L605)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_fbe2e96ca80ea351).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_dns_record_get_opcode`](../../docs/core_catalog/bindings/net.lm2#L7226)

  Get the DNS Record OpCode

  **Result:** opcode

  **Call shape [`ares_dns_record_get_opcode`](../../docs/core_catalog/bindings/net.lm2#L7226):**

  ```lm2
  net\dns\cares\ares_dns_record_get_opcode(input_dnsrec)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ares_dns_record.c:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=en#line-117)

  Source: [ares_dns_record.h:624](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L624) · [ares_dns_record.h:630](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L630)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_25afe6be428f43fe).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_dns_record_get_rcode`](../../docs/core_catalog/bindings/net.lm2#L7237)

  Get the DNS Record RCode

  **Result:** rcode

  **Call shape [`ares_dns_record_get_rcode`](../../docs/core_catalog/bindings/net.lm2#L7237):**

  ```lm2
  net\dns\cares\ares_dns_record_get_rcode(input_dnsrec)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ares_dns_record.c:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=en#line-125)

  Source: [ares_dns_record.h:632](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L632) · [ares_dns_record.h:638](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L638)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_11b9d00c9dbfb9d6).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_dns_record_rr_get`](../../docs/core_catalog/bindings/net.lm2#L6489)

  Fetch a writable resource record based on the section and index.

  **Result:** NULL on misuse, otherwise a writable pointer to the resource record

  **Call shape [`ares_dns_record_rr_get`](../../docs/core_catalog/bindings/net.lm2#L6489):**

  ```lm2
  net\dns\cares\ares_dns_record_rr_get(input_dnsrec input_sect input_idx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ares_dns_record.c:474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=en#line-474)

  Source: [ares_dns_record.h:730](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L730) · [ares_dns_record.h:737](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L737)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_7945c9ae1a81faf1).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_dns_record_rr_get_const`](../../docs/core_catalog/bindings/net.lm2#L6797)

  Fetch a non-writeable resource record based on the section and index.

  **Result:** NULL on misuse, otherwise a const pointer to the resource record

  **Call shape [`ares_dns_record_rr_get_const`](../../docs/core_catalog/bindings/net.lm2#L6797):**

  ```lm2
  net\dns\cares\ares_dns_record_rr_get_const(input_dnsrec input_sect input_idx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ares_dns_record.c:499](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=en#line-499)

  Source: [ares_dns_record.h:741](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L741) · [ares_dns_record.h:749](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L749)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_c2cd2732de18ff7f).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_dns_rr_get_abin`](../../docs/core_catalog/bindings/net.lm2#L6996)

  Retrieve a pointer to the binary array data from the specified index. Can only be used on keys with datatype ARES_DATATYPE_ABINP. If ABINP, the data is guaranteed to have a NULL terminator which is NOT included in the length. If want all array membersconcatenated, may use ares_dns_rr_get_bin() instead.

  **Result:** pointer binary data or NULL on error

  **Call shape [`ares_dns_rr_get_abin`](../../docs/core_catalog/bindings/net.lm2#L6996):**

  ```lm2
  net\dns\cares\ares_dns_rr_get_abin(input_dns_rr input_key input_idx input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ares_dns_record.c:890](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=en#line-890)

  Source: [ares_dns_record.h:1017](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L1017) · [ares_dns_record.h:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L1030)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_8fbd989b9fbc671a).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_dns_rr_get_abin_cnt`](../../docs/core_catalog/bindings/net.lm2#L6890)

  Retrieve the count of the array of stored binary values. Can only be used on keys with datatype ARES_DATATYPE_ABINP.

  **Result:** count of values

  **Call shape [`ares_dns_rr_get_abin_cnt`](../../docs/core_catalog/bindings/net.lm2#L6890):**

  ```lm2
  net\dns\cares\ares_dns_rr_get_abin_cnt(input_dns_rr input_key)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ares_dns_record.c:873](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=en#line-873)

  Source: [ares_dns_record.h:1007](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L1007) · [ares_dns_record.h:1014](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L1014)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_8a052f9607f2f9ec).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_dns_rr_get_addr`](../../docs/core_catalog/bindings/net.lm2#L6876)

  Retrieve a pointer to the ipv4 address. Can only be used on keys with datatype ARES_DATATYPE_INADDR.

  **Result:** pointer to ipv4 address or NULL on error

  **Call shape [`ares_dns_rr_get_addr`](../../docs/core_catalog/bindings/net.lm2#L6876):**

  ```lm2
  net\dns\cares\ares_dns_rr_get_addr(input_dns_rr input_key)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ares_dns_record.c:748](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=en#line-748)

  Source: [ares_dns_record.h:933](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L933) · [ares_dns_record.h:941](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L941)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_2204be01d024ac10).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_dns_rr_get_addr6`](../../docs/core_catalog/bindings/net.lm2#L6863)

  Retrieve a pointer to the ipv6 address. Can only be used on keys with datatype ARES_DATATYPE_INADDR6.

  **Result:** pointer to ipv6 address or NULL on error

  **Call shape [`ares_dns_rr_get_addr6`](../../docs/core_catalog/bindings/net.lm2#L6863):**

  ```lm2
  net\dns\cares\ares_dns_rr_get_addr6(input_dns_rr input_key)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ares_dns_record.c:765](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=en#line-765)

  Source: [ares_dns_record.h:943](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L943) · [ares_dns_record.h:951](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L951)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_d0a7c50d45265781).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_dns_rr_get_bin`](../../docs/core_catalog/bindings/net.lm2#L6955)

  Retrieve a pointer to the binary data. Can only be used on keys with datatype ARES_DATATYPE_BIN, ARES_DATATYPE_BINP, or ARES_DATATYPE_ABINP. If BINP or ABINP, the data is guaranteed to have a NULL terminator which is NOT included in the length.

  **Result:** pointer binary data or NULL on error

  **Call shape [`ares_dns_rr_get_bin`](../../docs/core_catalog/bindings/net.lm2#L6955):**

  ```lm2
  net\dns\cares\ares_dns_rr_get_bin(input_dns_rr input_key input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ares_dns_record.c:833](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=en#line-833)

  Source: [ares_dns_record.h:993](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L993) · [ares_dns_record.h:1004](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L1004)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_c8514c8a7bc40dc7).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_dns_rr_get_class`](../../docs/core_catalog/bindings/net.lm2#L7289)

  Retrieve the resource record class

  **Result:** class

  **Call shape [`ares_dns_rr_get_class`](../../docs/core_catalog/bindings/net.lm2#L7289):**

  ```lm2
  net\dns\cares\ares_dns_rr_get_class(input_rr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ares_dns_record.c:521](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=en#line-521)

  Source: [ares_dns_record.h:779](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L779) · [ares_dns_record.h:784](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L784)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_1a51fa52f61f403b).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_dns_rr_get_keys`](../../docs/core_catalog/bindings/net.lm2#L5950)

  Retrieve a list of Resource Record keys that can be set or retrieved for the Resource record type.

  **Result:** array of keys associated with Resource Record

  **Call shape [`ares_dns_rr_get_keys`](../../docs/core_catalog/bindings/net.lm2#L5950):**

  ```lm2
  net\dns\cares\ares_dns_rr_get_keys(input_type input_cnt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ares_dns_mapping.c:603](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_mapping.c&lang=en#line-603)

  Source: [ares_dns_record.h:530](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L530) · [ares_dns_record.h:538](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L538)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_85f538d133a7931c).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_dns_rr_get_name`](../../docs/core_catalog/bindings/net.lm2#L7311)

  Retrieve the resource record Name/Hostname

  **Result:** Name

  **Call shape [`ares_dns_rr_get_name`](../../docs/core_catalog/bindings/net.lm2#L7311):**

  ```lm2
  net\dns\cares\ares_dns_rr_get_name(input_rr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ares_dns_record.c:505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=en#line-505)

  Source: [ares_dns_record.h:765](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L765) · [ares_dns_record.h:770](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L770)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_4868370ad7e232c1).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_dns_rr_get_opt`](../../docs/core_catalog/bindings/net.lm2#L6976)

  Retrieve the option for the RR by index.

  **Result:** option key/id on success, 65535 on misuse.

  **Call shape [`ares_dns_rr_get_opt`](../../docs/core_catalog/bindings/net.lm2#L6976):**

  ```lm2
  net\dns\cares\ares_dns_rr_get_opt(input_dns_rr input_key input_idx input_val input_val_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ares_dns_record.c:1018](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=en#line-1018)

  Source: [ares_dns_record.h:1043](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L1043) · [ares_dns_record.h:1057](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L1057)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_f9aed0058419a873).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_dns_rr_get_opt_byid`](../../docs/core_catalog/bindings/net.lm2#L7017)

  Retrieve the option for the RR by the option key/id.

  **Result:** ARES_TRUE on success, ARES_FALSE on misuse.

  **Call shape [`ares_dns_rr_get_opt_byid`](../../docs/core_catalog/bindings/net.lm2#L7017):**

  ```lm2
  net\dns\cares\ares_dns_rr_get_opt_byid(input_dns_rr input_key input_opt input_val input_val_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ares_dns_record.c:1056](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=en#line-1056)

  Source: [ares_dns_record.h:1060](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L1060) · [ares_dns_record.h:1073](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L1073)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_68caaf0ae8f9f305).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_dns_rr_get_opt_cnt`](../../docs/core_catalog/bindings/net.lm2#L6898)

  Retrieve the number of options stored for the RR.

  **Result:** count, or 0 if none.

  **Call shape [`ares_dns_rr_get_opt_cnt`](../../docs/core_catalog/bindings/net.lm2#L6898):**

  ```lm2
  net\dns\cares\ares_dns_rr_get_opt_cnt(input_dns_rr input_key)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ares_dns_record.c:1001](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=en#line-1001)

  Source: [ares_dns_record.h:1034](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L1034) · [ares_dns_record.h:1040](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L1040)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_70f991f790b56231).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_dns_rr_get_str`](../../docs/core_catalog/bindings/net.lm2#L6850)

  Retrieve a pointer to the string. Can only be used on keys with datatype ARES_DATATYPE_STR and ARES_DATATYPE_NAME.

  **Result:** pointer string or NULL on error

  **Call shape [`ares_dns_rr_get_str`](../../docs/core_catalog/bindings/net.lm2#L6850):**

  ```lm2
  net\dns\cares\ares_dns_rr_get_str(input_dns_rr input_key)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ares_dns_record.c:983](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=en#line-983)

  Source: [ares_dns_record.h:953](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L953) · [ares_dns_record.h:960](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L960)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_a4adb4b74aeb9a31).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_dns_rr_get_ttl`](../../docs/core_catalog/bindings/net.lm2#L7322)

  Retrieve the resource record TTL

  **Result:** TTL

  **Call shape [`ares_dns_rr_get_ttl`](../../docs/core_catalog/bindings/net.lm2#L7322):**

  ```lm2
  net\dns\cares\ares_dns_rr_get_ttl(input_rr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ares_dns_record.c:529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=en#line-529)

  Source: [ares_dns_record.h:786](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L786) · [ares_dns_record.h:791](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L791)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_4226932c0c050588).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_dns_rr_get_type`](../../docs/core_catalog/bindings/net.lm2#L7300)

  Retrieve the resource record type

  **Result:** type

  **Call shape [`ares_dns_rr_get_type`](../../docs/core_catalog/bindings/net.lm2#L7300):**

  ```lm2
  net\dns\cares\ares_dns_rr_get_type(input_rr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ares_dns_record.c:513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=en#line-513)

  Source: [ares_dns_record.h:772](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L772) · [ares_dns_record.h:777](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L777)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_f70f85b99395bb80).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_dns_rr_get_u16`](../../docs/core_catalog/bindings/net.lm2#L6937)

  Retrieve an 16bit unsigned integer. Can only be used on keys with datatype ARES_DATATYPE_U16.

  **Result:** 16bit unsigned integer

  **Call shape [`ares_dns_rr_get_u16`](../../docs/core_catalog/bindings/net.lm2#L6937):**

  ```lm2
  net\dns\cares\ares_dns_rr_get_u16(input_dns_rr input_key)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ares_dns_record.c:799](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=en#line-799)

  Source: [ares_dns_record.h:973](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L973) · [ares_dns_record.h:980](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L980)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_68cb4a1d8764fbf1).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_dns_rr_get_u32`](../../docs/core_catalog/bindings/net.lm2#L6924)

  Retrieve an 32bit unsigned integer. Can only be used on keys with datatype ARES_DATATYPE_U32.

  **Result:** 32bit unsigned integer

  **Call shape [`ares_dns_rr_get_u32`](../../docs/core_catalog/bindings/net.lm2#L6924):**

  ```lm2
  net\dns\cares\ares_dns_rr_get_u32(input_dns_rr input_key)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ares_dns_record.c:816](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=en#line-816)

  Source: [ares_dns_record.h:983](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L983) · [ares_dns_record.h:990](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L990)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_93ce5fc85bf98ea8).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_dns_rr_get_u8`](../../docs/core_catalog/bindings/net.lm2#L6911)

  Retrieve an 8bit unsigned integer. Can only be used on keys with datatype ARES_DATATYPE_U8.

  **Result:** 8bit unsigned integer

  **Call shape [`ares_dns_rr_get_u8`](../../docs/core_catalog/bindings/net.lm2#L6911):**

  ```lm2
  net\dns\cares\ares_dns_rr_get_u8(input_dns_rr input_key)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ares_dns_record.c:782](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=en#line-782)

  Source: [ares_dns_record.h:963](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L963) · [ares_dns_record.h:970](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L970)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_4fdc58ba6fd48bd9).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

### State preparation and reset

Creation and initialization prepare working state; reset returns it to the starting point of the selected protocol.

`dnsrec`, `id`, `flags`, `opcode`, `rcode` — Dnsrec receives a new DNS message. Id, flags, opcode, and rcode sets its header: identifier, flags, operation, and response code.

- [`net\dns\ares_dns_record_create`](../../docs/core_catalog/bindings/net.lm2#L7066)

  Create a new DNS record object

  **Result:** ARES_SUCCESS on success

  **Call shape [`ares_dns_record_create`](../../docs/core_catalog/bindings/net.lm2#L7066):**

  ```lm2
  net\dns\cares\ares_dns_record_create(input_dnsrec input_id input_flags input_opcode input_rcode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ares_dns_record.c:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=en#line-52)

  Source: [ares_dns_record.h:575](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L575) · [ares_dns_record.h:587](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L587)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_d7c7020a8feffb51).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

### Completion and release

Completion operations close an exchange or release resources owned by an object.

`dnsrec` is the DNS record that destroy releases along with its owned data.

- [`net\dns\ares_dns_record_destroy`](../../docs/core_catalog/bindings/net.lm2#L7192)

  Destroy a DNS record object

  **Call shape [`ares_dns_record_destroy`](../../docs/core_catalog/bindings/net.lm2#L7192):**

  ```lm2
  net\dns\cares\ares_dns_record_destroy(input_dnsrec)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ares_dns_record.c:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=en#line-223)

  Source: [ares_dns_record.h:593](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L593) · [ares_dns_record.h:597](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L597)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_3a08efdb6d63d01c).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

### Settings and callbacks

Settings control subsequent work; a callback connects an event to an application handler.

| Arguments | Purpose and use |
| --- | --- |
| `dnsrec`, `id`, `dns_rr`, `key`, `opt` | Set_id changes the dnsrec message ID. Other setters select key in dns_rr; set_opt also selects option ID opt. |
| `addr`, `val`, `len`, `val_len` | Addr/val is the new field value: an address, string, number, or binary data. Len/val_len specifies the binary-data length in bytes. |

- [`net\dns\ares_dns_record_set_id`](../../docs/core_catalog/bindings/net.lm2#L6555)

  Overwrite the DNS query id

  **Result:** ARES_TRUE on success, ARES_FALSE on usage error

  **Call shape [`ares_dns_record_set_id`](../../docs/core_catalog/bindings/net.lm2#L6555):**

  ```lm2
  net\dns\cares\ares_dns_record_set_id(input_dnsrec input_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ares_dns_record.c:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=en#line-100)

  Source: [ares_dns_record.h:607](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L607) · [ares_dns_record.h:613](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L613)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_94a9d522015c7d62).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_dns_rr_set_addr`](../../docs/core_catalog/bindings/net.lm2#L6636)

  Set ipv4 address data type for specified resource record and key. Can only be used on keys with datatype ARES_DATATYPE_INADDR

  **Result:** ARES_SUCCESS on success

  **Call shape [`ares_dns_rr_set_addr`](../../docs/core_catalog/bindings/net.lm2#L6636):**

  ```lm2
  net\dns\cares\ares_dns_rr_set_addr(input_dns_rr input_key input_addr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ares_dns_record.c:1105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=en#line-1105)

  Source: [ares_dns_record.h:793](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L793) · [ares_dns_record.h:801](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L801)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_ea14c86843b97f38).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_dns_rr_set_addr6`](../../docs/core_catalog/bindings/net.lm2#L6619)

  Set ipv6 address data type for specified resource record and key. Can only be used on keys with datatype ARES_DATATYPE_INADDR6

  **Result:** ARES_SUCCESS on success

  **Call shape [`ares_dns_rr_set_addr6`](../../docs/core_catalog/bindings/net.lm2#L6619):**

  ```lm2
  net\dns\cares\ares_dns_rr_set_addr6(input_dns_rr input_key input_addr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ares_dns_record.c:1123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=en#line-1123)

  Source: [ares_dns_record.h:805](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L805) · [ares_dns_record.h:814](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L814)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_e8a43ab044c688a9).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_dns_rr_set_bin`](../../docs/core_catalog/bindings/net.lm2#L6602)

  Set binary (BIN or BINP) data for specified resource record and key. Can only be used on keys with datatype ARES_DATATYPE_BIN or ARES_DATATYPE_BINP.

  **Result:** ARES_SUCCESS on success

  **Call shape [`ares_dns_rr_set_bin`](../../docs/core_catalog/bindings/net.lm2#L6602):**

  ```lm2
  net\dns\cares\ares_dns_rr_set_bin(input_dns_rr input_key input_val input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ares_dns_record.c:1242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=en#line-1242)

  Source: [ares_dns_record.h:865](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L865) · [ares_dns_record.h:874](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L874)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_6ff1a0624ffafe35).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_dns_rr_set_opt`](../../docs/core_catalog/bindings/net.lm2#L6739)

  Set the option for the RR

  **Result:** ARES_SUCCESS on success

  **Call shape [`ares_dns_rr_set_opt`](../../docs/core_catalog/bindings/net.lm2#L6739):**

  ```lm2
  net\dns\cares\ares_dns_rr_set_opt(input_dns_rr input_key input_opt input_val input_val_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ares_dns_record.c:1424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=en#line-1424)

  Source: [ares_dns_record.h:907](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L907) · [ares_dns_record.h:916](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L916)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_2f32d2f215d6b02f).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_dns_rr_set_str`](../../docs/core_catalog/bindings/net.lm2#L6572)

  Set string data for specified resource record and key. Can only be used on keys with datatype ARES_DATATYPE_STR or ARES_DATATYPE_NAME.

  **Result:** ARES_SUCCESS on success

  **Call shape [`ares_dns_rr_set_str`](../../docs/core_catalog/bindings/net.lm2#L6572):**

  ```lm2
  net\dns\cares\ares_dns_rr_set_str(input_dns_rr input_key input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ares_dns_record.c:1314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=en#line-1314)

  Source: [ares_dns_record.h:817](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L817) · [ares_dns_record.h:825](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L825)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_8c8b5e2d0478c77e).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_dns_rr_set_u16`](../../docs/core_catalog/bindings/net.lm2#L6719)

  Set 16bit unsigned integer for specified resource record and key. Can only be used on keys with datatype ARES_DATATYPE_U16

  **Result:** ARES_SUCCESS on success

  **Call shape [`ares_dns_rr_set_u16`](../../docs/core_catalog/bindings/net.lm2#L6719):**

  ```lm2
  net\dns\cares\ares_dns_rr_set_u16(input_dns_rr input_key input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ares_dns_record.c:1160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=en#line-1160)

  Source: [ares_dns_record.h:841](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L841) · [ares_dns_record.h:849](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L849)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_f1f3015036ab5d79).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_dns_rr_set_u32`](../../docs/core_catalog/bindings/net.lm2#L6687)

  Set 32bit unsigned integer for specified resource record and key. Can only be used on keys with datatype ARES_DATATYPE_U32

  **Result:** ARES_SUCCESS on success

  **Call shape [`ares_dns_rr_set_u32`](../../docs/core_catalog/bindings/net.lm2#L6687):**

  ```lm2
  net\dns\cares\ares_dns_rr_set_u32(input_dns_rr input_key input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ares_dns_record.c:1178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=en#line-1178)

  Source: [ares_dns_record.h:853](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L853) · [ares_dns_record.h:861](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L861)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_1d710394ee00f7a6).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_dns_rr_set_u8`](../../docs/core_catalog/bindings/net.lm2#L6670)

  Set 8bit unsigned integer for specified resource record and key. Can only be used on keys with datatype ARES_DATATYPE_U8

  **Result:** ARES_SUCCESS on success

  **Call shape [`ares_dns_rr_set_u8`](../../docs/core_catalog/bindings/net.lm2#L6670):**

  ```lm2
  net\dns\cares\ares_dns_rr_set_u8(input_dns_rr input_key input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ares_dns_record.c:1142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=en#line-1142)

  Source: [ares_dns_record.h:829](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L829) · [ares_dns_record.h:837](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L837)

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

- [`net\dns\ares_expand_name`](../../docs/core_catalog/bindings/net.lm2#L6014)

  **Call shape [`ares_expand_name`](../../docs/core_catalog/bindings/net.lm2#L6014):**

  ```lm2
  net\dns\cares\ares_expand_name(input_encoded input_abuf input_alen input_s input_enclen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ares_expand_name.c:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Flegacy%2Fares_expand_name.c&lang=en#line-84)

  Source: [ares.h:973](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L973)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_cdc4f4f22f9795a8).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_expand_string`](../../docs/core_catalog/bindings/net.lm2#L6032)

  **Call shape [`ares_expand_string`](../../docs/core_catalog/bindings/net.lm2#L6032):**

  ```lm2
  net\dns\cares\ares_expand_string(input_encoded input_abuf input_alen input_s input_enclen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ares_expand_string.c:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Flegacy%2Fares_expand_string.c&lang=en#line-93)

  Source: [ares.h:977](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L977)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_c486dcf8191f6586).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_free_hostent`](../../docs/core_catalog/bindings/net.lm2#L7371)

  **Call shape [`ares_free_hostent`](../../docs/core_catalog/bindings/net.lm2#L7371):**

  ```lm2
  net\dns\cares\ares_free_hostent(input_host)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ares_free_hostent.c:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_free_hostent.c&lang=en#line-33)

  Source: [ares.h:1147](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1147)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_68fdf2dc52c98222).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_freeaddrinfo`](../../docs/core_catalog/bindings/net.lm2#L7353)

  **Call shape [`ares_freeaddrinfo`](../../docs/core_catalog/bindings/net.lm2#L7353):**

  ```lm2
  net\dns\cares\ares_freeaddrinfo(input_ai)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ares_freeaddrinfo.c:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_freeaddrinfo.c&lang=en#line-57)

  Source: [ares.h:556](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L556)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_5f018e78b7c0d450).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_inet_ntop`](../../docs/core_catalog/bindings/net.lm2#L6104)

  char * inet_ntop(af, src, dst, size) convert a network format address to presentation format.

  **Result:** pointer to presentation format address (`dst'), or NULL (see errno).
  author:
  Paul Vixie, 1996.

  **Call shape [`ares_inet_ntop`](../../docs/core_catalog/bindings/net.lm2#L6104):**

  ```lm2
  net\dns\cares\ares_inet_ntop(input_af input_src input_dst input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [inet_ntop.c:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Finet_ntop.c&lang=en#line-64)

  Source: [inet_ntop.c:56](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/src/lib/inet_ntop.c#L56) · [ares.h:1199](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1199)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_2a1d5121729b5dcd).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_inet_pton`](../../docs/core_catalog/bindings/net.lm2#L6086)

  int inet_pton(af, src, dst) convert an address (not a network) from presentation to network format, like POSIX inet_pton(). A "/bits" prefix length denotes a prefix, not an address (RFC 4291 Section 2.3 vs. the address text forms of Section 2.2), and is rejected; dst is always fully written on success (4 bytes for AF_INET, 16 bytes for AF_INET6). For a network with a prefix length, use ares_inet_net_pton().

  **Result:** 1 on success, 0 if src is not a valid address for af (as POSIX
  inet_pton() does for any unparsable input), or -1 with errno set to
  EAFNOSUPPORT if af is not supported.

  **Call shape [`ares_inet_pton`](../../docs/core_catalog/bindings/net.lm2#L6086):**

  ```lm2
  net\dns\cares\ares_inet_pton(input_af input_src input_dst)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [inet_net_pton.c:443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Finet_net_pton.c&lang=en#line-443)

  Source: [inet_net_pton.c:429](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/src/lib/inet_net_pton.c#L429) · [ares.h:1202](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1202)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_fff5ee4c01044ed1).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

<a id="example-capi_fff5ee4c01044ed1"></a>
### Call template: `net\dns\ares_inet_pton`

Convert 127.0.0.1 to four network-order IPv4 bytes [127,0,0,1].

The caller supplies the initialized DATA described below. This template uses existing native resources and buffers, kept alive for the call.

```lm2
Examples:
    usage:
        int: af
        const_char_ptr: src
        @: dst
        return: int
        run:
            return: net\dns\ares_inet_pton(af src dst)
```

Native inputs of this example:

| Argument | Value and meaning |
| --- | --- |
| `af` | The admitted target-platform value of AF_INET, obtained from its header/profile rather than assumed to be a portable numeric literal. |
| `src` | NUL-terminated ASCII string "127.0.0.1". |
| `dst` | Writable buffer at least sizeof(struct in_addr), with alignment appropriate for the admitted IPv4 address representation. |

Conditions of this example:

- No DNS channel, socket operation or network connection is needed for this conversion.

The check expects the native result: `1`.

The check observes the result and output data:

| Observation | Expected |
| --- | --- |
| Observe the first network-order output byte. | `127` |
| Observe the second network-order output byte. | `0` |
| Observe the third network-order output byte. | `0` |
| Observe the fourth network-order output byte. | `1` |

[LMX example](../../docs/core_catalog/bindings/network_extra_cares.help.lm2#L63) · [LMX test](../../docs/core_catalog/bindings/network_extra_cares.help.lm2#L102)

Test execution status: `NOT_RUN`.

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

- [`net\dns\ares_cancel`](../../docs/core_catalog/bindings/net.lm2#L7172)

  ares_cancel() cancels all ongoing requests/resolves that might be going on on the given channel. It does NOT kill the channel, use ares_destroy() for that.

  **Call shape [`ares_cancel`](../../docs/core_catalog/bindings/net.lm2#L7172):**

  ```lm2
  net\dns\cares\ares_cancel(input_channel)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ares_cancel.c:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_cancel.c&lang=en#line-34)

  Source: [ares_cancel.c:29](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/src/lib/ares_cancel.c#L29) · [ares.h:513](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L513)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_83856ee6421bfdc5).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_dup`](../../docs/core_catalog/bindings/net.lm2#L7030)

  ares_dup() duplicates a channel handle with all its options and returns a new channel handle

  **Call shape [`ares_dup`](../../docs/core_catalog/bindings/net.lm2#L7030):**

  ```lm2
  net\dns\cares\ares_dup(input_dest input_src)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ares_init.c:473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_init.c&lang=en#line-473)

  Source: [ares_init.c:471](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/src/lib/ares_init.c#L471) · [ares.h:507](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L507)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_15b5ce8c9d6d8513).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_fds`](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_a0a0c8239d43796e)

  **Call form `ares_fds`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  **C implementation:** [ares_fds.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Flegacy%2Fares_fds.c&lang=en#line-30)

  Source: [ares.h:906](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L906)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_a0a0c8239d43796e).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_process`](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_86dbe5150ff40109)

  Something interesting happened on the wire, or there was a timeout. See what's up and respond accordingly.

  **Call form `ares_process`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  **C implementation:** [ares_process.c:409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_process.c&lang=en#line-409)

  Source: [ares_process.c:406](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/src/lib/ares_process.c#L406) · [ares.h:918](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L918)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_86dbe5150ff40109).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_process_fd`](../../docs/core_catalog/bindings/net.lm2#L6169)

  **Call shape [`ares_process_fd`](../../docs/core_catalog/bindings/net.lm2#L6169):**

  ```lm2
  net\dns\cares\ares_process_fd(input_channel input_read_fd input_write_fd)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ares_process.c:342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_process.c&lang=en#line-342)

  Source: [ares.h:961](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L961)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_3a37d80311d6830f).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_process_fds`](../../docs/core_catalog/bindings/net.lm2#L6379)

  Process events on multiple file descriptors based on the event mask associated with each file descriptor. Recommended over calling ares_process_fd() multiple times since it would trigger additional logic such as timeout processing on each call.

  **Result:** ARES_ENOMEM on out of memory, ARES_EFORMERR on misuse,
  otherwise ARES_SUCCESS

  **Call shape [`ares_process_fds`](../../docs/core_catalog/bindings/net.lm2#L6379):**

  ```lm2
  net\dns\cares\ares_process_fds(input_channel input_events input_nevents input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ares_process.c:326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_process.c&lang=en#line-326)

  Source: [ares.h:943](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L943) · [ares.h:957](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L957)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_b34497ee63110d14).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_process_pending_write`](../../docs/core_catalog/bindings/net.lm2#L7182)

  **Call shape [`ares_process_pending_write`](../../docs/core_catalog/bindings/net.lm2#L7182):**

  ```lm2
  net\dns\cares\ares_process_pending_write(input_channel)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ares_process.c:483](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_process.c&lang=en#line-483)

  Source: [ares.h:546](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L546)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_43e22a64386cf964).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_queue_active_queries`](../../docs/core_catalog/bindings/net.lm2#L7214)

  Retrieve the total number of active queries pending answers from servers. Some c-ares requests may spawn multiple queries, such as ares_getaddrinfo() when using AF_UNSPEC, which will be reflected in this number.

  **Result:** Number of active queries to servers

  **Call shape [`ares_queue_active_queries`](../../docs/core_catalog/bindings/net.lm2#L7214):**

  ```lm2
  net\dns\cares\ares_queue_active_queries(input_channel)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ares_send.c:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_send.c&lang=en#line-356)

  Source: [ares.h:1224](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1224) · [ares.h:1231](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1231)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_699c3c3096d1aba2).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_queue_wait_empty`](../../docs/core_catalog/bindings/net.lm2#L6316)

  Block until notified that there are no longer any queries in queue, or the specified timeout has expired.

  **Result:** ARES_ENOTIMP if not built with threading support, ARES_ETIMEOUT
  if requested timeout expires, ARES_SUCCESS when queue is empty.

  **Call shape [`ares_queue_wait_empty`](../../docs/core_catalog/bindings/net.lm2#L6316):**

  ```lm2
  net\dns\cares\ares_queue_wait_empty(input_channel input_timeout_ms)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ares_threads.c:551](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Futil%2Fares_threads.c&lang=en#line-551)

  Source: [ares_threads.c:550](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/src/lib/util/ares_threads.c#L550) · [ares.h:1211](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1211)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_71af72266a23225e).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_save_options`](../../docs/core_catalog/bindings/net.lm2#L6753)

  **Call shape [`ares_save_options`](../../docs/core_catalog/bindings/net.lm2#L6753):**

  ```lm2
  net\dns\cares\ares_save_options(input_channel input_options input_optmask)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ares_options.c:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_options.c&lang=en#line-249)

  Source: [ares.h:502](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L502)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_7ebe9fafc20a6270).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_strerror`](../../docs/core_catalog/bindings/net.lm2#L5907)

  **Call shape [`ares_strerror`](../../docs/core_catalog/bindings/net.lm2#L5907):**

  ```lm2
  net\dns\cares\ares_strerror(input_code)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ares_strerror.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_strerror.c&lang=en#line-30)

  Source: [ares.h:1151](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1151)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_62a605ecb60b1bde).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_threadsafety`](../../docs/core_catalog/bindings/net.lm2#L7102)

  Whether or not the c-ares library was built with threadsafety

  **Result:** ARES_TRUE if built with threadsafety, ARES_FALSE if not

  **Call shape [`ares_threadsafety`](../../docs/core_catalog/bindings/net.lm2#L7102):**

  ```lm2
  net\dns\cares\ares_threadsafety()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation — source variants:** [ares_threads.c:415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Futil%2Fares_threads.c&lang=en#line-415) · [ares_threads.c:497](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Futil%2Fares_threads.c&lang=en#line-497)

  Source: [ares.h:1204](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1204) · [ares.h:1208](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1208)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_a168d376a044b0de).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_timeout`](../../docs/core_catalog/bindings/net.lm2#L6767)

  **Call shape [`ares_timeout`](../../docs/core_catalog/bindings/net.lm2#L6767):**

  ```lm2
  net\dns\cares\ares_timeout(input_channel input_maxtv input_tv)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ares_timeout.c:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_timeout.c&lang=en#line-146)

  Source: [ares.h:914](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L914)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_aba9e7c6d99a1a4c).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

### Completion and release

Completion operations close an exchange or release resources owned by an object.

`channel`, `options`, `dataptr`, `str` — Destroy releases channel; destroy_options releases saved options. Free_data/free_string releases a c-ares result of the corresponding kind through dataptr/str. Library_cleanup takes no arguments.

- [`net\dns\ares_destroy`](../../docs/core_catalog/bindings/net.lm2#L7177)

  **Call shape [`ares_destroy`](../../docs/core_catalog/bindings/net.lm2#L7177):**

  ```lm2
  net\dns\cares\ares_destroy(input_channel)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ares_destroy.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_destroy.c&lang=en#line-32)

  Source: [ares.h:511](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L511)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_792ff55d21c6ae27).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_destroy_options`](../../docs/core_catalog/bindings/net.lm2#L7362)

  **Call shape [`ares_destroy_options`](../../docs/core_catalog/bindings/net.lm2#L7362):**

  ```lm2
  net\dns\cares\ares_destroy_options(input_options)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ares_options.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_options.c&lang=en#line-37)

  Source: [ares.h:505](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L505)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_091731932eef1916).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_free_data`](../../docs/core_catalog/bindings/net.lm2#L7135)

  * ares_free_data() - c-ares external API function. * * This function must be used by the application to free data memory that * has been internally allocated by some c-ares function and for which a * pointer has already been returned to the calling application. The list * of c-ares functions returning pointers that must be free'ed using this * function is: * * ares_get_servers() * ares_parse_srv_reply() * ares_parse_txt_reply()

  **Call shape [`ares_free_data`](../../docs/core_catalog/bindings/net.lm2#L7135):**

  ```lm2
  net\dns\cares\ares_free_data(input_dataptr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ares_data.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_data.c&lang=en#line-46)

  Source: [ares_data.c:32](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/src/lib/ares_data.c#L32) · [ares.h:1149](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1149)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_b1064b31d55f5f3a).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_free_string`](../../docs/core_catalog/bindings/net.lm2#L7143)

  **Call shape [`ares_free_string`](../../docs/core_catalog/bindings/net.lm2#L7143):**

  ```lm2
  net\dns\cares\ares_free_string(input_str)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ares_free_string.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_free_string.c&lang=en#line-30)

  Source: [ares.h:1145](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1145)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_c49114d93684ea26).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_library_cleanup`](../../docs/core_catalog/bindings/net.lm2#L7122)

  **Call shape [`ares_library_cleanup`](../../docs/core_catalog/bindings/net.lm2#L7122):**

  ```lm2
  net\dns\cares\ares_library_cleanup()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [ares_library_init.c:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_library_init.c&lang=en#line-158)

  Source: [ares.h:491](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L491)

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

  Source: [ares.h:1191](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1191)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_3a76d772a579a006).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_get_servers_csv`](../../docs/core_catalog/bindings/net.lm2#L7202)

  **Call shape [`ares_get_servers_csv`](../../docs/core_catalog/bindings/net.lm2#L7202):**

  ```lm2
  net\dns\cares\ares_get_servers_csv(input_channel)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ares_update_servers.c:1358](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_update_servers.c&lang=en#line-1358)

  Source: [ares.h:1189](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1189)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_d9e2d1f368565667).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_get_servers_ports`](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_de6cfc047109d74b)

  **Call form `ares_get_servers_ports`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  **C implementation:** [ares_update_servers.c:1208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_update_servers.c&lang=en#line-1208)

  Source: [ares.h:1196](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1196)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_de6cfc047109d74b).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_getsock`](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_288ca4cd988aecea)

  **Call form `ares_getsock`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  **C implementation:** [ares_getsock.c:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Flegacy%2Fares_getsock.c&lang=en#line-29)

  Source: [ares.h:911](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L911)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_288ca4cd988aecea).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_version`](../../docs/core_catalog/bindings/net.lm2#L7344)

  **Call shape [`ares_version`](../../docs/core_catalog/bindings/net.lm2#L7344):**

  ```lm2
  net\dns\cares\ares_version(input_version)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ares_version.c:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_version.c&lang=en#line-29)

  Source: [ares.h:493](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L493)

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

  Source: [ares_init.c:51](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/src/lib/ares_init.c#L51) · [ares.h:495](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L495)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_59e2ba490163eff2).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_init_options`](../../docs/core_catalog/bindings/net.lm2#L7044)

  **Call shape [`ares_init_options`](../../docs/core_catalog/bindings/net.lm2#L7044):**

  ```lm2
  net\dns\cares\ares_init_options(input_channelptr input_options input_optmask)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ares_init.c:256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_init.c&lang=en#line-256)

  Source: [ares.h:498](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L498)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_991c18a082ed5e40).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_library_android_initialized`](../../docs/core_catalog/bindings/net.lm2#L7110)

  **Call shape [`ares_library_android_initialized`](../../docs/core_catalog/bindings/net.lm2#L7110):**

  ```lm2
  net\dns\cares\ares_library_android_initialized()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [ares_android.c:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_android.c&lang=en#line-234)

  Source: [ares.h:483](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L483)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_e8addecd50cc7713).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_library_init`](../../docs/core_catalog/bindings/net.lm2#L5916)

  **Call shape [`ares_library_init`](../../docs/core_catalog/bindings/net.lm2#L5916):**

  ```lm2
  net\dns\cares\ares_library_init(input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ares_library_init.c:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_library_init.c&lang=en#line-128)

  Source: [ares.h:473](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L473)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_3a55036aae11e3df).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_library_init_android`](../../docs/core_catalog/bindings/net.lm2#L5936)

  **Call shape [`ares_library_init_android`](../../docs/core_catalog/bindings/net.lm2#L5936):**

  ```lm2
  net\dns\cares\ares_library_init_android(input_connectivity_manager)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ares_android.c:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_android.c&lang=en#line-107)

  Source: [ares.h:482](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L482)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_6baf33201308c6cb).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_library_init_jvm`](../../docs/core_catalog/bindings/net.lm2#L7152)

  **Call shape [`ares_library_init_jvm`](../../docs/core_catalog/bindings/net.lm2#L7152):**

  ```lm2
  net\dns\cares\ares_library_init_jvm(input_jvm)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ares_android.c:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_android.c&lang=en#line-102)

  Source: [ares.h:481](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L481)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_698a5eec775b2fb5).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_library_init_mem`](../../docs/core_catalog/bindings/net.lm2#L6067)

  **Call shape [`ares_library_init_mem`](../../docs/core_catalog/bindings/net.lm2#L6067):**

  ```lm2
  net\dns\cares\ares_library_init_mem(input_flags input_amalloc input_afree input_arealloc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ares_library_init.c:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_library_init.c&lang=en#line-142)

  Source: [ares.h:475](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L475)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_fc92568cc42f1100).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_library_initialized`](../../docs/core_catalog/bindings/net.lm2#L7115)

  **Call shape [`ares_library_initialized`](../../docs/core_catalog/bindings/net.lm2#L7115):**

  ```lm2
  net\dns\cares\ares_library_initialized()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [ares_library_init.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_library_init.c&lang=en#line-179)

  Source: [ares.h:489](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L489)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_cd8b686efdaccac9).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_reinit`](../../docs/core_catalog/bindings/net.lm2#L7162)

  **Call shape [`ares_reinit`](../../docs/core_catalog/bindings/net.lm2#L7162):**

  ```lm2
  net\dns\cares\ares_reinit(input_channel)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ares_init.c:425](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_init.c&lang=en#line-425)

  Source: [ares.h:509](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L509)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_741974da32c24070).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

### Settings and callbacks

Settings control subsequent work; a callback connects an event to an application handler.

| Arguments | Purpose and use |
| --- | --- |
| `channel`, `local_dev_name`, `local_ip`, `local_ip6` | Channel is the resolver to configure. Local_dev_name selects a network interface; local_ip/local_ip6 supplies the local IPv4/IPv6 address for its sockets. |
| `servers`, `sortstr` | Servers supplies DNS servers as an address list or CSV string. Sortstr specifies result-address ordering by network. |
| `callback`, `user_data`, `funcs` | Callback with user_data handles socket creation/configuration, server-state changes, or pending writes, as selected by the setter. Funcs supplies socket functions with the same user_data. |

- [`net\dns\ares_set_local_dev`](../../docs/core_catalog/bindings/net.lm2#L6181)

  local_dev_name should be null terminated.

  **Call shape [`ares_set_local_dev`](../../docs/core_catalog/bindings/net.lm2#L6181):**

  ```lm2
  net\dns\cares\ares_set_local_dev(input_channel input_local_dev_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ares_init.c:596](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_init.c&lang=en#line-596)

  Source: [ares_init.c:595](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/src/lib/ares_init.c#L595) · [ares.h:526](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L526)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_14f8ddbc0fe0c1be).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_set_local_ip4`](../../docs/core_catalog/bindings/net.lm2#L6430)

  These next 3 configure local binding for the out-going socket connection. Use these to specify source IP and/or network device on multi-homed systems.

  **Call shape [`ares_set_local_ip4`](../../docs/core_catalog/bindings/net.lm2#L6430):**

  ```lm2
  net\dns\cares\ares_set_local_ip4(input_channel input_local_ip)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ares_init.c:574](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_init.c&lang=en#line-574)

  Source: [ares.h:515](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L515) · [ares.h:519](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L519)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_c5996966a624fd1e).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_set_local_ip6`](../../docs/core_catalog/bindings/net.lm2#L6282)

  local_ip6 should be 16 bytes in length

  **Call shape [`ares_set_local_ip6`](../../docs/core_catalog/bindings/net.lm2#L6282):**

  ```lm2
  net\dns\cares\ares_set_local_ip6(input_channel input_local_ip6)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ares_init.c:585](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_init.c&lang=en#line-585)

  Source: [ares_init.c:584](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/src/lib/ares_init.c#L584) · [ares.h:522](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L522)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_5a81d39361521666).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_set_pending_write_cb`](../../docs/core_catalog/bindings/net.lm2#L6117)

  **Call shape [`ares_set_pending_write_cb`](../../docs/core_catalog/bindings/net.lm2#L6117):**

  ```lm2
  net\dns\cares\ares_set_pending_write_cb(input_channel input_callback input_user_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ares_socket.c:445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_socket.c&lang=en#line-445)

  Source: [ares.h:542](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L542)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_95ed920f8fd47384).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_set_server_state_callback`](../../docs/core_catalog/bindings/net.lm2#L6130)

  **Call shape [`ares_set_server_state_callback`](../../docs/core_catalog/bindings/net.lm2#L6130):**

  ```lm2
  net\dns\cares\ares_set_server_state_callback(input_channel input_callback input_user_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ares_update_servers.c:1398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_update_servers.c&lang=en#line-1398)

  Source: [ares.h:538](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L538)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_b75362b8fd7ff0dd).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_set_servers`](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_b1ad1ac624ed6bd5)

  **Call form `ares_set_servers`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  **C implementation:** [ares_update_servers.c:1265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_update_servers.c&lang=en#line-1265)

  Source: [ares.h:1176](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1176)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_b1ad1ac624ed6bd5).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_set_servers_csv`](../../docs/core_catalog/bindings/net.lm2#L6193)

  Incoming string format: host[:port][,host[:port]]...

  **Call shape [`ares_set_servers_csv`](../../docs/core_catalog/bindings/net.lm2#L6193):**

  ```lm2
  net\dns\cares\ares_set_servers_csv(input_channel input_servers)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ares_update_servers.c:1348](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_update_servers.c&lang=en#line-1348)

  Source: [ares_update_servers.c:1347](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/src/lib/ares_update_servers.c#L1347) · [ares.h:1184](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1184)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_715108815d0e7412).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_set_servers_ports`](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_9e7d233b6a4276af)

  **Call form `ares_set_servers_ports`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  **C implementation:** [ares_update_servers.c:1289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_update_servers.c&lang=en#line-1289)

  Source: [ares.h:1181](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1181)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_9e7d233b6a4276af).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_set_servers_ports_csv`](../../docs/core_catalog/bindings/net.lm2#L6199)

  **Call shape [`ares_set_servers_ports_csv`](../../docs/core_catalog/bindings/net.lm2#L6199):**

  ```lm2
  net\dns\cares\ares_set_servers_ports_csv(input_channel input_servers)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ares_update_servers.c:1353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_update_servers.c&lang=en#line-1353)

  Source: [ares.h:1187](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1187)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_25b6328d8178cc30).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_set_socket_callback`](../../docs/core_catalog/bindings/net.lm2#L6156)

  **Call shape [`ares_set_socket_callback`](../../docs/core_catalog/bindings/net.lm2#L6156):**

  ```lm2
  net\dns\cares\ares_set_socket_callback(input_channel input_callback input_user_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ares_socket.c:424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_socket.c&lang=en#line-424)

  Source: [ares.h:530](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L530)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_8fdfc5ebc0e98255).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_set_socket_configure_callback`](../../docs/core_catalog/bindings/net.lm2#L6143)

  **Call shape [`ares_set_socket_configure_callback`](../../docs/core_catalog/bindings/net.lm2#L6143):**

  ```lm2
  net\dns\cares\ares_set_socket_configure_callback(input_channel input_callback input_user_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ares_socket.c:434](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_socket.c&lang=en#line-434)

  Source: [ares.h:534](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L534)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_e8f5e9ed10e6718d).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_set_socket_functions`](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_6d43c933f0fe6dc6)

  **Call form `ares_set_socket_functions`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  **C implementation:** [ares_set_socket_functions.c:579](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_set_socket_functions.c&lang=en#line-579)

  Source: [ares.h:579](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L579)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_6d43c933f0fe6dc6).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_set_socket_functions_ex`](../../docs/core_catalog/bindings/net.lm2#L6398)

  Override the native socket functions for the OS with the provided set. An optional user data thunk may be specified which will be passed to each registered callback. Replaces ares_set_socket_functions().

  **Result:** ARES_SUCCESS on success, or another error code such as ARES_EFORMERR
  on misuse.

  **Call shape [`ares_set_socket_functions_ex`](../../docs/core_catalog/bindings/net.lm2#L6398):**

  ```lm2
  net\dns\cares\ares_set_socket_functions_ex(input_channel input_funcs input_user_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ares_set_socket_functions.c:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_set_socket_functions.c&lang=en#line-89)

  Source: [ares.h:805](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L805) · [ares.h:819](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L819)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_8ed3763acd42b9f5).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_set_sortlist`](../../docs/core_catalog/bindings/net.lm2#L6210)

  **Call shape [`ares_set_sortlist`](../../docs/core_catalog/bindings/net.lm2#L6210):**

  ```lm2
  net\dns\cares\ares_set_sortlist(input_channel input_sortstr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ares_init.c:609](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_init.c&lang=en#line-609)

  Source: [ares.h:548](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L548)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_2d16246768afc03b).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

[All operator groups](../operators.en.md)
