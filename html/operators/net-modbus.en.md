# Modbus communication

Modbus communication — the nanoMODBUS library.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `net\modbus`.

Modbus accesses device bits and registers by address and function code. Select the transport and node address, then specify the range to read or write. Timeouts and checksums describe communication rather than register values.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| nanoMODBUS | [Help](../../docs/core_catalog/bindings/control_extra_nanomodbus.help.lm2) · [Example](../../docs/core_catalog/bindings/help/control_extra_nanomodbus.md#example) | [Adapters](../../docs/core_catalog/bindings/net.lm2#L27370) | Modbus RTU/TCP client and server operations with application-supplied transport callbacks. |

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

- [`net\modbus\nmbs_read_coils`](../../docs/core_catalog/bindings/net.lm2#L27595)

  Send a FC 01 (0x01) Read Coils request

  **Result:** NMBS_ERROR_NONE if successful, other errors otherwise.

  **Call shape [`nmbs_read_coils`](../../docs/core_catalog/bindings/net.lm2#L27595):**

  ```lm2
  net\modbus\nanomodbus\nmbs_read_coils(input_nmbs input_address input_quantity input_coils_out)
  ```

  **C implementation:** [nanomodbus.c:1989](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.c&lang=en#line-1989)

  Source: [nanomodbus.h:352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=en#line-352) · [LMX adapter: net.lm2:27583](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-27583) · [nanomodbus.h:360](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=en#line-360) · [LMX adapter: net.lm2:27583](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-27583)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_nanomodbus.md#method-capi_6333411f696f30d9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modbus](https://en.wikipedia.org/wiki/Modbus) · [C source: nanomodbus.h:360 (nanomodbus: nmbs_read_coils)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=en#line-360) · [LMX adapter: net.lm2:27583](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-27583)

- [`net\modbus\nmbs_read_device_identification`](../../docs/core_catalog/bindings/net.lm2#L27728)

  Send a FC 43 / 14 (0x2B / 0x0E) Read Device Identification to retrieve a single Object Id value (Read Device ID code 4)

  **Result:** NMBS_ERROR_NONE if successful, other errors otherwise.

  **Call shape [`nmbs_read_device_identification`](../../docs/core_catalog/bindings/net.lm2#L27728):**

  ```lm2
  net\modbus\nanomodbus\nmbs_read_device_identification(input_nmbs input_object_id input_buffer input_buffer_length)
  ```

  **C implementation:** [nanomodbus.c:2357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.c&lang=en#line-2357)

  Source: [nanomodbus.h:510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=en#line-510) · [LMX adapter: net.lm2:27714](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-27714) · [nanomodbus.h:518](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=en#line-518) · [LMX adapter: net.lm2:27714](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-27714)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_nanomodbus.md#method-capi_16c74b04ce969c29).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modbus](https://en.wikipedia.org/wiki/Modbus) · [C source: nanomodbus.h:518 (nanomodbus: nmbs_read_device_identification)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=en#line-518) · [LMX adapter: net.lm2:27714](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-27714)

- [`net\modbus\nmbs_read_device_identification_basic`](../../docs/core_catalog/bindings/net.lm2#L27462)

  Send a FC 43 / 14 (0x2B / 0x0E) Read Device Identification to read all Basic Object Id values (Read Device ID code 1)

  **Result:** NMBS_ERROR_NONE if successful, other errors otherwise.

  **Call shape [`nmbs_read_device_identification_basic`](../../docs/core_catalog/bindings/net.lm2#L27462):**

  ```lm2
  net\modbus\nanomodbus\nmbs_read_device_identification_basic(input_nmbs input_vendor_name input_product_code input_major_minor_revision input_buffers_length)
  ```

  **C implementation:** [nanomodbus.c:2249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.c&lang=en#line-2249)

  Source: [nanomodbus.h:469](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=en#line-469) · [LMX adapter: net.lm2:27448](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-27448) · [nanomodbus.h:478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=en#line-478) · [LMX adapter: net.lm2:27448](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-27448)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_nanomodbus.md#method-capi_ffb2855e26f471c4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modbus](https://en.wikipedia.org/wiki/Modbus) · [C source: nanomodbus.h:478 (nanomodbus: nmbs_read_device_identification_basic)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=en#line-478) · [LMX adapter: net.lm2:27448](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-27448)

- [`net\modbus\nmbs_read_device_identification_extended`](../../docs/core_catalog/bindings/net.lm2#L27773)

  Send a FC 43 / 14 (0x2B / 0x0E) Read Device Identification to read all Extended Object Id values (Read Device ID code 3)

  **Result:** NMBS_ERROR_NONE if successful, NMBS_INVALID_ARGUMENT if buffers_count is less than retrieved Object Ids count,
  other errors otherwise.

  **Call shape [`nmbs_read_device_identification_extended`](../../docs/core_catalog/bindings/net.lm2#L27773):**

  ```lm2
  net\modbus\nanomodbus\nmbs_read_device_identification_extended(input_nmbs input_object_id_start input_ids input_buffers input_ids_length input_buffer_length input_objects_count_out)
  ```

  **C implementation:** [nanomodbus.c:2321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.c&lang=en#line-2321)

  Source: [nanomodbus.h:494](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=en#line-494) · [LMX adapter: net.lm2:27753](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-27753) · [nanomodbus.h:506](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=en#line-506) · [LMX adapter: net.lm2:27753](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-27753)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_nanomodbus.md#method-capi_78416b4a0135c0fb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modbus](https://en.wikipedia.org/wiki/Modbus) · [C source: nanomodbus.h:506 (nanomodbus: nmbs_read_device_identification_extended)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=en#line-506) · [LMX adapter: net.lm2:27753](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-27753)

- [`net\modbus\nmbs_read_device_identification_regular`](../../docs/core_catalog/bindings/net.lm2#L27443)

  Send a FC 43 / 14 (0x2B / 0x0E) Read Device Identification to read all Regular Object Id values (Read Device ID code 2)

  **Result:** NMBS_ERROR_NONE if successful, other errors otherwise.

  **Call shape [`nmbs_read_device_identification_regular`](../../docs/core_catalog/bindings/net.lm2#L27443):**

  ```lm2
  net\modbus\nanomodbus\nmbs_read_device_identification_regular(input_nmbs input_vendor_url input_product_name input_model_name input_user_application_name input_buffers_length)
  ```

  **C implementation:** [nanomodbus.c:2285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.c&lang=en#line-2285)

  Source: [nanomodbus.h:481](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=en#line-481) · [LMX adapter: net.lm2:27428](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-27428) · [nanomodbus.h:491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=en#line-491) · [LMX adapter: net.lm2:27428](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-27428)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_nanomodbus.md#method-capi_eaa752d188749f18).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modbus](https://en.wikipedia.org/wiki/Modbus) · [C source: nanomodbus.h:491 (nanomodbus: nmbs_read_device_identification_regular)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=en#line-491) · [LMX adapter: net.lm2:27428](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-27428)

- [`net\modbus\nmbs_read_discrete_inputs`](../../docs/core_catalog/bindings/net.lm2#L27611)

  Send a FC 02 (0x02) Read Discrete Inputs request

  **Result:** NMBS_ERROR_NONE if successful, other errors otherwise.

  **Call shape [`nmbs_read_discrete_inputs`](../../docs/core_catalog/bindings/net.lm2#L27611):**

  ```lm2
  net\modbus\nanomodbus\nmbs_read_discrete_inputs(input_nmbs input_address input_quantity input_inputs_out)
  ```

  **C implementation:** [nanomodbus.c:1994](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.c&lang=en#line-1994)

  Source: [nanomodbus.h:362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=en#line-362) · [LMX adapter: net.lm2:27599](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-27599) · [nanomodbus.h:370](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=en#line-370) · [LMX adapter: net.lm2:27599](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-27599)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_nanomodbus.md#method-capi_896bc9e7db416b69).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modbus](https://en.wikipedia.org/wiki/Modbus) · [C source: nanomodbus.h:370 (nanomodbus: nmbs_read_discrete_inputs)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=en#line-370) · [LMX adapter: net.lm2:27599](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-27599)

- [`net\modbus\nmbs_read_file_record`](../../docs/core_catalog/bindings/net.lm2#L27657)

  Send a FC 20 (0x14) Read File Record

  **Result:** NMBS_ERROR_NONE if successful, other errors otherwise.

  **Call shape [`nmbs_read_file_record`](../../docs/core_catalog/bindings/net.lm2#L27657):**

  ```lm2
  net\modbus\nanomodbus\nmbs_read_file_record(input_nmbs input_file_number input_record_number input_registers input_count)
  ```

  **C implementation:** [nanomodbus.c:2141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.c&lang=en#line-2141)

  Source: [nanomodbus.h:430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=en#line-430) · [LMX adapter: net.lm2:27643](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-27643) · [nanomodbus.h:439](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=en#line-439) · [LMX adapter: net.lm2:27643](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-27643)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_nanomodbus.md#method-capi_9e0077755d086aae).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modbus](https://en.wikipedia.org/wiki/Modbus) · [C source: nanomodbus.h:439 (nanomodbus: nmbs_read_file_record)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=en#line-439) · [LMX adapter: net.lm2:27643](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-27643)

- [`net\modbus\nmbs_read_holding_registers`](../../docs/core_catalog/bindings/net.lm2#L27628)

  Send a FC 03 (0x03) Read Holding Registers request

  **Result:** NMBS_ERROR_NONE if successful, other errors otherwise.

  **Call shape [`nmbs_read_holding_registers`](../../docs/core_catalog/bindings/net.lm2#L27628):**

  ```lm2
  net\modbus\nanomodbus\nmbs_read_holding_registers(input_nmbs input_address input_quantity input_registers_out)
  ```

  **C implementation:** [nanomodbus.c:2021](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.c&lang=en#line-2021)

  Source: [nanomodbus.h:372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=en#line-372) · [LMX adapter: net.lm2:27616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-27616) · [nanomodbus.h:380](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=en#line-380) · [LMX adapter: net.lm2:27616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-27616)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_nanomodbus.md#method-capi_3c2112b0822b51ca).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modbus](https://en.wikipedia.org/wiki/Modbus) · [C source: nanomodbus.h:380 (nanomodbus: nmbs_read_holding_registers)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=en#line-380) · [LMX adapter: net.lm2:27616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-27616)

- [`net\modbus\nmbs_read_input_registers`](../../docs/core_catalog/bindings/net.lm2#L27638)

  Send a FC 04 (0x04) Read Input Registers request

  **Result:** NMBS_ERROR_NONE if successful, other errors otherwise.

  **Call shape [`nmbs_read_input_registers`](../../docs/core_catalog/bindings/net.lm2#L27638):**

  ```lm2
  net\modbus\nanomodbus\nmbs_read_input_registers(input_nmbs input_address input_quantity input_registers_out)
  ```

  **C implementation:** [nanomodbus.c:2026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.c&lang=en#line-2026)

  Source: [nanomodbus.h:382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=en#line-382) · [LMX adapter: net.lm2:27616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-27616) · [nanomodbus.h:390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=en#line-390) · [LMX adapter: net.lm2:27616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-27616)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_nanomodbus.md#method-capi_8743e02e095efe8b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modbus](https://en.wikipedia.org/wiki/Modbus) · [C source: nanomodbus.h:390 (nanomodbus: nmbs_read_input_registers)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=en#line-390) · [LMX adapter: net.lm2:27616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-27616)

- [`net\modbus\nmbs_read_write_registers`](../../docs/core_catalog/bindings/net.lm2#L27679)

  Send a FC 23 (0x17) Read Write Multiple registers

  **Result:** NMBS_ERROR_NONE if successful, other errors otherwise.

  **Call shape [`nmbs_read_write_registers`](../../docs/core_catalog/bindings/net.lm2#L27679):**

  ```lm2
  net\modbus\nanomodbus\nmbs_read_write_registers(input_nmbs input_read_address input_read_quantity input_registers_out input_write_address input_write_quantity input_registers)
  ```

  **C implementation:** [nanomodbus.c:2206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.c&lang=en#line-2206)

  Source: [nanomodbus.h:454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=en#line-454) · [LMX adapter: net.lm2:27662](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-27662) · [nanomodbus.h:465](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=en#line-465) · [LMX adapter: net.lm2:27662](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-27662)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_nanomodbus.md#method-capi_14ee930cb1545d43).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modbus](https://en.wikipedia.org/wiki/Modbus) · [C source: nanomodbus.h:465 (nanomodbus: nmbs_read_write_registers)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=en#line-465) · [LMX adapter: net.lm2:27662](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-27662)

- [`net\modbus\nmbs_receive_raw_pdu_response`](../../docs/core_catalog/bindings/net.lm2#L27494)

  Receive a raw response Modbus PDU.

  **Result:** NMBS_ERROR_NONE if successful, other errors otherwise.

  **Call shape [`nmbs_receive_raw_pdu_response`](../../docs/core_catalog/bindings/net.lm2#L27494):**

  ```lm2
  net\modbus\nanomodbus\nmbs_receive_raw_pdu_response(input_nmbs input_data_out input_data_out_len)
  ```

  <a id="worked-capi_c6ee27c00e06ebbe"></a>
  **LMX example · `nmbs_receive_raw_pdu_response`**

  Collect the inputs of `nmbs_receive_raw_pdu_response` in one method description.

  ```lm2
  ReadNmbsReceiveRawPduResponse:
      @net\modbus\nanomodbus\nmbs_t: nmbs
      @uint8_t: data_out
      uint8_t: data_out_len
      return: net\modbus\nanomodbus\nmbs_error
      run:
          return: net\modbus\nanomodbus\nmbs_receive_raw_pdu_response(nmbs data_out data_out_len)
  ```

  Calling `run` yields a `nmbs_error` value that another method of the same input type can receive.

  **C implementation:** [nanomodbus.c:2390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.c&lang=en#line-2390)

  Source: [nanomodbus.h:531](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=en#line-531) · [LMX adapter: net.lm2:27482](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-27482) · [nanomodbus.h:538](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=en#line-538) · [LMX adapter: net.lm2:27482](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-27482)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_nanomodbus.md#method-capi_c6ee27c00e06ebbe).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modbus](https://en.wikipedia.org/wiki/Modbus) · [C source: nanomodbus.h:538 (nanomodbus: nmbs_receive_raw_pdu_response)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=en#line-538) · [LMX adapter: net.lm2:27482](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-27482)

- [`net\modbus\nmbs_set_read_timeout`](../../docs/core_catalog/bindings/net.lm2#L27404)

  Set the request/response timeout. If the target instance is a server, sets the timeout of the nmbs_server_poll() function. If the target instance is a client, sets the response timeout after sending a request. In case of timeout, the called method will return NMBS_ERROR_TIMEOUT.

  **Call shape [`nmbs_set_read_timeout`](../../docs/core_catalog/bindings/net.lm2#L27404):**

  ```lm2
  net\modbus\nanomodbus\nmbs_set_read_timeout(input_nmbs input_timeout_ms)
  ```

  **C implementation:** [nanomodbus.c:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.c&lang=en#line-252)

  Source: [nanomodbus.h:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=en#line-278) · [LMX adapter: net.lm2:27388](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-27388) · [nanomodbus.h:285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=en#line-285) · [LMX adapter: net.lm2:27388](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-27388)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_nanomodbus.md#method-capi_649c240b0b841837).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modbus](https://en.wikipedia.org/wiki/Modbus) · [C source: nanomodbus.h:285 (nanomodbus: nmbs_set_read_timeout)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=en#line-285) · [LMX adapter: net.lm2:27388](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-27388)

<a id="purpose-write"></a>
## Writing registers and bits

Writing supplies a destination address and one value or a range of values.

| Arguments | Purpose and use |
| --- | --- |
| `nmbs`, `address`, `quantity`, `file_number`, `record_number`, `count` | Nmbs is the client. Address/quantity selects the coil/register range; file_number/record_number selects a file record with count 16-bit registers. |
| `coils`, `registers`, `value`, `fc`, `data`, `data_len` | Coils/registers supplies input values; value supplies one value. Raw PDU sends function code fc and data_len bytes from data. |

- [`net\modbus\nmbs_send_raw_pdu`](../../docs/core_catalog/bindings/net.lm2#L27709)

  Send a raw Modbus PDU. CRC on RTU will be calculated and sent by this function.

  **Result:** NMBS_ERROR_NONE if successful, other errors otherwise.

  **Call shape [`nmbs_send_raw_pdu`](../../docs/core_catalog/bindings/net.lm2#L27709):**

  ```lm2
  net\modbus\nanomodbus\nmbs_send_raw_pdu(input_nmbs input_fc input_data input_data_len)
  ```

  **C implementation:** [nanomodbus.c:2376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.c&lang=en#line-2376)

  Source: [nanomodbus.h:520](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=en#line-520) · [LMX adapter: net.lm2:27696](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-27696) · [nanomodbus.h:529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=en#line-529) · [LMX adapter: net.lm2:27696](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-27696)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_nanomodbus.md#method-capi_0b3db436a56508fa).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modbus](https://en.wikipedia.org/wiki/Modbus) · [C source: nanomodbus.h:529 (nanomodbus: nmbs_send_raw_pdu)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=en#line-529) · [LMX adapter: net.lm2:27696](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-27696)

- [`net\modbus\nmbs_write_file_record`](../../docs/core_catalog/bindings/net.lm2#L27578)

  Send a FC 21 (0x15) Write File Record

  **Result:** NMBS_ERROR_NONE if successful, other errors otherwise.

  **Call shape [`nmbs_write_file_record`](../../docs/core_catalog/bindings/net.lm2#L27578):**

  ```lm2
  net\modbus\nanomodbus\nmbs_write_file_record(input_nmbs input_file_number input_record_number input_registers input_count)
  ```

  **C implementation:** [nanomodbus.c:2171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.c&lang=en#line-2171)

  Source: [nanomodbus.h:442](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=en#line-442) · [LMX adapter: net.lm2:27564](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-27564) · [nanomodbus.h:451](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=en#line-451) · [LMX adapter: net.lm2:27564](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-27564)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_nanomodbus.md#method-capi_79551df3b5374d3f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modbus](https://en.wikipedia.org/wiki/Modbus) · [C source: nanomodbus.h:451 (nanomodbus: nmbs_write_file_record)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=en#line-451) · [LMX adapter: net.lm2:27564](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-27564)

- [`net\modbus\nmbs_write_multiple_coils`](../../docs/core_catalog/bindings/net.lm2#L27542)

  Send a FC 15 (0x0F) Write Multiple Coils

  **Result:** NMBS_ERROR_NONE if successful, other errors otherwise.

  **Call shape [`nmbs_write_multiple_coils`](../../docs/core_catalog/bindings/net.lm2#L27542):**

  ```lm2
  net\modbus\nanomodbus\nmbs_write_multiple_coils(input_nmbs input_address input_quantity input_coils)
  ```

  **C implementation:** [nanomodbus.c:2073](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.c&lang=en#line-2073)

  Source: [nanomodbus.h:410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=en#line-410) · [LMX adapter: net.lm2:27530](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-27530) · [nanomodbus.h:418](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=en#line-418) · [LMX adapter: net.lm2:27530](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-27530)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_nanomodbus.md#method-capi_5869c1097fc90d25).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modbus](https://en.wikipedia.org/wiki/Modbus) · [C source: nanomodbus.h:418 (nanomodbus: nmbs_write_multiple_coils)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=en#line-418) · [LMX adapter: net.lm2:27530](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-27530)

- [`net\modbus\nmbs_write_multiple_registers`](../../docs/core_catalog/bindings/net.lm2#L27559)

  Send a FC 16 (0x10) Write Multiple Registers

  **Result:** NMBS_ERROR_NONE if successful, other errors otherwise.

  **Call shape [`nmbs_write_multiple_registers`](../../docs/core_catalog/bindings/net.lm2#L27559):**

  ```lm2
  net\modbus\nanomodbus\nmbs_write_multiple_registers(input_nmbs input_address input_quantity input_registers)
  ```

  **C implementation:** [nanomodbus.c:2107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.c&lang=en#line-2107)

  Source: [nanomodbus.h:420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=en#line-420) · [LMX adapter: net.lm2:27547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-27547) · [nanomodbus.h:428](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=en#line-428) · [LMX adapter: net.lm2:27547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-27547)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_nanomodbus.md#method-capi_d598ed73619d0437).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modbus](https://en.wikipedia.org/wiki/Modbus) · [C source: nanomodbus.h:428 (nanomodbus: nmbs_write_multiple_registers)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=en#line-428) · [LMX adapter: net.lm2:27547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-27547)

- [`net\modbus\nmbs_write_single_coil`](../../docs/core_catalog/bindings/net.lm2#L27510)

  Send a FC 05 (0x05) Write Single Coil request

  **Result:** NMBS_ERROR_NONE if successful, other errors otherwise.

  **Call shape [`nmbs_write_single_coil`](../../docs/core_catalog/bindings/net.lm2#L27510):**

  ```lm2
  net\modbus\nanomodbus\nmbs_write_single_coil(input_nmbs input_address input_value)
  ```

  <a id="worked-capi_429f92611ca5076b"></a>
  **LMX example · `nmbs_write_single_coil`**

  Collect the inputs of `nmbs_write_single_coil` in one method description.

  ```lm2
  ReadNmbsWriteSingleCoil:
      @net\modbus\nanomodbus\nmbs_t: nmbs
      uint16_t: address
      native_bool: givenValue
      return: net\modbus\nanomodbus\nmbs_error
      run:
          return: net\modbus\nanomodbus\nmbs_write_single_coil(nmbs address givenValue)
  ```

  Calling `run` yields a `nmbs_error` value that another method of the same input type can receive.

  **C implementation:** [nanomodbus.c:2031](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.c&lang=en#line-2031)

  Source: [nanomodbus.h:392](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=en#line-392) · [LMX adapter: net.lm2:27499](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-27499) · [nanomodbus.h:399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=en#line-399) · [LMX adapter: net.lm2:27499](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-27499)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_nanomodbus.md#method-capi_429f92611ca5076b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modbus](https://en.wikipedia.org/wiki/Modbus) · [C source: nanomodbus.h:399 (nanomodbus: nmbs_write_single_coil)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=en#line-399) · [LMX adapter: net.lm2:27499](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-27499)

- [`net\modbus\nmbs_write_single_register`](../../docs/core_catalog/bindings/net.lm2#L27525)

  Send a FC 06 (0x06) Write Single Register request

  **Result:** NMBS_ERROR_NONE if successful, other errors otherwise.

  **Call shape [`nmbs_write_single_register`](../../docs/core_catalog/bindings/net.lm2#L27525):**

  ```lm2
  net\modbus\nanomodbus\nmbs_write_single_register(input_nmbs input_address input_value)
  ```

  **C implementation:** [nanomodbus.c:2053](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.c&lang=en#line-2053)

  Source: [nanomodbus.h:401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=en#line-401) · [LMX adapter: net.lm2:27515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-27515) · [nanomodbus.h:408](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=en#line-408) · [LMX adapter: net.lm2:27515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-27515)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_nanomodbus.md#method-capi_9660b78995c131cb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modbus](https://en.wikipedia.org/wiki/Modbus) · [C source: nanomodbus.h:408 (nanomodbus: nmbs_write_single_register)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=en#line-408) · [LMX adapter: net.lm2:27515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-27515)

<a id="purpose-connection"></a>
## Connection, addressing and options

The context connects transport callbacks, the node address and timeout settings.

| Arguments | Purpose and use |
| --- | --- |
| `nmbs`, `platform_conf`, `callbacks`, `arg` | Nmbs holds client/server state. Platform_conf supplies transport callbacks; callbacks supplies server handlers. Create initializes the corresponding object; arg associates user data with the selected callback set. |
| `address_rtu`, `address`, `timeout_ms` | Address_rtu sets the server’s RTU unit; set_destination_rtu_address address selects the remote RTU unit. Timeout_ms limits waiting for the next byte in milliseconds. |
| `data`, `length`, `error` | Crc_calc reads length bytes from data; error selects the strerror message. |

- [`net\modbus\nmbs_callbacks_create`](../../docs/core_catalog/bindings/net.lm2#L27855)

  Create a new nmbs_callbacks struct.

  **Call shape [`nmbs_callbacks_create`](../../docs/core_catalog/bindings/net.lm2#L27855):**

  ```lm2
  net\modbus\nanomodbus\nmbs_callbacks_create(input_callbacks)
  ```

  **C implementation:** [nanomodbus.c:1895](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.c&lang=en#line-1895)

  Source: [nanomodbus.h:305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=en#line-305) · [LMX adapter: net.lm2:27850](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-27850) · [nanomodbus.h:308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=en#line-308) · [LMX adapter: net.lm2:27850](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-27850)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_nanomodbus.md#method-capi_63c99a8e5a69fb81).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modbus](https://en.wikipedia.org/wiki/Modbus) · [C source: nanomodbus.h:308 (nanomodbus: nmbs_callbacks_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=en#line-308) · [LMX adapter: net.lm2:27850](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-27850)

- [`net\modbus\nmbs_client_create`](../../docs/core_catalog/bindings/net.lm2#L27477)

  Create a new Modbus client.

  **Result:** NMBS_ERROR_NONE if successful, NMBS_ERROR_INVALID_ARGUMENT otherwise.

  **Call shape [`nmbs_client_create`](../../docs/core_catalog/bindings/net.lm2#L27477):**

  ```lm2
  net\modbus\nanomodbus\nmbs_client_create(input_nmbs input_platform_conf)
  ```

  **C implementation:** [nanomodbus.c:1961](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.c&lang=en#line-1961)

  Source: [nanomodbus.h:338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=en#line-338) · [LMX adapter: net.lm2:27467](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-27467) · [nanomodbus.h:344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=en#line-344) · [LMX adapter: net.lm2:27467](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-27467)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_nanomodbus.md#method-capi_fa0c996e9eac46f4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modbus](https://en.wikipedia.org/wiki/Modbus) · [C source: nanomodbus.h:344 (nanomodbus: nmbs_client_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=en#line-344) · [LMX adapter: net.lm2:27467](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-27467)

- [`net\modbus\nmbs_crc_calc`](../../docs/core_catalog/bindings/net.lm2#L27383)

  Calculate the Modbus CRC of some data.

  **Call shape [`nmbs_crc_calc`](../../docs/core_catalog/bindings/net.lm2#L27383):**

  ```lm2
  net\modbus\nanomodbus\nmbs_crc_calc(input_data input_length input_arg)
  ```

  **C implementation:** [nanomodbus.c:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.c&lang=en#line-281)

  Source: [nanomodbus.h:541](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=en#line-541) · [LMX adapter: net.lm2:27373](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-27373) · [nanomodbus.h:546](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=en#line-546) · [LMX adapter: net.lm2:27373](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-27373)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_nanomodbus.md#method-capi_bce7824b23c58671).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modbus](https://en.wikipedia.org/wiki/Modbus) · [C source: nanomodbus.h:546 (nanomodbus: nmbs_crc_calc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=en#line-546) · [LMX adapter: net.lm2:27373](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-27373)

  <a id="scenario-more_systems_modbus_crc"></a>
  **Check a Modbus request checksum**

  Use the RTU request 01 03 00 00 00 0A to read ten registers from device 1. Its CRC detects changes to the transmitted bytes.

  ```lm3
  include: "../bindings/net.lm2"
  include: "../bindings/standard.lm2"

  MoreSystemsModbusCrc:
      return: int
      run:
          []uchar: request := [1 3 0 0 0 10]
          ushort: crc := net\modbus\nanomodbus\nmbs_crc_calc(@request[0] 6 0)
          Standard\assert(crc = 0xc5cd)
          request[5] := 11
          Standard\assert(net\modbus\nanomodbus\nmbs_crc_calc(@request[0] 6 0) != crc)
          Standard\puts("Modbus request CRC = C5 CD")
          return: 0
  ```

  nanomodbus returns 0xC5CD for this request, with the high result byte sent first. Changing the register count changes the checksum.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_modbus_crc.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_modbus_crc.lm3&lang=en&ref=main#line-1)

- [`net\modbus\nmbs_platform_conf_create`](../../docs/core_catalog/bindings/net.lm2#L27865)

  Create a new nmbs_platform_conf struct.

  **Call shape [`nmbs_platform_conf_create`](../../docs/core_catalog/bindings/net.lm2#L27865):**

  ```lm2
  net\modbus\nanomodbus\nmbs_platform_conf_create(input_platform_conf)
  ```

  **C implementation:** [nanomodbus.c:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.c&lang=en#line-262)

  Source: [nanomodbus.h:293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=en#line-293) · [LMX adapter: net.lm2:27860](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-27860) · [nanomodbus.h:296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=en#line-296) · [LMX adapter: net.lm2:27860](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-27860)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_nanomodbus.md#method-capi_148e00fd8ed9464d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modbus](https://en.wikipedia.org/wiki/Modbus) · [C source: nanomodbus.h:296 (nanomodbus: nmbs_platform_conf_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=en#line-296) · [LMX adapter: net.lm2:27860](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-27860)

- [`net\modbus\nmbs_server_create`](../../docs/core_catalog/bindings/net.lm2#L27748)

  Create a new Modbus server.

  **Result:** NMBS_ERROR_NONE if successful, NMBS_ERROR_INVALID_ARGUMENT otherwise.

  **Call shape [`nmbs_server_create`](../../docs/core_catalog/bindings/net.lm2#L27748):**

  ```lm2
  net\modbus\nanomodbus\nmbs_server_create(input_nmbs input_address_rtu input_platform_conf input_callbacks)
  ```

  **C implementation:** [nanomodbus.c:1901](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.c&lang=en#line-1901)

  Source: [nanomodbus.h:310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=en#line-310) · [LMX adapter: net.lm2:27733](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-27733) · [nanomodbus.h:318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=en#line-318) · [LMX adapter: net.lm2:27733](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-27733)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_nanomodbus.md#method-capi_c00a582f5b2df6c3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modbus](https://en.wikipedia.org/wiki/Modbus) · [C source: nanomodbus.h:318 (nanomodbus: nmbs_server_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=en#line-318) · [LMX adapter: net.lm2:27733](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-27733)

- [`net\modbus\nmbs_server_poll`](../../docs/core_catalog/bindings/net.lm2#L27879)

  Handle incoming requests to the server. This function should be called in a loop in order to serve any incoming request. Its maximum duration, in case of no received request, is the value set with nmbs_set_read_timeout() (unless set to < 0).

  **Result:** NMBS_ERROR_NONE if successful, other errors otherwise.

  **Call shape [`nmbs_server_poll`](../../docs/core_catalog/bindings/net.lm2#L27879):**

  ```lm2
  net\modbus\nanomodbus\nmbs_server_poll(input_nmbs)
  ```

  **C implementation:** [nanomodbus.c:1920](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.c&lang=en#line-1920)

  Source: [nanomodbus.h:321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=en#line-321) · [LMX adapter: net.lm2:27870](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-27870) · [nanomodbus.h:328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=en#line-328) · [LMX adapter: net.lm2:27870](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-27870)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_nanomodbus.md#method-capi_346021da5466ae43).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Wikipedia: Modbus](https://en.wikipedia.org/wiki/Modbus) · [C source: nanomodbus.h:328 (nanomodbus: nmbs_server_poll)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=en#line-328) · [LMX adapter: net.lm2:27870](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-27870)

- [`net\modbus\nmbs_set_byte_timeout`](../../docs/core_catalog/bindings/net.lm2#L27395)

  Set the timeout between the reception/transmission of two consecutive bytes.

  **Call shape [`nmbs_set_byte_timeout`](../../docs/core_catalog/bindings/net.lm2#L27395):**

  ```lm2
  net\modbus\nanomodbus\nmbs_set_byte_timeout(input_nmbs input_timeout_ms)
  ```

  **C implementation:** [nanomodbus.c:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.c&lang=en#line-257)

  Source: [nanomodbus.h:287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=en#line-287) · [LMX adapter: net.lm2:27388](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-27388) · [nanomodbus.h:291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=en#line-291) · [LMX adapter: net.lm2:27388](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-27388)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_nanomodbus.md#method-capi_e5d2ecb1ab826809).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modbus](https://en.wikipedia.org/wiki/Modbus) · [C source: nanomodbus.h:291 (nanomodbus: nmbs_set_byte_timeout)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=en#line-291) · [LMX adapter: net.lm2:27388](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-27388)

- [`net\modbus\nmbs_set_callbacks_arg`](../../docs/core_catalog/bindings/net.lm2#L27416)

  Set the pointer to user data argument passed to server request callbacks.

  **Call shape [`nmbs_set_callbacks_arg`](../../docs/core_catalog/bindings/net.lm2#L27416):**

  ```lm2
  net\modbus\nanomodbus\nmbs_set_callbacks_arg(input_nmbs input_arg)
  ```

  **C implementation:** [nanomodbus.c:1954](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.c&lang=en#line-1954)

  Source: [nanomodbus.h:330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=en#line-330) · [LMX adapter: net.lm2:27409](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-27409) · [nanomodbus.h:334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=en#line-334) · [LMX adapter: net.lm2:27409](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-27409)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_nanomodbus.md#method-capi_ef6d0e3a2b01d6ec).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modbus](https://en.wikipedia.org/wiki/Modbus) · [C source: nanomodbus.h:334 (nanomodbus: nmbs_set_callbacks_arg)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=en#line-334) · [LMX adapter: net.lm2:27409](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-27409)

- [`net\modbus\nmbs_set_destination_rtu_address`](../../docs/core_catalog/bindings/net.lm2#L27691)

  Set the recipient server address of the next request on RTU transport.

  **Call shape [`nmbs_set_destination_rtu_address`](../../docs/core_catalog/bindings/net.lm2#L27691):**

  ```lm2
  net\modbus\nanomodbus\nmbs_set_destination_rtu_address(input_nmbs input_address)
  ```

  **C implementation:** [nanomodbus.c:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.c&lang=en#line-271)

  Source: [nanomodbus.h:346](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=en#line-346) · [LMX adapter: net.lm2:27684](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-27684) · [nanomodbus.h:350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=en#line-350) · [LMX adapter: net.lm2:27684](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-27684)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_nanomodbus.md#method-capi_9843b2b70f975cfa).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modbus](https://en.wikipedia.org/wiki/Modbus) · [C source: nanomodbus.h:350 (nanomodbus: nmbs_set_destination_rtu_address)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=en#line-350) · [LMX adapter: net.lm2:27684](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-27684)

- [`net\modbus\nmbs_set_platform_arg`](../../docs/core_catalog/bindings/net.lm2#L27423)

  Set the pointer to user data argument passed to platform functions.

  **Call shape [`nmbs_set_platform_arg`](../../docs/core_catalog/bindings/net.lm2#L27423):**

  ```lm2
  net\modbus\nanomodbus\nmbs_set_platform_arg(input_nmbs input_arg)
  ```

  **C implementation:** [nanomodbus.c:276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.c&lang=en#line-276)

  Source: [nanomodbus.h:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=en#line-298) · [LMX adapter: net.lm2:27409](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-27409) · [nanomodbus.h:302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=en#line-302) · [LMX adapter: net.lm2:27409](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-27409)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_nanomodbus.md#method-capi_c0fef3744b773109).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modbus](https://en.wikipedia.org/wiki/Modbus) · [C source: nanomodbus.h:302 (nanomodbus: nmbs_set_platform_arg)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=en#line-302) · [LMX adapter: net.lm2:27409](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-27409)

- [`net\modbus\nmbs_strerror`](../../docs/core_catalog/bindings/net.lm2#L27821)

  Convert a nmbs_error to string

  **Result:** string representation of the error

  **Call shape [`nmbs_strerror`](../../docs/core_catalog/bindings/net.lm2#L27821):**

  ```lm2
  net\modbus\nanomodbus\nmbs_strerror(input_error)
  ```

  <a id="worked-capi_3ba89788dff69a56"></a>
  **LMX example · `nmbs_strerror`**

  Save the address returned by `nmbs_strerror` and check it before accessing the data.

  ```lm2
  const: @char: address := net\modbus\nanomodbus\nmbs_strerror(givenError)
  int: hasAddress := address != 0
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  **C implementation:** [nanomodbus.c:2418](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.c&lang=en#line-2418)

  Source: [nanomodbus.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=en#line-549) · [LMX adapter: net.lm2:27814](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-27814) · [nanomodbus.h:554](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=en#line-554) · [LMX adapter: net.lm2:27814](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-27814)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_nanomodbus.md#method-capi_3ba89788dff69a56).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modbus](https://en.wikipedia.org/wiki/Modbus) · [C source: nanomodbus.h:554 (nanomodbus: nmbs_strerror)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=en#line-554) · [LMX adapter: net.lm2:27814](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-27814)

<a id="example-capi_bce7824b23c58671"></a>
### LMX example · `nmbs_crc_calc`

Compute the Modbus checksum of the nine ASCII bytes `123456789`. Supply a null C pointer for the unused context.

```lm2
ModbusChecksum:
    const: @uint8_t: digits
    @: context
    return: uint16_t
    run:
        uint32_t: length := 9
        return: net\modbus\nanomodbus\nmbs_crc_calc(digits length context)
```

The result is 14155 in this library’s byte order. Use the same byte order when comparing implementations.

[`nmbs_crc_calc`](../../docs/core_catalog/bindings/help/control_extra_nanomodbus.md#method-capi_bce7824b23c58671) · [Reference inputs](../../docs/core_catalog/bindings/control_extra_nanomodbus.help.lm2#L65) · [Call check](../../docs/core_catalog/bindings/control_extra_nanomodbus.help.lm2#L81)

**Practical examples**

- [Check a Modbus request checksum](../../docs/core_catalog/bindings/help/control_extra_nanomodbus.md#scenario-more_systems_modbus_crc)
