# Modbus communication

Modbus communication — the nanoMODBUS library.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `net\modbus`.

Modbus accesses device bits and registers by address and function code. Select the transport and node address, then specify the range to read or write. Timeouts and checksums describe communication rather than register values.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| nanoMODBUS | [Help](../../docs/core_catalog/bindings/control_extra_nanomodbus.help.lm2) | [Adapters](../../docs/core_catalog/bindings/net.lm2#L26776) | Modbus RTU/TCP client and server operations with application-supplied transport callbacks. |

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

- [`net\modbus\nmbs_read_coils`](../../docs/core_catalog/bindings/net.lm2#L27041)

  Send a FC 01 (0x01) Read Coils request

  **Result:** NMBS_ERROR_NONE if successful, other errors otherwise.

  **Call shape [`nmbs_read_coils`](../../docs/core_catalog/bindings/net.lm2#L27041):**

  ```lm2
  net\modbus\nanomodbus\nmbs_read_coils(input_nmbs input_address input_quantity input_coils_out)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nanomodbus.c:1989](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.c&lang=en#line-1989)

  Source: [nanomodbus.h:352](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L352) · [nanomodbus.h:360](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L360)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_nanomodbus.md#method-capi_6333411f696f30d9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modbus](https://en.wikipedia.org/wiki/Modbus) · [Repository: nanomodbus: nmbs_read_coils](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L360)

- [`net\modbus\nmbs_read_device_identification`](../../docs/core_catalog/bindings/net.lm2#L27179)

  Send a FC 43 / 14 (0x2B / 0x0E) Read Device Identification to retrieve a single Object Id value (Read Device ID code 4)

  **Result:** NMBS_ERROR_NONE if successful, other errors otherwise.

  **Call shape [`nmbs_read_device_identification`](../../docs/core_catalog/bindings/net.lm2#L27179):**

  ```lm2
  net\modbus\nanomodbus\nmbs_read_device_identification(input_nmbs input_object_id input_buffer input_buffer_length)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nanomodbus.c:2357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.c&lang=en#line-2357)

  Source: [nanomodbus.h:510](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L510) · [nanomodbus.h:518](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L518)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_nanomodbus.md#method-capi_16c74b04ce969c29).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modbus](https://en.wikipedia.org/wiki/Modbus) · [Repository: nanomodbus: nmbs_read_device_identification](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L518)

- [`net\modbus\nmbs_read_device_identification_basic`](../../docs/core_catalog/bindings/net.lm2#L26903)

  Send a FC 43 / 14 (0x2B / 0x0E) Read Device Identification to read all Basic Object Id values (Read Device ID code 1)

  **Result:** NMBS_ERROR_NONE if successful, other errors otherwise.

  **Call shape [`nmbs_read_device_identification_basic`](../../docs/core_catalog/bindings/net.lm2#L26903):**

  ```lm2
  net\modbus\nanomodbus\nmbs_read_device_identification_basic(input_nmbs input_vendor_name input_product_code input_major_minor_revision input_buffers_length)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nanomodbus.c:2249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.c&lang=en#line-2249)

  Source: [nanomodbus.h:469](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L469) · [nanomodbus.h:478](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L478)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_nanomodbus.md#method-capi_ffb2855e26f471c4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modbus](https://en.wikipedia.org/wiki/Modbus) · [Repository: nanomodbus: nmbs_read_device_identification_basic](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L478)

- [`net\modbus\nmbs_read_device_identification_extended`](../../docs/core_catalog/bindings/net.lm2#L27225)

  Send a FC 43 / 14 (0x2B / 0x0E) Read Device Identification to read all Extended Object Id values (Read Device ID code 3)

  **Result:** NMBS_ERROR_NONE if successful, NMBS_INVALID_ARGUMENT if buffers_count is less than retrieved Object Ids count,
  other errors otherwise.

  **Call shape [`nmbs_read_device_identification_extended`](../../docs/core_catalog/bindings/net.lm2#L27225):**

  ```lm2
  net\modbus\nanomodbus\nmbs_read_device_identification_extended(input_nmbs input_object_id_start input_ids input_buffers input_ids_length input_buffer_length input_objects_count_out)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nanomodbus.c:2321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.c&lang=en#line-2321)

  Source: [nanomodbus.h:494](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L494) · [nanomodbus.h:506](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L506)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_nanomodbus.md#method-capi_78416b4a0135c0fb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modbus](https://en.wikipedia.org/wiki/Modbus) · [Repository: nanomodbus: nmbs_read_device_identification_extended](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L506)

- [`net\modbus\nmbs_read_device_identification_regular`](../../docs/core_catalog/bindings/net.lm2#L26882)

  Send a FC 43 / 14 (0x2B / 0x0E) Read Device Identification to read all Regular Object Id values (Read Device ID code 2)

  **Result:** NMBS_ERROR_NONE if successful, other errors otherwise.

  **Call shape [`nmbs_read_device_identification_regular`](../../docs/core_catalog/bindings/net.lm2#L26882):**

  ```lm2
  net\modbus\nanomodbus\nmbs_read_device_identification_regular(input_nmbs input_vendor_url input_product_name input_model_name input_user_application_name input_buffers_length)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nanomodbus.c:2285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.c&lang=en#line-2285)

  Source: [nanomodbus.h:481](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L481) · [nanomodbus.h:491](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L491)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_nanomodbus.md#method-capi_eaa752d188749f18).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modbus](https://en.wikipedia.org/wiki/Modbus) · [Repository: nanomodbus: nmbs_read_device_identification_regular](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L491)

- [`net\modbus\nmbs_read_discrete_inputs`](../../docs/core_catalog/bindings/net.lm2#L27058)

  Send a FC 02 (0x02) Read Discrete Inputs request

  **Result:** NMBS_ERROR_NONE if successful, other errors otherwise.

  **Call shape [`nmbs_read_discrete_inputs`](../../docs/core_catalog/bindings/net.lm2#L27058):**

  ```lm2
  net\modbus\nanomodbus\nmbs_read_discrete_inputs(input_nmbs input_address input_quantity input_inputs_out)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nanomodbus.c:1994](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.c&lang=en#line-1994)

  Source: [nanomodbus.h:362](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L362) · [nanomodbus.h:370](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L370)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_nanomodbus.md#method-capi_896bc9e7db416b69).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modbus](https://en.wikipedia.org/wiki/Modbus) · [Repository: nanomodbus: nmbs_read_discrete_inputs](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L370)

- [`net\modbus\nmbs_read_file_record`](../../docs/core_catalog/bindings/net.lm2#L27106)

  Send a FC 20 (0x14) Read File Record

  **Result:** NMBS_ERROR_NONE if successful, other errors otherwise.

  **Call shape [`nmbs_read_file_record`](../../docs/core_catalog/bindings/net.lm2#L27106):**

  ```lm2
  net\modbus\nanomodbus\nmbs_read_file_record(input_nmbs input_file_number input_record_number input_registers input_count)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nanomodbus.c:2141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.c&lang=en#line-2141)

  Source: [nanomodbus.h:430](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L430) · [nanomodbus.h:439](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L439)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_nanomodbus.md#method-capi_9e0077755d086aae).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modbus](https://en.wikipedia.org/wiki/Modbus) · [Repository: nanomodbus: nmbs_read_file_record](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L439)

- [`net\modbus\nmbs_read_holding_registers`](../../docs/core_catalog/bindings/net.lm2#L27076)

  Send a FC 03 (0x03) Read Holding Registers request

  **Result:** NMBS_ERROR_NONE if successful, other errors otherwise.

  **Call shape [`nmbs_read_holding_registers`](../../docs/core_catalog/bindings/net.lm2#L27076):**

  ```lm2
  net\modbus\nanomodbus\nmbs_read_holding_registers(input_nmbs input_address input_quantity input_registers_out)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nanomodbus.c:2021](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.c&lang=en#line-2021)

  Source: [nanomodbus.h:372](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L372) · [nanomodbus.h:380](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L380)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_nanomodbus.md#method-capi_3c2112b0822b51ca).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modbus](https://en.wikipedia.org/wiki/Modbus) · [Repository: nanomodbus: nmbs_read_holding_registers](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L380)

- [`net\modbus\nmbs_read_input_registers`](../../docs/core_catalog/bindings/net.lm2#L27086)

  Send a FC 04 (0x04) Read Input Registers request

  **Result:** NMBS_ERROR_NONE if successful, other errors otherwise.

  **Call shape [`nmbs_read_input_registers`](../../docs/core_catalog/bindings/net.lm2#L27086):**

  ```lm2
  net\modbus\nanomodbus\nmbs_read_input_registers(input_nmbs input_address input_quantity input_registers_out)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nanomodbus.c:2026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.c&lang=en#line-2026)

  Source: [nanomodbus.h:382](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L382) · [nanomodbus.h:390](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L390)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_nanomodbus.md#method-capi_8743e02e095efe8b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modbus](https://en.wikipedia.org/wiki/Modbus) · [Repository: nanomodbus: nmbs_read_input_registers](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L390)

- [`net\modbus\nmbs_read_write_registers`](../../docs/core_catalog/bindings/net.lm2#L27130)

  Send a FC 23 (0x17) Read Write Multiple registers

  **Result:** NMBS_ERROR_NONE if successful, other errors otherwise.

  **Call shape [`nmbs_read_write_registers`](../../docs/core_catalog/bindings/net.lm2#L27130):**

  ```lm2
  net\modbus\nanomodbus\nmbs_read_write_registers(input_nmbs input_read_address input_read_quantity input_registers_out input_write_address input_write_quantity input_registers)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nanomodbus.c:2206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.c&lang=en#line-2206)

  Source: [nanomodbus.h:454](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L454) · [nanomodbus.h:465](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L465)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_nanomodbus.md#method-capi_14ee930cb1545d43).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modbus](https://en.wikipedia.org/wiki/Modbus) · [Repository: nanomodbus: nmbs_read_write_registers](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L465)

- [`net\modbus\nmbs_receive_raw_pdu_response`](../../docs/core_catalog/bindings/net.lm2#L26935)

  Receive a raw response Modbus PDU.

  **Result:** NMBS_ERROR_NONE if successful, other errors otherwise.

  **Call shape [`nmbs_receive_raw_pdu_response`](../../docs/core_catalog/bindings/net.lm2#L26935):**

  ```lm2
  net\modbus\nanomodbus\nmbs_receive_raw_pdu_response(input_nmbs input_data_out input_data_out_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nanomodbus.c:2390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.c&lang=en#line-2390)

  Source: [nanomodbus.h:531](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L531) · [nanomodbus.h:538](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L538)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_nanomodbus.md#method-capi_c6ee27c00e06ebbe).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modbus](https://en.wikipedia.org/wiki/Modbus) · [Repository: nanomodbus: nmbs_receive_raw_pdu_response](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L538)

- [`net\modbus\nmbs_set_read_timeout`](../../docs/core_catalog/bindings/net.lm2#L26840)

  Set the request/response timeout. If the target instance is a server, sets the timeout of the nmbs_server_poll() function. If the target instance is a client, sets the response timeout after sending a request. In case of timeout, the called method will return NMBS_ERROR_TIMEOUT.

  **Call shape [`nmbs_set_read_timeout`](../../docs/core_catalog/bindings/net.lm2#L26840):**

  ```lm2
  net\modbus\nanomodbus\nmbs_set_read_timeout(input_nmbs input_timeout_ms)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nanomodbus.c:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.c&lang=en#line-252)

  Source: [nanomodbus.h:278](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L278) · [nanomodbus.h:285](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L285)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_nanomodbus.md#method-capi_649c240b0b841837).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modbus](https://en.wikipedia.org/wiki/Modbus) · [Repository: nanomodbus: nmbs_set_read_timeout](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L285)

<a id="purpose-write"></a>
## Writing registers and bits

Writing supplies a destination address and one value or a range of values.

| Arguments | Purpose and use |
| --- | --- |
| `nmbs`, `address`, `quantity`, `file_number`, `record_number`, `count` | Nmbs is the client. Address/quantity selects the coil/register range; file_number/record_number selects a file record with count 16-bit registers. |
| `coils`, `registers`, `value`, `fc`, `data`, `data_len` | Coils/registers supplies input values; value supplies one value. Raw PDU sends function code fc and data_len bytes from data. |

- [`net\modbus\nmbs_send_raw_pdu`](../../docs/core_catalog/bindings/net.lm2#L27160)

  Send a raw Modbus PDU. CRC on RTU will be calculated and sent by this function.

  **Result:** NMBS_ERROR_NONE if successful, other errors otherwise.

  **Call shape [`nmbs_send_raw_pdu`](../../docs/core_catalog/bindings/net.lm2#L27160):**

  ```lm2
  net\modbus\nanomodbus\nmbs_send_raw_pdu(input_nmbs input_fc input_data input_data_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nanomodbus.c:2376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.c&lang=en#line-2376)

  Source: [nanomodbus.h:520](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L520) · [nanomodbus.h:529](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L529)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_nanomodbus.md#method-capi_0b3db436a56508fa).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modbus](https://en.wikipedia.org/wiki/Modbus) · [Repository: nanomodbus: nmbs_send_raw_pdu](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L529)

- [`net\modbus\nmbs_write_file_record`](../../docs/core_catalog/bindings/net.lm2#L27023)

  Send a FC 21 (0x15) Write File Record

  **Result:** NMBS_ERROR_NONE if successful, other errors otherwise.

  **Call shape [`nmbs_write_file_record`](../../docs/core_catalog/bindings/net.lm2#L27023):**

  ```lm2
  net\modbus\nanomodbus\nmbs_write_file_record(input_nmbs input_file_number input_record_number input_registers input_count)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nanomodbus.c:2171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.c&lang=en#line-2171)

  Source: [nanomodbus.h:442](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L442) · [nanomodbus.h:451](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L451)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_nanomodbus.md#method-capi_79551df3b5374d3f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modbus](https://en.wikipedia.org/wiki/Modbus) · [Repository: nanomodbus: nmbs_write_file_record](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L451)

- [`net\modbus\nmbs_write_multiple_coils`](../../docs/core_catalog/bindings/net.lm2#L26985)

  Send a FC 15 (0x0F) Write Multiple Coils

  **Result:** NMBS_ERROR_NONE if successful, other errors otherwise.

  **Call shape [`nmbs_write_multiple_coils`](../../docs/core_catalog/bindings/net.lm2#L26985):**

  ```lm2
  net\modbus\nanomodbus\nmbs_write_multiple_coils(input_nmbs input_address input_quantity input_coils)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nanomodbus.c:2073](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.c&lang=en#line-2073)

  Source: [nanomodbus.h:410](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L410) · [nanomodbus.h:418](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L418)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_nanomodbus.md#method-capi_5869c1097fc90d25).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modbus](https://en.wikipedia.org/wiki/Modbus) · [Repository: nanomodbus: nmbs_write_multiple_coils](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L418)

- [`net\modbus\nmbs_write_multiple_registers`](../../docs/core_catalog/bindings/net.lm2#L27003)

  Send a FC 16 (0x10) Write Multiple Registers

  **Result:** NMBS_ERROR_NONE if successful, other errors otherwise.

  **Call shape [`nmbs_write_multiple_registers`](../../docs/core_catalog/bindings/net.lm2#L27003):**

  ```lm2
  net\modbus\nanomodbus\nmbs_write_multiple_registers(input_nmbs input_address input_quantity input_registers)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nanomodbus.c:2107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.c&lang=en#line-2107)

  Source: [nanomodbus.h:420](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L420) · [nanomodbus.h:428](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L428)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_nanomodbus.md#method-capi_d598ed73619d0437).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modbus](https://en.wikipedia.org/wiki/Modbus) · [Repository: nanomodbus: nmbs_write_multiple_registers](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L428)

- [`net\modbus\nmbs_write_single_coil`](../../docs/core_catalog/bindings/net.lm2#L26951)

  Send a FC 05 (0x05) Write Single Coil request

  **Result:** NMBS_ERROR_NONE if successful, other errors otherwise.

  **Call shape [`nmbs_write_single_coil`](../../docs/core_catalog/bindings/net.lm2#L26951):**

  ```lm2
  net\modbus\nanomodbus\nmbs_write_single_coil(input_nmbs input_address input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nanomodbus.c:2031](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.c&lang=en#line-2031)

  Source: [nanomodbus.h:392](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L392) · [nanomodbus.h:399](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L399)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_nanomodbus.md#method-capi_429f92611ca5076b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modbus](https://en.wikipedia.org/wiki/Modbus) · [Repository: nanomodbus: nmbs_write_single_coil](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L399)

- [`net\modbus\nmbs_write_single_register`](../../docs/core_catalog/bindings/net.lm2#L26967)

  Send a FC 06 (0x06) Write Single Register request

  **Result:** NMBS_ERROR_NONE if successful, other errors otherwise.

  **Call shape [`nmbs_write_single_register`](../../docs/core_catalog/bindings/net.lm2#L26967):**

  ```lm2
  net\modbus\nanomodbus\nmbs_write_single_register(input_nmbs input_address input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nanomodbus.c:2053](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.c&lang=en#line-2053)

  Source: [nanomodbus.h:401](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L401) · [nanomodbus.h:408](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L408)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_nanomodbus.md#method-capi_9660b78995c131cb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modbus](https://en.wikipedia.org/wiki/Modbus) · [Repository: nanomodbus: nmbs_write_single_register](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L408)

<a id="purpose-connection"></a>
## Connection, addressing and options

The context connects transport callbacks, the node address and timeout settings.

| Arguments | Purpose and use |
| --- | --- |
| `nmbs`, `platform_conf`, `callbacks`, `arg` | Nmbs holds client/server state. Platform_conf supplies transport callbacks; callbacks supplies server handlers. Create initializes the corresponding object; arg associates user data with the selected callback set. |
| `address_rtu`, `address`, `timeout_ms` | Address_rtu sets the server’s RTU unit; set_destination_rtu_address address selects the remote RTU unit. Timeout_ms limits waiting for the next byte in milliseconds. |
| `data`, `length`, `error` | Crc_calc reads length bytes from data; error selects the strerror message. |

- [`net\modbus\nmbs_callbacks_create`](../../docs/core_catalog/bindings/net.lm2#L27297)

  Create a new nmbs_callbacks struct.

  **Call shape [`nmbs_callbacks_create`](../../docs/core_catalog/bindings/net.lm2#L27297):**

  ```lm2
  net\modbus\nanomodbus\nmbs_callbacks_create(input_callbacks)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nanomodbus.c:1895](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.c&lang=en#line-1895)

  Source: [nanomodbus.h:305](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L305) · [nanomodbus.h:308](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L308)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_nanomodbus.md#method-capi_63c99a8e5a69fb81).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modbus](https://en.wikipedia.org/wiki/Modbus) · [Repository: nanomodbus: nmbs_callbacks_create](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L308)

- [`net\modbus\nmbs_client_create`](../../docs/core_catalog/bindings/net.lm2#L26918)

  Create a new Modbus client.

  **Result:** NMBS_ERROR_NONE if successful, NMBS_ERROR_INVALID_ARGUMENT otherwise.

  **Call shape [`nmbs_client_create`](../../docs/core_catalog/bindings/net.lm2#L26918):**

  ```lm2
  net\modbus\nanomodbus\nmbs_client_create(input_nmbs input_platform_conf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nanomodbus.c:1961](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.c&lang=en#line-1961)

  Source: [nanomodbus.h:338](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L338) · [nanomodbus.h:344](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L344)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_nanomodbus.md#method-capi_fa0c996e9eac46f4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modbus](https://en.wikipedia.org/wiki/Modbus) · [Repository: nanomodbus: nmbs_client_create](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L344)

- [`net\modbus\nmbs_crc_calc`](../../docs/core_catalog/bindings/net.lm2#L26819)

  Calculate the Modbus CRC of some data.

  **Call shape [`nmbs_crc_calc`](../../docs/core_catalog/bindings/net.lm2#L26819):**

  ```lm2
  net\modbus\nanomodbus\nmbs_crc_calc(input_data input_length input_arg)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nanomodbus.c:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.c&lang=en#line-281)

  Source: [nanomodbus.h:541](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L541) · [nanomodbus.h:546](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L546)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_nanomodbus.md#method-capi_bce7824b23c58671).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modbus](https://en.wikipedia.org/wiki/Modbus) · [Repository: nanomodbus: nmbs_crc_calc](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L546)

- [`net\modbus\nmbs_platform_conf_create`](../../docs/core_catalog/bindings/net.lm2#L27307)

  Create a new nmbs_platform_conf struct.

  **Call shape [`nmbs_platform_conf_create`](../../docs/core_catalog/bindings/net.lm2#L27307):**

  ```lm2
  net\modbus\nanomodbus\nmbs_platform_conf_create(input_platform_conf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nanomodbus.c:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.c&lang=en#line-262)

  Source: [nanomodbus.h:293](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L293) · [nanomodbus.h:296](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L296)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_nanomodbus.md#method-capi_148e00fd8ed9464d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modbus](https://en.wikipedia.org/wiki/Modbus) · [Repository: nanomodbus: nmbs_platform_conf_create](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L296)

- [`net\modbus\nmbs_server_create`](../../docs/core_catalog/bindings/net.lm2#L27199)

  Create a new Modbus server.

  **Result:** NMBS_ERROR_NONE if successful, NMBS_ERROR_INVALID_ARGUMENT otherwise.

  **Call shape [`nmbs_server_create`](../../docs/core_catalog/bindings/net.lm2#L27199):**

  ```lm2
  net\modbus\nanomodbus\nmbs_server_create(input_nmbs input_address_rtu input_platform_conf input_callbacks)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nanomodbus.c:1901](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.c&lang=en#line-1901)

  Source: [nanomodbus.h:310](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L310) · [nanomodbus.h:318](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L318)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_nanomodbus.md#method-capi_c00a582f5b2df6c3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modbus](https://en.wikipedia.org/wiki/Modbus) · [Repository: nanomodbus: nmbs_server_create](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L318)

- [`net\modbus\nmbs_server_poll`](../../docs/core_catalog/bindings/net.lm2#L27321)

  Handle incoming requests to the server. This function should be called in a loop in order to serve any incoming request. Its maximum duration, in case of no received request, is the value set with nmbs_set_read_timeout() (unless set to < 0).

  **Result:** NMBS_ERROR_NONE if successful, other errors otherwise.

  **Call shape [`nmbs_server_poll`](../../docs/core_catalog/bindings/net.lm2#L27321):**

  ```lm2
  net\modbus\nanomodbus\nmbs_server_poll(input_nmbs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nanomodbus.c:1920](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.c&lang=en#line-1920)

  Source: [nanomodbus.h:321](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L321) · [nanomodbus.h:328](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L328)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_nanomodbus.md#method-capi_346021da5466ae43).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Wikipedia: Modbus](https://en.wikipedia.org/wiki/Modbus) · [Repository: nanomodbus: nmbs_server_poll](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L328)

- [`net\modbus\nmbs_set_byte_timeout`](../../docs/core_catalog/bindings/net.lm2#L26831)

  Set the timeout between the reception/transmission of two consecutive bytes.

  **Call shape [`nmbs_set_byte_timeout`](../../docs/core_catalog/bindings/net.lm2#L26831):**

  ```lm2
  net\modbus\nanomodbus\nmbs_set_byte_timeout(input_nmbs input_timeout_ms)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nanomodbus.c:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.c&lang=en#line-257)

  Source: [nanomodbus.h:287](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L287) · [nanomodbus.h:291](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L291)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_nanomodbus.md#method-capi_e5d2ecb1ab826809).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modbus](https://en.wikipedia.org/wiki/Modbus) · [Repository: nanomodbus: nmbs_set_byte_timeout](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L291)

- [`net\modbus\nmbs_set_callbacks_arg`](../../docs/core_catalog/bindings/net.lm2#L26852)

  Set the pointer to user data argument passed to server request callbacks.

  **Call shape [`nmbs_set_callbacks_arg`](../../docs/core_catalog/bindings/net.lm2#L26852):**

  ```lm2
  net\modbus\nanomodbus\nmbs_set_callbacks_arg(input_nmbs input_arg)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nanomodbus.c:1954](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.c&lang=en#line-1954)

  Source: [nanomodbus.h:330](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L330) · [nanomodbus.h:334](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L334)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_nanomodbus.md#method-capi_ef6d0e3a2b01d6ec).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modbus](https://en.wikipedia.org/wiki/Modbus) · [Repository: nanomodbus: nmbs_set_callbacks_arg](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L334)

- [`net\modbus\nmbs_set_destination_rtu_address`](../../docs/core_catalog/bindings/net.lm2#L27142)

  Set the recipient server address of the next request on RTU transport.

  **Call shape [`nmbs_set_destination_rtu_address`](../../docs/core_catalog/bindings/net.lm2#L27142):**

  ```lm2
  net\modbus\nanomodbus\nmbs_set_destination_rtu_address(input_nmbs input_address)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nanomodbus.c:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.c&lang=en#line-271)

  Source: [nanomodbus.h:346](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L346) · [nanomodbus.h:350](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L350)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_nanomodbus.md#method-capi_9843b2b70f975cfa).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modbus](https://en.wikipedia.org/wiki/Modbus) · [Repository: nanomodbus: nmbs_set_destination_rtu_address](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L350)

- [`net\modbus\nmbs_set_platform_arg`](../../docs/core_catalog/bindings/net.lm2#L26859)

  Set the pointer to user data argument passed to platform functions.

  **Call shape [`nmbs_set_platform_arg`](../../docs/core_catalog/bindings/net.lm2#L26859):**

  ```lm2
  net\modbus\nanomodbus\nmbs_set_platform_arg(input_nmbs input_arg)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nanomodbus.c:276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.c&lang=en#line-276)

  Source: [nanomodbus.h:298](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L298) · [nanomodbus.h:302](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L302)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_nanomodbus.md#method-capi_c0fef3744b773109).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modbus](https://en.wikipedia.org/wiki/Modbus) · [Repository: nanomodbus: nmbs_set_platform_arg](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L302)

- [`net\modbus\nmbs_strerror`](../../docs/core_catalog/bindings/net.lm2#L27267)

  Convert a nmbs_error to string

  **Result:** string representation of the error

  **Call shape [`nmbs_strerror`](../../docs/core_catalog/bindings/net.lm2#L27267):**

  ```lm2
  net\modbus\nanomodbus\nmbs_strerror(input_error)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nanomodbus.c:2418](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.c&lang=en#line-2418)

  Source: [nanomodbus.h:549](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L549) · [nanomodbus.h:554](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L554)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_nanomodbus.md#method-capi_3ba89788dff69a56).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modbus](https://en.wikipedia.org/wiki/Modbus) · [Repository: nanomodbus: nmbs_strerror](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L554)

<a id="example-capi_bce7824b23c58671"></a>
### Call template: `net\modbus\nmbs_crc_calc`

Compute the library wire-order CRC of the ASCII bytes 123456789.

The caller supplies the initialized DATA described below. This template uses existing native resources and buffers, kept alive for the call.

```lm2
Examples:
    usage:
        const_uint8_t_ptr: data
        uint32_t: length
        @: arg
        return: uint16_t
        run:
            return: net\modbus\nmbs_crc_calc(data length arg)
```

Native inputs of this example:

| Argument | Value and meaning |
| --- | --- |
| `data` | `"123456789"` — A readable nine-byte ASCII input buffer. |
| `length` | `9` — Input byte length, excluding a terminator. |
| `arg` | `0` — Unused native user-data pointer. |

The check expects the native result: `14155`.

[LMX example](../../docs/core_catalog/bindings/control_extra_nanomodbus.help.lm2#L57) · [LMX test](../../docs/core_catalog/bindings/control_extra_nanomodbus.help.lm2#L72)

Test execution status: `NOT_RUN`.
