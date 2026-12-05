# Modbus communication

Modbus communication — the nanoMODBUS library.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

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

| Arguments | Purpose and use |
| --- | --- |
| `nmbs`, `address`, `quantity`, `read_address`, `read_quantity`, `write_address`, `write_quantity` | Nmbs is the Modbus client. Address and quantity supplies the first bit/register and count. Read_write_registers specifies separate read and write ranges. |
| `coils_out`, `inputs_out`, `registers_out`, `registers`, `file_number`, `record_number`, `count` | Read fills an output bitfield or 16-bit register array; in read_write_registers, registers is the write input. File_number/record_number selects a file record; count is the number of 16-bit registers. |
| `object_id`, `object_id_start`, `buffer`, `buffer_length`, `vendor_name`, `product_code`, `major_minor_revision`, `buffers_length`, `vendor_url`, `product_name`, `model_name`, `user_application_name` | Identification reads the selected Object IDs and writes strings into output buffers; buffer_length/buffers_length specifies each string buffer’s byte capacity. |
| `ids`, `buffers`, `ids_length`, `objects_count_out` | Extended fills the ID array and corresponding string buffers. Ids_length is array capacity in entries; objects_count_out receives the returned object count. |
| `data_out`, `data_out_len`, `timeout_ms` | Raw response writes data_out_len bytes into data_out. Timeout_ms sets the response wait in milliseconds. |

