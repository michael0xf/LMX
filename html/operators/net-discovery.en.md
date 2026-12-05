# Network service discovery

Network service discovery — the mdns library.

[All operator groups](../operators.en.md)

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

- `net\discovery\mdns_answer_add_question_unicast`
- `net\discovery\mdns_answer_add_record`
- `net\discovery\mdns_answer_add_record_header`
- `net\discovery\mdns_answer_add_txt_record`
- `net\discovery\mdns_answer_multicast_rclass_ttl`
- `net\discovery\mdns_multiquery_send`
- `net\discovery\mdns_query_answer_multicast`
- `net\discovery\mdns_query_answer_unicast`
- `net\discovery\mdns_query_recv`
- `net\discovery\mdns_query_send`
- `net\discovery\mdns_record_parse_a`
- `net\discovery\mdns_record_parse_aaaa`
- `net\discovery\mdns_record_parse_ptr`
- `net\discovery\mdns_record_parse_srv`
- `net\discovery\mdns_record_parse_txt`
- `net\discovery\mdns_record_update_rclass_ttl`
- `net\discovery\mdns_records_parse`

### State and parameter queries

Queries return properties of an existing object, sizes and results of earlier work.

- `net\discovery\mdns_answer_get_record_count`

<a id="purpose-events"></a>
## Connections, events and options

A socket and event loop deliver queries and discovered records.

### Operations on working state

The following methods operate on the selected family’s state and data.

- `net\discovery\mdns_announce_multicast`
- `net\discovery\mdns_discovery_recv`
- `net\discovery\mdns_discovery_send`
- `net\discovery\mdns_goodbye_multicast`
- `net\discovery\mdns_htonl`
- `net\discovery\mdns_htons`
- `net\discovery\mdns_multicast_send`
- `net\discovery\mdns_ntohl`
- `net\discovery\mdns_ntohs`
- `net\discovery\mdns_socket_listen`
- `net\discovery\mdns_socket_open_ipv4`
- `net\discovery\mdns_socket_open_ipv6`
- `net\discovery\mdns_string_equal`
- `net\discovery\mdns_string_extract`
- `net\discovery\mdns_string_find`
- `net\discovery\mdns_string_make`
- `net\discovery\mdns_string_make_ref`
- `net\discovery\mdns_string_skip`
- `net\discovery\mdns_string_table_add`
- `net\discovery\mdns_string_table_find`
- `net\discovery\mdns_unicast_send`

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

- `net\discovery\mdns_get_next_substring`
- `net\discovery\mdns_is_string_ref`

### Completion and release

Completion operations close an exchange or release resources owned by an object.

- `net\discovery\mdns_socket_close`

### Settings and callbacks

Settings control subsequent work; a callback connects an event to an application handler.

- `net\discovery\mdns_socket_setup_ipv4`
- `net\discovery\mdns_socket_setup_ipv6`

[All operator groups](../operators.en.md)
