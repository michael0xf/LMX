# Network service discovery

Network service discovery — the mdns library.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `net\discovery`.

Service discovery uses DNS records in local communication. An application builds a query or announcement, sends it through a socket and parses the records it receives; service name, address and port describe different parts of the result.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| mdns | [Help](../../docs/core_catalog/bindings/network_extra_mdns.help.lm2) | [Adapters](../../docs/core_catalog/bindings/net.lm2#L4299) | Local-network service discovery and Multicast DNS packet processing. |

## Contents

- [Records and packets](#purpose-records)
- [Connections, events and options](#purpose-events)

<a id="purpose-records"></a>
## Records and packets

A packet contains typed DNS records; reading and writing preserve their fields and lengths.

### Operations on working state

The following methods operate on the selected family’s state and data.

| Arguments | Purpose and use |
| --- | --- |
| `sock`, `address`, `address_size`, `from`, `addrlen`, `addr` | Sock is the communication socket. Address/address_size specifies a unicast recipient; from/addrlen is the sender address supplied when parsing a packet. Parse_a/aaaa writes the address into addr. |
| `buffer`, `data`, `size`, `capacity`, `offset`, `length`, `strbuffer` | Buffer holds the packet; data in add_* points to the current write position. Size/offset/length bounds the input byte span. Strbuffer receives a parsed name; its capacity is in bytes. |
| `records`, `record_count` | In add_txt, records is an input record array and record_count its length. In parse_txt, records is the output array and capacity counts records. In records_parse, records specifies how many records to parse. |
| `record_type`, `type`, `name`, `name_length`, `record`, `rclass`, `ttl`, `query_id` | Name, type and class describe a question or record; name length is in bytes and ttl in seconds. Query_id associates a response with a query. |
| `answer`, `authority`, `authority_count`, `additional`, `additional_count`, `query`, `count` | Answer is the main response record; authority/additional are separate arrays with element counts. Multiquery takes the query array and count questions. |
| `callback`, `user_data`, `string_table` | Callback receives parsed records and user_data. String_table holds positions of previously written DNS names for reference compression. |

- [`net\discovery\mdns_answer_add_question_unicast`](../../docs/core_catalog/bindings/net.lm2#L5060)

  **Call shape [`mdns_answer_add_question_unicast`](../../docs/core_catalog/bindings/net.lm2#L5060):**

  ```lm2
  net\discovery\mdns\mdns_answer_add_question_unicast(input_buffer input_capacity input_data input_record_type input_name input_name_length input_string_table)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [mdns.h:1195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-1195)

  Source: [mdns.h:1195](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_mdns.md#method-capi_ec2f65bceca4d6f8).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Multicast DNS](https://en.wikipedia.org/wiki/Multicast_DNS) · [Repository: mdns: mdns_answer_add_question_unicast](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L1195)

- [`net\discovery\mdns_answer_add_record`](../../docs/core_catalog/bindings/net.lm2#L5029)

  **Call shape [`mdns_answer_add_record`](../../docs/core_catalog/bindings/net.lm2#L5029):**

  ```lm2
  net\discovery\mdns\mdns_answer_add_record(input_buffer input_capacity input_data input_record input_string_table)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [mdns.h:1229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-1229)

  Source: [mdns.h:1229](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L1229)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_mdns.md#method-capi_efea4498a780a29f).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Multicast DNS](https://en.wikipedia.org/wiki/Multicast_DNS) · [Repository: mdns: mdns_answer_add_record](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L1229)

- [`net\discovery\mdns_answer_add_record_header`](../../docs/core_catalog/bindings/net.lm2#L5038)

  **Call shape [`mdns_answer_add_record_header`](../../docs/core_catalog/bindings/net.lm2#L5038):**

  ```lm2
  net\discovery\mdns\mdns_answer_add_record_header(input_buffer input_capacity input_data input_record input_string_table)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [mdns.h:1212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-1212)

  Source: [mdns.h:1212](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L1212)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_mdns.md#method-capi_b05b0d71f487e44f).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Multicast DNS](https://en.wikipedia.org/wiki/Multicast_DNS) · [Repository: mdns: mdns_answer_add_record_header](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L1212)

- [`net\discovery\mdns_answer_add_txt_record`](../../docs/core_catalog/bindings/net.lm2#L5084)

  **Call shape [`mdns_answer_add_txt_record`](../../docs/core_catalog/bindings/net.lm2#L5084):**

  ```lm2
  net\discovery\mdns\mdns_answer_add_txt_record(input_buffer input_capacity input_data input_records input_record_count input_rclass input_ttl input_string_table)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [mdns.h:1299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-1299)

  Source: [mdns.h:1299](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L1299)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_mdns.md#method-capi_d7ade5cc4a9564e6).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Multicast DNS](https://en.wikipedia.org/wiki/Multicast_DNS) · [Repository: mdns: mdns_answer_add_txt_record](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L1299)

- [`net\discovery\mdns_answer_multicast_rclass_ttl`](../../docs/core_catalog/bindings/net.lm2#L4848)

  **Call shape [`mdns_answer_multicast_rclass_ttl`](../../docs/core_catalog/bindings/net.lm2#L4848):**

  ```lm2
  net\discovery\mdns\mdns_answer_multicast_rclass_ttl(input_sock input_buffer input_capacity input_answer input_authority input_authority_count input_additional input_additional_count input_rclass input_ttl)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [mdns.h:1427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-1427)

  Source: [mdns.h:1427](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L1427)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_mdns.md#method-capi_0ab316597d6a7642).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Multicast DNS](https://en.wikipedia.org/wiki/Multicast_DNS) · [Repository: mdns: mdns_answer_multicast_rclass_ttl](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L1427)

- [`net\discovery\mdns_multiquery_send`](../../docs/core_catalog/bindings/net.lm2#L4929)

  Send a multicast mDNS query on the given socket for the given service names. The supplied buffer will be used to build the query packet and must be 32 bit aligned. The query ID can be set to non-zero to filter responses, however the RFC states that the query ID SHOULD be set to 0 for multicast queries. Each additional service name query consists of a triplet - a record type (mdns_record_type_t), a name string pointer (const char*) and a name length (size_t). The list of variable arguments should be terminated with a record type of 0. The query will request a unicast response if the socket is bound to an ephemeral port, or a multicast response if the socket is bound to mDNS port 5353. Returns the used query ID, or <0 if error.

  **Call shape [`mdns_multiquery_send`](../../docs/core_catalog/bindings/net.lm2#L4929):**

  ```lm2
  net\discovery\mdns\mdns_multiquery_send(input_sock input_query input_count input_buffer input_capacity input_query_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [mdns.h:1074](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-1074)

  Source: [mdns.h:245](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L245) · [mdns.h:254](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L254)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_mdns.md#method-capi_5571ffa97b189815).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Multicast DNS](https://en.wikipedia.org/wiki/Multicast_DNS) · [Repository: mdns: mdns_multiquery_send](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L254)

- [`net\discovery\mdns_query_answer_multicast`](../../docs/core_catalog/bindings/net.lm2#L4905)

  Send a variable multicast mDNS query answer to any question with variable number of records. Use the top bit of the query class field (MDNS_UNICAST_RESPONSE) in the query recieved to determine if the answer should be sent unicast (bit set) or multicast (bit not set). Buffer must be 32 bit aligned. Returns 0 if success, or <0 if error.

  **Call shape [`mdns_query_answer_multicast`](../../docs/core_catalog/bindings/net.lm2#L4905):**

  ```lm2
  net\discovery\mdns\mdns_query_answer_multicast(input_sock input_buffer input_capacity input_answer input_authority input_authority_count input_additional input_additional_count)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [mdns.h:1476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-1476)

  Source: [mdns.h:278](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L278) · [mdns.h:283](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L283)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_mdns.md#method-capi_981c2be807c5abac).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Multicast DNS](https://en.wikipedia.org/wiki/Multicast_DNS) · [Repository: mdns: mdns_query_answer_multicast](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L283)

- [`net\discovery\mdns_query_answer_unicast`](../../docs/core_catalog/bindings/net.lm2#L4737)

  Send a variable unicast mDNS query answer to any question with variable number of records to the given address. Use the top bit of the query class field (MDNS_UNICAST_RESPONSE) in the query recieved to determine if the answer should be sent unicast (bit set) or multicast (bit not set). Buffer must be 32 bit aligned. The record type and name should match the data from the query recieved. Returns 0 if success, or <0 if error.

  **Call shape [`mdns_query_answer_unicast`](../../docs/core_catalog/bindings/net.lm2#L4737):**

  ```lm2
  net\discovery\mdns\mdns_query_answer_unicast(input_sock input_address input_address_size input_buffer input_capacity input_query_id input_record_type input_name input_name_length input_answer input_authority input_authority_count input_additional input_additional_count)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [mdns.h:1363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-1363)

  Source: [mdns.h:266](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L266) · [mdns.h:272](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L272)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_mdns.md#method-capi_2cc0bd03e586fe76).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Multicast DNS](https://en.wikipedia.org/wiki/Multicast_DNS) · [Repository: mdns: mdns_query_answer_unicast](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L272)

- [`net\discovery\mdns_query_recv`](../../docs/core_catalog/bindings/net.lm2#L4820)

  Receive unicast responses to a mDNS query sent with mdns_[multi]query_send, optionally filtering out any responses not matching the given query ID. Set the query ID to 0 to parse all responses, even if it is not matching the query ID set in a specific query. Any data will be piped to the given callback for parsing. Buffer must be 32 bit aligned. Parsing is stopped when callback function returns non-zero. Returns the number of responses parsed.

  **Call shape [`mdns_query_recv`](../../docs/core_catalog/bindings/net.lm2#L4820):**

  ```lm2
  net\discovery\mdns\mdns_query_recv(input_sock input_buffer input_capacity input_callback input_user_data input_query_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [mdns.h:1128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-1128)

  Source: [mdns.h:257](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L257) · [mdns.h:263](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L263)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_mdns.md#method-capi_72f6900ad2547067).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Multicast DNS](https://en.wikipedia.org/wiki/Multicast_DNS) · [Repository: mdns: mdns_query_recv](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L263)

- [`net\discovery\mdns_query_send`](../../docs/core_catalog/bindings/net.lm2#L4763)

  Send a multicast mDNS query on the given socket for the given service name. The supplied buffer will be used to build the query packet and must be 32 bit aligned. The query ID can be set to non-zero to filter responses, however the RFC states that the query ID SHOULD be set to 0 for multicast queries. The query will request a unicast response if the socket is bound to an ephemeral port, or a multicast response if the socket is bound to mDNS port 5353. Returns the used query ID, or <0 if error.

  **Call shape [`mdns_query_send`](../../docs/core_catalog/bindings/net.lm2#L4763):**

  ```lm2
  net\discovery\mdns\mdns_query_send(input_sock input_type input_name input_length input_buffer input_capacity input_query_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [mdns.h:1064](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-1064)

  Source: [mdns.h:235](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L235) · [mdns.h:242](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L242)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_mdns.md#method-capi_780cb7c04ca944dc).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Multicast DNS](https://en.wikipedia.org/wiki/Multicast_DNS) · [Repository: mdns: mdns_query_send](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L242)

- [`net\discovery\mdns_record_parse_a`](../../docs/core_catalog/bindings/net.lm2#L4646)

  Parse an A record, returns the IPv4 address in the record

  **Call shape [`mdns_record_parse_a`](../../docs/core_catalog/bindings/net.lm2#L4646):**

  ```lm2
  net\discovery\mdns\mdns_record_parse_a(input_buffer input_size input_offset input_length input_addr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [mdns.h:1536](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-1536)

  Source: [mdns.h:314](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L314) · [mdns.h:316](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L316)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_mdns.md#method-capi_a74f2a5478d19ca2).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Multicast DNS](https://en.wikipedia.org/wiki/Multicast_DNS) · [Repository: mdns: mdns_record_parse_a](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L316)

- [`net\discovery\mdns_record_parse_aaaa`](../../docs/core_catalog/bindings/net.lm2#L4665)

  Parse an AAAA record, returns the IPv6 address in the record

  **Call shape [`mdns_record_parse_aaaa`](../../docs/core_catalog/bindings/net.lm2#L4665):**

  ```lm2
  net\discovery\mdns\mdns_record_parse_aaaa(input_buffer input_size input_offset input_length input_addr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [mdns.h:1549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-1549)

  Source: [mdns.h:319](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L319) · [mdns.h:321](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L321)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_mdns.md#method-capi_200d23e2526dfe95).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Multicast DNS](https://en.wikipedia.org/wiki/Multicast_DNS) · [Repository: mdns: mdns_record_parse_aaaa](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L321)

- [`net\discovery\mdns_record_parse_ptr`](../../docs/core_catalog/bindings/net.lm2#L4605)

  Parse records functions

  **Call shape [`mdns_record_parse_ptr`](../../docs/core_catalog/bindings/net.lm2#L4605):**

  ```lm2
  net\discovery\mdns\mdns_record_parse_ptr(input_buffer input_size input_offset input_length input_strbuffer input_capacity)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [mdns.h:1504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-1504)

  Source: [mdns.h:302](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L302) · [mdns.h:306](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L306)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_mdns.md#method-capi_f136557c653d82f0).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Multicast DNS](https://en.wikipedia.org/wiki/Multicast_DNS) · [Repository: mdns: mdns_record_parse_ptr](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L306)

- [`net\discovery\mdns_record_parse_srv`](../../docs/core_catalog/bindings/net.lm2#L4585)

  Parse a SRV record, returns the priority, weight, port and name in the record

  **Call shape [`mdns_record_parse_srv`](../../docs/core_catalog/bindings/net.lm2#L4585):**

  ```lm2
  net\discovery\mdns\mdns_record_parse_srv(input_buffer input_size input_offset input_length input_strbuffer input_capacity)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [mdns.h:1514](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-1514)

  Source: [mdns.h:309](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L309) · [mdns.h:311](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L311)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_mdns.md#method-capi_3863965362d81c3a).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Multicast DNS](https://en.wikipedia.org/wiki/Multicast_DNS) · [Repository: mdns: mdns_record_parse_srv](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L311)

- [`net\discovery\mdns_record_parse_txt`](../../docs/core_catalog/bindings/net.lm2#L4627)

  Parse a TXT record, returns the number of key=value records parsed and stores the key-value pairs in the supplied buffer

  **Call shape [`mdns_record_parse_txt`](../../docs/core_catalog/bindings/net.lm2#L4627):**

  ```lm2
  net\discovery\mdns\mdns_record_parse_txt(input_buffer input_size input_offset input_length input_records input_capacity)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [mdns.h:1562](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-1562)

  Source: [mdns.h:324](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L324) · [mdns.h:327](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L327)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_mdns.md#method-capi_d68661b4cf425fb7).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Multicast DNS](https://en.wikipedia.org/wiki/Multicast_DNS) · [Repository: mdns: mdns_record_parse_txt](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L327)

- [`net\discovery\mdns_record_update_rclass_ttl`](../../docs/core_catalog/bindings/net.lm2#L5147)

  **Call shape [`mdns_record_update_rclass_ttl`](../../docs/core_catalog/bindings/net.lm2#L5147):**

  ```lm2
  net\discovery\mdns\mdns_record_update_rclass_ttl(input_record input_rclass input_ttl)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [mdns.h:1287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-1287)

  Source: [mdns.h:1287](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L1287)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_mdns.md#method-capi_bc34ebced1b41a21).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Multicast DNS](https://en.wikipedia.org/wiki/Multicast_DNS) · [Repository: mdns: mdns_record_update_rclass_ttl](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L1287)

- [`net\discovery\mdns_records_parse`](../../docs/core_catalog/bindings/net.lm2#L4991)

  **Call shape [`mdns_records_parse`](../../docs/core_catalog/bindings/net.lm2#L4991):**

  ```lm2
  net\discovery\mdns\mdns_records_parse(input_sock input_from input_addrlen input_buffer input_size input_offset input_type input_query_id input_records input_callback input_user_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [mdns.h:776](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-776)

  Source: [mdns.h:776](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L776)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_mdns.md#method-capi_899e7ffb87dd17c0).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Multicast DNS](https://en.wikipedia.org/wiki/Multicast_DNS) · [Repository: mdns: mdns_records_parse](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L776)

### State and parameter queries

Queries return properties of an existing object, sizes and results of earlier work.

`records` is an answer-record array and `record_count` its element count; the result reports the number of DNS records produced by the collection.

- [`net\discovery\mdns_answer_get_record_count`](../../docs/core_catalog/bindings/net.lm2#L5134)

  **Call shape [`mdns_answer_get_record_count`](../../docs/core_catalog/bindings/net.lm2#L5134):**

  ```lm2
  net\discovery\mdns\mdns_answer_get_record_count(input_records input_record_count)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [mdns.h:1349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-1349)

  Source: [mdns.h:1349](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L1349)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_mdns.md#method-capi_bc5da6d05ca907af).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Multicast DNS](https://en.wikipedia.org/wiki/Multicast_DNS) · [Repository: mdns: mdns_answer_get_record_count](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L1349)

<a id="purpose-events"></a>
## Connections, events and options

A socket and event loop deliver queries and discovered records.

### Operations on working state

The following methods operate on the selected family’s state and data.

| Arguments | Purpose and use |
| --- | --- |
| `sock`, `saddr`, `address`, `address_size` | Sock is the communication socket; saddr sets a local address when opening, and address/address_size identifies a unicast recipient. |
| `buffer`, `capacity`, `size`, `data` | Send reads size bytes from buffer; recv/listen fills a buffer with capacity bytes. In string_make, data is the current output-packet position. |
| `answer`, `authority`, `authority_count`, `additional`, `additional_count`, `callback`, `user_data` | Announcements take a main record and authority/additional arrays with counts. On reception, callback is invoked for records with the supplied user_data. |
| `buffer_lhs`, `size_lhs`, `ofs_lhs`, `buffer_rhs`, `size_rhs`, `ofs_rhs`, `offset`, `str`, `length`, `name`, `c` | Name parsing takes source packets/lengths and updates offset pointers. Extract writes a name into str; find searches for character c. Make reads name with length bytes. |
| `string_table`, `ref_offset`, `first_length`, `total_length` | String_table holds DNS-name positions; ref_offset supplies a packet reference. First_length and total_length describe the first label and remaining name in bytes. |
| `val` | Htons/htonl writes val to data in network byte order; ntohs/ntohl reads a number from data. |

- [`net\discovery\mdns_announce_multicast`](../../docs/core_catalog/bindings/net.lm2#L4875)

  Send a variable multicast mDNS announcement (as an unsolicited answer) with variable number of records.Buffer must be 32 bit aligned. Returns 0 if success, or <0 if error. Use this on service startup to announce your instance to the local network.

  **Call shape [`mdns_announce_multicast`](../../docs/core_catalog/bindings/net.lm2#L4875):**

  ```lm2
  net\discovery\mdns\mdns_announce_multicast(input_sock input_buffer input_capacity input_answer input_authority input_authority_count input_additional input_additional_count)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [mdns.h:1485](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-1485)

  Source: [mdns.h:287](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L287) · [mdns.h:291](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L291)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_mdns.md#method-capi_a84d9e26160c5561).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Multicast DNS](https://en.wikipedia.org/wiki/Multicast_DNS) · [Repository: mdns: mdns_announce_multicast](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L291)

- [`net\discovery\mdns_discovery_recv`](../../docs/core_catalog/bindings/net.lm2#L4784)

  Recieve unicast responses to a DNS-SD sent with mdns_discovery_send. Any data will be piped to the given callback for parsing. Buffer must be 32 bit aligned. Parsing is stopped when callback function returns non-zero. Returns the number of responses parsed.

  **Call shape [`mdns_discovery_recv`](../../docs/core_catalog/bindings/net.lm2#L4784):**

  ```lm2
  net\discovery\mdns\mdns_discovery_recv(input_sock input_buffer input_capacity input_callback input_user_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [mdns.h:879](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-879)

  Source: [mdns.h:228](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L228) · [mdns.h:232](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L232)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_mdns.md#method-capi_da7693767397058a).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Multicast DNS](https://en.wikipedia.org/wiki/Multicast_DNS) · [Repository: mdns: mdns_discovery_recv](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L232)

- [`net\discovery\mdns_discovery_send`](../../docs/core_catalog/bindings/net.lm2#L4379)

  Send a multicast DNS-SD reqeuest on the given socket to discover available services. Returns 0 on success, or <0 if error.

  **Call shape [`mdns_discovery_send`](../../docs/core_catalog/bindings/net.lm2#L4379):**

  ```lm2
  net\discovery\mdns\mdns_discovery_send(input_sock)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [mdns.h:874](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-874)

  Source: [mdns.h:223](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L223) · [mdns.h:226](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L226)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_mdns.md#method-capi_1a17c528ee5ca7a0).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Multicast DNS](https://en.wikipedia.org/wiki/Multicast_DNS) · [Repository: mdns: mdns_discovery_send](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L226)

- [`net\discovery\mdns_goodbye_multicast`](../../docs/core_catalog/bindings/net.lm2#L4889)

  Send a variable multicast mDNS announcement. Use this on service end for removing the resource from the local network. The records must be identical to the according announcement.

  **Call shape [`mdns_goodbye_multicast`](../../docs/core_catalog/bindings/net.lm2#L4889):**

  ```lm2
  net\discovery\mdns\mdns_goodbye_multicast(input_sock input_buffer input_capacity input_answer input_authority input_authority_count input_additional input_additional_count)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [mdns.h:1494](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-1494)

  Source: [mdns.h:295](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L295) · [mdns.h:298](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L298)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_mdns.md#method-capi_7d9b2d5a0eda1c06).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Multicast DNS](https://en.wikipedia.org/wiki/Multicast_DNS) · [Repository: mdns: mdns_goodbye_multicast](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L298)

- [`net\discovery\mdns_htonl`](../../docs/core_catalog/bindings/net.lm2#L5122)

  **Call shape [`mdns_htonl`](../../docs/core_catalog/bindings/net.lm2#L5122):**

  ```lm2
  net\discovery\mdns\mdns_htonl(input_data input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [mdns.h:380](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-380)

  Source: [mdns.h:380](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L380)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_mdns.md#method-capi_bc9e0d8a3104f2cc).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Multicast DNS](https://en.wikipedia.org/wiki/Multicast_DNS) · [Repository: mdns: mdns_htonl](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L380)

- [`net\discovery\mdns_htons`](../../docs/core_catalog/bindings/net.lm2#L5110)

  **Call shape [`mdns_htons`](../../docs/core_catalog/bindings/net.lm2#L5110):**

  ```lm2
  net\discovery\mdns\mdns_htons(input_data input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [mdns.h:373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-373)

  Source: [mdns.h:373](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L373)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_mdns.md#method-capi_d424090b5ccc1ee0).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Multicast DNS](https://en.wikipedia.org/wiki/Multicast_DNS) · [Repository: mdns: mdns_htons](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L373)

- [`net\discovery\mdns_multicast_send`](../../docs/core_catalog/bindings/net.lm2#L4679)

  **Call shape [`mdns_multicast_send`](../../docs/core_catalog/bindings/net.lm2#L4679):**

  ```lm2
  net\discovery\mdns\mdns_multicast_send(input_sock input_buffer input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [mdns.h:819](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-819)

  Source: [mdns.h:819](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L819)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_mdns.md#method-capi_ea92f8e9c5dd89c4).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Multicast DNS](https://en.wikipedia.org/wiki/Multicast_DNS) · [Repository: mdns: mdns_multicast_send](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L819)

- [`net\discovery\mdns_ntohl`](../../docs/core_catalog/bindings/net.lm2#L4367)

  **Call shape [`mdns_ntohl`](../../docs/core_catalog/bindings/net.lm2#L4367):**

  ```lm2
  net\discovery\mdns\mdns_ntohl(input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [mdns.h:366](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-366)

  Source: [mdns.h:366](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L366)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_mdns.md#method-capi_378426872175fead).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Multicast DNS](https://en.wikipedia.org/wiki/Multicast_DNS) · [Repository: mdns: mdns_ntohl](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L366)

- [`net\discovery\mdns_ntohs`](../../docs/core_catalog/bindings/net.lm2#L4358)

  Implementations

  **Call shape [`mdns_ntohs`](../../docs/core_catalog/bindings/net.lm2#L4358):**

  ```lm2
  net\discovery\mdns\mdns_ntohs(input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [mdns.h:359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-359)

  Source: [mdns.h:356](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L356) · [mdns.h:359](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L359)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_mdns.md#method-capi_37a84d2fbf02d1ca).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Multicast DNS](https://en.wikipedia.org/wiki/Multicast_DNS) · [Repository: mdns: mdns_ntohs](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L359)

- [`net\discovery\mdns_socket_listen`](../../docs/core_catalog/bindings/net.lm2#L4796)

  Listen for incoming multicast DNS-SD and mDNS query requests. The socket should have been opened on port MDNS_PORT using one of the mdns open or setup socket functions. Buffer must be 32 bit aligned. Parsing is stopped when callback function returns non-zero. Returns the number of queries parsed.

  **Call shape [`mdns_socket_listen`](../../docs/core_catalog/bindings/net.lm2#L4796):**

  ```lm2
  net\discovery\mdns\mdns_socket_listen(input_sock input_buffer input_capacity input_callback input_user_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [mdns.h:983](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-983)

  Source: [mdns.h:215](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L215) · [mdns.h:220](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L220)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_mdns.md#method-capi_46072de6decf85ed).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Multicast DNS](https://en.wikipedia.org/wiki/Multicast_DNS) · [Repository: mdns: mdns_socket_listen](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L220)

- [`net\discovery\mdns_socket_open_ipv4`](../../docs/core_catalog/bindings/net.lm2#L5189)

  mDNS/DNS-SD public API

  **Call shape [`mdns_socket_open_ipv4`](../../docs/core_catalog/bindings/net.lm2#L5189):**

  ```lm2
  net\discovery\mdns\mdns_socket_open_ipv4(input_saddr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [mdns.h:387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-387)

  Source: [mdns.h:177](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L177) · [mdns.h:185](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L185)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_mdns.md#method-capi_1f6234831ce23796).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Multicast DNS](https://en.wikipedia.org/wiki/Multicast_DNS) · [Repository: mdns: mdns_socket_open_ipv4](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L185)

- [`net\discovery\mdns_socket_open_ipv6`](../../docs/core_catalog/bindings/net.lm2#L5203)

  Open and setup a IPv6 socket for mDNS/DNS-SD. To bind the socket to a specific interface, pass in the appropriate socket address in saddr, otherwise pass a null pointer for in6addr_any. To send one-shot discovery requests and queries pass a null pointer or set 0 as port to assign a random user level ephemeral port. To run discovery service listening for incoming discoveries and queries, you must set MDNS_PORT as port.

  **Call shape [`mdns_socket_open_ipv6`](../../docs/core_catalog/bindings/net.lm2#L5203):**

  ```lm2
  net\discovery\mdns\mdns_socket_open_ipv6(input_saddr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [mdns.h:451](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-451)

  Source: [mdns.h:195](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L195) · [mdns.h:201](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L201)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_mdns.md#method-capi_8717cb23910b640f).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Multicast DNS](https://en.wikipedia.org/wiki/Multicast_DNS) · [Repository: mdns: mdns_socket_open_ipv6](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L201)

- [`net\discovery\mdns_string_equal`](../../docs/core_catalog/bindings/net.lm2#L4531)

  Compare if two strings are equal. If the strings are equal it returns >0 and the offset variables are updated to the end of the corresponding strings. If the strings are not equal it returns 0 and the offset variables are NOT updated.

  **Call shape [`mdns_string_equal`](../../docs/core_catalog/bindings/net.lm2#L4531):**

  ```lm2
  net\discovery\mdns\mdns_string_equal(input_buffer_lhs input_size_lhs input_ofs_lhs input_buffer_rhs input_size_rhs input_ofs_rhs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [mdns.h:583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-583)

  Source: [mdns.h:341](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L341) · [mdns.h:345](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L345)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_mdns.md#method-capi_8e59e636acd9c41b).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Multicast DNS](https://en.wikipedia.org/wiki/Multicast_DNS) · [Repository: mdns: mdns_string_equal](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L345)

- [`net\discovery\mdns_string_extract`](../../docs/core_catalog/bindings/net.lm2#L4550)

  Internal functions

  **Call shape [`mdns_string_extract`](../../docs/core_catalog/bindings/net.lm2#L4550):**

  ```lm2
  net\discovery\mdns\mdns_string_extract(input_buffer input_size input_offset input_str input_capacity)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [mdns.h:624](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-624)

  Source: [mdns.h:330](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L330) · [mdns.h:333](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L333)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_mdns.md#method-capi_642a96e44e5c447d).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Multicast DNS](https://en.wikipedia.org/wiki/Multicast_DNS) · [Repository: mdns: mdns_string_extract](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L333)

- [`net\discovery\mdns_string_find`](../../docs/core_catalog/bindings/net.lm2#L4494)

  **Call shape [`mdns_string_find`](../../docs/core_catalog/bindings/net.lm2#L4494):**

  ```lm2
  net\discovery\mdns\mdns_string_find(input_str input_length input_c input_offset)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [mdns.h:720](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-720)

  Source: [mdns.h:339](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L339)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_mdns.md#method-capi_884a7667dd951244).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Multicast DNS](https://en.wikipedia.org/wiki/Multicast_DNS) · [Repository: mdns: mdns_string_find](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L339)

- [`net\discovery\mdns_string_make`](../../docs/core_catalog/bindings/net.lm2#L5011)

  **Call shape [`mdns_string_make`](../../docs/core_catalog/bindings/net.lm2#L5011):**

  ```lm2
  net\discovery\mdns\mdns_string_make(input_buffer input_capacity input_data input_name input_length input_string_table)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [mdns.h:738](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-738)

  Source: [mdns.h:349](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L349)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_mdns.md#method-capi_b09883d699f0366e).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Multicast DNS](https://en.wikipedia.org/wiki/Multicast_DNS) · [Repository: mdns: mdns_string_make](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L349)

- [`net\discovery\mdns_string_make_ref`](../../docs/core_catalog/bindings/net.lm2#L5098)

  **Call shape [`mdns_string_make_ref`](../../docs/core_catalog/bindings/net.lm2#L5098):**

  ```lm2
  net\discovery\mdns\mdns_string_make_ref(input_data input_capacity input_ref_offset)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [mdns.h:731](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-731)

  Source: [mdns.h:731](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L731)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_mdns.md#method-capi_bed42eb848210876).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Multicast DNS](https://en.wikipedia.org/wiki/Multicast_DNS) · [Repository: mdns: mdns_string_make_ref](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L731)

- [`net\discovery\mdns_string_skip`](../../docs/core_catalog/bindings/net.lm2#L4508)

  **Call shape [`mdns_string_skip`](../../docs/core_catalog/bindings/net.lm2#L4508):**

  ```lm2
  net\discovery\mdns\mdns_string_skip(input_buffer input_size input_offset)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [mdns.h:563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-563)

  Source: [mdns.h:336](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L336)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_mdns.md#method-capi_32f779f0e904eadb).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Multicast DNS](https://en.wikipedia.org/wiki/Multicast_DNS) · [Repository: mdns: mdns_string_skip](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L336)

- [`net\discovery\mdns_string_table_add`](../../docs/core_catalog/bindings/net.lm2#L5178)

  **Call shape [`mdns_string_table_add`](../../docs/core_catalog/bindings/net.lm2#L5178):**

  ```lm2
  net\discovery\mdns\mdns_string_table_add(input_string_table input_offset)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [mdns.h:706](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-706)

  Source: [mdns.h:706](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L706)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_mdns.md#method-capi_402df844843cc741).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Multicast DNS](https://en.wikipedia.org/wiki/Multicast_DNS) · [Repository: mdns: mdns_string_table_add](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L706)

- [`net\discovery\mdns_string_table_find`](../../docs/core_catalog/bindings/net.lm2#L5167)

  **Call shape [`mdns_string_table_find`](../../docs/core_catalog/bindings/net.lm2#L5167):**

  ```lm2
  net\discovery\mdns\mdns_string_table_find(input_string_table input_buffer input_capacity input_str input_first_length input_total_length)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [mdns.h:662](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-662)

  Source: [mdns.h:353](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L353)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_mdns.md#method-capi_86c71b9670a73bb6).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Multicast DNS](https://en.wikipedia.org/wiki/Multicast_DNS) · [Repository: mdns: mdns_string_table_find](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L353)

- [`net\discovery\mdns_unicast_send`](../../docs/core_catalog/bindings/net.lm2#L4697)

  **Call shape [`mdns_unicast_send`](../../docs/core_catalog/bindings/net.lm2#L4697):**

  ```lm2
  net\discovery\mdns\mdns_unicast_send(input_sock input_address input_address_size input_buffer input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [mdns.h:810](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-810)

  Source: [mdns.h:810](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L810)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_mdns.md#method-capi_934c8b2d08754182).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Multicast DNS](https://en.wikipedia.org/wiki/Multicast_DNS) · [Repository: mdns: mdns_unicast_send](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L810)

<a id="example-capi_37a84d2fbf02d1ca"></a>
#### Call template: `net\discovery\mdns_ntohs`

Decode the two DNS wire bytes 0x12, 0x34 as the integer 4660.

The caller supplies the initialized DATA described below. This template uses existing native resources and buffers, kept alive for the call.

```lm2
Examples:
    usage:
        const_void_ptr: data
        return: uint16_t
        run:
            return: net\discovery\mdns_ntohs(data)
```

Native inputs of this example:

| Argument | Value and meaning |
| --- | --- |
| `data` | An admitted readable two-byte region containing 18 then 52; this pointer need not be aligned to uint16_t. |

Conditions of this example:

- The input region remains readable for the call and is not retained or modified.

The check expects the native result: `4660`.

[LMX example](../../docs/core_catalog/bindings/network_extra_mdns.help.lm2#L47) · [LMX test](../../docs/core_catalog/bindings/network_extra_mdns.help.lm2#L60)

Test execution status: `NOT_RUN`.

### State and parameter queries

Queries return properties of an existing object, sizes and results of earlier work.

| Arguments | Purpose and use |
| --- | --- |
| `rawdata`, `size`, `offset` | The source DNS packet, its byte size and the next name-label offset. |
| `val` | A label length/type byte; is_string_ref tests whether it denotes a compressed reference. |

- [`net\discovery\mdns_get_next_substring`](../../docs/core_catalog/bindings/net.lm2#L4564)

  **Call shape [`mdns_get_next_substring`](../../docs/core_catalog/bindings/net.lm2#L4564):**

  ```lm2
  net\discovery\mdns\mdns_get_next_substring(input_rawdata input_size input_offset)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [mdns.h:529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-529)

  Source: [mdns.h:529](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L529)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_mdns.md#method-capi_2c56395c37e49ceb).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Multicast DNS](https://en.wikipedia.org/wiki/Multicast_DNS) · [Repository: mdns: mdns_get_next_substring](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L529)

- [`net\discovery\mdns_is_string_ref`](../../docs/core_catalog/bindings/net.lm2#L5233)

  **Call shape [`mdns_is_string_ref`](../../docs/core_catalog/bindings/net.lm2#L5233):**

  ```lm2
  net\discovery\mdns\mdns_is_string_ref(input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [mdns.h:524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-524)

  Source: [mdns.h:524](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L524)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_mdns.md#method-capi_86bb8d8fb1a9f919).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Multicast DNS](https://en.wikipedia.org/wiki/Multicast_DNS) · [Repository: mdns: mdns_is_string_ref](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L524)

### Completion and release

Completion operations close an exchange or release resources owned by an object.

`sock` is the mDNS socket to close.

- [`net\discovery\mdns_socket_close`](../../docs/core_catalog/bindings/net.lm2#L4388)

  Close a socket opened with mdns_socket_open_ipv4 and mdns_socket_open_ipv6.

  **Call shape [`mdns_socket_close`](../../docs/core_catalog/bindings/net.lm2#L4388):**

  ```lm2
  net\discovery\mdns\mdns_socket_close(input_sock)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [mdns.h:515](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-515)

  Source: [mdns.h:211](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L211) · [mdns.h:213](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L213)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_mdns.md#method-capi_3fddaf01b5767298).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Multicast DNS](https://en.wikipedia.org/wiki/Multicast_DNS) · [Repository: mdns: mdns_socket_close](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L213)

### Settings and callbacks

Settings control subsequent work; a callback connects an event to an application handler.

`sock` is an open socket; `saddr` supplies the local IPv4/IPv6 address for mDNS multicast configuration.

- [`net\discovery\mdns_socket_setup_ipv4`](../../docs/core_catalog/bindings/net.lm2#L4945)

  Setup an already opened IPv4 socket for mDNS/DNS-SD. To bind the socket to a specific interface, pass in the appropriate socket address in saddr, otherwise pass a null pointer for INADDR_ANY. To send one-shot discovery requests and queries pass a null pointer or set 0 as port to assign a random user level ephemeral port. To run discovery service listening for incoming discoveries and queries, you must set MDNS_PORT as port.

  **Call shape [`mdns_socket_setup_ipv4`](../../docs/core_catalog/bindings/net.lm2#L4945):**

  ```lm2
  net\discovery\mdns\mdns_socket_setup_ipv4(input_sock input_saddr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [mdns.h:399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-399)

  Source: [mdns.h:187](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L187) · [mdns.h:193](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L193)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_mdns.md#method-capi_f95f9e332768de1b).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Multicast DNS](https://en.wikipedia.org/wiki/Multicast_DNS) · [Repository: mdns: mdns_socket_setup_ipv4](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L193)

- [`net\discovery\mdns_socket_setup_ipv6`](../../docs/core_catalog/bindings/net.lm2#L4961)

  Setup an already opened IPv6 socket for mDNS/DNS-SD. To bind the socket to a specific interface, pass in the appropriate socket address in saddr, otherwise pass a null pointer for in6addr_any. To send one-shot discovery requests and queries pass a null pointer or set 0 as port to assign a random user level ephemeral port. To run discovery service listening for incoming discoveries and queries, you must set MDNS_PORT as port.

  **Call shape [`mdns_socket_setup_ipv6`](../../docs/core_catalog/bindings/net.lm2#L4961):**

  ```lm2
  net\discovery\mdns\mdns_socket_setup_ipv6(input_sock input_saddr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [mdns.h:463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-463)

  Source: [mdns.h:203](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L203) · [mdns.h:209](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L209)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_mdns.md#method-capi_33d90b6d763b00af).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Multicast DNS](https://en.wikipedia.org/wiki/Multicast_DNS) · [Repository: mdns: mdns_socket_setup_ipv6](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L209)

[All operator groups](../operators.en.md)