- [`net\modbus\nmbs_read_coils`](../../docs/core_catalog/bindings/control_extra_nanomodbus.lm3#L321) — Send a FC 01 (0x01) Read Coils request
- [`net\modbus\nmbs_read_device_identification`](../../docs/core_catalog/bindings/control_extra_nanomodbus.lm3#L336) — Send a FC 43 / 14 (0x2B / 0x0E) Read Device Identification to retrieve a single Object Id value (Read Device ID code 4)
- [`net\modbus\nmbs_read_device_identification_basic`](../../docs/core_catalog/bindings/control_extra_nanomodbus.lm3#L351) — Send a FC 43 / 14 (0x2B / 0x0E) Read Device Identification to read all Basic Object Id values (Read Device ID code 1)
- [`net\modbus\nmbs_read_device_identification_extended`](../../docs/core_catalog/bindings/control_extra_nanomodbus.lm3#L367) — Send a FC 43 / 14 (0x2B / 0x0E) Read Device Identification to read all Extended Object Id values (Read Device ID code 3)
- [`net\modbus\nmbs_read_device_identification_regular`](../../docs/core_catalog/bindings/control_extra_nanomodbus.lm3#L385) — Send a FC 43 / 14 (0x2B / 0x0E) Read Device Identification to read all Regular Object Id values (Read Device ID code 2)
- [`net\modbus\nmbs_read_discrete_inputs`](../../docs/core_catalog/bindings/control_extra_nanomodbus.lm3#L402) — Send a FC 02 (0x02) Read Discrete Inputs request
- [`net\modbus\nmbs_read_file_record`](../../docs/core_catalog/bindings/control_extra_nanomodbus.lm3#L417) — Send a FC 20 (0x14) Read File Record
- [`net\modbus\nmbs_read_holding_registers`](../../docs/core_catalog/bindings/control_extra_nanomodbus.lm3#L433) — Send a FC 03 (0x03) Read Holding Registers request
- [`net\modbus\nmbs_read_input_registers`](../../docs/core_catalog/bindings/control_extra_nanomodbus.lm3#L448) — Send a FC 04 (0x04) Read Input Registers request
- [`net\modbus\nmbs_read_write_registers`](../../docs/core_catalog/bindings/control_extra_nanomodbus.lm3#L463) — Send a FC 23 (0x17) Read Write Multiple registers
- [`net\modbus\nmbs_receive_raw_pdu_response`](../../docs/core_catalog/bindings/control_extra_nanomodbus.lm3#L481) — Receive a raw response Modbus PDU.
- [`net\modbus\nmbs_set_read_timeout`](../../docs/core_catalog/bindings/control_extra_nanomodbus.lm3#L589) — Set the request/response timeout.

<a id="purpose-write"></a>
## Writing registers and bits

Writing supplies a destination address and one value or a range of values.

| Arguments | Purpose and use |
| --- | --- |
| `nmbs`, `address`, `quantity`, `file_number`, `record_number`, `count` | Nmbs is the client. Address/quantity selects the coil/register range; file_number/record_number selects a file record with count 16-bit registers. |
| `coils`, `registers`, `value`, `fc`, `data`, `data_len` | Coils/registers supplies input values; value supplies one value. Raw PDU sends function code fc and data_len bytes from data. |

- [`net\modbus\nmbs_send_raw_pdu`](../../docs/core_catalog/bindings/control_extra_nanomodbus.lm3#L495) — Send a raw Modbus PDU.
- [`net\modbus\nmbs_write_file_record`](../../docs/core_catalog/bindings/control_extra_nanomodbus.lm3#L614) — Send a FC 21 (0x15) Write File Record
- [`net\modbus\nmbs_write_multiple_coils`](../../docs/core_catalog/bindings/control_extra_nanomodbus.lm3#L630) — Send a FC 15 (0x0F) Write Multiple Coils
- [`net\modbus\nmbs_write_multiple_registers`](../../docs/core_catalog/bindings/control_extra_nanomodbus.lm3#L645) — Send a FC 16 (0x10) Write Multiple Registers
- [`net\modbus\nmbs_write_single_coil`](../../docs/core_catalog/bindings/control_extra_nanomodbus.lm3#L660) — Send a FC 05 (0x05) Write Single Coil request
- [`net\modbus\nmbs_write_single_register`](../../docs/core_catalog/bindings/control_extra_nanomodbus.lm3#L674) — Send a FC 06 (0x06) Write Single Register request

<a id="purpose-connection"></a>
## Connection, addressing and options

The context connects transport callbacks, the node address and timeout settings.

| Arguments | Purpose and use |
| --- | --- |
| `nmbs`, `platform_conf`, `callbacks`, `arg` | Nmbs holds client/server state. Platform_conf supplies transport callbacks; callbacks supplies server handlers. Create initializes the corresponding object; arg associates user data with the selected callback set. |
| `address_rtu`, `address`, `timeout_ms` | Address_rtu sets the server’s RTU unit; set_destination_rtu_address address selects the remote RTU unit. Timeout_ms limits waiting for the next byte in milliseconds. |
| `data`, `length`, `error` | Crc_calc reads length bytes from data; error selects the strerror message. |

- [`net\modbus\nmbs_callbacks_create`](../../docs/core_catalog/bindings/control_extra_nanomodbus.lm3#L270) — Create a new nmbs_callbacks struct.
- [`net\modbus\nmbs_client_create`](../../docs/core_catalog/bindings/control_extra_nanomodbus.lm3#L282) — Create a new Modbus client.
- [`net\modbus\nmbs_crc_calc`](../../docs/core_catalog/bindings/control_extra_nanomodbus.lm3#L295) — Calculate the Modbus CRC of some data.
- [`net\modbus\nmbs_platform_conf_create`](../../docs/core_catalog/bindings/control_extra_nanomodbus.lm3#L309) — Create a new nmbs_platform_conf struct.
- [`net\modbus\nmbs_server_create`](../../docs/core_catalog/bindings/control_extra_nanomodbus.lm3#L510) — Create a new Modbus server.
- [`net\modbus\nmbs_server_poll`](../../docs/core_catalog/bindings/control_extra_nanomodbus.lm3#L525) — Handle incoming requests to the server.
- [`net\modbus\nmbs_set_byte_timeout`](../../docs/core_catalog/bindings/control_extra_nanomodbus.lm3#L537) — Set the timeout between the reception/transmission of two consecutive bytes.
- [`net\modbus\nmbs_set_callbacks_arg`](../../docs/core_catalog/bindings/control_extra_nanomodbus.lm3#L550) — Set the pointer to user data argument passed to server request callbacks.
- [`net\modbus\nmbs_set_destination_rtu_address`](../../docs/core_catalog/bindings/control_extra_nanomodbus.lm3#L563) — Set the recipient server address of the next request on RTU transport.
- [`net\modbus\nmbs_set_platform_arg`](../../docs/core_catalog/bindings/control_extra_nanomodbus.lm3#L576) — Set the pointer to user data argument passed to platform functions.
- [`net\modbus\nmbs_strerror`](../../docs/core_catalog/bindings/control_extra_nanomodbus.lm3#L602) — Convert a nmbs_error to string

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
