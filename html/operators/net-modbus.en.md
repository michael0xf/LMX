# Modbus communication

Modbus communication — the nanoMODBUS library.

[All operator groups](../operators.en.md)

Group: `net\modbus`.

Modbus accesses device bits and registers by address and function code. Select the transport and node address, then specify the range to read or write. Timeouts and checksums describe communication rather than register values.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| nanoMODBUS | [Help](../../docs/core_catalog/bindings/control_extra_nanomodbus.help.lmx) | [Adapters](../../docs/core_catalog/bindings/control_extra_nanomodbus.lm3) | Modbus RTU/TCP client and server operations with application-supplied transport callbacks. |

## Contents

- [Reading registers and bits](#purpose-read)
- [Writing registers and bits](#purpose-write)
- [Connection, addressing and options](#purpose-connection)

<a id="purpose-read"></a>
## Reading registers and bits

Specify a starting address and element count; the response returns values from that range.

- `net\modbus\nmbs_read_coils` — Send a FC 01 (0x01) Read Coils request
- `net\modbus\nmbs_read_device_identification` — Send a FC 43 / 14 (0x2B / 0x0E) Read Device Identification to retrieve a single Object Id value (Read Device ID code 4)
- `net\modbus\nmbs_read_device_identification_basic` — Send a FC 43 / 14 (0x2B / 0x0E) Read Device Identification to read all Basic Object Id values (Read Device ID code 1)
- `net\modbus\nmbs_read_device_identification_extended` — Send a FC 43 / 14 (0x2B / 0x0E) Read Device Identification to read all Extended Object Id values (Read Device ID code 3)
- `net\modbus\nmbs_read_device_identification_regular` — Send a FC 43 / 14 (0x2B / 0x0E) Read Device Identification to read all Regular Object Id values (Read Device ID code 2)
- `net\modbus\nmbs_read_discrete_inputs` — Send a FC 02 (0x02) Read Discrete Inputs request
- `net\modbus\nmbs_read_file_record` — Send a FC 20 (0x14) Read File Record
- `net\modbus\nmbs_read_holding_registers` — Send a FC 03 (0x03) Read Holding Registers request
- `net\modbus\nmbs_read_input_registers` — Send a FC 04 (0x04) Read Input Registers request
- `net\modbus\nmbs_read_write_registers` — Send a FC 23 (0x17) Read Write Multiple registers
- `net\modbus\nmbs_receive_raw_pdu_response` — Receive a raw response Modbus PDU.
- `net\modbus\nmbs_set_read_timeout` — Set the request/response timeout.

<a id="purpose-write"></a>
## Writing registers and bits

Writing supplies a destination address and one value or a range of values.

- `net\modbus\nmbs_send_raw_pdu` — Send a raw Modbus PDU.
- `net\modbus\nmbs_write_file_record` — Send a FC 21 (0x15) Write File Record
- `net\modbus\nmbs_write_multiple_coils` — Send a FC 15 (0x0F) Write Multiple Coils
- `net\modbus\nmbs_write_multiple_registers` — Send a FC 16 (0x10) Write Multiple Registers
- `net\modbus\nmbs_write_single_coil` — Send a FC 05 (0x05) Write Single Coil request
- `net\modbus\nmbs_write_single_register` — Send a FC 06 (0x06) Write Single Register request

<a id="purpose-connection"></a>
## Connection, addressing and options

The context connects transport callbacks, the node address and timeout settings.

- `net\modbus\nmbs_callbacks_create` — Create a new nmbs_callbacks struct.
- `net\modbus\nmbs_client_create` — Create a new Modbus client.
- `net\modbus\nmbs_crc_calc` — Calculate the Modbus CRC of some data.
- `net\modbus\nmbs_platform_conf_create` — Create a new nmbs_platform_conf struct.
- `net\modbus\nmbs_server_create` — Create a new Modbus server.
- `net\modbus\nmbs_server_poll` — Handle incoming requests to the server.
- `net\modbus\nmbs_set_byte_timeout` — Set the timeout between the reception/transmission of two consecutive bytes.
- `net\modbus\nmbs_set_callbacks_arg` — Set the pointer to user data argument passed to server request callbacks.
- `net\modbus\nmbs_set_destination_rtu_address` — Set the recipient server address of the next request on RTU transport.
- `net\modbus\nmbs_set_platform_arg` — Set the pointer to user data argument passed to platform functions.
- `net\modbus\nmbs_strerror` — Convert a nmbs_error to string

<a id="example-capi_bce7824b23c58671"></a>
### Example: `net\modbus\nmbs_crc_calc`

Compute the library wire-order CRC of the ASCII bytes 123456789.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_control_extra_nanomodbus\capi_bce7824b23c58671(request := activeRequest)
```

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `data` | `"123456789"` — A readable nine-byte ASCII input buffer. |
| `length` | `9` — Input byte length, excluding a terminator. |
| `arg` | `0` — Unused native user-data pointer. |

The example check expects: `14155`.

[LMX example](../../docs/core_catalog/bindings/control_extra_nanomodbus.help.lmx#L52) · [LMX test](../../docs/core_catalog/bindings/control_extra_nanomodbus.help.lmx#L69)


[All operator groups](../operators.en.md)
