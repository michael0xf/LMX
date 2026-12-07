# DNS name resolution

DNS name resolution — the c-ares library.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `net\dns`.

DNS resolves names to addresses and returns other domain records. Create a resolver with its settings, submit a query and service sockets and timers until its callback. Parse the response by record type, then release the returned data.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| c-ares | [Help](../../docs/core_catalog/bindings/network_extra_cares.help.lm2) | [Adapters](../../docs/core_catalog/bindings/net.lm2#L4245) | Perform asynchronous DNS queries and related address conversions; this example only parses local text. |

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

  Source: [ares.h:965](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L965)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_d3385e7b78e22336).

### Operations on working state

The following methods operate on the selected family’s state and data.

| Arguments | Purpose and use |
| --- | --- |
| `channel`, `dnsrec`, `name`, `qtype`, `qclass`, `dnsclass`, `type`, `id`, `rd` | Channel services the query. Name/type/class defines the question; query_add appends it to dnsrec. Mkquery also takes id and recursion flag rd. |
| `buf`, `buflen`, `qbuf`, `qlen` | Mkquery returns an allocated packet and byte length through buf/buflen. Send reads qlen bytes of a prepared packet at qbuf. |
| `callback`, `arg`, `qid` | Callback receives the response and supplied arg when the query completes. Qid receives the assigned query ID. |

- [`net\dns\ares_dns_record_query_add`](../../docs/core_catalog/bindings/net.lm2#L5385)

  Add a query to the DNS Record. Typically a record will have only 1 query. Most DNS servers will reject queries with more than 1 question.

  **Result:** ARES_SUCCESS on success

  **Call shape [`ares_dns_record_query_add`](../../docs/core_catalog/bindings/net.lm2#L5385):**

  ```lm2
  net\dns\cares\ares_dns_record_query_add(input_dnsrec input_name input_qtype input_qclass)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ares_dns_record.h:640](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L640) · [ares_dns_record.h:649](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L649)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_8f93739099bd771c).

- [`net\dns\ares_dns_record_query_cnt`](../../docs/core_catalog/bindings/net.lm2#L4432)

  Get the count of queries in the DNS Record

  **Result:** count of queries

  **Call shape [`ares_dns_record_query_cnt`](../../docs/core_catalog/bindings/net.lm2#L4432):**

  ```lm2
  net\dns\cares\ares_dns_record_query_cnt(input_dnsrec)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ares_dns_record.h:680](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L680) · [ares_dns_record.h:685](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L685)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_4218afbeac84ae3a).

- [`net\dns\ares_mkquery`](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_34f55336748dadb8)

  **Call form `ares_mkquery`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  Source: [ares.h:969](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L969)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_34f55336748dadb8).

- [`net\dns\ares_query`](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_53cf74c128c6a1db)

  **Call form `ares_query`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  Source: [ares.h:844](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L844)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_53cf74c128c6a1db).

