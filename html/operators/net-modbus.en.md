# Modbus communication

Modbus communication — the nanoMODBUS library.

[All operator groups](../operators.en.md)

Group: `net\modbus`.

| Library | Help | Adapters | Catalog |
| --- | --- | --- | --- |
| nanoMODBUS | [Help](../../docs/core_catalog/bindings/control_extra_nanomodbus.help.lmx) | [Adapters](../../docs/core_catalog/bindings/control_extra_nanomodbus.lm3) | [Catalog](../../docs/core_catalog/catalog/control_extra_nanomodbus.lmx) |

## Contents

- [Reading registers and bits](#purpose-read)
- [Writing registers and bits](#purpose-write)
- [Connection, addressing and options](#purpose-connection)

<a id="purpose-read"></a>
## Reading registers and bits

- [`net\modbus\nmbs_read_coils`](../../docs/core_catalog/catalog/control_extra_nanomodbus.lmx#L55) — Send a FC 01 (0x01) Read Coils request
- [`net\modbus\nmbs_read_device_identification`](../../docs/core_catalog/catalog/control_extra_nanomodbus.lmx#L56) — Send a FC 43 / 14 (0x2B / 0x0E) Read Device Identification to retrieve a single Object Id value (Read Device ID code 4)
- [`net\modbus\nmbs_read_device_identification_basic`](../../docs/core_catalog/catalog/control_extra_nanomodbus.lmx#L57) — Send a FC 43 / 14 (0x2B / 0x0E) Read Device Identification to read all Basic Object Id values (Read Device ID code 1)
- [`net\modbus\nmbs_read_device_identification_extended`](../../docs/core_catalog/catalog/control_extra_nanomodbus.lmx#L58) — Send a FC 43 / 14 (0x2B / 0x0E) Read Device Identification to read all Extended Object Id values (Read Device ID code 3)
- [`net\modbus\nmbs_read_device_identification_regular`](../../docs/core_catalog/catalog/control_extra_nanomodbus.lmx#L59) — Send a FC 43 / 14 (0x2B / 0x0E) Read Device Identification to read all Regular Object Id values (Read Device ID code 2)
- [`net\modbus\nmbs_read_discrete_inputs`](../../docs/core_catalog/catalog/control_extra_nanomodbus.lmx#L60) — Send a FC 02 (0x02) Read Discrete Inputs request
- [`net\modbus\nmbs_read_file_record`](../../docs/core_catalog/catalog/control_extra_nanomodbus.lmx#L61) — Send a FC 20 (0x14) Read File Record
- [`net\modbus\nmbs_read_holding_registers`](../../docs/core_catalog/catalog/control_extra_nanomodbus.lmx#L62) — Send a FC 03 (0x03) Read Holding Registers request
- [`net\modbus\nmbs_read_input_registers`](../../docs/core_catalog/catalog/control_extra_nanomodbus.lmx#L63) — Send a FC 04 (0x04) Read Input Registers request
- [`net\modbus\nmbs_read_write_registers`](../../docs/core_catalog/catalog/control_extra_nanomodbus.lmx#L64) — Send a FC 23 (0x17) Read Write Multiple registers
- [`net\modbus\nmbs_receive_raw_pdu_response`](../../docs/core_catalog/catalog/control_extra_nanomodbus.lmx#L65) — Receive a raw response Modbus PDU.
- [`net\modbus\nmbs_set_read_timeout`](../../docs/core_catalog/catalog/control_extra_nanomodbus.lmx#L73) — Set the request/response timeout.

<a id="purpose-write"></a>
## Writing registers and bits

- [`net\modbus\nmbs_send_raw_pdu`](../../docs/core_catalog/catalog/control_extra_nanomodbus.lmx#L66) — Send a raw Modbus PDU.
- [`net\modbus\nmbs_write_file_record`](../../docs/core_catalog/catalog/control_extra_nanomodbus.lmx#L75) — Send a FC 21 (0x15) Write File Record
- [`net\modbus\nmbs_write_multiple_coils`](../../docs/core_catalog/catalog/control_extra_nanomodbus.lmx#L76) — Send a FC 15 (0x0F) Write Multiple Coils
- [`net\modbus\nmbs_write_multiple_registers`](../../docs/core_catalog/catalog/control_extra_nanomodbus.lmx#L77) — Send a FC 16 (0x10) Write Multiple Registers
- [`net\modbus\nmbs_write_single_coil`](../../docs/core_catalog/catalog/control_extra_nanomodbus.lmx#L78) — Send a FC 05 (0x05) Write Single Coil request
- [`net\modbus\nmbs_write_single_register`](../../docs/core_catalog/catalog/control_extra_nanomodbus.lmx#L79) — Send a FC 06 (0x06) Write Single Register request

<a id="purpose-connection"></a>
## Connection, addressing and options

- [`net\modbus\nmbs_callbacks_create`](../../docs/core_catalog/catalog/control_extra_nanomodbus.lmx#L50) — Create a new nmbs_callbacks struct.
- [`net\modbus\nmbs_client_create`](../../docs/core_catalog/catalog/control_extra_nanomodbus.lmx#L51) — Create a new Modbus client.
- [`net\modbus\nmbs_crc_calc`](../../docs/core_catalog/catalog/control_extra_nanomodbus.lmx#L52) — Calculate the Modbus CRC of some data.
- [`net\modbus\nmbs_platform_conf_create`](../../docs/core_catalog/catalog/control_extra_nanomodbus.lmx#L54) — Create a new nmbs_platform_conf struct.
- [`net\modbus\nmbs_server_create`](../../docs/core_catalog/catalog/control_extra_nanomodbus.lmx#L67) — Create a new Modbus server.
- [`net\modbus\nmbs_server_poll`](../../docs/core_catalog/catalog/control_extra_nanomodbus.lmx#L68) — Handle incoming requests to the server.
- [`net\modbus\nmbs_set_byte_timeout`](../../docs/core_catalog/catalog/control_extra_nanomodbus.lmx#L69) — Set the timeout between the reception/transmission of two consecutive bytes.
- [`net\modbus\nmbs_set_callbacks_arg`](../../docs/core_catalog/catalog/control_extra_nanomodbus.lmx#L70) — Set the pointer to user data argument passed to server request callbacks.
- [`net\modbus\nmbs_set_destination_rtu_address`](../../docs/core_catalog/catalog/control_extra_nanomodbus.lmx#L71) — Set the recipient server address of the next request on RTU transport.
- [`net\modbus\nmbs_set_platform_arg`](../../docs/core_catalog/catalog/control_extra_nanomodbus.lmx#L72) — Set the pointer to user data argument passed to platform functions.
- [`net\modbus\nmbs_strerror`](../../docs/core_catalog/catalog/control_extra_nanomodbus.lmx#L74) — Convert a nmbs_error to string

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

[Example and result check](../../docs/core_catalog/bindings/control_extra_nanomodbus.help.lmx)

[All operator groups](../operators.en.md)
