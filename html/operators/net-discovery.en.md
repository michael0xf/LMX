# Network service discovery

Network service discovery — the mdns library.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `net\discovery`.

Service discovery uses DNS records in local communication. An application builds a query or announcement, sends it through a socket and parses the records it receives; service name, address and port describe different parts of the result.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| mdns | [Help](../../docs/core_catalog/bindings/network_extra_mdns.help.lmx) | [Adapters](../../docs/core_catalog/bindings/network_extra_mdns.lm3) | Local-network service discovery and Multicast DNS packet processing. |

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

- [`net\discovery\mdns_answer_add_question_unicast`](../../docs/core_catalog/bindings/network_extra_mdns.lm3#L424)
- [`net\discovery\mdns_answer_add_record`](../../docs/core_catalog/bindings/network_extra_mdns.lm3#L442)
- [`net\discovery\mdns_answer_add_record_header`](../../docs/core_catalog/bindings/network_extra_mdns.lm3#L458)
- [`net\discovery\mdns_answer_add_txt_record`](../../docs/core_catalog/bindings/network_extra_mdns.lm3#L474)
- [`net\discovery\mdns_answer_multicast_rclass_ttl`](../../docs/core_catalog/bindings/network_extra_mdns.lm3#L506)
- [`net\discovery\mdns_multiquery_send`](../../docs/core_catalog/bindings/network_extra_mdns.lm3#L640)
- [`net\discovery\mdns_query_answer_multicast`](../../docs/core_catalog/bindings/network_extra_mdns.lm3#L681)
- [`net\discovery\mdns_query_answer_unicast`](../../docs/core_catalog/bindings/network_extra_mdns.lm3#L700)
- [`net\discovery\mdns_query_recv`](../../docs/core_catalog/bindings/network_extra_mdns.lm3#L725)
- [`net\discovery\mdns_query_send`](../../docs/core_catalog/bindings/network_extra_mdns.lm3#L742)
- [`net\discovery\mdns_record_parse_a`](../../docs/core_catalog/bindings/network_extra_mdns.lm3#L760)
- [`net\discovery\mdns_record_parse_aaaa`](../../docs/core_catalog/bindings/network_extra_mdns.lm3#L776)
- [`net\discovery\mdns_record_parse_ptr`](../../docs/core_catalog/bindings/network_extra_mdns.lm3#L792)
- [`net\discovery\mdns_record_parse_srv`](../../docs/core_catalog/bindings/network_extra_mdns.lm3#L809)
- [`net\discovery\mdns_record_parse_txt`](../../docs/core_catalog/bindings/network_extra_mdns.lm3#L826)
- [`net\discovery\mdns_record_update_rclass_ttl`](../../docs/core_catalog/bindings/network_extra_mdns.lm3#L843)
- [`net\discovery\mdns_records_parse`](../../docs/core_catalog/bindings/network_extra_mdns.lm3#L857)

### State and parameter queries

Queries return properties of an existing object, sizes and results of earlier work.

`records` is an answer-record array and `record_count` its element count; the result reports the number of DNS records produced by the collection.

- [`net\discovery\mdns_answer_get_record_count`](../../docs/core_catalog/bindings/network_extra_mdns.lm3#L493)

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

- [`net\discovery\mdns_announce_multicast`](../../docs/core_catalog/bindings/network_extra_mdns.lm3#L405)
- [`net\discovery\mdns_discovery_recv`](../../docs/core_catalog/bindings/network_extra_mdns.lm3#L527)
- [`net\discovery\mdns_discovery_send`](../../docs/core_catalog/bindings/network_extra_mdns.lm3#L543)
- [`net\discovery\mdns_goodbye_multicast`](../../docs/core_catalog/bindings/network_extra_mdns.lm3#L569)
- [`net\discovery\mdns_htonl`](../../docs/core_catalog/bindings/network_extra_mdns.lm3#L588)
- [`net\discovery\mdns_htons`](../../docs/core_catalog/bindings/network_extra_mdns.lm3#L601)
- [`net\discovery\mdns_multicast_send`](../../docs/core_catalog/bindings/network_extra_mdns.lm3#L626)
- [`net\discovery\mdns_ntohl`](../../docs/core_catalog/bindings/network_extra_mdns.lm3#L657)
- [`net\discovery\mdns_ntohs`](../../docs/core_catalog/bindings/network_extra_mdns.lm3#L669)
- [`net\discovery\mdns_socket_listen`](../../docs/core_catalog/bindings/network_extra_mdns.lm3#L891)
- [`net\discovery\mdns_socket_open_ipv4`](../../docs/core_catalog/bindings/network_extra_mdns.lm3#L907)
- [`net\discovery\mdns_socket_open_ipv6`](../../docs/core_catalog/bindings/network_extra_mdns.lm3#L919)
- [`net\discovery\mdns_string_equal`](../../docs/core_catalog/bindings/network_extra_mdns.lm3#L957)
- [`net\discovery\mdns_string_extract`](../../docs/core_catalog/bindings/network_extra_mdns.lm3#L974)
- [`net\discovery\mdns_string_find`](../../docs/core_catalog/bindings/network_extra_mdns.lm3#L990)
- [`net\discovery\mdns_string_make`](../../docs/core_catalog/bindings/network_extra_mdns.lm3#L1005)
- [`net\discovery\mdns_string_make_ref`](../../docs/core_catalog/bindings/network_extra_mdns.lm3#L1022)
- [`net\discovery\mdns_string_skip`](../../docs/core_catalog/bindings/network_extra_mdns.lm3#L1036)
- [`net\discovery\mdns_string_table_add`](../../docs/core_catalog/bindings/network_extra_mdns.lm3#L1050)
- [`net\discovery\mdns_string_table_find`](../../docs/core_catalog/bindings/network_extra_mdns.lm3#L1063)
- [`net\discovery\mdns_unicast_send`](../../docs/core_catalog/bindings/network_extra_mdns.lm3#L1080)

<a id="example-capi_37a84d2fbf02d1ca"></a>
#### Example: `net\discovery\mdns_ntohs`

Decode the two DNS wire bytes 0x12, 0x34 as the integer 4660.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_network_extra_mdns\capi_37a84d2fbf02d1ca(request := activeRequest)
```

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `arg_data` | An admitted readable two-byte region containing 18 then 52; this pointer need not be aligned to uint16_t. |

Conditions of this example:

- The input region remains readable for the call and is not retained or modified.

The example check expects: `4660`.

[LMX example](../../docs/core_catalog/bindings/network_extra_mdns.help.lmx#L44) · [LMX test](../../docs/core_catalog/bindings/network_extra_mdns.help.lmx#L61)


### State and parameter queries

Queries return properties of an existing object, sizes and results of earlier work.

| Arguments | Purpose and use |
| --- | --- |
| `rawdata`, `size`, `offset` | The source DNS packet, its byte size and the next name-label offset. |
| `val` | A label length/type byte; is_string_ref tests whether it denotes a compressed reference. |

- [`net\discovery\mdns_get_next_substring`](../../docs/core_catalog/bindings/network_extra_mdns.lm3#L555)
- [`net\discovery\mdns_is_string_ref`](../../docs/core_catalog/bindings/network_extra_mdns.lm3#L614)

### Completion and release

Completion operations close an exchange or release resources owned by an object.

`sock` is the mDNS socket to close.

- [`net\discovery\mdns_socket_close`](../../docs/core_catalog/bindings/network_extra_mdns.lm3#L879)

### Settings and callbacks

Settings control subsequent work; a callback connects an event to an application handler.

`sock` is an open socket; `saddr` supplies the local IPv4/IPv6 address for mDNS multicast configuration.

- [`net\discovery\mdns_socket_setup_ipv4`](../../docs/core_catalog/bindings/network_extra_mdns.lm3#L931)
- [`net\discovery\mdns_socket_setup_ipv6`](../../docs/core_catalog/bindings/network_extra_mdns.lm3#L944)

[All operator groups](../operators.en.md)