- [`net\dns\ares_query_dnsrec`](../../docs/core_catalog/bindings/net.lm2#L5150)

  Perform a DNS query with a callback containing the parsed DNS record.

  **Result:** One of the c-ares status codes.

  **Call shape [`ares_query_dnsrec`](../../docs/core_catalog/bindings/net.lm2#L5150):**

  ```lm2
  net\dns\cares\ares_query_dnsrec(input_channel input_name input_dnsclass input_type input_callback input_arg input_qid)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ares.h:848](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L848) · [ares.h:860](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L860)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_11409c9d5a38c999).

- [`net\dns\ares_search`](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_1e5f90fa5f6dcce2)

  Search for a DNS name with given class and type. Wrapper around ares_search_int() where the DNS record to search is first constructed.

  **Call form `ares_search`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  Source: [ares_search.c:428](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/src/lib/ares_search.c#L428) · [ares.h:867](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L867)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_1e5f90fa5f6dcce2).

- [`net\dns\ares_search_dnsrec`](../../docs/core_catalog/bindings/net.lm2#L5087)

  Search for a complete DNS message.

  **Result:** One of the c-ares status codes.  In all cases, except
  ARES_EFORMERR due to misuse, this error code will also be sent
  to the provided callback.

  **Call shape [`ares_search_dnsrec`](../../docs/core_catalog/bindings/net.lm2#L5087):**

  ```lm2
  net\dns\cares\ares_search_dnsrec(input_channel input_dnsrec input_callback input_arg)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ares_search.c:477](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/src/lib/ares_search.c#L477) · [ares.h:871](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L871)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_02347021975fa015).

- [`net\dns\ares_send`](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_46361b7488313b91)

  **Call form `ares_send`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  Source: [ares.h:824](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L824)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_46361b7488313b91).

- [`net\dns\ares_send_dnsrec`](../../docs/core_catalog/bindings/net.lm2#L5067)

  Send a DNS query as an ares_dns_record_t with a callback containing the parsed DNS record.

  **Result:** One of the c-ares status codes.

  **Call shape [`ares_send_dnsrec`](../../docs/core_catalog/bindings/net.lm2#L5067):**

  ```lm2
  net\dns\cares\ares_send_dnsrec(input_channel input_dnsrec input_callback input_arg input_qid)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ares.h:828](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L828) · [ares.h:839](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L839)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_fe47db7a87993a61).

### State and parameter queries

Queries return properties of an existing object, sizes and results of earlier work.

| Arguments | Purpose and use |
| --- | --- |
| `dnsrec`, `idx`, `name`, `qtype`, `qclass` | Idx selects a question in dnsrec. Query_get returns its name, type, and class through output pointers; set_name reads a new name. |
| `channel`, `node`, `service`, `addr`, `addrlen`, `family`, `sa`, `salen`, `flags` | Channel performs lookup by node/name, service, or address addr/sa. Family selects the address family; addrlen/salen gives the address size in bytes. Flags controls getnameinfo. |
| `hints`, `callback`, `arg`, `host` | Hints constrains getaddrinfo results. Callback receives the asynchronous result with arg; gethostbyname_file returns host directly through a pointer. |

- [`net\dns\ares_dns_record_query_get`](../../docs/core_catalog/bindings/net.lm2#L4644)

  Get the data about the query at the provided index.

  **Result:** ARES_SUCCESS on success

  **Call shape [`ares_dns_record_query_get`](../../docs/core_catalog/bindings/net.lm2#L4644):**

  ```lm2
  net\dns\cares\ares_dns_record_query_get(input_dnsrec input_idx input_name input_qtype input_qclass)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ares_dns_record.h:687](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L687) · [ares_dns_record.h:698](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L698)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_feb5df27859f4cd1).

- [`net\dns\ares_dns_record_query_set_name`](../../docs/core_catalog/bindings/net.lm2#L5432)

  Replace the question name with a new name. This may be used when performing a search with aliases.

  **Result:** ARES_SUCCESS on success

  **Call shape [`ares_dns_record_query_set_name`](../../docs/core_catalog/bindings/net.lm2#L5432):**

  ```lm2
  net\dns\cares\ares_dns_record_query_set_name(input_dnsrec input_idx input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ares_dns_record.h:654](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L654) · [ares_dns_record.h:665](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L665)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_7b3036322d12205c).

- [`net\dns\ares_getaddrinfo`](../../docs/core_catalog/bindings/net.lm2#L5169)

  **Call shape [`ares_getaddrinfo`](../../docs/core_catalog/bindings/net.lm2#L5169):**

  ```lm2
  net\dns\cares\ares_getaddrinfo(input_channel input_node input_service input_hints input_callback input_arg)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ares.h:551](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L551)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_15f3c8db47e42d04).

- [`net\dns\ares_gethostbyaddr`](../../docs/core_catalog/bindings/net.lm2#L5279)

  **Call shape [`ares_gethostbyaddr`](../../docs/core_catalog/bindings/net.lm2#L5279):**

  ```lm2
  net\dns\cares\ares_gethostbyaddr(input_channel input_addr input_addrlen input_family input_callback input_arg)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ares.h:895](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L895)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_89577fdb87e71175).

- [`net\dns\ares_gethostbyname`](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_8b4dcaf574db13d7)

  **Call form `ares_gethostbyname`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  Source: [ares.h:887](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L887)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_8b4dcaf574db13d7).

- [`net\dns\ares_gethostbyname_file`](../../docs/core_catalog/bindings/net.lm2#L5125)

  **Call shape [`ares_gethostbyname_file`](../../docs/core_catalog/bindings/net.lm2#L5125):**

  ```lm2
  net\dns\cares\ares_gethostbyname_file(input_channel input_name input_family input_host)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ares.h:891](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L891)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_029ba1da4ebb3bdf).

- [`net\dns\ares_getnameinfo`](../../docs/core_catalog/bindings/net.lm2#L5248)

  **Call shape [`ares_getnameinfo`](../../docs/core_catalog/bindings/net.lm2#L5248):**

  ```lm2
  net\dns\cares\ares_getnameinfo(input_channel input_sa input_salen input_flags input_callback input_arg)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ares.h:899](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L899)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_e9c711fad2fb8f29).

### Settings and callbacks

Settings control subsequent work; a callback connects an event to an application handler.

`dnsrec` is the DNS record; `idx` selects a question in its array, and `qtype` sets that question’s new type.

- [`net\dns\ares_dns_record_query_set_type`](../../docs/core_catalog/bindings/net.lm2#L5416)

  Replace the question type with a different type. This may be used when needing to query more than one address class (e.g. A and AAAA)

  **Result:** ARES_SUCCESS on success

  **Call shape [`ares_dns_record_query_set_type`](../../docs/core_catalog/bindings/net.lm2#L5416):**

  ```lm2
  net\dns\cares\ares_dns_record_query_set_type(input_dnsrec input_idx input_qtype)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ares_dns_record.h:669](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L669) · [ares_dns_record.h:677](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L677)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_e1adc67dd016803f).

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

- [`net\dns\ares_dns_addr_to_ptr`](../../docs/core_catalog/bindings/net.lm2#L4489)

  Convert an ip address into the PTR format for in-addr.arpa or in6.arpa

  **Result:** String representing PTR, use ares_free_string() to free

  **Call shape [`ares_dns_addr_to_ptr`](../../docs/core_catalog/bindings/net.lm2#L4489):**

  ```lm2
  net\dns\cares\ares_dns_addr_to_ptr(input_addr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ares_dns_record.h:500](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L500) · [ares_dns_record.h:505](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L505)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_95809b6660a7f8f9).

- [`net\dns\ares_dns_class_fromstr`](../../docs/core_catalog/bindings/net.lm2#L5321)

  Convert DNS class name as string to ares_dns_class_t

  **Result:** ARES_TRUE on success

  **Call shape [`ares_dns_class_fromstr`](../../docs/core_catalog/bindings/net.lm2#L5321):**

  ```lm2
  net\dns\cares\ares_dns_class_fromstr(input_qclass input_str)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ares_dns_record.h:461](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L461) · [ares_dns_record.h:467](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L467)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_61f2a9a5a248f604).

- [`net\dns\ares_dns_class_tostr`](../../docs/core_catalog/bindings/net.lm2#L4255)

  String representation of DNS Class

  **Result:** string

  **Call shape [`ares_dns_class_tostr`](../../docs/core_catalog/bindings/net.lm2#L4255):**

  ```lm2
  net\dns\cares\ares_dns_class_tostr(input_qclass)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ares_dns_record.h:433](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L433) · [ares_dns_record.h:438](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L438)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_879a54335204b2d6).

- [`net\dns\ares_dns_opcode_tostr`](../../docs/core_catalog/bindings/net.lm2#L4267)

  String representation of DNS OpCode

  **Result:** string

  **Call shape [`ares_dns_opcode_tostr`](../../docs/core_catalog/bindings/net.lm2#L4267):**

  ```lm2
  net\dns\cares\ares_dns_opcode_tostr(input_opcode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ares_dns_record.h:440](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L440) · [ares_dns_record.h:445](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L445)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_98de33338fcca3e0).

- [`net\dns\ares_dns_parse`](../../docs/core_catalog/bindings/net.lm2#L4928)

  Parse a complete DNS message.

  **Result:** ARES_SUCCESS on success

  **Call shape [`ares_dns_parse`](../../docs/core_catalog/bindings/net.lm2#L4928):**

  ```lm2
  net\dns\cares\ares_dns_parse(input_buf input_buf_len input_flags input_dnsrec)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ares_dns_record.h:1079](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L1079) · [ares_dns_record.h:1088](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L1088)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_9b15b418c478e2b5).

- [`net\dns\ares_dns_pton`](../../docs/core_catalog/bindings/net.lm2#L4873)

  Convert any valid ip address (ipv4 or ipv6) into struct ares_addr and return the starting pointer of the network byte order address and the length of the address (4 or 16).

  **Result:** Pointer to start of binary address or NULL on error.

  **Call shape [`ares_dns_pton`](../../docs/core_catalog/bindings/net.lm2#L4873):**

  ```lm2
  net\dns\cares\ares_dns_pton(input_ipaddr input_addr input_out_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ares_dns_record.h:487](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L487) · [ares_dns_record.h:497](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L497)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_96d1bd314071e312).

- [`net\dns\ares_dns_rcode_tostr`](../../docs/core_catalog/bindings/net.lm2#L4279)

  Convert DNS response code as string to from ares_dns_rcode_t

  **Result:** ARES_TRUE on success

  **Call shape [`ares_dns_rcode_tostr`](../../docs/core_catalog/bindings/net.lm2#L4279):**

  ```lm2
  net\dns\cares\ares_dns_rcode_tostr(input_rcode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ares_dns_record.h:480](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L480) · [ares_dns_record.h:485](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L485)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_1ad890c4da890955).

- [`net\dns\ares_dns_rec_type_fromstr`](../../docs/core_catalog/bindings/net.lm2#L5335)

  Convert DNS record type as string to ares_dns_rec_type_t

  **Result:** ARES_TRUE on success

  **Call shape [`ares_dns_rec_type_fromstr`](../../docs/core_catalog/bindings/net.lm2#L5335):**

  ```lm2
  net\dns\cares\ares_dns_rec_type_fromstr(input_qtype input_str)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ares_dns_record.h:470](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L470) · [ares_dns_record.h:476](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L476)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_b3d075c874774e31).

- [`net\dns\ares_dns_rec_type_tostr`](../../docs/core_catalog/bindings/net.lm2#L4291)

  String representation of DNS Record Type

  **Result:** string

  **Call shape [`ares_dns_rec_type_tostr`](../../docs/core_catalog/bindings/net.lm2#L4291):**

  ```lm2
  net\dns\cares\ares_dns_rec_type_tostr(input_type)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ares_dns_record.h:426](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L426) · [ares_dns_record.h:431](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L431)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_49cb5484744d2db5).

- [`net\dns\ares_dns_record_duplicate`](../../docs/core_catalog/bindings/net.lm2#L4421)

  Duplicate a complete DNS message. This does not copy internal members (such as the ttl decrement capability).

  **Result:** duplicated DNS record object, or NULL on out of memory.

  **Call shape [`ares_dns_record_duplicate`](../../docs/core_catalog/bindings/net.lm2#L4421):**

  ```lm2
  net\dns\cares\ares_dns_record_duplicate(input_dnsrec)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ares_dns_record.h:1104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L1104) · [ares_dns_record.h:1111](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L1111)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_e2c34a778b222905).

- [`net\dns\ares_dns_record_rr_add`](../../docs/core_catalog/bindings/net.lm2#L5690)

  Add a Resource Record to the DNS Record.

  **Result:** ARES_SUCCESS on success

  **Call shape [`ares_dns_record_rr_add`](../../docs/core_catalog/bindings/net.lm2#L5690):**

  ```lm2
  net\dns\cares\ares_dns_record_rr_add(input_rr_out input_dnsrec input_sect input_name input_type input_rclass input_ttl)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ares_dns_record.h:712](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L712) · [ares_dns_record.h:725](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L725)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_78cd562107992c9e).

- [`net\dns\ares_dns_record_rr_cnt`](../../docs/core_catalog/bindings/net.lm2#L4658)

  Get the count of Resource Records in the provided section

  **Result:** count of resource records.

  **Call shape [`ares_dns_record_rr_cnt`](../../docs/core_catalog/bindings/net.lm2#L4658):**

  ```lm2
  net\dns\cares\ares_dns_record_rr_cnt(input_dnsrec input_sect)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ares_dns_record.h:702](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L702) · [ares_dns_record.h:708](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L708)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_93fa1976bf4969f0).

- [`net\dns\ares_dns_record_rr_del`](../../docs/core_catalog/bindings/net.lm2#L5351)

  Remove the resource record based on the section and index

  **Result:** ARES_SUCCESS on success, otherwise an error code.

  **Call shape [`ares_dns_record_rr_del`](../../docs/core_catalog/bindings/net.lm2#L5351):**

  ```lm2
  net\dns\cares\ares_dns_record_rr_del(input_dnsrec input_sect input_idx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ares_dns_record.h:753](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L753) · [ares_dns_record.h:760](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L760)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_358a6f7ab279bd96).

- [`net\dns\ares_dns_rr_add_abin`](../../docs/core_catalog/bindings/net.lm2#L5517)

  Add binary array value (ABINP) data for specified resource record and key. Can only be used on keys with datatype ARES_DATATYPE_ABINP. The value will Be added as the last element in the array.

  **Result:** ARES_SUCCESS on success

  **Call shape [`ares_dns_rr_add_abin`](../../docs/core_catalog/bindings/net.lm2#L5517):**

  ```lm2
  net\dns\cares\ares_dns_rr_add_abin(input_dns_rr input_key input_val input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ares_dns_record.h:879](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L879) · [ares_dns_record.h:889](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L889)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_6da5cbfe3dd8e37a).

- [`net\dns\ares_dns_rr_del_abin`](../../docs/core_catalog/bindings/net.lm2#L5599)

  Delete binary array value (ABINP) data for specified resource record and key by specified index. Can only be used on keys with datatype ARES_DATATYPE_ABINP. The value at the index will be deleted.

  **Result:** ARES_SUCCESS on success

  **Call shape [`ares_dns_rr_del_abin`](../../docs/core_catalog/bindings/net.lm2#L5599):**

  ```lm2
  net\dns\cares\ares_dns_rr_del_abin(input_dns_rr input_key input_idx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ares_dns_record.h:894](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L894) · [ares_dns_record.h:903](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L903)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_a4e765215250b1c0).

- [`net\dns\ares_dns_rr_del_opt_byid`](../../docs/core_catalog/bindings/net.lm2#L5482)

  Delete the option for the RR by id

  **Result:** ARES_SUCCESS if removed, ARES_ENOTFOUND if not found

  **Call shape [`ares_dns_rr_del_opt_byid`](../../docs/core_catalog/bindings/net.lm2#L5482):**

  ```lm2
  net\dns\cares\ares_dns_rr_del_opt_byid(input_dns_rr input_key input_opt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ares_dns_record.h:922](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L922) · [ares_dns_record.h:929](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L929)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_777c43a0f5fc5d04).

- [`net\dns\ares_dns_rr_key_datatype`](../../docs/core_catalog/bindings/net.lm2#L4303)

  Retrieve the datatype associated with a Resource Record key.

  **Result:** datatype

  **Call shape [`ares_dns_rr_key_datatype`](../../docs/core_catalog/bindings/net.lm2#L4303):**

  ```lm2
  net\dns\cares\ares_dns_rr_key_datatype(input_key)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ares_dns_record.h:540](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L540) · [ares_dns_record.h:546](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L546)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_f99422192939846c).

- [`net\dns\ares_dns_rr_key_to_rec_type`](../../docs/core_catalog/bindings/net.lm2#L4314)

  Retrieve the DNS Resource Record type associated with a Resource Record key.

  **Result:** DNS Resource Record Type

  **Call shape [`ares_dns_rr_key_to_rec_type`](../../docs/core_catalog/bindings/net.lm2#L4314):**

  ```lm2
  net\dns\cares\ares_dns_rr_key_to_rec_type(input_key)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ares_dns_record.h:548](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L548) · [ares_dns_record.h:554](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L554)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_e0cb70d9a0b6cc87).

- [`net\dns\ares_dns_rr_key_tostr`](../../docs/core_catalog/bindings/net.lm2#L4325)

  String representation of DNS Resource Record Parameter

  **Result:** string

  **Call shape [`ares_dns_rr_key_tostr`](../../docs/core_catalog/bindings/net.lm2#L4325):**

  ```lm2
  net\dns\cares\ares_dns_rr_key_tostr(input_key)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ares_dns_record.h:447](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L447) · [ares_dns_record.h:452](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L452)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_c128aed7d890fa57).

- [`net\dns\ares_dns_section_tostr`](../../docs/core_catalog/bindings/net.lm2#L4337)

  String representation of DNS Resource Record section

  **Result:** string

  **Call shape [`ares_dns_section_tostr`](../../docs/core_catalog/bindings/net.lm2#L4337):**

  ```lm2
  net\dns\cares\ares_dns_section_tostr(input_section)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ares_dns_record.h:454](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L454) · [ares_dns_record.h:459](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L459)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_a83a786e726ddfe5).

- [`net\dns\ares_dns_write`](../../docs/core_catalog/bindings/net.lm2#L4623)

  Write a complete DNS message

  **Result:** ARES_SUCCESS on success

  **Call shape [`ares_dns_write`](../../docs/core_catalog/bindings/net.lm2#L4623):**

  ```lm2
  net\dns\cares\ares_dns_write(input_dnsrec input_buf input_buf_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ares_dns_record.h:1092](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L1092) · [ares_dns_record.h:1100](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L1100)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_9ee4bebf729fdf66).

- [`net\dns\ares_parse_a_reply`](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_444979bf6982a56c)

  * Parse the buffer, starting at *abuf and of length alen bytes, previously * obtained from an ares_search call. Put the results in *host, if nonnull. * Also, if addrttls is nonnull, put up to *naddrttls IPv4 addresses along with * their TTLs in that array, and set *naddrttls to the number of addresses * so written.

  **Call form `ares_parse_a_reply`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  Source: [ares.h:1098](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1098) · [ares.h:1106](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1106)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_444979bf6982a56c).

- [`net\dns\ares_parse_aaaa_reply`](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_ff85b05e2a514ba7)

  **Call form `ares_parse_aaaa_reply`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  Source: [ares.h:1110](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1110)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_ff85b05e2a514ba7).

- [`net\dns\ares_parse_caa_reply`](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_4e93763143f1ac53)

  **Call form `ares_parse_caa_reply`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  Source: [ares.h:1114](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1114)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_4e93763143f1ac53).

- [`net\dns\ares_parse_mx_reply`](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_2d2e1fe3150272c1)

  **Call form `ares_parse_mx_reply`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  Source: [ares.h:1127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1127)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_2d2e1fe3150272c1).

- [`net\dns\ares_parse_naptr_reply`](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_865b1ce5110a50f5)

  **Call form `ares_parse_naptr_reply`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  Source: [ares.h:1136](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1136)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_865b1ce5110a50f5).

- [`net\dns\ares_parse_ns_reply`](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_d8c54d3ac76afb16)

  **Call form `ares_parse_ns_reply`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  Source: [ares.h:1121](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1121)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_d8c54d3ac76afb16).

- [`net\dns\ares_parse_ptr_reply`](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_b7ade3b482baad48)

  **Call form `ares_parse_ptr_reply`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  Source: [ares.h:1117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1117)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_b7ade3b482baad48).

- [`net\dns\ares_parse_soa_reply`](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_fc4340bd09fcf4f5)

  **Call form `ares_parse_soa_reply`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  Source: [ares.h:1139](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1139)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_fc4340bd09fcf4f5).

- [`net\dns\ares_parse_srv_reply`](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_944c47b59f462df1)

  **Call form `ares_parse_srv_reply`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  Source: [ares.h:1124](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1124)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_944c47b59f462df1).

- [`net\dns\ares_parse_txt_reply`](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_905a01a7abffc3f0)

  **Call form `ares_parse_txt_reply`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  Source: [ares.h:1130](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1130)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_905a01a7abffc3f0).

- [`net\dns\ares_parse_txt_reply_ext`](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_5731d24b8dfd6562)

  **Call form `ares_parse_txt_reply_ext`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  Source: [ares.h:1133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1133)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_5731d24b8dfd6562).

- [`net\dns\ares_parse_uri_reply`](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_c9145241c3e6e291)

  **Call form `ares_parse_uri_reply`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  Source: [ares.h:1142](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1142)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_c9145241c3e6e291).

### State and parameter queries

Queries return properties of an existing object, sizes and results of earlier work.

| Arguments | Purpose and use |
| --- | --- |
| `dnsrec`, `dns_rr`, `rr`, `sect`, `idx`, `key`, `opt`, `type` | Dnsrec holds a message, dns_rr/rr an individual record. Sect/idx selects a record, key a field; opt or idx selects a field option. Type selects the record type whose keys are queried. |
| `len`, `val`, `val_len`, `cnt` | Len/val_len receives the binary value’s byte size; val receives the option-data pointer. Cnt receives the key count returned by get_keys. Getter data belongs to the record. |

- [`net\dns\ares_dns_opt_get_datatype`](../../docs/core_catalog/bindings/net.lm2#L4564)

  The options/parameters extensions to some RRs can be somewhat opaque, this is a helper to return the best match for a datatype for interpreting the option record.

  **Result:** Datatype

  **Call shape [`ares_dns_opt_get_datatype`](../../docs/core_catalog/bindings/net.lm2#L4564):**

  ```lm2
  net\dns\cares\ares_dns_opt_get_datatype(input_key input_opt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ares_dns_record.h:508](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L508) · [ares_dns_record.h:517](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L517)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_5e31b73e9347383e).

- [`net\dns\ares_dns_opt_get_name`](../../docs/core_catalog/bindings/net.lm2#L4578)

  The options/parameters extensions to some RRs can be somewhat opaque, this is a helper to return the name if the option is known.

  **Result:** name, or NULL if not known.

  **Call shape [`ares_dns_opt_get_name`](../../docs/core_catalog/bindings/net.lm2#L4578):**

  ```lm2
  net\dns\cares\ares_dns_opt_get_name(input_key input_opt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ares_dns_record.h:519](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L519) · [ares_dns_record.h:526](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L526)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_540c65abe4f2515c).

- [`net\dns\ares_dns_record_get_flags`](../../docs/core_catalog/bindings/net.lm2#L4403)

  Get the DNS Record Flags

  **Result:** One or more \ares_dns_flags_t

  **Call shape [`ares_dns_record_get_flags`](../../docs/core_catalog/bindings/net.lm2#L4403):**

  ```lm2
  net\dns\cares\ares_dns_record_get_flags(input_dnsrec)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ares_dns_record.h:616](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L616) · [ares_dns_record.h:622](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L622)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_2d64466ec580d39c).

- [`net\dns\ares_dns_record_get_id`](../../docs/core_catalog/bindings/net.lm2#L4410)

  Get the DNS Query ID

  **Result:** DNS query id

  **Call shape [`ares_dns_record_get_id`](../../docs/core_catalog/bindings/net.lm2#L4410):**

  ```lm2
  net\dns\cares\ares_dns_record_get_id(input_dnsrec)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ares_dns_record.h:599](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L599) · [ares_dns_record.h:605](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L605)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_fbe2e96ca80ea351).

- [`net\dns\ares_dns_record_get_opcode`](../../docs/core_catalog/bindings/net.lm2#L4381)

  Get the DNS Record OpCode

  **Result:** opcode

  **Call shape [`ares_dns_record_get_opcode`](../../docs/core_catalog/bindings/net.lm2#L4381):**

  ```lm2
  net\dns\cares\ares_dns_record_get_opcode(input_dnsrec)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ares_dns_record.h:624](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L624) · [ares_dns_record.h:630](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L630)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_25afe6be428f43fe).

- [`net\dns\ares_dns_record_get_rcode`](../../docs/core_catalog/bindings/net.lm2#L4392)

  Get the DNS Record RCode

  **Result:** rcode

  **Call shape [`ares_dns_record_get_rcode`](../../docs/core_catalog/bindings/net.lm2#L4392):**

  ```lm2
  net\dns\cares\ares_dns_record_get_rcode(input_dnsrec)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ares_dns_record.h:632](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L632) · [ares_dns_record.h:638](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L638)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_11b9d00c9dbfb9d6).

- [`net\dns\ares_dns_record_rr_get`](../../docs/core_catalog/bindings/net.lm2#L5366)

  Fetch a writable resource record based on the section and index.

  **Result:** NULL on misuse, otherwise a writable pointer to the resource record

  **Call shape [`ares_dns_record_rr_get`](../../docs/core_catalog/bindings/net.lm2#L5366):**

  ```lm2
  net\dns\cares\ares_dns_record_rr_get(input_dnsrec input_sect input_idx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ares_dns_record.h:730](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L730) · [ares_dns_record.h:737](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L737)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_7945c9ae1a81faf1).

- [`net\dns\ares_dns_record_rr_get_const`](../../docs/core_catalog/bindings/net.lm2#L4674)

  Fetch a non-writeable resource record based on the section and index.

  **Result:** NULL on misuse, otherwise a const pointer to the resource record

  **Call shape [`ares_dns_record_rr_get_const`](../../docs/core_catalog/bindings/net.lm2#L4674):**

  ```lm2
  net\dns\cares\ares_dns_record_rr_get_const(input_dnsrec input_sect input_idx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ares_dns_record.h:741](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L741) · [ares_dns_record.h:749](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L749)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_c2cd2732de18ff7f).

- [`net\dns\ares_dns_rr_get_abin`](../../docs/core_catalog/bindings/net.lm2#L4856)

  Retrieve a pointer to the binary array data from the specified index. Can only be used on keys with datatype ARES_DATATYPE_ABINP. If ABINP, the data is guaranteed to have a NULL terminator which is NOT included in the length. If want all array membersconcatenated, may use ares_dns_rr_get_bin() instead.

  **Result:** pointer binary data or NULL on error

  **Call shape [`ares_dns_rr_get_abin`](../../docs/core_catalog/bindings/net.lm2#L4856):**

  ```lm2
  net\dns\cares\ares_dns_rr_get_abin(input_dns_rr input_key input_idx input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ares_dns_record.h:1017](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L1017) · [ares_dns_record.h:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L1030)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_8fbd989b9fbc671a).

- [`net\dns\ares_dns_rr_get_abin_cnt`](../../docs/core_catalog/bindings/net.lm2#L4794)

  Retrieve the count of the array of stored binary values. Can only be used on keys with datatype ARES_DATATYPE_ABINP.

  **Result:** count of values

  **Call shape [`ares_dns_rr_get_abin_cnt`](../../docs/core_catalog/bindings/net.lm2#L4794):**

  ```lm2
  net\dns\cares\ares_dns_rr_get_abin_cnt(input_dns_rr input_key)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ares_dns_record.h:1007](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L1007) · [ares_dns_record.h:1014](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L1014)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_8a052f9607f2f9ec).

- [`net\dns\ares_dns_rr_get_addr`](../../docs/core_catalog/bindings/net.lm2#L4754)

  Retrieve a pointer to the ipv4 address. Can only be used on keys with datatype ARES_DATATYPE_INADDR.

  **Result:** pointer to ipv4 address or NULL on error

  **Call shape [`ares_dns_rr_get_addr`](../../docs/core_catalog/bindings/net.lm2#L4754):**

  ```lm2
  net\dns\cares\ares_dns_rr_get_addr(input_dns_rr input_key)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ares_dns_record.h:933](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L933) · [ares_dns_record.h:941](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L941)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_2204be01d024ac10).

- [`net\dns\ares_dns_rr_get_addr6`](../../docs/core_catalog/bindings/net.lm2#L4741)

  Retrieve a pointer to the ipv6 address. Can only be used on keys with datatype ARES_DATATYPE_INADDR6.

  **Result:** pointer to ipv6 address or NULL on error

  **Call shape [`ares_dns_rr_get_addr6`](../../docs/core_catalog/bindings/net.lm2#L4741):**

  ```lm2
  net\dns\cares\ares_dns_rr_get_addr6(input_dns_rr input_key)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ares_dns_record.h:943](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L943) · [ares_dns_record.h:951](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L951)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_d0a7c50d45265781).

- [`net\dns\ares_dns_rr_get_bin`](../../docs/core_catalog/bindings/net.lm2#L4713)

  Retrieve a pointer to the binary data. Can only be used on keys with datatype ARES_DATATYPE_BIN, ARES_DATATYPE_BINP, or ARES_DATATYPE_ABINP. If BINP or ABINP, the data is guaranteed to have a NULL terminator which is NOT included in the length.

  **Result:** pointer binary data or NULL on error

  **Call shape [`ares_dns_rr_get_bin`](../../docs/core_catalog/bindings/net.lm2#L4713):**

  ```lm2
  net\dns\cares\ares_dns_rr_get_bin(input_dns_rr input_key input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ares_dns_record.h:993](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L993) · [ares_dns_record.h:1004](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L1004)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_c8514c8a7bc40dc7).

- [`net\dns\ares_dns_rr_get_class`](../../docs/core_catalog/bindings/net.lm2#L4444)

  Retrieve the resource record class

  **Result:** class

  **Call shape [`ares_dns_rr_get_class`](../../docs/core_catalog/bindings/net.lm2#L4444):**

  ```lm2
  net\dns\cares\ares_dns_rr_get_class(input_rr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ares_dns_record.h:779](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L779) · [ares_dns_record.h:784](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L784)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_1a51fa52f61f403b).

- [`net\dns\ares_dns_rr_get_keys`](../../docs/core_catalog/bindings/net.lm2#L4549)

  Retrieve a list of Resource Record keys that can be set or retrieved for the Resource record type.

  **Result:** array of keys associated with Resource Record

  **Call shape [`ares_dns_rr_get_keys`](../../docs/core_catalog/bindings/net.lm2#L4549):**

  ```lm2
  net\dns\cares\ares_dns_rr_get_keys(input_type input_cnt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ares_dns_record.h:530](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L530) · [ares_dns_record.h:538](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L538)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_85f538d133a7931c).

- [`net\dns\ares_dns_rr_get_name`](../../docs/core_catalog/bindings/net.lm2#L4466)

  Retrieve the resource record Name/Hostname

  **Result:** Name

  **Call shape [`ares_dns_rr_get_name`](../../docs/core_catalog/bindings/net.lm2#L4466):**

  ```lm2
  net\dns\cares\ares_dns_rr_get_name(input_rr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ares_dns_record.h:765](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L765) · [ares_dns_record.h:770](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L770)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_4868370ad7e232c1).

- [`net\dns\ares_dns_rr_get_opt`](../../docs/core_catalog/bindings/net.lm2#L4836)

  Retrieve the option for the RR by index.

  **Result:** option key/id on success, 65535 on misuse.

  **Call shape [`ares_dns_rr_get_opt`](../../docs/core_catalog/bindings/net.lm2#L4836):**

  ```lm2
  net\dns\cares\ares_dns_rr_get_opt(input_dns_rr input_key input_idx input_val input_val_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ares_dns_record.h:1043](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L1043) · [ares_dns_record.h:1057](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L1057)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_f9aed0058419a873).

- [`net\dns\ares_dns_rr_get_opt_byid`](../../docs/core_catalog/bindings/net.lm2#L4695)

  Retrieve the option for the RR by the option key/id.

  **Result:** ARES_TRUE on success, ARES_FALSE on misuse.

  **Call shape [`ares_dns_rr_get_opt_byid`](../../docs/core_catalog/bindings/net.lm2#L4695):**

  ```lm2
  net\dns\cares\ares_dns_rr_get_opt_byid(input_dns_rr input_key input_opt input_val input_val_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ares_dns_record.h:1060](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L1060) · [ares_dns_record.h:1073](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L1073)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_68caaf0ae8f9f305).

- [`net\dns\ares_dns_rr_get_opt_cnt`](../../docs/core_catalog/bindings/net.lm2#L4802)

  Retrieve the number of options stored for the RR.

  **Result:** count, or 0 if none.

  **Call shape [`ares_dns_rr_get_opt_cnt`](../../docs/core_catalog/bindings/net.lm2#L4802):**

  ```lm2
  net\dns\cares\ares_dns_rr_get_opt_cnt(input_dns_rr input_key)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ares_dns_record.h:1034](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L1034) · [ares_dns_record.h:1040](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L1040)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_70f991f790b56231).

- [`net\dns\ares_dns_rr_get_str`](../../docs/core_catalog/bindings/net.lm2#L4728)

  Retrieve a pointer to the string. Can only be used on keys with datatype ARES_DATATYPE_STR and ARES_DATATYPE_NAME.

  **Result:** pointer string or NULL on error

  **Call shape [`ares_dns_rr_get_str`](../../docs/core_catalog/bindings/net.lm2#L4728):**

  ```lm2
  net\dns\cares\ares_dns_rr_get_str(input_dns_rr input_key)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ares_dns_record.h:953](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L953) · [ares_dns_record.h:960](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L960)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_a4adb4b74aeb9a31).

- [`net\dns\ares_dns_rr_get_ttl`](../../docs/core_catalog/bindings/net.lm2#L4477)

  Retrieve the resource record TTL

  **Result:** TTL

  **Call shape [`ares_dns_rr_get_ttl`](../../docs/core_catalog/bindings/net.lm2#L4477):**

  ```lm2
  net\dns\cares\ares_dns_rr_get_ttl(input_rr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ares_dns_record.h:786](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L786) · [ares_dns_record.h:791](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L791)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_4226932c0c050588).

- [`net\dns\ares_dns_rr_get_type`](../../docs/core_catalog/bindings/net.lm2#L4455)

  Retrieve the resource record type

  **Result:** type

  **Call shape [`ares_dns_rr_get_type`](../../docs/core_catalog/bindings/net.lm2#L4455):**

  ```lm2
  net\dns\cares\ares_dns_rr_get_type(input_rr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ares_dns_record.h:772](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L772) · [ares_dns_record.h:777](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L777)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_f70f85b99395bb80).

- [`net\dns\ares_dns_rr_get_u16`](../../docs/core_catalog/bindings/net.lm2#L4780)

  Retrieve an 16bit unsigned integer. Can only be used on keys with datatype ARES_DATATYPE_U16.

  **Result:** 16bit unsigned integer

  **Call shape [`ares_dns_rr_get_u16`](../../docs/core_catalog/bindings/net.lm2#L4780):**

  ```lm2
  net\dns\cares\ares_dns_rr_get_u16(input_dns_rr input_key)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ares_dns_record.h:973](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L973) · [ares_dns_record.h:980](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L980)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_68cb4a1d8764fbf1).

- [`net\dns\ares_dns_rr_get_u32`](../../docs/core_catalog/bindings/net.lm2#L4815)

  Retrieve an 32bit unsigned integer. Can only be used on keys with datatype ARES_DATATYPE_U32.

  **Result:** 32bit unsigned integer

  **Call shape [`ares_dns_rr_get_u32`](../../docs/core_catalog/bindings/net.lm2#L4815):**

  ```lm2
  net\dns\cares\ares_dns_rr_get_u32(input_dns_rr input_key)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ares_dns_record.h:983](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L983) · [ares_dns_record.h:990](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L990)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_93ce5fc85bf98ea8).

- [`net\dns\ares_dns_rr_get_u8`](../../docs/core_catalog/bindings/net.lm2#L4767)

  Retrieve an 8bit unsigned integer. Can only be used on keys with datatype ARES_DATATYPE_U8.

  **Result:** 8bit unsigned integer

  **Call shape [`ares_dns_rr_get_u8`](../../docs/core_catalog/bindings/net.lm2#L4767):**

  ```lm2
  net\dns\cares\ares_dns_rr_get_u8(input_dns_rr input_key)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ares_dns_record.h:963](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L963) · [ares_dns_record.h:970](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L970)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_4fdc58ba6fd48bd9).

### State preparation and reset

Creation and initialization prepare working state; reset returns it to the starting point of the selected protocol.

`dnsrec`, `id`, `flags`, `opcode`, `rcode` — Dnsrec receives a new DNS message. Id, flags, opcode, and rcode sets its header: identifier, flags, operation, and response code.

- [`net\dns\ares_dns_record_create`](../../docs/core_catalog/bindings/net.lm2#L5665)

  Create a new DNS record object

  **Result:** ARES_SUCCESS on success

  **Call shape [`ares_dns_record_create`](../../docs/core_catalog/bindings/net.lm2#L5665):**

  ```lm2
  net\dns\cares\ares_dns_record_create(input_dnsrec input_id input_flags input_opcode input_rcode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ares_dns_record.h:575](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L575) · [ares_dns_record.h:587](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L587)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_d7c7020a8feffb51).

### Completion and release

Completion operations close an exchange or release resources owned by an object.

`dnsrec` is the DNS record that destroy releases along with its owned data.

- [`net\dns\ares_dns_record_destroy`](../../docs/core_catalog/bindings/net.lm2#L5791)

  Destroy a DNS record object

  **Call shape [`ares_dns_record_destroy`](../../docs/core_catalog/bindings/net.lm2#L5791):**

  ```lm2
  net\dns\cares\ares_dns_record_destroy(input_dnsrec)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ares_dns_record.h:593](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L593) · [ares_dns_record.h:597](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L597)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_3a08efdb6d63d01c).

### Settings and callbacks

Settings control subsequent work; a callback connects an event to an application handler.

| Arguments | Purpose and use |
| --- | --- |
| `dnsrec`, `id`, `dns_rr`, `key`, `opt` | Set_id changes the dnsrec message ID. Other setters select key in dns_rr; set_opt also selects option ID opt. |
| `addr`, `val`, `len`, `val_len` | Addr/val is the new field value: an address, string, number, or binary data. Len/val_len specifies the binary-data length in bytes. |

- [`net\dns\ares_dns_record_set_id`](../../docs/core_catalog/bindings/net.lm2#L5399)

  Overwrite the DNS query id

  **Result:** ARES_TRUE on success, ARES_FALSE on usage error

  **Call shape [`ares_dns_record_set_id`](../../docs/core_catalog/bindings/net.lm2#L5399):**

  ```lm2
  net\dns\cares\ares_dns_record_set_id(input_dnsrec input_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ares_dns_record.h:607](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L607) · [ares_dns_record.h:613](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L613)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_94a9d522015c7d62).

- [`net\dns\ares_dns_rr_set_addr`](../../docs/core_catalog/bindings/net.lm2#L5466)

  Set ipv4 address data type for specified resource record and key. Can only be used on keys with datatype ARES_DATATYPE_INADDR

  **Result:** ARES_SUCCESS on success

  **Call shape [`ares_dns_rr_set_addr`](../../docs/core_catalog/bindings/net.lm2#L5466):**

  ```lm2
  net\dns\cares\ares_dns_rr_set_addr(input_dns_rr input_key input_addr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ares_dns_record.h:793](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L793) · [ares_dns_record.h:801](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L801)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_ea14c86843b97f38).

- [`net\dns\ares_dns_rr_set_addr6`](../../docs/core_catalog/bindings/net.lm2#L5565)

  Set ipv6 address data type for specified resource record and key. Can only be used on keys with datatype ARES_DATATYPE_INADDR6

  **Result:** ARES_SUCCESS on success

  **Call shape [`ares_dns_rr_set_addr6`](../../docs/core_catalog/bindings/net.lm2#L5565):**

  ```lm2
  net\dns\cares\ares_dns_rr_set_addr6(input_dns_rr input_key input_addr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ares_dns_record.h:805](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L805) · [ares_dns_record.h:814](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L814)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_e8a43ab044c688a9).

- [`net\dns\ares_dns_rr_set_bin`](../../docs/core_catalog/bindings/net.lm2#L5528)

  Set binary (BIN or BINP) data for specified resource record and key. Can only be used on keys with datatype ARES_DATATYPE_BIN or ARES_DATATYPE_BINP.

  **Result:** ARES_SUCCESS on success

  **Call shape [`ares_dns_rr_set_bin`](../../docs/core_catalog/bindings/net.lm2#L5528):**

  ```lm2
  net\dns\cares\ares_dns_rr_set_bin(input_dns_rr input_key input_val input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ares_dns_record.h:865](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L865) · [ares_dns_record.h:874](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L874)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_6ff1a0624ffafe35).

- [`net\dns\ares_dns_rr_set_opt`](../../docs/core_catalog/bindings/net.lm2#L5548)

  Set the option for the RR

  **Result:** ARES_SUCCESS on success

  **Call shape [`ares_dns_rr_set_opt`](../../docs/core_catalog/bindings/net.lm2#L5548):**

  ```lm2
  net\dns\cares\ares_dns_rr_set_opt(input_dns_rr input_key input_opt input_val input_val_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ares_dns_record.h:907](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L907) · [ares_dns_record.h:916](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L916)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_2f32d2f215d6b02f).

- [`net\dns\ares_dns_rr_set_str`](../../docs/core_catalog/bindings/net.lm2#L5582)

  Set string data for specified resource record and key. Can only be used on keys with datatype ARES_DATATYPE_STR or ARES_DATATYPE_NAME.

  **Result:** ARES_SUCCESS on success

  **Call shape [`ares_dns_rr_set_str`](../../docs/core_catalog/bindings/net.lm2#L5582):**

  ```lm2
  net\dns\cares\ares_dns_rr_set_str(input_dns_rr input_key input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ares_dns_record.h:817](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L817) · [ares_dns_record.h:825](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L825)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_8c8b5e2d0478c77e).

- [`net\dns\ares_dns_rr_set_u16`](../../docs/core_catalog/bindings/net.lm2#L5498)

  Set 16bit unsigned integer for specified resource record and key. Can only be used on keys with datatype ARES_DATATYPE_U16

  **Result:** ARES_SUCCESS on success

  **Call shape [`ares_dns_rr_set_u16`](../../docs/core_catalog/bindings/net.lm2#L5498):**

  ```lm2
  net\dns\cares\ares_dns_rr_set_u16(input_dns_rr input_key input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ares_dns_record.h:841](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L841) · [ares_dns_record.h:849](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L849)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_f1f3015036ab5d79).

- [`net\dns\ares_dns_rr_set_u32`](../../docs/core_catalog/bindings/net.lm2#L5616)

  Set 32bit unsigned integer for specified resource record and key. Can only be used on keys with datatype ARES_DATATYPE_U32

  **Result:** ARES_SUCCESS on success

  **Call shape [`ares_dns_rr_set_u32`](../../docs/core_catalog/bindings/net.lm2#L5616):**

  ```lm2
  net\dns\cares\ares_dns_rr_set_u32(input_dns_rr input_key input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ares_dns_record.h:853](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L853) · [ares_dns_record.h:861](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L861)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_1d710394ee00f7a6).

- [`net\dns\ares_dns_rr_set_u8`](../../docs/core_catalog/bindings/net.lm2#L5449)

  Set 8bit unsigned integer for specified resource record and key. Can only be used on keys with datatype ARES_DATATYPE_U8

  **Result:** ARES_SUCCESS on success

  **Call shape [`ares_dns_rr_set_u8`](../../docs/core_catalog/bindings/net.lm2#L5449):**

  ```lm2
  net\dns\cares\ares_dns_rr_set_u8(input_dns_rr input_key input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ares_dns_record.h:829](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L829) · [ares_dns_record.h:837](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L837)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_394d3770ab292d20).

<a id="purpose-addresses"></a>
## Addresses and names

Conversions distinguish textual names, numeric addresses and structured representations.

| Arguments | Purpose and use |
| --- | --- |
| `encoded`, `abuf`, `alen`, `s`, `enclen` | Encoded points to a name/string inside DNS packet abuf of alen bytes. Expand returns an allocated string through s; enclen receives the byte length of the encoded input. |
| `af`, `src`, `dst`, `size` | Ntop reads binary src and writes text into dst with size-byte capacity. Pton reads text src and writes binary dst; af selects IPv4/IPv6. |
| `host`, `ai` | The hostent or addrinfo object to release with its matching function. |

- [`net\dns\ares_expand_name`](../../docs/core_catalog/bindings/net.lm2#L4909)

  **Call shape [`ares_expand_name`](../../docs/core_catalog/bindings/net.lm2#L4909):**

  ```lm2
  net\dns\cares\ares_expand_name(input_encoded input_abuf input_alen input_s input_enclen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ares.h:973](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L973)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_cdc4f4f22f9795a8).

- [`net\dns\ares_expand_string`](../../docs/core_catalog/bindings/net.lm2#L4891)

  **Call shape [`ares_expand_string`](../../docs/core_catalog/bindings/net.lm2#L4891):**

  ```lm2
  net\dns\cares\ares_expand_string(input_encoded input_abuf input_alen input_s input_enclen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ares.h:977](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L977)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_c486dcf8191f6586).

- [`net\dns\ares_free_hostent`](../../docs/core_catalog/bindings/net.lm2#L4516)

  **Call shape [`ares_free_hostent`](../../docs/core_catalog/bindings/net.lm2#L4516):**

  ```lm2
  net\dns\cares\ares_free_hostent(input_host)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ares.h:1147](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1147)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_68fdf2dc52c98222).

- [`net\dns\ares_freeaddrinfo`](../../docs/core_catalog/bindings/net.lm2#L4498)

  **Call shape [`ares_freeaddrinfo`](../../docs/core_catalog/bindings/net.lm2#L4498):**

  ```lm2
  net\dns\cares\ares_freeaddrinfo(input_ai)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ares.h:556](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L556)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_5f018e78b7c0d450).

- [`net\dns\ares_inet_ntop`](../../docs/core_catalog/bindings/net.lm2#L4965)

  char * inet_ntop(af, src, dst, size) convert a network format address to presentation format.

  **Result:** pointer to presentation format address (`dst'), or NULL (see errno).
  author:
  Paul Vixie, 1996.

  **Call shape [`ares_inet_ntop`](../../docs/core_catalog/bindings/net.lm2#L4965):**

  ```lm2
  net\dns\cares\ares_inet_ntop(input_af input_src input_dst input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [inet_ntop.c:56](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/src/lib/inet_ntop.c#L56) · [ares.h:1199](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1199)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_2a1d5121729b5dcd).

- [`net\dns\ares_inet_pton`](../../docs/core_catalog/bindings/net.lm2#L4947)

  int inet_pton(af, src, dst) convert an address (not a network) from presentation to network format, like POSIX inet_pton(). A "/bits" prefix length denotes a prefix, not an address (RFC 4291 Section 2.3 vs. the address text forms of Section 2.2), and is rejected; dst is always fully written on success (4 bytes for AF_INET, 16 bytes for AF_INET6). For a network with a prefix length, use ares_inet_net_pton().

  **Result:** 1 on success, 0 if src is not a valid address for af (as POSIX
  inet_pton() does for any unparsable input), or -1 with errno set to
  EAFNOSUPPORT if af is not supported.

  **Call shape [`ares_inet_pton`](../../docs/core_catalog/bindings/net.lm2#L4947):**

  ```lm2
  net\dns\cares\ares_inet_pton(input_af input_src input_dst)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [inet_net_pton.c:429](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/src/lib/inet_net_pton.c#L429) · [ares.h:1202](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1202)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_fff5ee4c01044ed1).

<a id="example-capi_fff5ee4c01044ed1"></a>
### Call template: `net\dns\ares_inet_pton`

Convert 127.0.0.1 to four network-order IPv4 bytes [127,0,0,1].

The caller supplies the initialized DATA described below. This template uses existing native resources and buffers, kept alive for the call.

```lm2
Examples:
    usage:
        int: af
        c.lmx_network_extra_cares_readonly_char_0fe7ee42a3: src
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

[LMX example](../../docs/core_catalog/bindings/network_extra_cares.help.lm2#L62) · [LMX test](../../docs/core_catalog/bindings/network_extra_cares.help.lm2#L101)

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

- [`net\dns\ares_cancel`](../../docs/core_catalog/bindings/net.lm2#L5771)

  ares_cancel() cancels all ongoing requests/resolves that might be going on on the given channel. It does NOT kill the channel, use ares_destroy() for that.

  **Call shape [`ares_cancel`](../../docs/core_catalog/bindings/net.lm2#L5771):**

  ```lm2
  net\dns\cares\ares_cancel(input_channel)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ares_cancel.c:29](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/src/lib/ares_cancel.c#L29) · [ares.h:513](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L513)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_83856ee6421bfdc5).

- [`net\dns\ares_dup`](../../docs/core_catalog/bindings/net.lm2#L5629)

  ares_dup() duplicates a channel handle with all its options and returns a new channel handle

  **Call shape [`ares_dup`](../../docs/core_catalog/bindings/net.lm2#L5629):**

  ```lm2
  net\dns\cares\ares_dup(input_dest input_src)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ares_init.c:471](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/src/lib/ares_init.c#L471) · [ares.h:507](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L507)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_15b5ce8c9d6d8513).

- [`net\dns\ares_fds`](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_a0a0c8239d43796e)

  **Call form `ares_fds`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  Source: [ares.h:906](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L906)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_a0a0c8239d43796e).

- [`net\dns\ares_process`](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_86dbe5150ff40109)

  Something interesting happened on the wire, or there was a timeout. See what's up and respond accordingly.

  **Call form `ares_process`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  Source: [ares_process.c:406](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/src/lib/ares_process.c#L406) · [ares.h:918](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L918)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_86dbe5150ff40109).

- [`net\dns\ares_process_fd`](../../docs/core_catalog/bindings/net.lm2#L5046)

  **Call shape [`ares_process_fd`](../../docs/core_catalog/bindings/net.lm2#L5046):**

  ```lm2
  net\dns\cares\ares_process_fd(input_channel input_read_fd input_write_fd)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ares.h:961](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L961)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_3a37d80311d6830f).

- [`net\dns\ares_process_fds`](../../docs/core_catalog/bindings/net.lm2#L5109)

  Process events on multiple file descriptors based on the event mask associated with each file descriptor. Recommended over calling ares_process_fd() multiple times since it would trigger additional logic such as timeout processing on each call.

  **Result:** ARES_ENOMEM on out of memory, ARES_EFORMERR on misuse,
  otherwise ARES_SUCCESS

  **Call shape [`ares_process_fds`](../../docs/core_catalog/bindings/net.lm2#L5109):**

  ```lm2
  net\dns\cares\ares_process_fds(input_channel input_events input_nevents input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ares.h:943](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L943) · [ares.h:957](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L957)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_b34497ee63110d14).

- [`net\dns\ares_process_pending_write`](../../docs/core_catalog/bindings/net.lm2#L5781)

  **Call shape [`ares_process_pending_write`](../../docs/core_catalog/bindings/net.lm2#L5781):**

  ```lm2
  net\dns\cares\ares_process_pending_write(input_channel)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ares.h:546](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L546)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_43e22a64386cf964).

- [`net\dns\ares_queue_active_queries`](../../docs/core_catalog/bindings/net.lm2#L4369)

  Retrieve the total number of active queries pending answers from servers. Some c-ares requests may spawn multiple queries, such as ares_getaddrinfo() when using AF_UNSPEC, which will be reflected in this number.

  **Result:** Number of active queries to servers

  **Call shape [`ares_queue_active_queries`](../../docs/core_catalog/bindings/net.lm2#L4369):**

  ```lm2
  net\dns\cares\ares_queue_active_queries(input_channel)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ares.h:1224](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1224) · [ares.h:1231](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1231)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_699c3c3096d1aba2).

- [`net\dns\ares_queue_wait_empty`](../../docs/core_catalog/bindings/net.lm2#L5294)

  Block until notified that there are no longer any queries in queue, or the specified timeout has expired.

  **Result:** ARES_ENOTIMP if not built with threading support, ARES_ETIMEOUT
  if requested timeout expires, ARES_SUCCESS when queue is empty.

  **Call shape [`ares_queue_wait_empty`](../../docs/core_catalog/bindings/net.lm2#L5294):**

  ```lm2
  net\dns\cares\ares_queue_wait_empty(input_channel input_timeout_ms)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ares_threads.c:550](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/src/lib/util/ares_threads.c#L550) · [ares.h:1211](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1211)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_71af72266a23225e).

- [`net\dns\ares_save_options`](../../docs/core_catalog/bindings/net.lm2#L4592)

  **Call shape [`ares_save_options`](../../docs/core_catalog/bindings/net.lm2#L4592):**

  ```lm2
  net\dns\cares\ares_save_options(input_channel input_options input_optmask)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ares.h:502](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L502)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_7ebe9fafc20a6270).

- [`net\dns\ares_strerror`](../../docs/core_catalog/bindings/net.lm2#L4526)

  **Call shape [`ares_strerror`](../../docs/core_catalog/bindings/net.lm2#L4526):**

  ```lm2
  net\dns\cares\ares_strerror(input_code)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ares.h:1151](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1151)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_62a605ecb60b1bde).

- [`net\dns\ares_threadsafety`](../../docs/core_catalog/bindings/net.lm2#L5701)

  Whether or not the c-ares library was built with threadsafety

  **Result:** ARES_TRUE if built with threadsafety, ARES_FALSE if not

  **Call shape [`ares_threadsafety`](../../docs/core_catalog/bindings/net.lm2#L5701):**

  ```lm2
  net\dns\cares\ares_threadsafety()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [ares.h:1204](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1204) · [ares.h:1208](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1208)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_a168d376a044b0de).

- [`net\dns\ares_timeout`](../../docs/core_catalog/bindings/net.lm2#L4606)

  **Call shape [`ares_timeout`](../../docs/core_catalog/bindings/net.lm2#L4606):**

  ```lm2
  net\dns\cares\ares_timeout(input_channel input_maxtv input_tv)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ares.h:914](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L914)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_aba9e7c6d99a1a4c).

### Completion and release

Completion operations close an exchange or release resources owned by an object.

`channel`, `options`, `dataptr`, `str` — Destroy releases channel; destroy_options releases saved options. Free_data/free_string releases a c-ares result of the corresponding kind through dataptr/str. Library_cleanup takes no arguments.

- [`net\dns\ares_destroy`](../../docs/core_catalog/bindings/net.lm2#L5776)

  **Call shape [`ares_destroy`](../../docs/core_catalog/bindings/net.lm2#L5776):**

  ```lm2
  net\dns\cares\ares_destroy(input_channel)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ares.h:511](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L511)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_792ff55d21c6ae27).

- [`net\dns\ares_destroy_options`](../../docs/core_catalog/bindings/net.lm2#L4507)

  **Call shape [`ares_destroy_options`](../../docs/core_catalog/bindings/net.lm2#L4507):**

  ```lm2
  net\dns\cares\ares_destroy_options(input_options)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ares.h:505](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L505)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_091731932eef1916).

- [`net\dns\ares_free_data`](../../docs/core_catalog/bindings/net.lm2#L5734)

  * ares_free_data() - c-ares external API function. * * This function must be used by the application to free data memory that * has been internally allocated by some c-ares function and for which a * pointer has already been returned to the calling application. The list * of c-ares functions returning pointers that must be free'ed using this * function is: * * ares_get_servers() * ares_parse_srv_reply() * ares_parse_txt_reply()

  **Call shape [`ares_free_data`](../../docs/core_catalog/bindings/net.lm2#L5734):**

  ```lm2
  net\dns\cares\ares_free_data(input_dataptr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ares_data.c:32](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/src/lib/ares_data.c#L32) · [ares.h:1149](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1149)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_b1064b31d55f5f3a).

- [`net\dns\ares_free_string`](../../docs/core_catalog/bindings/net.lm2#L5742)

  **Call shape [`ares_free_string`](../../docs/core_catalog/bindings/net.lm2#L5742):**

  ```lm2
  net\dns\cares\ares_free_string(input_str)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ares.h:1145](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1145)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_c49114d93684ea26).

- [`net\dns\ares_library_cleanup`](../../docs/core_catalog/bindings/net.lm2#L5721)

  **Call shape [`ares_library_cleanup`](../../docs/core_catalog/bindings/net.lm2#L5721):**

  ```lm2
  net\dns\cares\ares_library_cleanup()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [ares.h:491](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L491)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_d80d92fb038d9e2e).

### State and parameter queries

Queries return properties of an existing object, sizes and results of earlier work.

| Arguments | Purpose and use |
| --- | --- |
| `channel`, `servers` | Channel is the resolver whose DNS servers are queried. Servers receives an allocated address list; get_servers_csv returns a string directly. |
| `socks`, `numsocks`, `version` | Getsock fills socks with capacity numsocks entries and returns a readiness-interest mask. Version receives the numeric version; the function returns its text. |

- [`net\dns\ares_get_servers`](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_3a76d772a579a006)

  **Call form `ares_get_servers`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  Source: [ares.h:1191](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1191)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_3a76d772a579a006).

- [`net\dns\ares_get_servers_csv`](../../docs/core_catalog/bindings/net.lm2#L4357)

  **Call shape [`ares_get_servers_csv`](../../docs/core_catalog/bindings/net.lm2#L4357):**

  ```lm2
  net\dns\cares\ares_get_servers_csv(input_channel)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ares.h:1189](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1189)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_d9e2d1f368565667).

- [`net\dns\ares_get_servers_ports`](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_de6cfc047109d74b)

  **Call form `ares_get_servers_ports`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  Source: [ares.h:1196](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1196)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_de6cfc047109d74b).

- [`net\dns\ares_getsock`](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_288ca4cd988aecea)

  **Call form `ares_getsock`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  Source: [ares.h:911](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L911)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_288ca4cd988aecea).

- [`net\dns\ares_version`](../../docs/core_catalog/bindings/net.lm2#L5801)

  **Call shape [`ares_version`](../../docs/core_catalog/bindings/net.lm2#L5801):**

  ```lm2
  net\dns\cares\ares_version(input_version)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ares.h:493](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L493)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_c3ac82fe01cec1dd).

### State preparation and reset

Creation and initialization prepare working state; reset returns it to the starting point of the selected protocol.

| Arguments | Purpose and use |
| --- | --- |
| `channelptr`, `options`, `optmask`, `channel`, `flags` | Init returns a new resolver through channelptr; options supplies settings selected by optmask. Reinit refreshes channel. Flags selects global library initialization. |
| `connectivity_manager`, `jvm`, `amalloc`, `afree`, `arealloc` | Connectivity_manager and jvm connect Android system name resolution. Amalloc/afree/arealloc replaces memory-management functions. |

- [`net\dns\ares_init`](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_59e2ba490163eff2)

  From the Bionic sources

  **Call form `ares_init`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  Source: [ares_init.c:51](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/src/lib/ares_init.c#L51) · [ares.h:495](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L495)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_59e2ba490163eff2).

- [`net\dns\ares_init_options`](../../docs/core_catalog/bindings/net.lm2#L5643)

  **Call shape [`ares_init_options`](../../docs/core_catalog/bindings/net.lm2#L5643):**

  ```lm2
  net\dns\cares\ares_init_options(input_channelptr input_options input_optmask)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ares.h:498](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L498)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_991c18a082ed5e40).

- [`net\dns\ares_library_android_initialized`](../../docs/core_catalog/bindings/net.lm2#L5709)

  **Call shape [`ares_library_android_initialized`](../../docs/core_catalog/bindings/net.lm2#L5709):**

  ```lm2
  net\dns\cares\ares_library_android_initialized()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [ares.h:483](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L483)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_e8addecd50cc7713).

- [`net\dns\ares_library_init`](../../docs/core_catalog/bindings/net.lm2#L4535)

  **Call shape [`ares_library_init`](../../docs/core_catalog/bindings/net.lm2#L4535):**

  ```lm2
  net\dns\cares\ares_library_init(input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ares.h:473](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L473)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_3a55036aae11e3df).

- [`net\dns\ares_library_init_android`](../../docs/core_catalog/bindings/net.lm2#L4347)

  **Call shape [`ares_library_init_android`](../../docs/core_catalog/bindings/net.lm2#L4347):**

  ```lm2
  net\dns\cares\ares_library_init_android(input_connectivity_manager)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ares.h:482](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L482)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_6baf33201308c6cb).

- [`net\dns\ares_library_init_jvm`](../../docs/core_catalog/bindings/net.lm2#L5751)

  **Call shape [`ares_library_init_jvm`](../../docs/core_catalog/bindings/net.lm2#L5751):**

  ```lm2
  net\dns\cares\ares_library_init_jvm(input_jvm)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ares.h:481](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L481)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_698a5eec775b2fb5).

- [`net\dns\ares_library_init_mem`](../../docs/core_catalog/bindings/net.lm2#L4981)

  **Call shape [`ares_library_init_mem`](../../docs/core_catalog/bindings/net.lm2#L4981):**

  ```lm2
  net\dns\cares\ares_library_init_mem(input_flags input_amalloc input_afree input_arealloc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ares.h:475](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L475)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_fc92568cc42f1100).

- [`net\dns\ares_library_initialized`](../../docs/core_catalog/bindings/net.lm2#L5714)

  **Call shape [`ares_library_initialized`](../../docs/core_catalog/bindings/net.lm2#L5714):**

  ```lm2
  net\dns\cares\ares_library_initialized()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [ares.h:489](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L489)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_cd8b686efdaccac9).

- [`net\dns\ares_reinit`](../../docs/core_catalog/bindings/net.lm2#L5761)

  **Call shape [`ares_reinit`](../../docs/core_catalog/bindings/net.lm2#L5761):**

  ```lm2
  net\dns\cares\ares_reinit(input_channel)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ares.h:509](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L509)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_741974da32c24070).

### Settings and callbacks

Settings control subsequent work; a callback connects an event to an application handler.

| Arguments | Purpose and use |
| --- | --- |
| `channel`, `local_dev_name`, `local_ip`, `local_ip6` | Channel is the resolver to configure. Local_dev_name selects a network interface; local_ip/local_ip6 supplies the local IPv4/IPv6 address for its sockets. |
| `servers`, `sortstr` | Servers supplies DNS servers as an address list or CSV string. Sortstr specifies result-address ordering by network. |
| `callback`, `user_data`, `funcs` | Callback with user_data handles socket creation/configuration, server-state changes, or pending writes, as selected by the setter. Funcs supplies socket functions with the same user_data. |

- [`net\dns\ares_set_local_dev`](../../docs/core_catalog/bindings/net.lm2#L5181)

  local_dev_name should be null terminated.

  **Call shape [`ares_set_local_dev`](../../docs/core_catalog/bindings/net.lm2#L5181):**

  ```lm2
  net\dns\cares\ares_set_local_dev(input_channel input_local_dev_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ares_init.c:595](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/src/lib/ares_init.c#L595) · [ares.h:526](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L526)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_14f8ddbc0fe0c1be).

- [`net\dns\ares_set_local_ip4`](../../docs/core_catalog/bindings/net.lm2#L5307)

  These next 3 configure local binding for the out-going socket connection. Use these to specify source IP and/or network device on multi-homed systems.

  **Call shape [`ares_set_local_ip4`](../../docs/core_catalog/bindings/net.lm2#L5307):**

  ```lm2
  net\dns\cares\ares_set_local_ip4(input_channel input_local_ip)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ares.h:515](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L515) · [ares.h:519](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L519)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_c5996966a624fd1e).

- [`net\dns\ares_set_local_ip6`](../../docs/core_catalog/bindings/net.lm2#L5260)

  local_ip6 should be 16 bytes in length

  **Call shape [`ares_set_local_ip6`](../../docs/core_catalog/bindings/net.lm2#L5260):**

  ```lm2
  net\dns\cares\ares_set_local_ip6(input_channel input_local_ip6)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ares_init.c:584](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/src/lib/ares_init.c#L584) · [ares.h:522](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L522)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_5a81d39361521666).

- [`net\dns\ares_set_pending_write_cb`](../../docs/core_catalog/bindings/net.lm2#L4994)

  **Call shape [`ares_set_pending_write_cb`](../../docs/core_catalog/bindings/net.lm2#L4994):**

  ```lm2
  net\dns\cares\ares_set_pending_write_cb(input_channel input_callback input_user_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ares.h:542](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L542)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_95ed920f8fd47384).

- [`net\dns\ares_set_server_state_callback`](../../docs/core_catalog/bindings/net.lm2#L5007)

  **Call shape [`ares_set_server_state_callback`](../../docs/core_catalog/bindings/net.lm2#L5007):**

  ```lm2
  net\dns\cares\ares_set_server_state_callback(input_channel input_callback input_user_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ares.h:538](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L538)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_b75362b8fd7ff0dd).

- [`net\dns\ares_set_servers`](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_b1ad1ac624ed6bd5)

  **Call form `ares_set_servers`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  Source: [ares.h:1176](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1176)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_b1ad1ac624ed6bd5).

- [`net\dns\ares_set_servers_csv`](../../docs/core_catalog/bindings/net.lm2#L5193)

  Incoming string format: host[:port][,host[:port]]...

  **Call shape [`ares_set_servers_csv`](../../docs/core_catalog/bindings/net.lm2#L5193):**

  ```lm2
  net\dns\cares\ares_set_servers_csv(input_channel input_servers)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ares_update_servers.c:1347](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/src/lib/ares_update_servers.c#L1347) · [ares.h:1184](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1184)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_715108815d0e7412).

- [`net\dns\ares_set_servers_ports`](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_9e7d233b6a4276af)

  **Call form `ares_set_servers_ports`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  Source: [ares.h:1181](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1181)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_9e7d233b6a4276af).

- [`net\dns\ares_set_servers_ports_csv`](../../docs/core_catalog/bindings/net.lm2#L5199)

  **Call shape [`ares_set_servers_ports_csv`](../../docs/core_catalog/bindings/net.lm2#L5199):**

  ```lm2
  net\dns\cares\ares_set_servers_ports_csv(input_channel input_servers)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ares.h:1187](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1187)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_25b6328d8178cc30).

- [`net\dns\ares_set_socket_callback`](../../docs/core_catalog/bindings/net.lm2#L5033)

  **Call shape [`ares_set_socket_callback`](../../docs/core_catalog/bindings/net.lm2#L5033):**

  ```lm2
  net\dns\cares\ares_set_socket_callback(input_channel input_callback input_user_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ares.h:530](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L530)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_8fdfc5ebc0e98255).

- [`net\dns\ares_set_socket_configure_callback`](../../docs/core_catalog/bindings/net.lm2#L5020)

  **Call shape [`ares_set_socket_configure_callback`](../../docs/core_catalog/bindings/net.lm2#L5020):**

  ```lm2
  net\dns\cares\ares_set_socket_configure_callback(input_channel input_callback input_user_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ares.h:534](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L534)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_e8f5e9ed10e6718d).

- [`net\dns\ares_set_socket_functions`](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_6d43c933f0fe6dc6)

  **Call form `ares_set_socket_functions`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  Source: [ares.h:579](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L579)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_6d43c933f0fe6dc6).

- [`net\dns\ares_set_socket_functions_ex`](../../docs/core_catalog/bindings/net.lm2#L5229)

  Override the native socket functions for the OS with the provided set. An optional user data thunk may be specified which will be passed to each registered callback. Replaces ares_set_socket_functions().

  **Result:** ARES_SUCCESS on success, or another error code such as ARES_EFORMERR
  on misuse.

  **Call shape [`ares_set_socket_functions_ex`](../../docs/core_catalog/bindings/net.lm2#L5229):**

  ```lm2
  net\dns\cares\ares_set_socket_functions_ex(input_channel input_funcs input_user_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ares.h:805](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L805) · [ares.h:819](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L819)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_8ed3763acd42b9f5).

- [`net\dns\ares_set_sortlist`](../../docs/core_catalog/bindings/net.lm2#L5210)

  **Call shape [`ares_set_sortlist`](../../docs/core_catalog/bindings/net.lm2#L5210):**

  ```lm2
  net\dns\cares\ares_set_sortlist(input_channel input_sortstr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ares.h:548](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L548)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_2d16246768afc03b).

[All operator groups](../operators.en.md)
