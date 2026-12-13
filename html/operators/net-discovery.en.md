# Network service discovery

Network service discovery — the mdns library.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `net\discovery`.

Service discovery uses DNS records in local communication. An application builds a query or announcement, sends it through a socket and parses the records it receives; service name, address and port describe different parts of the result.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| mdns | [Help](../../docs/core_catalog/bindings/network_extra_mdns.help.lm2) · [Example](../../docs/core_catalog/bindings/help/network_extra_mdns.md#example) | [Adapters](../../docs/core_catalog/bindings/net.lm2#L4492) | Local-network service discovery and Multicast DNS packet processing. |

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

- [`net\discovery\mdns_answer_add_question_unicast`](../../docs/core_catalog/bindings/net.lm2#L5267)

  **Call shape [`mdns_answer_add_question_unicast`](../../docs/core_catalog/bindings/net.lm2#L5267):**

  ```lm2
  net\discovery\mdns\mdns_answer_add_question_unicast(input_buffer input_capacity input_data input_record_type input_name input_name_length input_string_table)
  ```

  **Implementation in header:** [mdns.h:1195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-1195) · [LMX adapter: net.lm2:5248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5248)

  Source: [mdns.h:1195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-1195) · [LMX adapter: net.lm2:5248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5248)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_mdns.md#method-capi_ec2f65bceca4d6f8).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Multicast DNS](https://en.wikipedia.org/wiki/Multicast_DNS) · [C source: mdns.h:1195 (mdns: mdns_answer_add_question_unicast)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-1195) · [LMX adapter: net.lm2:5248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5248)

- [`net\discovery\mdns_answer_add_record`](../../docs/core_catalog/bindings/net.lm2#L5232)

  **Call shape [`mdns_answer_add_record`](../../docs/core_catalog/bindings/net.lm2#L5232):**

  ```lm2
  net\discovery\mdns\mdns_answer_add_record(input_buffer input_capacity input_data input_record input_string_table)
  ```

  **Implementation in header:** [mdns.h:1229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-1229) · [LMX adapter: net.lm2:5217](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5217)

  Source: [mdns.h:1229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-1229) · [LMX adapter: net.lm2:5217](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5217)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_mdns.md#method-capi_efea4498a780a29f).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Multicast DNS](https://en.wikipedia.org/wiki/Multicast_DNS) · [C source: mdns.h:1229 (mdns: mdns_answer_add_record)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-1229) · [LMX adapter: net.lm2:5217](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5217)

- [`net\discovery\mdns_answer_add_record_header`](../../docs/core_catalog/bindings/net.lm2#L5243)

  **Call shape [`mdns_answer_add_record_header`](../../docs/core_catalog/bindings/net.lm2#L5243):**

  ```lm2
  net\discovery\mdns\mdns_answer_add_record_header(input_buffer input_capacity input_data input_record input_string_table)
  ```

  **Implementation in header:** [mdns.h:1212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-1212) · [LMX adapter: net.lm2:5217](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5217)

  Source: [mdns.h:1212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-1212) · [LMX adapter: net.lm2:5217](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5217)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_mdns.md#method-capi_b05b0d71f487e44f).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Multicast DNS](https://en.wikipedia.org/wiki/Multicast_DNS) · [C source: mdns.h:1212 (mdns: mdns_answer_add_record_header)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-1212) · [LMX adapter: net.lm2:5217](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5217)

- [`net\discovery\mdns_answer_add_txt_record`](../../docs/core_catalog/bindings/net.lm2#L5293)

  **Call shape [`mdns_answer_add_txt_record`](../../docs/core_catalog/bindings/net.lm2#L5293):**

  ```lm2
  net\discovery\mdns\mdns_answer_add_txt_record(input_buffer input_capacity input_data input_records input_record_count input_rclass input_ttl input_string_table)
  ```

  **Implementation in header:** [mdns.h:1299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-1299) · [LMX adapter: net.lm2:5272](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5272)

  Source: [mdns.h:1299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-1299) · [LMX adapter: net.lm2:5272](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5272)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_mdns.md#method-capi_d7ade5cc4a9564e6).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Multicast DNS](https://en.wikipedia.org/wiki/Multicast_DNS) · [C source: mdns.h:1299 (mdns: mdns_answer_add_txt_record)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-1299) · [LMX adapter: net.lm2:5272](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5272)

- [`net\discovery\mdns_answer_multicast_rclass_ttl`](../../docs/core_catalog/bindings/net.lm2#L5037)

  **Call shape [`mdns_answer_multicast_rclass_ttl`](../../docs/core_catalog/bindings/net.lm2#L5037):**

  ```lm2
  net\discovery\mdns\mdns_answer_multicast_rclass_ttl(input_sock input_buffer input_capacity input_answer input_authority input_authority_count input_additional input_additional_count input_rclass input_ttl)
  ```

  **Implementation in header:** [mdns.h:1427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-1427) · [LMX adapter: net.lm2:5013](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5013)

  Source: [mdns.h:1427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-1427) · [LMX adapter: net.lm2:5013](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5013)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_mdns.md#method-capi_0ab316597d6a7642).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Multicast DNS](https://en.wikipedia.org/wiki/Multicast_DNS) · [C source: mdns.h:1427 (mdns: mdns_answer_multicast_rclass_ttl)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-1427) · [LMX adapter: net.lm2:5013](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5013)

- [`net\discovery\mdns_multiquery_send`](../../docs/core_catalog/bindings/net.lm2#L5122)

  Send a multicast mDNS query on the given socket for the given service names. The supplied buffer will be used to build the query packet and must be 32 bit aligned. The query ID can be set to non-zero to filter responses, however the RFC states that the query ID SHOULD be set to 0 for multicast queries.

  **Call shape [`mdns_multiquery_send`](../../docs/core_catalog/bindings/net.lm2#L5122):**

  ```lm2
  net\discovery\mdns\mdns_multiquery_send(input_sock input_query input_count input_buffer input_capacity input_query_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Send a multicast mDNS query on the given socket for the given service names. The supplied buffer will be used to build the query packet and must be 32 bit aligned. The query ID can be set to non-zero to filter responses, however the RFC states that the query ID SHOULD be set to 0 for multicast queries.

  Each additional service name query consists of a triplet - a record type (mdns_record_type_t), a name string pointer (const char*) and a name length (size_t). The list of variable arguments should be terminated with a record type of 0. The query will request a unicast response if the socket is bound to an ephemeral port, or a multicast response if the socket is bound to mDNS port 5353.

  Returns the used query ID, or <0 if error.

  </details>

  **Implementation in header:** [mdns.h:1074](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-1074) · [LMX adapter: net.lm2:5102](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5102)

  Source: [mdns.h:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-245) · [LMX adapter: net.lm2:5102](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5102) · [mdns.h:254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-254) · [LMX adapter: net.lm2:5102](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5102)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_mdns.md#method-capi_5571ffa97b189815).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Multicast DNS](https://en.wikipedia.org/wiki/Multicast_DNS) · [C source: mdns.h:254 (mdns: mdns_multiquery_send)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-254) · [LMX adapter: net.lm2:5102](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5102)

- [`net\discovery\mdns_query_answer_multicast`](../../docs/core_catalog/bindings/net.lm2#L5097)

  Send a variable multicast mDNS query answer to any question with variable number of records. Use the top bit of the query class field (MDNS_UNICAST_RESPONSE) in the query recieved to determine if the answer should be sent unicast (bit set) or multicast (bit not set). Buffer must be 32 bit aligned. Returns 0 if success, or <0 if error.

  **Call shape [`mdns_query_answer_multicast`](../../docs/core_catalog/bindings/net.lm2#L5097):**

  ```lm2
  net\discovery\mdns\mdns_query_answer_multicast(input_sock input_buffer input_capacity input_answer input_authority input_authority_count input_additional input_additional_count)
  ```

  **Implementation in header:** [mdns.h:1476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-1476) · [LMX adapter: net.lm2:5042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5042)

  Source: [mdns.h:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-278) · [LMX adapter: net.lm2:5042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5042) · [mdns.h:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-283) · [LMX adapter: net.lm2:5042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5042)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_mdns.md#method-capi_981c2be807c5abac).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Multicast DNS](https://en.wikipedia.org/wiki/Multicast_DNS) · [C source: mdns.h:283 (mdns: mdns_query_answer_multicast)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-283) · [LMX adapter: net.lm2:5042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5042)

- [`net\discovery\mdns_query_answer_unicast`](../../docs/core_catalog/bindings/net.lm2#L4918)

  Send a variable unicast mDNS query answer to any question with variable number of records to the given address. Use the top bit of the query class field (MDNS_UNICAST_RESPONSE) in the query recieved to determine if the answer should be sent unicast (bit set) or multicast (bit not set). Buffer must be 32 bit aligned. The record type and name should match the data from the query recieved. Returns 0 if success, or <0 if error.

  **Call shape [`mdns_query_answer_unicast`](../../docs/core_catalog/bindings/net.lm2#L4918):**

  ```lm2
  net\discovery\mdns\mdns_query_answer_unicast(input_sock input_address input_address_size input_buffer input_capacity input_query_id input_record_type input_name input_name_length input_answer input_authority input_authority_count input_additional input_additional_count)
  ```

  **Implementation in header:** [mdns.h:1363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-1363) · [LMX adapter: net.lm2:4882](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4882)

  Source: [mdns.h:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-266) · [LMX adapter: net.lm2:4882](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4882) · [mdns.h:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-272) · [LMX adapter: net.lm2:4882](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4882)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_mdns.md#method-capi_2cc0bd03e586fe76).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Multicast DNS](https://en.wikipedia.org/wiki/Multicast_DNS) · [C source: mdns.h:272 (mdns: mdns_query_answer_unicast)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-272) · [LMX adapter: net.lm2:4882](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4882)

- [`net\discovery\mdns_query_recv`](../../docs/core_catalog/bindings/net.lm2#L5008)

  Receive unicast responses to a mDNS query sent with mdns_[multi]query_send, optionally filtering out any responses not matching the given query ID. Set the query ID to 0 to parse all responses, even if it is not matching the query ID set in a specific query. Any data will be piped to the given callback for parsing. Buffer must be 32 bit aligned. Parsing is stopped when callback function returns non-zero. Returns the number of responses parsed.

  **Call shape [`mdns_query_recv`](../../docs/core_catalog/bindings/net.lm2#L5008):**

  ```lm2
  net\discovery\mdns\mdns_query_recv(input_sock input_buffer input_capacity input_callback input_user_data input_query_id)
  ```

  **Implementation in header:** [mdns.h:1128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-1128) · [LMX adapter: net.lm2:4987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4987)

  Source: [mdns.h:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-257) · [LMX adapter: net.lm2:4987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4987) · [mdns.h:263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-263) · [LMX adapter: net.lm2:4987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4987)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_mdns.md#method-capi_72f6900ad2547067).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Multicast DNS](https://en.wikipedia.org/wiki/Multicast_DNS) · [C source: mdns.h:263 (mdns: mdns_query_recv)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-263) · [LMX adapter: net.lm2:4987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4987)

- [`net\discovery\mdns_query_send`](../../docs/core_catalog/bindings/net.lm2#L4945)

  Send a multicast mDNS query on the given socket for the given service name. The supplied buffer will be used to build the query packet and must be 32 bit aligned. The query ID can be set to non-zero to filter responses, however the RFC states that the query ID SHOULD be set to 0 for multicast queries. The query will request a unicast response if the socket is bound to an ephemeral port, or a multicast response if the socket is bound to mDNS port 5353. Returns the used query ID, or <0 if error.

  **Call shape [`mdns_query_send`](../../docs/core_catalog/bindings/net.lm2#L4945):**

  ```lm2
  net\discovery\mdns\mdns_query_send(input_sock input_type input_name input_length input_buffer input_capacity input_query_id)
  ```

  **Implementation in header:** [mdns.h:1064](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-1064) · [LMX adapter: net.lm2:4923](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4923)

  Source: [mdns.h:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-235) · [LMX adapter: net.lm2:4923](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4923) · [mdns.h:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-242) · [LMX adapter: net.lm2:4923](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4923)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_mdns.md#method-capi_780cb7c04ca944dc).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Multicast DNS](https://en.wikipedia.org/wiki/Multicast_DNS) · [C source: mdns.h:242 (mdns: mdns_query_send)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-242) · [LMX adapter: net.lm2:4923](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4923)

- [`net\discovery\mdns_record_parse_a`](../../docs/core_catalog/bindings/net.lm2#L4824)

  Parse an A record, returns the IPv4 address in the record

  **Call shape [`mdns_record_parse_a`](../../docs/core_catalog/bindings/net.lm2#L4824):**

  ```lm2
  net\discovery\mdns\mdns_record_parse_a(input_buffer input_size input_offset input_length input_addr)
  ```

  <a id="worked-capi_a74f2a5478d19ca2"></a>
  **LMX example · `mdns_record_parse_a`**

  Save the address returned by `mdns_record_parse_a` and check it before accessing the data.

  ```lm2
  @net\discovery\mdns\struct_sockaddr_in: address := net\discovery\mdns\mdns_record_parse_a(buffer size offset length addr)
  int: hasAddress := address != 0
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  **Implementation in header:** [mdns.h:1536](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-1536) · [LMX adapter: net.lm2:4810](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4810)

  Source: [mdns.h:314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-314) · [LMX adapter: net.lm2:4810](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4810) · [mdns.h:316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-316) · [LMX adapter: net.lm2:4810](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4810)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_mdns.md#method-capi_a74f2a5478d19ca2).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Multicast DNS](https://en.wikipedia.org/wiki/Multicast_DNS) · [C source: mdns.h:316 (mdns: mdns_record_parse_a)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-316) · [LMX adapter: net.lm2:4810](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4810)

- [`net\discovery\mdns_record_parse_aaaa`](../../docs/core_catalog/bindings/net.lm2#L4843)

  Parse an AAAA record, returns the IPv6 address in the record

  **Call shape [`mdns_record_parse_aaaa`](../../docs/core_catalog/bindings/net.lm2#L4843):**

  ```lm2
  net\discovery\mdns\mdns_record_parse_aaaa(input_buffer input_size input_offset input_length input_addr)
  ```

  **Implementation in header:** [mdns.h:1549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-1549) · [LMX adapter: net.lm2:4829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4829)

  Source: [mdns.h:319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-319) · [LMX adapter: net.lm2:4829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4829) · [mdns.h:321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-321) · [LMX adapter: net.lm2:4829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4829)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_mdns.md#method-capi_200d23e2526dfe95).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Multicast DNS](https://en.wikipedia.org/wiki/Multicast_DNS) · [C source: mdns.h:321 (mdns: mdns_record_parse_aaaa)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-321) · [LMX adapter: net.lm2:4829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4829)

- [`net\discovery\mdns_record_parse_ptr`](../../docs/core_catalog/bindings/net.lm2#L4783)

  Parse records functions

  **Call shape [`mdns_record_parse_ptr`](../../docs/core_catalog/bindings/net.lm2#L4783):**

  ```lm2
  net\discovery\mdns\mdns_record_parse_ptr(input_buffer input_size input_offset input_length input_strbuffer input_capacity)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Parse a PTR record, returns the name in the record

  </details>

  **Implementation in header:** [mdns.h:1504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-1504) · [LMX adapter: net.lm2:4767](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4767)

  Source: [mdns.h:302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-302) · [LMX adapter: net.lm2:4767](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4767) · [mdns.h:306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-306) · [LMX adapter: net.lm2:4767](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4767)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_mdns.md#method-capi_f136557c653d82f0).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Multicast DNS](https://en.wikipedia.org/wiki/Multicast_DNS) · [C source: mdns.h:306 (mdns: mdns_record_parse_ptr)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-306) · [LMX adapter: net.lm2:4767](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4767)

- [`net\discovery\mdns_record_parse_srv`](../../docs/core_catalog/bindings/net.lm2#L4763)

  Parse a SRV record, returns the priority, weight, port and name in the record

  **Call shape [`mdns_record_parse_srv`](../../docs/core_catalog/bindings/net.lm2#L4763):**

  ```lm2
  net\discovery\mdns\mdns_record_parse_srv(input_buffer input_size input_offset input_length input_strbuffer input_capacity)
  ```

  **Implementation in header:** [mdns.h:1514](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-1514) · [LMX adapter: net.lm2:4747](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4747)

  Source: [mdns.h:309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-309) · [LMX adapter: net.lm2:4747](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4747) · [mdns.h:311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-311) · [LMX adapter: net.lm2:4747](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4747)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_mdns.md#method-capi_3863965362d81c3a).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Multicast DNS](https://en.wikipedia.org/wiki/Multicast_DNS) · [C source: mdns.h:311 (mdns: mdns_record_parse_srv)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-311) · [LMX adapter: net.lm2:4747](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4747)

- [`net\discovery\mdns_record_parse_txt`](../../docs/core_catalog/bindings/net.lm2#L4805)

  Parse a TXT record, returns the number of key=value records parsed and stores the key-value pairs in the supplied buffer

  **Call shape [`mdns_record_parse_txt`](../../docs/core_catalog/bindings/net.lm2#L4805):**

  ```lm2
  net\discovery\mdns\mdns_record_parse_txt(input_buffer input_size input_offset input_length input_records input_capacity)
  ```

  **Implementation in header:** [mdns.h:1562](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-1562) · [LMX adapter: net.lm2:4788](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4788)

  Source: [mdns.h:324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-324) · [LMX adapter: net.lm2:4788](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4788) · [mdns.h:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-327) · [LMX adapter: net.lm2:4788](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4788)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_mdns.md#method-capi_d68661b4cf425fb7).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Multicast DNS](https://en.wikipedia.org/wiki/Multicast_DNS) · [C source: mdns.h:327 (mdns: mdns_record_parse_txt)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-327) · [LMX adapter: net.lm2:4788](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4788)

- [`net\discovery\mdns_record_update_rclass_ttl`](../../docs/core_catalog/bindings/net.lm2#L5355)

  **Call shape [`mdns_record_update_rclass_ttl`](../../docs/core_catalog/bindings/net.lm2#L5355):**

  ```lm2
  net\discovery\mdns\mdns_record_update_rclass_ttl(input_record input_rclass input_ttl)
  ```

  **Implementation in header:** [mdns.h:1287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-1287) · [LMX adapter: net.lm2:5347](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5347)

  Source: [mdns.h:1287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-1287) · [LMX adapter: net.lm2:5347](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5347)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_mdns.md#method-capi_bc34ebced1b41a21).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Multicast DNS](https://en.wikipedia.org/wiki/Multicast_DNS) · [C source: mdns.h:1287 (mdns: mdns_record_update_rclass_ttl)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-1287) · [LMX adapter: net.lm2:5347](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5347)

- [`net\discovery\mdns_records_parse`](../../docs/core_catalog/bindings/net.lm2#L5190)

  **Call shape [`mdns_records_parse`](../../docs/core_catalog/bindings/net.lm2#L5190):**

  ```lm2
  net\discovery\mdns\mdns_records_parse(input_sock input_from input_addrlen input_buffer input_size input_offset input_type input_query_id input_records input_callback input_user_data)
  ```

  **Implementation in header:** [mdns.h:776](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-776) · [LMX adapter: net.lm2:5161](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5161)

  Source: [mdns.h:776](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-776) · [LMX adapter: net.lm2:5161](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5161)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_mdns.md#method-capi_899e7ffb87dd17c0).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Multicast DNS](https://en.wikipedia.org/wiki/Multicast_DNS) · [C source: mdns.h:776 (mdns: mdns_records_parse)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-776) · [LMX adapter: net.lm2:5161](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5161)

### State and parameter queries

Queries return properties of an existing object, sizes and results of earlier work.

`records` is an answer-record array and `record_count` its element count; the result reports the number of DNS records produced by the collection.

- [`net\discovery\mdns_answer_get_record_count`](../../docs/core_catalog/bindings/net.lm2#L5342)

  **Call shape [`mdns_answer_get_record_count`](../../docs/core_catalog/bindings/net.lm2#L5342):**

  ```lm2
  net\discovery\mdns\mdns_answer_get_record_count(input_records input_record_count)
  ```

  <a id="worked-capi_bc5da6d05ca907af"></a>
  **LMX example · `mdns_answer_get_record_count`**

  Compare the result of `mdns_answer_get_record_count` with a threshold of 16, including the boundary.

  ```lm2
  uint16_t: measured := net\discovery\mdns\mdns_answer_get_record_count(records record_count)
  int: atLeast16 := measured >= 16
  ```

  The test is false for 15 and true for 16. The measured value remains available.

  **Implementation in header:** [mdns.h:1349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-1349) · [LMX adapter: net.lm2:5335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5335)

  Source: [mdns.h:1349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-1349) · [LMX adapter: net.lm2:5335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5335)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_mdns.md#method-capi_bc5da6d05ca907af).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Multicast DNS](https://en.wikipedia.org/wiki/Multicast_DNS) · [C source: mdns.h:1349 (mdns: mdns_answer_get_record_count)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-1349) · [LMX adapter: net.lm2:5335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5335)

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

- [`net\discovery\mdns_announce_multicast`](../../docs/core_catalog/bindings/net.lm2#L5065)

  Send a variable multicast mDNS announcement (as an unsolicited answer) with variable number of records.Buffer must be 32 bit aligned. Returns 0 if success, or <0 if error. Use this on service startup to announce your instance to the local network.

  **Call shape [`mdns_announce_multicast`](../../docs/core_catalog/bindings/net.lm2#L5065):**

  ```lm2
  net\discovery\mdns\mdns_announce_multicast(input_sock input_buffer input_capacity input_answer input_authority input_authority_count input_additional input_additional_count)
  ```

  **Implementation in header:** [mdns.h:1485](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-1485) · [LMX adapter: net.lm2:5042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5042)

  Source: [mdns.h:287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-287) · [LMX adapter: net.lm2:5042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5042) · [mdns.h:291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-291) · [LMX adapter: net.lm2:5042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5042)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_mdns.md#method-capi_a84d9e26160c5561).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Multicast DNS](https://en.wikipedia.org/wiki/Multicast_DNS) · [C source: mdns.h:291 (mdns: mdns_announce_multicast)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-291) · [LMX adapter: net.lm2:5042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5042)

- [`net\discovery\mdns_discovery_recv`](../../docs/core_catalog/bindings/net.lm2#L4968)

  Recieve unicast responses to a DNS-SD sent with mdns_discovery_send. Any data will be piped to the given callback for parsing. Buffer must be 32 bit aligned. Parsing is stopped when callback function returns non-zero. Returns the number of responses parsed.

  **Call shape [`mdns_discovery_recv`](../../docs/core_catalog/bindings/net.lm2#L4968):**

  ```lm2
  net\discovery\mdns\mdns_discovery_recv(input_sock input_buffer input_capacity input_callback input_user_data)
  ```

  **Implementation in header:** [mdns.h:879](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-879) · [LMX adapter: net.lm2:4950](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4950)

  Source: [mdns.h:228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-228) · [LMX adapter: net.lm2:4950](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4950) · [mdns.h:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-232) · [LMX adapter: net.lm2:4950](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4950)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_mdns.md#method-capi_da7693767397058a).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Multicast DNS](https://en.wikipedia.org/wiki/Multicast_DNS) · [C source: mdns.h:232 (mdns: mdns_discovery_recv)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-232) · [LMX adapter: net.lm2:4950](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4950)

- [`net\discovery\mdns_discovery_send`](../../docs/core_catalog/bindings/net.lm2#L4522)

  Send a multicast DNS-SD reqeuest on the given socket to discover available services. Returns 0 on success, or <0 if error.

  **Call shape [`mdns_discovery_send`](../../docs/core_catalog/bindings/net.lm2#L4522):**

  ```lm2
  net\discovery\mdns\mdns_discovery_send(input_sock)
  ```

  <a id="worked-capi_1a17c528ee5ca7a0"></a>
  **LMX example · `mdns_discovery_send`**

  Compare the result of `mdns_discovery_send` with a reference value `expected` of the same type.

  ```lm2
  int:
      observed := net\discovery\mdns\mdns_discovery_send(sock)
      matches := observed = expected
  ```

  The call runs once. On a mismatch both the actual and expected values remain available.

  **Implementation in header:** [mdns.h:874](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-874) · [LMX adapter: net.lm2:4515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4515)

  Source: [mdns.h:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-223) · [LMX adapter: net.lm2:4515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4515) · [mdns.h:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-226) · [LMX adapter: net.lm2:4515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4515)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_mdns.md#method-capi_1a17c528ee5ca7a0).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Multicast DNS](https://en.wikipedia.org/wiki/Multicast_DNS) · [C source: mdns.h:226 (mdns: mdns_discovery_send)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-226) · [LMX adapter: net.lm2:4515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4515)

- [`net\discovery\mdns_goodbye_multicast`](../../docs/core_catalog/bindings/net.lm2#L5080)

  Send a variable multicast mDNS announcement. Use this on service end for removing the resource from the local network. The records must be identical to the according announcement.

  **Call shape [`mdns_goodbye_multicast`](../../docs/core_catalog/bindings/net.lm2#L5080):**

  ```lm2
  net\discovery\mdns\mdns_goodbye_multicast(input_sock input_buffer input_capacity input_answer input_authority input_authority_count input_additional input_additional_count)
  ```

  **Implementation in header:** [mdns.h:1494](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-1494) · [LMX adapter: net.lm2:5042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5042)

  Source: [mdns.h:295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-295) · [LMX adapter: net.lm2:5042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5042) · [mdns.h:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-298) · [LMX adapter: net.lm2:5042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5042)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_mdns.md#method-capi_7d9b2d5a0eda1c06).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Multicast DNS](https://en.wikipedia.org/wiki/Multicast_DNS) · [C source: mdns.h:298 (mdns: mdns_goodbye_multicast)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-298) · [LMX adapter: net.lm2:5042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5042)

- [`net\discovery\mdns_htonl`](../../docs/core_catalog/bindings/net.lm2#L5330)

  **Call shape [`mdns_htonl`](../../docs/core_catalog/bindings/net.lm2#L5330):**

  ```lm2
  net\discovery\mdns\mdns_htonl(input_data input_val)
  ```

  **Implementation in header:** [mdns.h:380](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-380) · [LMX adapter: net.lm2:5323](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5323)

  Source: [mdns.h:380](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-380) · [LMX adapter: net.lm2:5323](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5323)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_mdns.md#method-capi_bc9e0d8a3104f2cc).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Multicast DNS](https://en.wikipedia.org/wiki/Multicast_DNS) · [C source: mdns.h:380 (mdns: mdns_htonl)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-380) · [LMX adapter: net.lm2:5323](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5323)

- [`net\discovery\mdns_htons`](../../docs/core_catalog/bindings/net.lm2#L5318)

  **Call shape [`mdns_htons`](../../docs/core_catalog/bindings/net.lm2#L5318):**

  ```lm2
  net\discovery\mdns\mdns_htons(input_data input_val)
  ```

  **Implementation in header:** [mdns.h:373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-373) · [LMX adapter: net.lm2:5311](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5311)

  Source: [mdns.h:373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-373) · [LMX adapter: net.lm2:5311](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5311)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_mdns.md#method-capi_d424090b5ccc1ee0).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Multicast DNS](https://en.wikipedia.org/wiki/Multicast_DNS) · [C source: mdns.h:373 (mdns: mdns_htons)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-373) · [LMX adapter: net.lm2:5311](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5311)

- [`net\discovery\mdns_multicast_send`](../../docs/core_catalog/bindings/net.lm2#L4858)

  **Call shape [`mdns_multicast_send`](../../docs/core_catalog/bindings/net.lm2#L4858):**

  ```lm2
  net\discovery\mdns\mdns_multicast_send(input_sock input_buffer input_size)
  ```

  **Implementation in header:** [mdns.h:819](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-819) · [LMX adapter: net.lm2:4848](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4848)

  Source: [mdns.h:819](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-819) · [LMX adapter: net.lm2:4848](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4848)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_mdns.md#method-capi_ea92f8e9c5dd89c4).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Multicast DNS](https://en.wikipedia.org/wiki/Multicast_DNS) · [C source: mdns.h:819 (mdns: mdns_multicast_send)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-819) · [LMX adapter: net.lm2:4848](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4848)

- [`net\discovery\mdns_ntohl`](../../docs/core_catalog/bindings/net.lm2#L4510)

  **Call shape [`mdns_ntohl`](../../docs/core_catalog/bindings/net.lm2#L4510):**

  ```lm2
  net\discovery\mdns\mdns_ntohl(input_data)
  ```

  **Implementation in header:** [mdns.h:366](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-366) · [LMX adapter: net.lm2:4505](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4505)

  Source: [mdns.h:366](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-366) · [LMX adapter: net.lm2:4505](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4505)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_mdns.md#method-capi_378426872175fead).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Multicast DNS](https://en.wikipedia.org/wiki/Multicast_DNS) · [C source: mdns.h:366 (mdns: mdns_ntohl)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-366) · [LMX adapter: net.lm2:4505](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4505)

- [`net\discovery\mdns_ntohs`](../../docs/core_catalog/bindings/net.lm2#L4501)

  Implementations

  **Call shape [`mdns_ntohs`](../../docs/core_catalog/bindings/net.lm2#L4501):**

  ```lm2
  net\discovery\mdns\mdns_ntohs(input_data)
  ```

  **Implementation in header:** [mdns.h:359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-359) · [LMX adapter: net.lm2:4495](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4495)

  Source: [mdns.h:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-356) · [LMX adapter: net.lm2:4495](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4495) · [mdns.h:359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-359) · [LMX adapter: net.lm2:4495](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4495)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_mdns.md#method-capi_37a84d2fbf02d1ca).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Multicast DNS](https://en.wikipedia.org/wiki/Multicast_DNS) · [C source: mdns.h:359 (mdns: mdns_ntohs)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-359) · [LMX adapter: net.lm2:4495](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4495)

- [`net\discovery\mdns_socket_listen`](../../docs/core_catalog/bindings/net.lm2#L4982)

  Listen for incoming multicast DNS-SD and mDNS query requests. The socket should have been opened on port MDNS_PORT using one of the mdns open or setup socket functions. Buffer must be 32 bit aligned. Parsing is stopped when callback function returns non-zero. Returns the number of queries parsed.

  **Call shape [`mdns_socket_listen`](../../docs/core_catalog/bindings/net.lm2#L4982):**

  ```lm2
  net\discovery\mdns\mdns_socket_listen(input_sock input_buffer input_capacity input_callback input_user_data)
  ```

  **Implementation in header:** [mdns.h:983](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-983) · [LMX adapter: net.lm2:4950](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4950)

  Source: [mdns.h:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-215) · [LMX adapter: net.lm2:4950](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4950) · [mdns.h:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-220) · [LMX adapter: net.lm2:4950](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4950)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_mdns.md#method-capi_46072de6decf85ed).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Multicast DNS](https://en.wikipedia.org/wiki/Multicast_DNS) · [C source: mdns.h:220 (mdns: mdns_socket_listen)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-220) · [LMX adapter: net.lm2:4950](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4950)

- [`net\discovery\mdns_socket_open_ipv4`](../../docs/core_catalog/bindings/net.lm2#L5402)

  mDNS/DNS-SD public API

  **Call shape [`mdns_socket_open_ipv4`](../../docs/core_catalog/bindings/net.lm2#L5402):**

  ```lm2
  net\discovery\mdns\mdns_socket_open_ipv4(input_saddr)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Open and setup a IPv4 socket for mDNS/DNS-SD. To bind the socket to a specific interface, pass
  in the appropriate socket address in saddr, otherwise pass a null pointer for INADDR_ANY. To
  send one-shot discovery requests and queries pass a null pointer or set 0 as port to assign a
  random user level ephemeral port. To run discovery service listening for incoming discoveries
  and queries, you must set MDNS_PORT as port.

  </details>

  **Implementation in header:** [mdns.h:387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-387) · [LMX adapter: net.lm2:5395](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5395)

  Source: [mdns.h:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-177) · [LMX adapter: net.lm2:5395](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5395) · [mdns.h:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-185) · [LMX adapter: net.lm2:5395](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5395)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_mdns.md#method-capi_1f6234831ce23796).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Multicast DNS](https://en.wikipedia.org/wiki/Multicast_DNS) · [C source: mdns.h:185 (mdns: mdns_socket_open_ipv4)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-185) · [LMX adapter: net.lm2:5395](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5395)

- [`net\discovery\mdns_socket_open_ipv6`](../../docs/core_catalog/bindings/net.lm2#L5417)

  Open and setup a IPv6 socket for mDNS/DNS-SD. To bind the socket to a specific interface, pass in the appropriate socket address in saddr, otherwise pass a null pointer for in6addr_any. To send one-shot discovery requests and queries pass a null pointer or set 0 as port to assign a random user level ephemeral port. To run discovery service listening for incoming discoveries and queries, you must set MDNS_PORT as port.

  **Call shape [`mdns_socket_open_ipv6`](../../docs/core_catalog/bindings/net.lm2#L5417):**

  ```lm2
  net\discovery\mdns\mdns_socket_open_ipv6(input_saddr)
  ```

  **Implementation in header:** [mdns.h:451](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-451) · [LMX adapter: net.lm2:5407](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5407)

  Source: [mdns.h:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-195) · [LMX adapter: net.lm2:5407](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5407) · [mdns.h:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-201) · [LMX adapter: net.lm2:5407](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5407)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_mdns.md#method-capi_8717cb23910b640f).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Multicast DNS](https://en.wikipedia.org/wiki/Multicast_DNS) · [C source: mdns.h:201 (mdns: mdns_socket_open_ipv6)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-201) · [LMX adapter: net.lm2:5407](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5407)

- [`net\discovery\mdns_string_equal`](../../docs/core_catalog/bindings/net.lm2#L4707)

  Compare if two strings are equal. If the strings are equal it returns >0 and the offset variables are updated to the end of the corresponding strings. If the strings are not equal it returns 0 and the offset variables are NOT updated.

  **Call shape [`mdns_string_equal`](../../docs/core_catalog/bindings/net.lm2#L4707):**

  ```lm2
  net\discovery\mdns\mdns_string_equal(input_buffer_lhs input_size_lhs input_ofs_lhs input_buffer_rhs input_size_rhs input_ofs_rhs)
  ```

  **Implementation in header:** [mdns.h:583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-583) · [LMX adapter: net.lm2:4689](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4689)

  Source: [mdns.h:341](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-341) · [LMX adapter: net.lm2:4689](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4689) · [mdns.h:345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-345) · [LMX adapter: net.lm2:4689](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4689)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_mdns.md#method-capi_8e59e636acd9c41b).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Multicast DNS](https://en.wikipedia.org/wiki/Multicast_DNS) · [C source: mdns.h:345 (mdns: mdns_string_equal)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-345) · [LMX adapter: net.lm2:4689](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4689)

- [`net\discovery\mdns_string_extract`](../../docs/core_catalog/bindings/net.lm2#L4728)

  Internal functions

  **Call shape [`mdns_string_extract`](../../docs/core_catalog/bindings/net.lm2#L4728):**

  ```lm2
  net\discovery\mdns\mdns_string_extract(input_buffer input_size input_offset input_str input_capacity)
  ```

  **Implementation in header:** [mdns.h:624](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-624) · [LMX adapter: net.lm2:4712](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4712)

  Source: [mdns.h:330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-330) · [LMX adapter: net.lm2:4712](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4712) · [mdns.h:333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-333) · [LMX adapter: net.lm2:4712](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4712)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_mdns.md#method-capi_642a96e44e5c447d).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Multicast DNS](https://en.wikipedia.org/wiki/Multicast_DNS) · [C source: mdns.h:333 (mdns: mdns_string_extract)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-333) · [LMX adapter: net.lm2:4712](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4712)

- [`net\discovery\mdns_string_find`](../../docs/core_catalog/bindings/net.lm2#L4668)

  **Call shape [`mdns_string_find`](../../docs/core_catalog/bindings/net.lm2#L4668):**

  ```lm2
  net\discovery\mdns\mdns_string_find(input_str input_length input_c input_offset)
  ```

  **Implementation in header:** [mdns.h:720](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-720) · [LMX adapter: net.lm2:4656](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4656)

  Source: [mdns.h:339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-339) · [LMX adapter: net.lm2:4656](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4656)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_mdns.md#method-capi_884a7667dd951244).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Multicast DNS](https://en.wikipedia.org/wiki/Multicast_DNS) · [C source: mdns.h:339 (mdns: mdns_string_find)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-339) · [LMX adapter: net.lm2:4656](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4656)

- [`net\discovery\mdns_string_make`](../../docs/core_catalog/bindings/net.lm2#L5212)

  **Call shape [`mdns_string_make`](../../docs/core_catalog/bindings/net.lm2#L5212):**

  ```lm2
  net\discovery\mdns\mdns_string_make(input_buffer input_capacity input_data input_name input_length input_string_table)
  ```

  **Implementation in header:** [mdns.h:738](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-738) · [LMX adapter: net.lm2:5195](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5195)

  Source: [mdns.h:349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-349) · [LMX adapter: net.lm2:5195](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5195)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_mdns.md#method-capi_b09883d699f0366e).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Multicast DNS](https://en.wikipedia.org/wiki/Multicast_DNS) · [C source: mdns.h:349 (mdns: mdns_string_make)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-349) · [LMX adapter: net.lm2:5195](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5195)

  <a id="scenario-more_systems_mdns_name"></a>
  **Pack a domain name into mDNS wire format**

  The name printer.local. travels as length-prefixed labels rather than an ordinary string. Encode it in a buffer without sending a packet.

  ```lm3
  include: "../bindings/net.lm2"
  include: "../bindings/standard.lm2"

  MoreSystemsMdnsName:
      return: int
      run:
          [64]uchar: wire
          [64]char: decoded
          Standard\memset(@wire[0] 0 64)
          size_t: offset := 0
          @: end := net\discovery\mdns\mdns_string_make(@wire[0] 64 @wire[0] "printer.local." 14 0)
          Standard\assert(end = @wire[15] && wire[0] = 7 && wire[8] = 5 && wire[14] = 0)
          net\discovery\mdns\mdns_string_t: name := net\discovery\mdns\mdns_string_extract(@wire[0] 15 @offset @decoded[0] 64)
          Standard\assert(name\length = 14 && Standard\memcmp(name\str "printer.local." 14) = 0)
          Standard\assert(offset = 15)
          Standard\puts("mDNS name: printer.local.; wire bytes = 15")
          return: 0
  ```

  Reading it back restores the original name and advances the offset just past the terminating zero byte.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_mdns_name.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_mdns_name.lm3&lang=en&ref=main#line-1)

- [`net\discovery\mdns_string_make_ref`](../../docs/core_catalog/bindings/net.lm2#L5306)

  **Call shape [`mdns_string_make_ref`](../../docs/core_catalog/bindings/net.lm2#L5306):**

  ```lm2
  net\discovery\mdns\mdns_string_make_ref(input_data input_capacity input_ref_offset)
  ```

  **Implementation in header:** [mdns.h:731](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-731) · [LMX adapter: net.lm2:5298](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5298)

  Source: [mdns.h:731](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-731) · [LMX adapter: net.lm2:5298](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5298)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_mdns.md#method-capi_bed42eb848210876).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Multicast DNS](https://en.wikipedia.org/wiki/Multicast_DNS) · [C source: mdns.h:731 (mdns: mdns_string_make_ref)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-731) · [LMX adapter: net.lm2:5298](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5298)

- [`net\discovery\mdns_string_skip`](../../docs/core_catalog/bindings/net.lm2#L4684)

  **Call shape [`mdns_string_skip`](../../docs/core_catalog/bindings/net.lm2#L4684):**

  ```lm2
  net\discovery\mdns\mdns_string_skip(input_buffer input_size input_offset)
  ```

  **Implementation in header:** [mdns.h:563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-563) · [LMX adapter: net.lm2:4673](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4673)

  Source: [mdns.h:336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-336) · [LMX adapter: net.lm2:4673](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4673)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_mdns.md#method-capi_32f779f0e904eadb).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Multicast DNS](https://en.wikipedia.org/wiki/Multicast_DNS) · [C source: mdns.h:336 (mdns: mdns_string_skip)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-336) · [LMX adapter: net.lm2:4673](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4673)

- [`net\discovery\mdns_string_table_add`](../../docs/core_catalog/bindings/net.lm2#L5390)

  **Call shape [`mdns_string_table_add`](../../docs/core_catalog/bindings/net.lm2#L5390):**

  ```lm2
  net\discovery\mdns\mdns_string_table_add(input_string_table input_offset)
  ```

  **Implementation in header:** [mdns.h:706](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-706) · [LMX adapter: net.lm2:5382](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5382)

  Source: [mdns.h:706](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-706) · [LMX adapter: net.lm2:5382](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5382)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_mdns.md#method-capi_402df844843cc741).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Multicast DNS](https://en.wikipedia.org/wiki/Multicast_DNS) · [C source: mdns.h:706 (mdns: mdns_string_table_add)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-706) · [LMX adapter: net.lm2:5382](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5382)

- [`net\discovery\mdns_string_table_find`](../../docs/core_catalog/bindings/net.lm2#L5377)

  **Call shape [`mdns_string_table_find`](../../docs/core_catalog/bindings/net.lm2#L5377):**

  ```lm2
  net\discovery\mdns\mdns_string_table_find(input_string_table input_buffer input_capacity input_str input_first_length input_total_length)
  ```

  **Implementation in header:** [mdns.h:662](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-662) · [LMX adapter: net.lm2:5360](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5360)

  Source: [mdns.h:353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-353) · [LMX adapter: net.lm2:5360](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5360)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_mdns.md#method-capi_86c71b9670a73bb6).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Multicast DNS](https://en.wikipedia.org/wiki/Multicast_DNS) · [C source: mdns.h:353 (mdns: mdns_string_table_find)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-353) · [LMX adapter: net.lm2:5360](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5360)

- [`net\discovery\mdns_unicast_send`](../../docs/core_catalog/bindings/net.lm2#L4877)

  **Call shape [`mdns_unicast_send`](../../docs/core_catalog/bindings/net.lm2#L4877):**

  ```lm2
  net\discovery\mdns\mdns_unicast_send(input_sock input_address input_address_size input_buffer input_size)
  ```

  **Implementation in header:** [mdns.h:810](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-810) · [LMX adapter: net.lm2:4863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4863)

  Source: [mdns.h:810](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-810) · [LMX adapter: net.lm2:4863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4863)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_mdns.md#method-capi_934c8b2d08754182).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Multicast DNS](https://en.wikipedia.org/wiki/Multicast_DNS) · [C source: mdns.h:810 (mdns: mdns_unicast_send)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-810) · [LMX adapter: net.lm2:4863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4863)

<a id="example-capi_37a84d2fbf02d1ca"></a>
#### LMX example · `mdns_ntohs`

A DNS message stores the high byte first. Read hexadecimal bytes `12 34`.

```lm2
DnsNumber:
    const: @: bytes
    return: uint16_t
    run:
        return: net\discovery\mdns\mdns_ntohs(bytes)
```

The result is `0x1234`, or 4660, ready for arithmetic.

[`mdns_ntohs`](../../docs/core_catalog/bindings/help/network_extra_mdns.md#method-capi_37a84d2fbf02d1ca) · [Reference inputs](../../docs/core_catalog/bindings/network_extra_mdns.help.lm2#L53) · [Call check](../../docs/core_catalog/bindings/network_extra_mdns.help.lm2#L67)

**Practical examples**

- [Pack a domain name into mDNS wire format](../../docs/core_catalog/bindings/help/network_extra_mdns.md#scenario-more_systems_mdns_name)

### State and parameter queries

Queries return properties of an existing object, sizes and results of earlier work.

| Arguments | Purpose and use |
| --- | --- |
| `rawdata`, `size`, `offset` | The source DNS packet, its byte size and the next name-label offset. |
| `val` | A label length/type byte; is_string_ref tests whether it denotes a compressed reference. |

- [`net\discovery\mdns_get_next_substring`](../../docs/core_catalog/bindings/net.lm2#L4742)

  **Call shape [`mdns_get_next_substring`](../../docs/core_catalog/bindings/net.lm2#L4742):**

  ```lm2
  net\discovery\mdns\mdns_get_next_substring(input_rawdata input_size input_offset)
  ```

  **Implementation in header:** [mdns.h:529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-529) · [LMX adapter: net.lm2:4733](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4733)

  Source: [mdns.h:529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-529) · [LMX adapter: net.lm2:4733](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4733)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_mdns.md#method-capi_2c56395c37e49ceb).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Multicast DNS](https://en.wikipedia.org/wiki/Multicast_DNS) · [C source: mdns.h:529 (mdns: mdns_get_next_substring)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-529) · [LMX adapter: net.lm2:4733](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4733)

- [`net\discovery\mdns_is_string_ref`](../../docs/core_catalog/bindings/net.lm2#L5463)

  **Call shape [`mdns_is_string_ref`](../../docs/core_catalog/bindings/net.lm2#L5463):**

  ```lm2
  net\discovery\mdns\mdns_is_string_ref(input_val)
  ```

  <a id="worked-capi_86bb8d8fb1a9f919"></a>
  **LMX example · `mdns_is_string_ref`**

  Record the answer from `mdns_is_string_ref` and count true results.

  ```lm2
  int: matches := 0, flag := net\discovery\mdns\mdns_is_string_ref(val)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  **Implementation in header:** [mdns.h:524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-524) · [LMX adapter: net.lm2:5458](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5458)

  Source: [mdns.h:524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-524) · [LMX adapter: net.lm2:5458](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5458)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_mdns.md#method-capi_86bb8d8fb1a9f919).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Multicast DNS](https://en.wikipedia.org/wiki/Multicast_DNS) · [C source: mdns.h:524 (mdns: mdns_is_string_ref)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-524) · [LMX adapter: net.lm2:5458](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5458)

### Completion and release

Completion operations close an exchange or release resources owned by an object.

`sock` is the mDNS socket to close.

- [`net\discovery\mdns_socket_close`](../../docs/core_catalog/bindings/net.lm2#L4531)

  Close a socket opened with mdns_socket_open_ipv4 and mdns_socket_open_ipv6.

  **Call shape [`mdns_socket_close`](../../docs/core_catalog/bindings/net.lm2#L4531):**

  ```lm2
  net\discovery\mdns\mdns_socket_close(input_sock)
  ```

  <a id="worked-capi_3fddaf01b5767298"></a>
  **LMX example · `mdns_socket_close`**

  Finish using the resource once, even when control reaches this code repeatedly.

  ```lm2
  if: releasePending
      net\discovery\mdns\mdns_socket_close(sock)
      releasePending := 0
  ```

  The owner sets `releasePending` after acquiring the resource. A second pass with the flag cleared skips `mdns_socket_close`.

  **Implementation in header:** [mdns.h:515](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-515) · [LMX adapter: net.lm2:4526](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4526)

  Source: [mdns.h:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-211) · [LMX adapter: net.lm2:4526](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4526) · [mdns.h:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-213) · [LMX adapter: net.lm2:4526](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4526)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_mdns.md#method-capi_3fddaf01b5767298).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Multicast DNS](https://en.wikipedia.org/wiki/Multicast_DNS) · [C source: mdns.h:213 (mdns: mdns_socket_close)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-213) · [LMX adapter: net.lm2:4526](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4526)

### Settings and callbacks

Settings control subsequent work; a callback connects an event to an application handler.

`sock` is an open socket; `saddr` supplies the local IPv4/IPv6 address for mDNS multicast configuration.

- [`net\discovery\mdns_socket_setup_ipv4`](../../docs/core_catalog/bindings/net.lm2#L5139)

  Setup an already opened IPv4 socket for mDNS/DNS-SD. To bind the socket to a specific interface, pass in the appropriate socket address in saddr, otherwise pass a null pointer for INADDR_ANY. To send one-shot discovery requests and queries pass a null pointer or set 0 as port to assign a random user level ephemeral port. To run discovery service listening for incoming discoveries and queries, you must set MDNS_PORT as port.

  **Call shape [`mdns_socket_setup_ipv4`](../../docs/core_catalog/bindings/net.lm2#L5139):**

  ```lm2
  net\discovery\mdns\mdns_socket_setup_ipv4(input_sock input_saddr)
  ```

  <a id="worked-capi_f95f9e332768de1b"></a>
  **LMX example · `mdns_socket_setup_ipv4`**

  Compare the result of `mdns_socket_setup_ipv4` with a reference value `expected` of the same type.

  ```lm2
  int:
      observed := net\discovery\mdns\mdns_socket_setup_ipv4(sock saddr)
      matches := observed = expected
  ```

  The call runs once. On a mismatch both the actual and expected values remain available.

  **Implementation in header:** [mdns.h:399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-399) · [LMX adapter: net.lm2:5127](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5127)

  Source: [mdns.h:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-187) · [LMX adapter: net.lm2:5127](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5127) · [mdns.h:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-193) · [LMX adapter: net.lm2:5127](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5127)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_mdns.md#method-capi_f95f9e332768de1b).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Multicast DNS](https://en.wikipedia.org/wiki/Multicast_DNS) · [C source: mdns.h:193 (mdns: mdns_socket_setup_ipv4)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-193) · [LMX adapter: net.lm2:5127](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5127)

- [`net\discovery\mdns_socket_setup_ipv6`](../../docs/core_catalog/bindings/net.lm2#L5156)

  Setup an already opened IPv6 socket for mDNS/DNS-SD. To bind the socket to a specific interface, pass in the appropriate socket address in saddr, otherwise pass a null pointer for in6addr_any. To send one-shot discovery requests and queries pass a null pointer or set 0 as port to assign a random user level ephemeral port. To run discovery service listening for incoming discoveries and queries, you must set MDNS_PORT as port.

  **Call shape [`mdns_socket_setup_ipv6`](../../docs/core_catalog/bindings/net.lm2#L5156):**

  ```lm2
  net\discovery\mdns\mdns_socket_setup_ipv6(input_sock input_saddr)
  ```

  **Implementation in header:** [mdns.h:463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-463) · [LMX adapter: net.lm2:5144](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5144)

  Source: [mdns.h:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-203) · [LMX adapter: net.lm2:5144](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5144) · [mdns.h:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-209) · [LMX adapter: net.lm2:5144](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5144)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_mdns.md#method-capi_33d90b6d763b00af).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Multicast DNS](https://en.wikipedia.org/wiki/Multicast_DNS) · [C source: mdns.h:209 (mdns: mdns_socket_setup_ipv6)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-209) · [LMX adapter: net.lm2:5144](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5144)

[All operator groups](../operators.en.md)
