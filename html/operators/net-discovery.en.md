# Network service discovery

Network service discovery — the mdns library.

[All operator groups](../operators.en.md)

An **adapter** is an LMX method that passes arguments to an external library function. Tables use that function's parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `net.discovery`.

Service discovery uses DNS records in local communication. An application builds a query or announcement, sends it through a socket and parses the records it receives; service name, address and port describe different parts of the result.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| mdns | [Help](../../docs/core_catalog/bindings/network_extra_mdns.help.lm2) · [Example](../../docs/core_catalog/bindings/help/network_extra_mdns.md#example) | [Adapters](../../docs/core_catalog/bindings/net.lm2#L4319) | Local-network service discovery and Multicast DNS packet processing. |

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

- [`net.discovery\mdns_answer_add_question_unicast`](../../docs/core_catalog/bindings/net.lm2#L4975)

  **Call shape [`mdns_answer_add_question_unicast`](../../docs/core_catalog/bindings/net.lm2#L4975):**

  ```lm2
  net.discovery\mdns\mdns_answer_add_question_unicast(input_buffer input_capacity input_data input_record_type input_name input_name_length input_string_table)
  ```

  **Implementation in header:** [mdns.h:1195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-1195) · [LMX adapter: net.lm2:4956](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4956)

  Source: [mdns.h:1195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-1195) · [LMX adapter: net.lm2:4956](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4956)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_mdns.md#method-capi_ec2f65bceca4d6f8).

  <a id="reading-method-capi_ec2f65bceca4d6f8"></a>

  [Explore: How DNS turns names into addresses and discovers nearby devices](../read.html?doc=html/reading/names-addresses.en.md&lang=en)

- [`net.discovery\mdns_answer_add_record`](../../docs/core_catalog/bindings/net.lm2#L4940)

  **Call shape [`mdns_answer_add_record`](../../docs/core_catalog/bindings/net.lm2#L4940):**

  ```lm2
  net.discovery\mdns\mdns_answer_add_record(input_buffer input_capacity input_data input_record input_string_table)
  ```

  **Implementation in header:** [mdns.h:1229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-1229) · [LMX adapter: net.lm2:4925](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4925)

  Source: [mdns.h:1229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-1229) · [LMX adapter: net.lm2:4925](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4925)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_mdns.md#method-capi_efea4498a780a29f).

  <a id="reading-method-capi_efea4498a780a29f"></a>

  [Explore: How DNS turns names into addresses and discovers nearby devices](../read.html?doc=html/reading/names-addresses.en.md&lang=en)

- [`net.discovery\mdns_answer_add_record_header`](../../docs/core_catalog/bindings/net.lm2#L4951)

  **Call shape [`mdns_answer_add_record_header`](../../docs/core_catalog/bindings/net.lm2#L4951):**

  ```lm2
  net.discovery\mdns\mdns_answer_add_record_header(input_buffer input_capacity input_data input_record input_string_table)
  ```

  **Implementation in header:** [mdns.h:1212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-1212) · [LMX adapter: net.lm2:4925](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4925)

  Source: [mdns.h:1212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-1212) · [LMX adapter: net.lm2:4925](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4925)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_mdns.md#method-capi_b05b0d71f487e44f).

  <a id="reading-method-capi_b05b0d71f487e44f"></a>

  [Explore: How DNS turns names into addresses and discovers nearby devices](../read.html?doc=html/reading/names-addresses.en.md&lang=en)

- [`net.discovery\mdns_answer_add_txt_record`](../../docs/core_catalog/bindings/net.lm2#L5001)

  **Call shape [`mdns_answer_add_txt_record`](../../docs/core_catalog/bindings/net.lm2#L5001):**

  ```lm2
  net.discovery\mdns\mdns_answer_add_txt_record(input_buffer input_capacity input_data input_records input_record_count input_rclass input_ttl input_string_table)
  ```

  **Implementation in header:** [mdns.h:1299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-1299) · [LMX adapter: net.lm2:4980](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4980)

  Source: [mdns.h:1299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-1299) · [LMX adapter: net.lm2:4980](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4980)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_mdns.md#method-capi_d7ade5cc4a9564e6).

  <a id="reading-method-capi_d7ade5cc4a9564e6"></a>

  [Explore: How DNS turns names into addresses and discovers nearby devices](../read.html?doc=html/reading/names-addresses.en.md&lang=en)

- [`net.discovery\mdns_answer_multicast_rclass_ttl`](../../docs/core_catalog/bindings/net.lm2#L4745)

  **Call shape [`mdns_answer_multicast_rclass_ttl`](../../docs/core_catalog/bindings/net.lm2#L4745):**

  ```lm2
  net.discovery\mdns\mdns_answer_multicast_rclass_ttl(input_sock input_buffer input_capacity input_answer input_authority input_authority_count input_additional input_additional_count input_rclass input_ttl)
  ```

  **Implementation in header:** [mdns.h:1427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-1427) · [LMX adapter: net.lm2:4721](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4721)

  Source: [mdns.h:1427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-1427) · [LMX adapter: net.lm2:4721](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4721)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_mdns.md#method-capi_0ab316597d6a7642).

  <a id="reading-method-capi_0ab316597d6a7642"></a>

  [Explore: How DNS turns names into addresses and discovers nearby devices](../read.html?doc=html/reading/names-addresses.en.md&lang=en)

- [`net.discovery\mdns_multiquery_send`](../../docs/core_catalog/bindings/net.lm2#L4830)

  Send a multicast mDNS query on the given socket for the given service names. The supplied buffer will be used to build the query packet and must be 32 bit aligned. The query ID can be set to non-zero to filter responses, however the RFC states that the query ID SHOULD be set to 0 for multicast queries.

  **Call shape [`mdns_multiquery_send`](../../docs/core_catalog/bindings/net.lm2#L4830):**

  ```lm2
  net.discovery\mdns\mdns_multiquery_send(input_sock input_query input_count input_buffer input_capacity input_query_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Send a multicast mDNS query on the given socket for the given service names. The supplied buffer will be used to build the query packet and must be 32 bit aligned. The query ID can be set to non-zero to filter responses, however the RFC states that the query ID SHOULD be set to 0 for multicast queries.

  Each additional service name query consists of a triplet - a record type (mdns_record_type_t), a name string pointer (const char*) and a name length (size_t). The list of variable arguments should be terminated with a record type of 0. The query will request a unicast response if the socket is bound to an ephemeral port, or a multicast response if the socket is bound to mDNS port 5353.

  Returns the used query ID, or <0 if error.

  </details>

  **Implementation in header:** [mdns.h:1074](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-1074) · [LMX adapter: net.lm2:4810](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4810)

  Source: [mdns.h:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-245) · [LMX adapter: net.lm2:4810](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4810) · [mdns.h:254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-254) · [LMX adapter: net.lm2:4810](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4810)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_mdns.md#method-capi_5571ffa97b189815).

  <a id="reading-method-capi_5571ffa97b189815"></a>

  [Explore: How DNS turns names into addresses and discovers nearby devices](../read.html?doc=html/reading/names-addresses.en.md&lang=en)

- [`net.discovery\mdns_query_answer_multicast`](../../docs/core_catalog/bindings/net.lm2#L4805)

  Send a variable multicast mDNS query answer to any question with variable number of records. Use the top bit of the query class field (MDNS_UNICAST_RESPONSE) in the query recieved to determine if the answer should be sent unicast (bit set) or multicast (bit not set). Buffer must be 32 bit aligned. Returns 0 if success, or <0 if error.

  **Call shape [`mdns_query_answer_multicast`](../../docs/core_catalog/bindings/net.lm2#L4805):**

  ```lm2
  net.discovery\mdns\mdns_query_answer_multicast(input_sock input_buffer input_capacity input_answer input_authority input_authority_count input_additional input_additional_count)
  ```

  **Implementation in header:** [mdns.h:1476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-1476) · [LMX adapter: net.lm2:4750](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4750)

  Source: [mdns.h:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-278) · [LMX adapter: net.lm2:4750](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4750) · [mdns.h:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-283) · [LMX adapter: net.lm2:4750](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4750)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_mdns.md#method-capi_981c2be807c5abac).

  <a id="reading-method-capi_981c2be807c5abac"></a>

  [Explore: How DNS turns names into addresses and discovers nearby devices](../read.html?doc=html/reading/names-addresses.en.md&lang=en)

- [`net.discovery\mdns_query_answer_unicast`](../../docs/core_catalog/bindings/net.lm2#L4626)

  Send a variable unicast mDNS query answer to any question with variable number of records to the given address. Use the top bit of the query class field (MDNS_UNICAST_RESPONSE) in the query recieved to determine if the answer should be sent unicast (bit set) or multicast (bit not set). Buffer must be 32 bit aligned. The record type and name should match the data from the query recieved. Returns 0 if success, or <0 if error.

  **Call shape [`mdns_query_answer_unicast`](../../docs/core_catalog/bindings/net.lm2#L4626):**

  ```lm2
  net.discovery\mdns\mdns_query_answer_unicast(input_sock input_address input_address_size input_buffer input_capacity input_query_id input_record_type input_name input_name_length input_answer input_authority input_authority_count input_additional input_additional_count)
  ```

  **Implementation in header:** [mdns.h:1363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-1363) · [LMX adapter: net.lm2:4590](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4590)

  Source: [mdns.h:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-266) · [LMX adapter: net.lm2:4590](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4590) · [mdns.h:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-272) · [LMX adapter: net.lm2:4590](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4590)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_mdns.md#method-capi_2cc0bd03e586fe76).

  <a id="reading-method-capi_2cc0bd03e586fe76"></a>

  [Explore: How DNS turns names into addresses and discovers nearby devices](../read.html?doc=html/reading/names-addresses.en.md&lang=en)

- [`net.discovery\mdns_query_recv`](../../docs/core_catalog/bindings/net.lm2#L4716)

  Receive unicast responses to a mDNS query sent with mdns_[multi]query_send, optionally filtering out any responses not matching the given query ID. Set the query ID to 0 to parse all responses, even if it is not matching the query ID set in a specific query. Any data will be piped to the given callback for parsing. Buffer must be 32 bit aligned. Parsing is stopped when callback function returns non-zero. Returns the number of responses parsed.

  **Call shape [`mdns_query_recv`](../../docs/core_catalog/bindings/net.lm2#L4716):**

  ```lm2
  net.discovery\mdns\mdns_query_recv(input_sock input_buffer input_capacity input_callback input_user_data input_query_id)
  ```

  **Implementation in header:** [mdns.h:1128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-1128) · [LMX adapter: net.lm2:4695](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4695)

  Source: [mdns.h:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-257) · [LMX adapter: net.lm2:4695](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4695) · [mdns.h:263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-263) · [LMX adapter: net.lm2:4695](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4695)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_mdns.md#method-capi_72f6900ad2547067).

  <a id="reading-method-capi_72f6900ad2547067"></a>

  [Explore: How DNS turns names into addresses and discovers nearby devices](../read.html?doc=html/reading/names-addresses.en.md&lang=en)

- [`net.discovery\mdns_query_send`](../../docs/core_catalog/bindings/net.lm2#L4653)

  Send a multicast mDNS query on the given socket for the given service name. The supplied buffer will be used to build the query packet and must be 32 bit aligned. The query ID can be set to non-zero to filter responses, however the RFC states that the query ID SHOULD be set to 0 for multicast queries. The query will request a unicast response if the socket is bound to an ephemeral port, or a multicast response if the socket is bound to mDNS port 5353. Returns the used query ID, or <0 if error.

  **Call shape [`mdns_query_send`](../../docs/core_catalog/bindings/net.lm2#L4653):**

  ```lm2
  net.discovery\mdns\mdns_query_send(input_sock input_type input_name input_length input_buffer input_capacity input_query_id)
  ```

  **Implementation in header:** [mdns.h:1064](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-1064) · [LMX adapter: net.lm2:4631](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4631)

  Source: [mdns.h:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-235) · [LMX adapter: net.lm2:4631](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4631) · [mdns.h:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-242) · [LMX adapter: net.lm2:4631](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4631)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_mdns.md#method-capi_780cb7c04ca944dc).

  <a id="reading-method-capi_780cb7c04ca944dc"></a>

  [Explore: How DNS turns names into addresses and discovers nearby devices](../read.html?doc=html/reading/names-addresses.en.md&lang=en)

- [`net.discovery\mdns_record_parse_a`](../../docs/core_catalog/bindings/net.lm2#L4532)

  Parse an A record, returns the IPv4 address in the record

  **Call shape [`mdns_record_parse_a`](../../docs/core_catalog/bindings/net.lm2#L4532):**

  ```lm2
  net.discovery\mdns\mdns_record_parse_a(input_buffer input_size input_offset input_length input_addr)
  ```

  <a id="worked-capi_a74f2a5478d19ca2"></a>
  **LMX example · `mdns_record_parse_a`**

  Save the address returned by `mdns_record_parse_a` and check it before accessing the data.

  ```lm2
  address :@net.discovery\mdns\struct_sockaddr_in net.discovery\mdns\mdns_record_parse_a(buffer size offset length addr)
  hasAddress :int (address != 0)
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  **Implementation in header:** [mdns.h:1536](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-1536) · [LMX adapter: net.lm2:4518](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4518)

  Source: [mdns.h:314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-314) · [LMX adapter: net.lm2:4518](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4518) · [mdns.h:316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-316) · [LMX adapter: net.lm2:4518](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4518)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_mdns.md#method-capi_a74f2a5478d19ca2).

  <a id="reading-method-capi_a74f2a5478d19ca2"></a>

  [Explore: How DNS turns names into addresses and discovers nearby devices](../read.html?doc=html/reading/names-addresses.en.md&lang=en)

- [`net.discovery\mdns_record_parse_aaaa`](../../docs/core_catalog/bindings/net.lm2#L4551)

  Parse an AAAA record, returns the IPv6 address in the record

  **Call shape [`mdns_record_parse_aaaa`](../../docs/core_catalog/bindings/net.lm2#L4551):**

  ```lm2
  net.discovery\mdns\mdns_record_parse_aaaa(input_buffer input_size input_offset input_length input_addr)
  ```

  **Implementation in header:** [mdns.h:1549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-1549) · [LMX adapter: net.lm2:4537](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4537)

  Source: [mdns.h:319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-319) · [LMX adapter: net.lm2:4537](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4537) · [mdns.h:321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-321) · [LMX adapter: net.lm2:4537](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4537)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_mdns.md#method-capi_200d23e2526dfe95).

  <a id="reading-method-capi_200d23e2526dfe95"></a>

  [Explore: How DNS turns names into addresses and discovers nearby devices](../read.html?doc=html/reading/names-addresses.en.md&lang=en)

- [`net.discovery\mdns_record_parse_ptr`](../../docs/core_catalog/bindings/net.lm2#L4491)

  Parse records functions

  **Call shape [`mdns_record_parse_ptr`](../../docs/core_catalog/bindings/net.lm2#L4491):**

  ```lm2
  net.discovery\mdns\mdns_record_parse_ptr(input_buffer input_size input_offset input_length input_strbuffer input_capacity)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Parse a PTR record, returns the name in the record

  </details>

  **Implementation in header:** [mdns.h:1504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-1504) · [LMX adapter: net.lm2:4475](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4475)

  Source: [mdns.h:302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-302) · [LMX adapter: net.lm2:4475](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4475) · [mdns.h:306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-306) · [LMX adapter: net.lm2:4475](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4475)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_mdns.md#method-capi_f136557c653d82f0).

  <a id="reading-method-capi_f136557c653d82f0"></a>

  [Explore: How DNS turns names into addresses and discovers nearby devices](../read.html?doc=html/reading/names-addresses.en.md&lang=en)

- [`net.discovery\mdns_record_parse_srv`](../../docs/core_catalog/bindings/net.lm2#L4471)

  Parse a SRV record, returns the priority, weight, port and name in the record

  **Call shape [`mdns_record_parse_srv`](../../docs/core_catalog/bindings/net.lm2#L4471):**

  ```lm2
  net.discovery\mdns\mdns_record_parse_srv(input_buffer input_size input_offset input_length input_strbuffer input_capacity)
  ```

  **Implementation in header:** [mdns.h:1514](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-1514) · [LMX adapter: net.lm2:4455](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4455)

  Source: [mdns.h:309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-309) · [LMX adapter: net.lm2:4455](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4455) · [mdns.h:311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-311) · [LMX adapter: net.lm2:4455](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4455)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_mdns.md#method-capi_3863965362d81c3a).

  <a id="reading-method-capi_3863965362d81c3a"></a>

  [Explore: How DNS turns names into addresses and discovers nearby devices](../read.html?doc=html/reading/names-addresses.en.md&lang=en)

- [`net.discovery\mdns_record_parse_txt`](../../docs/core_catalog/bindings/net.lm2#L4513)

  Parse a TXT record, returns the number of key=value records parsed and stores the key-value pairs in the supplied buffer

  **Call shape [`mdns_record_parse_txt`](../../docs/core_catalog/bindings/net.lm2#L4513):**

  ```lm2
  net.discovery\mdns\mdns_record_parse_txt(input_buffer input_size input_offset input_length input_records input_capacity)
  ```

  **Implementation in header:** [mdns.h:1562](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-1562) · [LMX adapter: net.lm2:4496](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4496)

  Source: [mdns.h:324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-324) · [LMX adapter: net.lm2:4496](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4496) · [mdns.h:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-327) · [LMX adapter: net.lm2:4496](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4496)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_mdns.md#method-capi_d68661b4cf425fb7).

  <a id="reading-method-capi_d68661b4cf425fb7"></a>

  [Explore: How DNS turns names into addresses and discovers nearby devices](../read.html?doc=html/reading/names-addresses.en.md&lang=en)

- [`net.discovery\mdns_record_update_rclass_ttl`](../../docs/core_catalog/bindings/net.lm2#L5063)

  **Call shape [`mdns_record_update_rclass_ttl`](../../docs/core_catalog/bindings/net.lm2#L5063):**

  ```lm2
  net.discovery\mdns\mdns_record_update_rclass_ttl(input_record input_rclass input_ttl)
  ```

  **Implementation in header:** [mdns.h:1287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-1287) · [LMX adapter: net.lm2:5055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5055)

  Source: [mdns.h:1287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-1287) · [LMX adapter: net.lm2:5055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5055)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_mdns.md#method-capi_bc34ebced1b41a21).

  <a id="reading-method-capi_bc34ebced1b41a21"></a>

  [Explore: How DNS turns names into addresses and discovers nearby devices](../read.html?doc=html/reading/names-addresses.en.md&lang=en)

- [`net.discovery\mdns_records_parse`](../../docs/core_catalog/bindings/net.lm2#L4898)

  **Call shape [`mdns_records_parse`](../../docs/core_catalog/bindings/net.lm2#L4898):**

  ```lm2
  net.discovery\mdns\mdns_records_parse(input_sock input_from input_addrlen input_buffer input_size input_offset input_type input_query_id input_records input_callback input_user_data)
  ```

  **Implementation in header:** [mdns.h:776](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-776) · [LMX adapter: net.lm2:4869](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4869)

  Source: [mdns.h:776](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-776) · [LMX adapter: net.lm2:4869](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4869)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_mdns.md#method-capi_899e7ffb87dd17c0).

  <a id="reading-method-capi_899e7ffb87dd17c0"></a>

  [Explore: How DNS turns names into addresses and discovers nearby devices](../read.html?doc=html/reading/names-addresses.en.md&lang=en)

### State and parameter queries

Queries return properties of an existing object, sizes and results of earlier work.

`records` is an answer-record array and `record_count` its element count; the result reports the number of DNS records produced by the collection.

- [`net.discovery\mdns_answer_get_record_count`](../../docs/core_catalog/bindings/net.lm2#L5050)

  **Call shape [`mdns_answer_get_record_count`](../../docs/core_catalog/bindings/net.lm2#L5050):**

  ```lm2
  net.discovery\mdns\mdns_answer_get_record_count(input_records input_record_count)
  ```

  <a id="worked-capi_bc5da6d05ca907af"></a>
  **LMX example · `mdns_answer_get_record_count`**

  Compare the result of `mdns_answer_get_record_count` with a threshold of 16, including the boundary.

  ```lm2
  measured :uint16_t net.discovery\mdns\mdns_answer_get_record_count(records record_count)
  atLeast16 :int (measured >= 16)
  ```

  The test is false for 15 and true for 16. The measured value remains available.

  **Implementation in header:** [mdns.h:1349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-1349) · [LMX adapter: net.lm2:5043](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5043)

  Source: [mdns.h:1349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-1349) · [LMX adapter: net.lm2:5043](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5043)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_mdns.md#method-capi_bc5da6d05ca907af).

  <a id="reading-method-capi_bc5da6d05ca907af"></a>

  [Explore: How DNS turns names into addresses and discovers nearby devices](../read.html?doc=html/reading/names-addresses.en.md&lang=en)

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

- [`net.discovery\mdns_announce_multicast`](../../docs/core_catalog/bindings/net.lm2#L4773)

  Send a variable multicast mDNS announcement (as an unsolicited answer) with variable number of records.Buffer must be 32 bit aligned. Returns 0 if success, or <0 if error. Use this on service startup to announce your instance to the local network.

  **Call shape [`mdns_announce_multicast`](../../docs/core_catalog/bindings/net.lm2#L4773):**

  ```lm2
  net.discovery\mdns\mdns_announce_multicast(input_sock input_buffer input_capacity input_answer input_authority input_authority_count input_additional input_additional_count)
  ```

  **Implementation in header:** [mdns.h:1485](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-1485) · [LMX adapter: net.lm2:4750](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4750)

  Source: [mdns.h:287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-287) · [LMX adapter: net.lm2:4750](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4750) · [mdns.h:291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-291) · [LMX adapter: net.lm2:4750](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4750)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_mdns.md#method-capi_a84d9e26160c5561).

  <a id="reading-method-capi_a84d9e26160c5561"></a>

  [Explore: How DNS turns names into addresses and discovers nearby devices](../read.html?doc=html/reading/names-addresses.en.md&lang=en)

- [`net.discovery\mdns_discovery_recv`](../../docs/core_catalog/bindings/net.lm2#L4676)

  Recieve unicast responses to a DNS-SD sent with mdns_discovery_send. Any data will be piped to the given callback for parsing. Buffer must be 32 bit aligned. Parsing is stopped when callback function returns non-zero. Returns the number of responses parsed.

  **Call shape [`mdns_discovery_recv`](../../docs/core_catalog/bindings/net.lm2#L4676):**

  ```lm2
  net.discovery\mdns\mdns_discovery_recv(input_sock input_buffer input_capacity input_callback input_user_data)
  ```

  **Implementation in header:** [mdns.h:879](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-879) · [LMX adapter: net.lm2:4658](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4658)

  Source: [mdns.h:228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-228) · [LMX adapter: net.lm2:4658](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4658) · [mdns.h:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-232) · [LMX adapter: net.lm2:4658](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4658)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_mdns.md#method-capi_da7693767397058a).

  <a id="reading-method-capi_da7693767397058a"></a>

  [Explore: How DNS turns names into addresses and discovers nearby devices](../read.html?doc=html/reading/names-addresses.en.md&lang=en)

- [`net.discovery\mdns_discovery_send`](../../docs/core_catalog/bindings/net.lm2#L4350)

  Send a multicast DNS-SD reqeuest on the given socket to discover available services. Returns 0 on success, or <0 if error.

  **Call shape [`mdns_discovery_send`](../../docs/core_catalog/bindings/net.lm2#L4350):**

  ```lm2
  net.discovery\mdns\mdns_discovery_send(input_sock)
  ```

  <a id="worked-capi_1a17c528ee5ca7a0"></a>
  **LMX example · `mdns_discovery_send`**

  Compare the result of `mdns_discovery_send` with a reference value `expected` of the same type.

  ```lm2
  int:
      observed := net.discovery\mdns\mdns_discovery_send(sock)
      matches := observed = expected
  ```

  The call runs once. On a mismatch both the actual and expected values remain available.

  **Implementation in header:** [mdns.h:874](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-874) · [LMX adapter: net.lm2:4343](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4343)

  Source: [mdns.h:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-223) · [LMX adapter: net.lm2:4343](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4343) · [mdns.h:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-226) · [LMX adapter: net.lm2:4343](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4343)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_mdns.md#method-capi_1a17c528ee5ca7a0).

  <a id="reading-method-capi_1a17c528ee5ca7a0"></a>

  [Explore: How DNS turns names into addresses and discovers nearby devices](../read.html?doc=html/reading/names-addresses.en.md&lang=en)

- [`net.discovery\mdns_goodbye_multicast`](../../docs/core_catalog/bindings/net.lm2#L4788)

  Send a variable multicast mDNS announcement. Use this on service end for removing the resource from the local network. The records must be identical to the according announcement.

  **Call shape [`mdns_goodbye_multicast`](../../docs/core_catalog/bindings/net.lm2#L4788):**

  ```lm2
  net.discovery\mdns\mdns_goodbye_multicast(input_sock input_buffer input_capacity input_answer input_authority input_authority_count input_additional input_additional_count)
  ```

  **Implementation in header:** [mdns.h:1494](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-1494) · [LMX adapter: net.lm2:4750](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4750)

  Source: [mdns.h:295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-295) · [LMX adapter: net.lm2:4750](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4750) · [mdns.h:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-298) · [LMX adapter: net.lm2:4750](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4750)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_mdns.md#method-capi_7d9b2d5a0eda1c06).

  <a id="reading-method-capi_7d9b2d5a0eda1c06"></a>

  [Explore: How DNS turns names into addresses and discovers nearby devices](../read.html?doc=html/reading/names-addresses.en.md&lang=en)

- [`net.discovery\mdns_htonl`](../../docs/core_catalog/bindings/net.lm2#L5038)

  **Call shape [`mdns_htonl`](../../docs/core_catalog/bindings/net.lm2#L5038):**

  ```lm2
  net.discovery\mdns\mdns_htonl(input_data input_val)
  ```

  **Implementation in header:** [mdns.h:380](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-380) · [LMX adapter: net.lm2:5031](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5031)

  Source: [mdns.h:380](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-380) · [LMX adapter: net.lm2:5031](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5031)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_mdns.md#method-capi_bc9e0d8a3104f2cc).

  <a id="reading-method-capi_bc9e0d8a3104f2cc"></a>

  [Explore: How DNS turns names into addresses and discovers nearby devices](../read.html?doc=html/reading/names-addresses.en.md&lang=en)

- [`net.discovery\mdns_htons`](../../docs/core_catalog/bindings/net.lm2#L5026)

  **Call shape [`mdns_htons`](../../docs/core_catalog/bindings/net.lm2#L5026):**

  ```lm2
  net.discovery\mdns\mdns_htons(input_data input_val)
  ```

  **Implementation in header:** [mdns.h:373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-373) · [LMX adapter: net.lm2:5019](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5019)

  Source: [mdns.h:373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-373) · [LMX adapter: net.lm2:5019](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5019)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_mdns.md#method-capi_d424090b5ccc1ee0).

  <a id="reading-method-capi_d424090b5ccc1ee0"></a>

  [Explore: How DNS turns names into addresses and discovers nearby devices](../read.html?doc=html/reading/names-addresses.en.md&lang=en)

- [`net.discovery\mdns_multicast_send`](../../docs/core_catalog/bindings/net.lm2#L4566)

  **Call shape [`mdns_multicast_send`](../../docs/core_catalog/bindings/net.lm2#L4566):**

  ```lm2
  net.discovery\mdns\mdns_multicast_send(input_sock input_buffer input_size)
  ```

  **Implementation in header:** [mdns.h:819](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-819) · [LMX adapter: net.lm2:4556](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4556)

  Source: [mdns.h:819](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-819) · [LMX adapter: net.lm2:4556](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4556)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_mdns.md#method-capi_ea92f8e9c5dd89c4).

  <a id="reading-method-capi_ea92f8e9c5dd89c4"></a>

  [Explore: How DNS turns names into addresses and discovers nearby devices](../read.html?doc=html/reading/names-addresses.en.md&lang=en)

- [`net.discovery\mdns_ntohl`](../../docs/core_catalog/bindings/net.lm2#L4338)

  **Call shape [`mdns_ntohl`](../../docs/core_catalog/bindings/net.lm2#L4338):**

  ```lm2
  net.discovery\mdns\mdns_ntohl(input_data)
  ```

  **Implementation in header:** [mdns.h:366](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-366) · [LMX adapter: net.lm2:4333](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4333)

  Source: [mdns.h:366](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-366) · [LMX adapter: net.lm2:4333](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4333)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_mdns.md#method-capi_378426872175fead).

  <a id="reading-method-capi_378426872175fead"></a>

  [Explore: How DNS turns names into addresses and discovers nearby devices](../read.html?doc=html/reading/names-addresses.en.md&lang=en)

- [`net.discovery\mdns_ntohs`](../../docs/core_catalog/bindings/net.lm2#L4329)

  Implementations

  **Call shape [`mdns_ntohs`](../../docs/core_catalog/bindings/net.lm2#L4329):**

  ```lm2
  net.discovery\mdns\mdns_ntohs(input_data)
  ```

  **Implementation in header:** [mdns.h:359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-359) · [LMX adapter: net.lm2:4323](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4323)

  Source: [mdns.h:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-356) · [LMX adapter: net.lm2:4323](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4323) · [mdns.h:359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-359) · [LMX adapter: net.lm2:4323](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4323)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_mdns.md#method-capi_37a84d2fbf02d1ca).

  <a id="reading-method-capi_37a84d2fbf02d1ca"></a>

  [Explore: How DNS turns names into addresses and discovers nearby devices](../read.html?doc=html/reading/names-addresses.en.md&lang=en)

- [`net.discovery\mdns_socket_listen`](../../docs/core_catalog/bindings/net.lm2#L4690)

  Listen for incoming multicast DNS-SD and mDNS query requests. The socket should have been opened on port MDNS_PORT using one of the mdns open or setup socket functions. Buffer must be 32 bit aligned. Parsing is stopped when callback function returns non-zero. Returns the number of queries parsed.

  **Call shape [`mdns_socket_listen`](../../docs/core_catalog/bindings/net.lm2#L4690):**

  ```lm2
  net.discovery\mdns\mdns_socket_listen(input_sock input_buffer input_capacity input_callback input_user_data)
  ```

  **Implementation in header:** [mdns.h:983](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-983) · [LMX adapter: net.lm2:4658](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4658)

  Source: [mdns.h:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-215) · [LMX adapter: net.lm2:4658](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4658) · [mdns.h:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-220) · [LMX adapter: net.lm2:4658](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4658)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_mdns.md#method-capi_46072de6decf85ed).

  <a id="reading-method-capi_46072de6decf85ed"></a>

  [Explore: How DNS turns names into addresses and discovers nearby devices](../read.html?doc=html/reading/names-addresses.en.md&lang=en)

- [`net.discovery\mdns_socket_open_ipv4`](../../docs/core_catalog/bindings/net.lm2#L5110)

  mDNS/DNS-SD public API

  **Call shape [`mdns_socket_open_ipv4`](../../docs/core_catalog/bindings/net.lm2#L5110):**

  ```lm2
  net.discovery\mdns\mdns_socket_open_ipv4(input_saddr)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Open and setup a IPv4 socket for mDNS/DNS-SD. To bind the socket to a specific interface, pass
  in the appropriate socket address in saddr, otherwise pass a null pointer for INADDR_ANY. To
  send one-shot discovery requests and queries pass a null pointer or set 0 as port to assign a
  random user level ephemeral port. To run discovery service listening for incoming discoveries
  and queries, you must set MDNS_PORT as port.

  </details>

  **Implementation in header:** [mdns.h:387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-387) · [LMX adapter: net.lm2:5103](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5103)

  Source: [mdns.h:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-177) · [LMX adapter: net.lm2:5103](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5103) · [mdns.h:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-185) · [LMX adapter: net.lm2:5103](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5103)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_mdns.md#method-capi_1f6234831ce23796).

  <a id="reading-method-capi_1f6234831ce23796"></a>

  [Explore: How DNS turns names into addresses and discovers nearby devices](../read.html?doc=html/reading/names-addresses.en.md&lang=en)

- [`net.discovery\mdns_socket_open_ipv6`](../../docs/core_catalog/bindings/net.lm2#L5125)

  Open and setup a IPv6 socket for mDNS/DNS-SD. To bind the socket to a specific interface, pass in the appropriate socket address in saddr, otherwise pass a null pointer for in6addr_any. To send one-shot discovery requests and queries pass a null pointer or set 0 as port to assign a random user level ephemeral port. To run discovery service listening for incoming discoveries and queries, you must set MDNS_PORT as port.

  **Call shape [`mdns_socket_open_ipv6`](../../docs/core_catalog/bindings/net.lm2#L5125):**

  ```lm2
  net.discovery\mdns\mdns_socket_open_ipv6(input_saddr)
  ```

  **Implementation in header:** [mdns.h:451](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-451) · [LMX adapter: net.lm2:5115](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5115)

  Source: [mdns.h:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-195) · [LMX adapter: net.lm2:5115](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5115) · [mdns.h:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-201) · [LMX adapter: net.lm2:5115](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5115)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_mdns.md#method-capi_8717cb23910b640f).

  <a id="reading-method-capi_8717cb23910b640f"></a>

  [Explore: How DNS turns names into addresses and discovers nearby devices](../read.html?doc=html/reading/names-addresses.en.md&lang=en)

- [`net.discovery\mdns_string_equal`](../../docs/core_catalog/bindings/net.lm2#L4415)

  Compare if two strings are equal. If the strings are equal it returns >0 and the offset variables are updated to the end of the corresponding strings. If the strings are not equal it returns 0 and the offset variables are NOT updated.

  **Call shape [`mdns_string_equal`](../../docs/core_catalog/bindings/net.lm2#L4415):**

  ```lm2
  net.discovery\mdns\mdns_string_equal(input_buffer_lhs input_size_lhs input_ofs_lhs input_buffer_rhs input_size_rhs input_ofs_rhs)
  ```

  **Implementation in header:** [mdns.h:583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-583) · [LMX adapter: net.lm2:4397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4397)

  Source: [mdns.h:341](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-341) · [LMX adapter: net.lm2:4397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4397) · [mdns.h:345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-345) · [LMX adapter: net.lm2:4397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4397)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_mdns.md#method-capi_8e59e636acd9c41b).

  <a id="reading-method-capi_8e59e636acd9c41b"></a>

  [Explore: How DNS turns names into addresses and discovers nearby devices](../read.html?doc=html/reading/names-addresses.en.md&lang=en)

- [`net.discovery\mdns_string_extract`](../../docs/core_catalog/bindings/net.lm2#L4436)

  Internal functions

  **Call shape [`mdns_string_extract`](../../docs/core_catalog/bindings/net.lm2#L4436):**

  ```lm2
  net.discovery\mdns\mdns_string_extract(input_buffer input_size input_offset input_str input_capacity)
  ```

  **Implementation in header:** [mdns.h:624](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-624) · [LMX adapter: net.lm2:4420](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4420)

  Source: [mdns.h:330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-330) · [LMX adapter: net.lm2:4420](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4420) · [mdns.h:333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-333) · [LMX adapter: net.lm2:4420](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4420)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_mdns.md#method-capi_642a96e44e5c447d).

  <a id="reading-method-capi_642a96e44e5c447d"></a>

  [Explore: How DNS turns names into addresses and discovers nearby devices](../read.html?doc=html/reading/names-addresses.en.md&lang=en)

- [`net.discovery\mdns_string_find`](../../docs/core_catalog/bindings/net.lm2#L4376)

  **Call shape [`mdns_string_find`](../../docs/core_catalog/bindings/net.lm2#L4376):**

  ```lm2
  net.discovery\mdns\mdns_string_find(input_str input_length input_c input_offset)
  ```

  **Implementation in header:** [mdns.h:720](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-720) · [LMX adapter: net.lm2:4364](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4364)

  Source: [mdns.h:339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-339) · [LMX adapter: net.lm2:4364](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4364)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_mdns.md#method-capi_884a7667dd951244).

  <a id="reading-method-capi_884a7667dd951244"></a>

  [Explore: How DNS turns names into addresses and discovers nearby devices](../read.html?doc=html/reading/names-addresses.en.md&lang=en)

- [`net.discovery\mdns_string_make`](../../docs/core_catalog/bindings/net.lm2#L4920)

  **Call shape [`mdns_string_make`](../../docs/core_catalog/bindings/net.lm2#L4920):**

  ```lm2
  net.discovery\mdns\mdns_string_make(input_buffer input_capacity input_data input_name input_length input_string_table)
  ```

  **Implementation in header:** [mdns.h:738](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-738) · [LMX adapter: net.lm2:4903](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4903)

  Source: [mdns.h:349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-349) · [LMX adapter: net.lm2:4903](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4903)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_mdns.md#method-capi_b09883d699f0366e).

  <a id="reading-method-capi_b09883d699f0366e"></a>

  [Explore: How DNS turns names into addresses and discovers nearby devices](../read.html?doc=html/reading/names-addresses.en.md&lang=en)

  <a id="scenario-more_systems_mdns_name"></a>
  **Pack a domain name into mDNS wire format**

  The name printer.local. travels as length-prefixed labels rather than an ordinary string. Encode it in a buffer without sending a packet.

  ```lm3
  include: "../bindings/net.lm2"
  include: "../bindings/standard.lm2"

  MoreSystemsMdnsName:
      return: int
      run:
          wire :[64]uchar
          decoded :[64]char
          standard.memset(@wire[0] 0 64)
          offset :size_t 0
          end :@ net.discovery\mdns\mdns_string_make(@wire[0] 64 @wire[0] "printer.local." 14 0)
          standard.assert(end = @wire[15] && wire[0] = 7 && wire[8] = 5 && wire[14] = 0)
          name :net.discovery\mdns\mdns_string_t net.discovery\mdns\mdns_string_extract(@wire[0] 15 @offset @decoded[0] 64)
          standard.assert(name\length = 14 && standard.memcmp(name\str "printer.local." 14) = 0)
          standard.assert(offset = 15)
          standard.puts("mDNS name: printer.local.; wire bytes = 15")
          return: 0
  ```

  Reading it back restores the original name and advances the offset just past the terminating zero byte.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_mdns_name.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_mdns_name.lm3&lang=en&ref=main#line-1)

- [`net.discovery\mdns_string_make_ref`](../../docs/core_catalog/bindings/net.lm2#L5014)

  **Call shape [`mdns_string_make_ref`](../../docs/core_catalog/bindings/net.lm2#L5014):**

  ```lm2
  net.discovery\mdns\mdns_string_make_ref(input_data input_capacity input_ref_offset)
  ```

  **Implementation in header:** [mdns.h:731](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-731) · [LMX adapter: net.lm2:5006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5006)

  Source: [mdns.h:731](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-731) · [LMX adapter: net.lm2:5006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5006)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_mdns.md#method-capi_bed42eb848210876).

  <a id="reading-method-capi_bed42eb848210876"></a>

  [Explore: How DNS turns names into addresses and discovers nearby devices](../read.html?doc=html/reading/names-addresses.en.md&lang=en)

- [`net.discovery\mdns_string_skip`](../../docs/core_catalog/bindings/net.lm2#L4392)

  **Call shape [`mdns_string_skip`](../../docs/core_catalog/bindings/net.lm2#L4392):**

  ```lm2
  net.discovery\mdns\mdns_string_skip(input_buffer input_size input_offset)
  ```

  **Implementation in header:** [mdns.h:563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-563) · [LMX adapter: net.lm2:4381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4381)

  Source: [mdns.h:336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-336) · [LMX adapter: net.lm2:4381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4381)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_mdns.md#method-capi_32f779f0e904eadb).

  <a id="reading-method-capi_32f779f0e904eadb"></a>

  [Explore: How DNS turns names into addresses and discovers nearby devices](../read.html?doc=html/reading/names-addresses.en.md&lang=en)

- [`net.discovery\mdns_string_table_add`](../../docs/core_catalog/bindings/net.lm2#L5098)

  **Call shape [`mdns_string_table_add`](../../docs/core_catalog/bindings/net.lm2#L5098):**

  ```lm2
  net.discovery\mdns\mdns_string_table_add(input_string_table input_offset)
  ```

  **Implementation in header:** [mdns.h:706](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-706) · [LMX adapter: net.lm2:5090](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5090)

  Source: [mdns.h:706](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-706) · [LMX adapter: net.lm2:5090](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5090)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_mdns.md#method-capi_402df844843cc741).

  <a id="reading-method-capi_402df844843cc741"></a>

  [Explore: How DNS turns names into addresses and discovers nearby devices](../read.html?doc=html/reading/names-addresses.en.md&lang=en)

- [`net.discovery\mdns_string_table_find`](../../docs/core_catalog/bindings/net.lm2#L5085)

  **Call shape [`mdns_string_table_find`](../../docs/core_catalog/bindings/net.lm2#L5085):**

  ```lm2
  net.discovery\mdns\mdns_string_table_find(input_string_table input_buffer input_capacity input_str input_first_length input_total_length)
  ```

  **Implementation in header:** [mdns.h:662](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-662) · [LMX adapter: net.lm2:5068](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5068)

  Source: [mdns.h:353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-353) · [LMX adapter: net.lm2:5068](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5068)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_mdns.md#method-capi_86c71b9670a73bb6).

  <a id="reading-method-capi_86c71b9670a73bb6"></a>

  [Explore: How DNS turns names into addresses and discovers nearby devices](../read.html?doc=html/reading/names-addresses.en.md&lang=en)

- [`net.discovery\mdns_unicast_send`](../../docs/core_catalog/bindings/net.lm2#L4585)

  **Call shape [`mdns_unicast_send`](../../docs/core_catalog/bindings/net.lm2#L4585):**

  ```lm2
  net.discovery\mdns\mdns_unicast_send(input_sock input_address input_address_size input_buffer input_size)
  ```

  **Implementation in header:** [mdns.h:810](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-810) · [LMX adapter: net.lm2:4571](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4571)

  Source: [mdns.h:810](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-810) · [LMX adapter: net.lm2:4571](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4571)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_mdns.md#method-capi_934c8b2d08754182).

  <a id="reading-method-capi_934c8b2d08754182"></a>

  [Explore: How DNS turns names into addresses and discovers nearby devices](../read.html?doc=html/reading/names-addresses.en.md&lang=en)

<a id="example-capi_37a84d2fbf02d1ca"></a>
#### LMX example · `mdns_ntohs`

A DNS message stores the high byte first. Read hexadecimal bytes `12 34`.

```lm2
DnsNumber:
    const: bytes :@
    return: uint16_t
    run:
        return: net.discovery\mdns\mdns_ntohs(bytes)
```

The result is `0x1234`, or 4660, ready for arithmetic.

[`mdns_ntohs`](../../docs/core_catalog/bindings/help/network_extra_mdns.md#method-capi_37a84d2fbf02d1ca) · [Reference inputs](../../docs/core_catalog/bindings/network_extra_mdns.help.lm2#L47) · [Call check](../../docs/core_catalog/bindings/network_extra_mdns.help.lm2#L60)

**Practical examples**

- [Pack a domain name into mDNS wire format](../../docs/core_catalog/bindings/help/network_extra_mdns.md#scenario-more_systems_mdns_name)

### State and parameter queries

Queries return properties of an existing object, sizes and results of earlier work.

| Arguments | Purpose and use |
| --- | --- |
| `rawdata`, `size`, `offset` | The source DNS packet, its byte size and the next name-label offset. |
| `val` | A label length/type byte; is_string_ref tests whether it denotes a compressed reference. |

- [`net.discovery\mdns_get_next_substring`](../../docs/core_catalog/bindings/net.lm2#L4450)

  **Call shape [`mdns_get_next_substring`](../../docs/core_catalog/bindings/net.lm2#L4450):**

  ```lm2
  net.discovery\mdns\mdns_get_next_substring(input_rawdata input_size input_offset)
  ```

  **Implementation in header:** [mdns.h:529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-529) · [LMX adapter: net.lm2:4441](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4441)

  Source: [mdns.h:529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-529) · [LMX adapter: net.lm2:4441](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4441)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_mdns.md#method-capi_2c56395c37e49ceb).

  <a id="reading-method-capi_2c56395c37e49ceb"></a>

  [Explore: How DNS turns names into addresses and discovers nearby devices](../read.html?doc=html/reading/names-addresses.en.md&lang=en)

- [`net.discovery\mdns_is_string_ref`](../../docs/core_catalog/bindings/net.lm2#L5135)

  **Call shape [`mdns_is_string_ref`](../../docs/core_catalog/bindings/net.lm2#L5135):**

  ```lm2
  net.discovery\mdns\mdns_is_string_ref(input_val)
  ```

  <a id="worked-capi_86bb8d8fb1a9f919"></a>
  **LMX example · `mdns_is_string_ref`**

  Record the answer from `mdns_is_string_ref` and count true results.

  ```lm2
  int:
      matches := 0, flag := net.discovery\mdns\mdns_is_string_ref(val)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  **Implementation in header:** [mdns.h:524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-524) · [LMX adapter: net.lm2:5130](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5130)

  Source: [mdns.h:524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-524) · [LMX adapter: net.lm2:5130](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5130)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_mdns.md#method-capi_86bb8d8fb1a9f919).

  <a id="reading-method-capi_86bb8d8fb1a9f919"></a>

  [Explore: How DNS turns names into addresses and discovers nearby devices](../read.html?doc=html/reading/names-addresses.en.md&lang=en)

### Completion and release

Completion operations close an exchange or release resources owned by an object.

`sock` is the mDNS socket to close.

- [`net.discovery\mdns_socket_close`](../../docs/core_catalog/bindings/net.lm2#L4359)

  Close a socket opened with mdns_socket_open_ipv4 and mdns_socket_open_ipv6.

  **Call shape [`mdns_socket_close`](../../docs/core_catalog/bindings/net.lm2#L4359):**

  ```lm2
  net.discovery\mdns\mdns_socket_close(input_sock)
  ```

  <a id="worked-capi_3fddaf01b5767298"></a>
  **LMX example · `mdns_socket_close`**

  Finish using the resource once, even when control reaches this code repeatedly.

  ```lm2
  if: releasePending
      net.discovery\mdns\mdns_socket_close(sock)
      releasePending := 0
  ```

  The owner sets `releasePending` after acquiring the resource. A second pass with the flag cleared skips `mdns_socket_close`.

  **Implementation in header:** [mdns.h:515](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-515) · [LMX adapter: net.lm2:4354](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4354)

  Source: [mdns.h:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-211) · [LMX adapter: net.lm2:4354](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4354) · [mdns.h:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-213) · [LMX adapter: net.lm2:4354](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4354)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_mdns.md#method-capi_3fddaf01b5767298).

  <a id="reading-method-capi_3fddaf01b5767298"></a>

  [Explore: How DNS turns names into addresses and discovers nearby devices](../read.html?doc=html/reading/names-addresses.en.md&lang=en)

### Settings and callbacks

Settings control subsequent work; a callback connects an event to an application handler.

`sock` is an open socket; `saddr` supplies the local IPv4/IPv6 address for mDNS multicast configuration.

- [`net.discovery\mdns_socket_setup_ipv4`](../../docs/core_catalog/bindings/net.lm2#L4847)

  Setup an already opened IPv4 socket for mDNS/DNS-SD. To bind the socket to a specific interface, pass in the appropriate socket address in saddr, otherwise pass a null pointer for INADDR_ANY. To send one-shot discovery requests and queries pass a null pointer or set 0 as port to assign a random user level ephemeral port. To run discovery service listening for incoming discoveries and queries, you must set MDNS_PORT as port.

  **Call shape [`mdns_socket_setup_ipv4`](../../docs/core_catalog/bindings/net.lm2#L4847):**

  ```lm2
  net.discovery\mdns\mdns_socket_setup_ipv4(input_sock input_saddr)
  ```

  <a id="worked-capi_f95f9e332768de1b"></a>
  **LMX example · `mdns_socket_setup_ipv4`**

  Compare the result of `mdns_socket_setup_ipv4` with a reference value `expected` of the same type.

  ```lm2
  int:
      observed := net.discovery\mdns\mdns_socket_setup_ipv4(sock saddr)
      matches := observed = expected
  ```

  The call runs once. On a mismatch both the actual and expected values remain available.

  **Implementation in header:** [mdns.h:399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-399) · [LMX adapter: net.lm2:4835](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4835)

  Source: [mdns.h:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-187) · [LMX adapter: net.lm2:4835](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4835) · [mdns.h:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-193) · [LMX adapter: net.lm2:4835](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4835)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_mdns.md#method-capi_f95f9e332768de1b).

  <a id="reading-method-capi_f95f9e332768de1b"></a>

  [Explore: How DNS turns names into addresses and discovers nearby devices](../read.html?doc=html/reading/names-addresses.en.md&lang=en)

- [`net.discovery\mdns_socket_setup_ipv6`](../../docs/core_catalog/bindings/net.lm2#L4864)

  Setup an already opened IPv6 socket for mDNS/DNS-SD. To bind the socket to a specific interface, pass in the appropriate socket address in saddr, otherwise pass a null pointer for in6addr_any. To send one-shot discovery requests and queries pass a null pointer or set 0 as port to assign a random user level ephemeral port. To run discovery service listening for incoming discoveries and queries, you must set MDNS_PORT as port.

  **Call shape [`mdns_socket_setup_ipv6`](../../docs/core_catalog/bindings/net.lm2#L4864):**

  ```lm2
  net.discovery\mdns\mdns_socket_setup_ipv6(input_sock input_saddr)
  ```

  **Implementation in header:** [mdns.h:463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-463) · [LMX adapter: net.lm2:4852](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4852)

  Source: [mdns.h:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-203) · [LMX adapter: net.lm2:4852](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4852) · [mdns.h:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-209) · [LMX adapter: net.lm2:4852](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4852)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_mdns.md#method-capi_33d90b6d763b00af).

  <a id="reading-method-capi_33d90b6d763b00af"></a>

  [Explore: How DNS turns names into addresses and discovers nearby devices](../read.html?doc=html/reading/names-addresses.en.md&lang=en)

[All operator groups](../operators.en.md)
