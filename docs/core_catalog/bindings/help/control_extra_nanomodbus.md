# control_extra:nanomodbus — method reference

Pinned source version: `snapshot 91d6782930ee`. License: MIT.

<a id="example"></a>
## LMX example · `nmbs_crc_calc`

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

[`nmbs_crc_calc`](#method-capi_bce7824b23c58671)

## Practical examples

- [Check a Modbus request checksum](#scenario-more_systems_modbus_crc)

## Function examples

[`nmbs_receive_raw_pdu_response`](#worked-capi_c6ee27c00e06ebbe) · [`nmbs_strerror`](#worked-capi_3ba89788dff69a56) · [`nmbs_write_single_coil`](#worked-capi_429f92611ca5076b)

## Reading the reference

In a call shape, a name starting with `input_` stands for a value in the argument table. Prepare objects and buffers before calling and keep them alive while the library uses them.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

<a id="method-capi_63c99a8e5a69fb81"></a>
## `nmbs_callbacks_create`

Create a new nmbs_callbacks struct.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `callbacks` | `@nmbs_callbacks` | pointer to the nmbs_callbacks instance |

```c
void nmbs_callbacks_create ( nmbs_callbacks * callbacks )
```

**Native result:** `void`.

**Call shape [`nmbs_callbacks_create`](../net.lm2#L27855):**

```lm2
net\modbus\nanomodbus\nmbs_callbacks_create(input_callbacks)
```

**C implementation:** [nanomodbus.c:1895](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.c&lang=en#line-1895)

Source: [nanomodbus.h:305](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=en#line-305) · [LMX adapter: net.lm2:27850](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-27850) · [nanomodbus.h:308](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=en#line-308) · [LMX adapter: net.lm2:27850](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-27850)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modbus](https://en.wikipedia.org/wiki/Modbus) · [C source: nanomodbus.h:308 (nanomodbus: nmbs_callbacks_create)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=en#line-308) · [LMX adapter: net.lm2:27850](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-27850)


<a id="method-capi_fa0c996e9eac46f4"></a>
## `nmbs_client_create`

Create a new Modbus client.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `nmbs` | `@nmbs_t` | pointer to the nmbs_t instance where the client will be created. |
| `platform_conf` | `const: @nmbs_platform_conf` | nmbs_platform_conf struct with platform configuration. It may be discarded after calling this method. |

**LMX result type:** `nmbs_error`.

```c
nmbs_error nmbs_client_create ( nmbs_t * nmbs , const nmbs_platform_conf * platform_conf )
```

**Result:** NMBS_ERROR_NONE if successful, NMBS_ERROR_INVALID_ARGUMENT otherwise.

**Call shape [`nmbs_client_create`](../net.lm2#L27477):**

```lm2
net\modbus\nanomodbus\nmbs_client_create(input_nmbs input_platform_conf)
```

**C implementation:** [nanomodbus.c:1961](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.c&lang=en#line-1961)

Source: [nanomodbus.h:338](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=en#line-338) · [LMX adapter: net.lm2:27467](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-27467) · [nanomodbus.h:344](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=en#line-344) · [LMX adapter: net.lm2:27467](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-27467)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modbus](https://en.wikipedia.org/wiki/Modbus) · [C source: nanomodbus.h:344 (nanomodbus: nmbs_client_create)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=en#line-344) · [LMX adapter: net.lm2:27467](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-27467)


<a id="method-capi_bce7824b23c58671"></a>
## `nmbs_crc_calc`

Calculate the Modbus CRC of some data.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `const: @uint8_t` | Data |
| `length` | `uint32_t` | Length of the data |
| `arg` | `@` | Optional argument (passed when used as a platform function) |

**LMX result type:** `uint16_t`.

```c
uint16_t nmbs_crc_calc ( const uint8_t * data , uint32_t length , void * arg )
```

**Native result:** `uint16_t`.

**Call shape [`nmbs_crc_calc`](../net.lm2#L27383):**

```lm2
net\modbus\nanomodbus\nmbs_crc_calc(input_data input_length input_arg)
```

**C implementation:** [nanomodbus.c:281](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.c&lang=en#line-281)

Source: [nanomodbus.h:541](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=en#line-541) · [LMX adapter: net.lm2:27373](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-27373) · [nanomodbus.h:546](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=en#line-546) · [LMX adapter: net.lm2:27373](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-27373)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modbus](https://en.wikipedia.org/wiki/Modbus) · [C source: nanomodbus.h:546 (nanomodbus: nmbs_crc_calc)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=en#line-546) · [LMX adapter: net.lm2:27373](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-27373)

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

[C99 prototype](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_modbus_crc.c&lang=en&ref=main#line-1) · [LMX source](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_modbus_crc.lm3&lang=en&ref=main#line-1)


<a id="method-capi_148e00fd8ed9464d"></a>
## `nmbs_platform_conf_create`

Create a new nmbs_platform_conf struct.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `platform_conf` | `@nmbs_platform_conf` | pointer to the nmbs_platform_conf instance |

```c
void nmbs_platform_conf_create ( nmbs_platform_conf * platform_conf )
```

**Native result:** `void`.

**Call shape [`nmbs_platform_conf_create`](../net.lm2#L27865):**

```lm2
net\modbus\nanomodbus\nmbs_platform_conf_create(input_platform_conf)
```

**C implementation:** [nanomodbus.c:262](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.c&lang=en#line-262)

Source: [nanomodbus.h:293](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=en#line-293) · [LMX adapter: net.lm2:27860](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-27860) · [nanomodbus.h:296](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=en#line-296) · [LMX adapter: net.lm2:27860](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-27860)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modbus](https://en.wikipedia.org/wiki/Modbus) · [C source: nanomodbus.h:296 (nanomodbus: nmbs_platform_conf_create)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=en#line-296) · [LMX adapter: net.lm2:27860](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-27860)


<a id="method-capi_6333411f696f30d9"></a>
## `nmbs_read_coils`

Send a FC 01 (0x01) Read Coils request

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `nmbs` | `@nmbs_t` | pointer to the nmbs_t instance |
| `address` | `uint16_t` | starting address |
| `quantity` | `uint16_t` | quantity of coils |
| `coils_out` | `nmbs_bitfield` | nmbs_bitfield where the coils will be stored |

**LMX result type:** `nmbs_error`.

```c
nmbs_error nmbs_read_coils ( nmbs_t * nmbs , uint16_t address , uint16_t quantity , nmbs_bitfield coils_out )
```

**Result:** NMBS_ERROR_NONE if successful, other errors otherwise.

**Call shape [`nmbs_read_coils`](../net.lm2#L27595):**

```lm2
net\modbus\nanomodbus\nmbs_read_coils(input_nmbs input_address input_quantity input_coils_out)
```

**C implementation:** [nanomodbus.c:1989](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.c&lang=en#line-1989)

Source: [nanomodbus.h:352](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=en#line-352) · [LMX adapter: net.lm2:27583](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-27583) · [nanomodbus.h:360](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=en#line-360) · [LMX adapter: net.lm2:27583](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-27583)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modbus](https://en.wikipedia.org/wiki/Modbus) · [C source: nanomodbus.h:360 (nanomodbus: nmbs_read_coils)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=en#line-360) · [LMX adapter: net.lm2:27583](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-27583)


<a id="method-capi_16c74b04ce969c29"></a>
## `nmbs_read_device_identification`

Send a FC 43 / 14 (0x2B / 0x0E) Read Device Identification to retrieve a single Object Id value (Read Device ID code 4)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `nmbs` | `@nmbs_t` | pointer to the nmbs_t instance |
| `object_id` | `uint8_t` | requested Object Id |
| `buffer` | `@char` | char array where the resulting value will be stored |
| `buffer_length` | `uint8_t` | length of the char array |

**LMX result type:** `nmbs_error`.

```c
nmbs_error nmbs_read_device_identification ( nmbs_t * nmbs , uint8_t object_id , char * buffer , uint8_t buffer_length )
```

**Result:** NMBS_ERROR_NONE if successful, other errors otherwise.

**Call shape [`nmbs_read_device_identification`](../net.lm2#L27728):**

```lm2
net\modbus\nanomodbus\nmbs_read_device_identification(input_nmbs input_object_id input_buffer input_buffer_length)
```

**C implementation:** [nanomodbus.c:2357](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.c&lang=en#line-2357)

Source: [nanomodbus.h:510](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=en#line-510) · [LMX adapter: net.lm2:27714](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-27714) · [nanomodbus.h:518](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=en#line-518) · [LMX adapter: net.lm2:27714](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-27714)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modbus](https://en.wikipedia.org/wiki/Modbus) · [C source: nanomodbus.h:518 (nanomodbus: nmbs_read_device_identification)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=en#line-518) · [LMX adapter: net.lm2:27714](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-27714)


<a id="method-capi_ffb2855e26f471c4"></a>
## `nmbs_read_device_identification_basic`

Send a FC 43 / 14 (0x2B / 0x0E) Read Device Identification to read all Basic Object Id values (Read Device ID code 1)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `nmbs` | `@nmbs_t` | pointer to the nmbs_t instance |
| `vendor_name` | `@char` | char array where the read VendorName value will be stored |
| `product_code` | `@char` | char array where the read ProductCode value will be stored |
| `major_minor_revision` | `@char` | char array where the read MajorMinorRevision value will be stored |
| `buffers_length` | `uint8_t` | length of every char array |

**LMX result type:** `nmbs_error`.

```c
nmbs_error nmbs_read_device_identification_basic ( nmbs_t * nmbs , char * vendor_name , char * product_code , char * major_minor_revision , uint8_t buffers_length )
```

**Result:** NMBS_ERROR_NONE if successful, other errors otherwise.

**Call shape [`nmbs_read_device_identification_basic`](../net.lm2#L27462):**

```lm2
net\modbus\nanomodbus\nmbs_read_device_identification_basic(input_nmbs input_vendor_name input_product_code input_major_minor_revision input_buffers_length)
```

**C implementation:** [nanomodbus.c:2249](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.c&lang=en#line-2249)

Source: [nanomodbus.h:469](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=en#line-469) · [LMX adapter: net.lm2:27448](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-27448) · [nanomodbus.h:478](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=en#line-478) · [LMX adapter: net.lm2:27448](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-27448)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modbus](https://en.wikipedia.org/wiki/Modbus) · [C source: nanomodbus.h:478 (nanomodbus: nmbs_read_device_identification_basic)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=en#line-478) · [LMX adapter: net.lm2:27448](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-27448)


<a id="method-capi_78416b4a0135c0fb"></a>
## `nmbs_read_device_identification_extended`

Send a FC 43 / 14 (0x2B / 0x0E) Read Device Identification to read all Extended Object Id values (Read Device ID code 3)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `nmbs` | `@nmbs_t` | pointer to the nmbs_t instance |
| `object_id_start` | `uint8_t` | Object Id to start reading from |
| `ids` | `@uint8_t` | array where the read Object Ids will be stored |
| `buffers` | `@@char` | array of char arrays where the read values will be stored |
| `ids_length` | `uint8_t` | length of the ids array and buffers array |
| `buffer_length` | `uint8_t` | length of each char array |
| `objects_count_out` | `@uint8_t` | retrieved Object Ids count |

**LMX result type:** `nmbs_error`.

```c
nmbs_error nmbs_read_device_identification_extended ( nmbs_t * nmbs , uint8_t object_id_start , uint8_t * ids , char * * buffers , uint8_t ids_length , uint8_t buffer_length , uint8_t * objects_count_out )
```

**Result:** NMBS_ERROR_NONE if successful, NMBS_INVALID_ARGUMENT if buffers_count is less than retrieved Object Ids count,
other errors otherwise.

**Call shape [`nmbs_read_device_identification_extended`](../net.lm2#L27773):**

```lm2
net\modbus\nanomodbus\nmbs_read_device_identification_extended(input_nmbs input_object_id_start input_ids input_buffers input_ids_length input_buffer_length input_objects_count_out)
```

**C implementation:** [nanomodbus.c:2321](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.c&lang=en#line-2321)

Source: [nanomodbus.h:494](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=en#line-494) · [LMX adapter: net.lm2:27753](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-27753) · [nanomodbus.h:506](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=en#line-506) · [LMX adapter: net.lm2:27753](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-27753)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modbus](https://en.wikipedia.org/wiki/Modbus) · [C source: nanomodbus.h:506 (nanomodbus: nmbs_read_device_identification_extended)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=en#line-506) · [LMX adapter: net.lm2:27753](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-27753)


<a id="method-capi_eaa752d188749f18"></a>
## `nmbs_read_device_identification_regular`

Send a FC 43 / 14 (0x2B / 0x0E) Read Device Identification to read all Regular Object Id values (Read Device ID code 2)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `nmbs` | `@nmbs_t` | pointer to the nmbs_t instance |
| `vendor_url` | `@char` | char array where the read VendorUrl value will be stored |
| `product_name` | `@char` | char array where the read ProductName value will be stored |
| `model_name` | `@char` | char array where the read ModelName value will be stored |
| `user_application_name` | `@char` | char array where the read UserApplicationName value will be stored |
| `buffers_length` | `uint8_t` | length of every char array |

**LMX result type:** `nmbs_error`.

```c
nmbs_error nmbs_read_device_identification_regular ( nmbs_t * nmbs , char * vendor_url , char * product_name , char * model_name , char * user_application_name , uint8_t buffers_length )
```

**Result:** NMBS_ERROR_NONE if successful, other errors otherwise.

**Call shape [`nmbs_read_device_identification_regular`](../net.lm2#L27443):**

```lm2
net\modbus\nanomodbus\nmbs_read_device_identification_regular(input_nmbs input_vendor_url input_product_name input_model_name input_user_application_name input_buffers_length)
```

**C implementation:** [nanomodbus.c:2285](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.c&lang=en#line-2285)

Source: [nanomodbus.h:481](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=en#line-481) · [LMX adapter: net.lm2:27428](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-27428) · [nanomodbus.h:491](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=en#line-491) · [LMX adapter: net.lm2:27428](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-27428)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modbus](https://en.wikipedia.org/wiki/Modbus) · [C source: nanomodbus.h:491 (nanomodbus: nmbs_read_device_identification_regular)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=en#line-491) · [LMX adapter: net.lm2:27428](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-27428)


<a id="method-capi_896bc9e7db416b69"></a>
## `nmbs_read_discrete_inputs`

Send a FC 02 (0x02) Read Discrete Inputs request

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `nmbs` | `@nmbs_t` | pointer to the nmbs_t instance |
| `address` | `uint16_t` | starting address |
| `quantity` | `uint16_t` | quantity of inputs |
| `inputs_out` | `nmbs_bitfield` | nmbs_bitfield where the discrete inputs will be stored |

**LMX result type:** `nmbs_error`.

```c
nmbs_error nmbs_read_discrete_inputs ( nmbs_t * nmbs , uint16_t address , uint16_t quantity , nmbs_bitfield inputs_out )
```

**Result:** NMBS_ERROR_NONE if successful, other errors otherwise.

**Call shape [`nmbs_read_discrete_inputs`](../net.lm2#L27611):**

```lm2
net\modbus\nanomodbus\nmbs_read_discrete_inputs(input_nmbs input_address input_quantity input_inputs_out)
```

**C implementation:** [nanomodbus.c:1994](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.c&lang=en#line-1994)

Source: [nanomodbus.h:362](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=en#line-362) · [LMX adapter: net.lm2:27599](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-27599) · [nanomodbus.h:370](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=en#line-370) · [LMX adapter: net.lm2:27599](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-27599)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modbus](https://en.wikipedia.org/wiki/Modbus) · [C source: nanomodbus.h:370 (nanomodbus: nmbs_read_discrete_inputs)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=en#line-370) · [LMX adapter: net.lm2:27599](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-27599)


<a id="method-capi_9e0077755d086aae"></a>
## `nmbs_read_file_record`

Send a FC 20 (0x14) Read File Record

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `nmbs` | `@nmbs_t` | pointer to the nmbs_t instance |
| `file_number` | `uint16_t` | file number (1 to 65535) |
| `record_number` | `uint16_t` | record number from file (0000 to 9999) |
| `registers` | `@uint16_t` | array of registers to read |
| `count` | `uint16_t` | count of registers |

**LMX result type:** `nmbs_error`.

```c
nmbs_error nmbs_read_file_record ( nmbs_t * nmbs , uint16_t file_number , uint16_t record_number , uint16_t * registers , uint16_t count )
```

**Result:** NMBS_ERROR_NONE if successful, other errors otherwise.

**Call shape [`nmbs_read_file_record`](../net.lm2#L27657):**

```lm2
net\modbus\nanomodbus\nmbs_read_file_record(input_nmbs input_file_number input_record_number input_registers input_count)
```

**C implementation:** [nanomodbus.c:2141](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.c&lang=en#line-2141)

Source: [nanomodbus.h:430](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=en#line-430) · [LMX adapter: net.lm2:27643](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-27643) · [nanomodbus.h:439](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=en#line-439) · [LMX adapter: net.lm2:27643](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-27643)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modbus](https://en.wikipedia.org/wiki/Modbus) · [C source: nanomodbus.h:439 (nanomodbus: nmbs_read_file_record)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=en#line-439) · [LMX adapter: net.lm2:27643](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-27643)


<a id="method-capi_3c2112b0822b51ca"></a>
## `nmbs_read_holding_registers`

Send a FC 03 (0x03) Read Holding Registers request

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `nmbs` | `@nmbs_t` | pointer to the nmbs_t instance |
| `address` | `uint16_t` | starting address |
| `quantity` | `uint16_t` | quantity of registers |
| `registers_out` | `@uint16_t` | array where the registers will be stored |

**LMX result type:** `nmbs_error`.

```c
nmbs_error nmbs_read_holding_registers ( nmbs_t * nmbs , uint16_t address , uint16_t quantity , uint16_t * registers_out )
```

**Result:** NMBS_ERROR_NONE if successful, other errors otherwise.

**Call shape [`nmbs_read_holding_registers`](../net.lm2#L27628):**

```lm2
net\modbus\nanomodbus\nmbs_read_holding_registers(input_nmbs input_address input_quantity input_registers_out)
```

**C implementation:** [nanomodbus.c:2021](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.c&lang=en#line-2021)

Source: [nanomodbus.h:372](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=en#line-372) · [LMX adapter: net.lm2:27616](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-27616) · [nanomodbus.h:380](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=en#line-380) · [LMX adapter: net.lm2:27616](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-27616)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modbus](https://en.wikipedia.org/wiki/Modbus) · [C source: nanomodbus.h:380 (nanomodbus: nmbs_read_holding_registers)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=en#line-380) · [LMX adapter: net.lm2:27616](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-27616)


<a id="method-capi_8743e02e095efe8b"></a>
## `nmbs_read_input_registers`

Send a FC 04 (0x04) Read Input Registers request

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `nmbs` | `@nmbs_t` | pointer to the nmbs_t instance |
| `address` | `uint16_t` | starting address |
| `quantity` | `uint16_t` | quantity of registers |
| `registers_out` | `@uint16_t` | array where the registers will be stored |

**LMX result type:** `nmbs_error`.

```c
nmbs_error nmbs_read_input_registers ( nmbs_t * nmbs , uint16_t address , uint16_t quantity , uint16_t * registers_out )
```

**Result:** NMBS_ERROR_NONE if successful, other errors otherwise.

**Call shape [`nmbs_read_input_registers`](../net.lm2#L27638):**

```lm2
net\modbus\nanomodbus\nmbs_read_input_registers(input_nmbs input_address input_quantity input_registers_out)
```

**C implementation:** [nanomodbus.c:2026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.c&lang=en#line-2026)

Source: [nanomodbus.h:382](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=en#line-382) · [LMX adapter: net.lm2:27616](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-27616) · [nanomodbus.h:390](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=en#line-390) · [LMX adapter: net.lm2:27616](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-27616)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modbus](https://en.wikipedia.org/wiki/Modbus) · [C source: nanomodbus.h:390 (nanomodbus: nmbs_read_input_registers)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=en#line-390) · [LMX adapter: net.lm2:27616](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-27616)


<a id="method-capi_14ee930cb1545d43"></a>
## `nmbs_read_write_registers`

Send a FC 23 (0x17) Read Write Multiple registers

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `nmbs` | `@nmbs_t` | pointer to the nmbs_t instance |
| `read_address` | `uint16_t` | starting read address |
| `read_quantity` | `uint16_t` | quantity of registers to read |
| `registers_out` | `@uint16_t` | array where the read registers will be stored |
| `write_address` | `uint16_t` | starting write address |
| `write_quantity` | `uint16_t` | quantity of registers to write |
| `registers` | `const: @uint16_t` | array of registers values to write |

**LMX result type:** `nmbs_error`.

```c
nmbs_error nmbs_read_write_registers ( nmbs_t * nmbs , uint16_t read_address , uint16_t read_quantity , uint16_t * registers_out , uint16_t write_address , uint16_t write_quantity , const uint16_t * registers )
```

**Result:** NMBS_ERROR_NONE if successful, other errors otherwise.

**Call shape [`nmbs_read_write_registers`](../net.lm2#L27679):**

```lm2
net\modbus\nanomodbus\nmbs_read_write_registers(input_nmbs input_read_address input_read_quantity input_registers_out input_write_address input_write_quantity input_registers)
```

**C implementation:** [nanomodbus.c:2206](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.c&lang=en#line-2206)

Source: [nanomodbus.h:454](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=en#line-454) · [LMX adapter: net.lm2:27662](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-27662) · [nanomodbus.h:465](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=en#line-465) · [LMX adapter: net.lm2:27662](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-27662)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modbus](https://en.wikipedia.org/wiki/Modbus) · [C source: nanomodbus.h:465 (nanomodbus: nmbs_read_write_registers)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=en#line-465) · [LMX adapter: net.lm2:27662](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-27662)


<a id="method-capi_c6ee27c00e06ebbe"></a>
## `nmbs_receive_raw_pdu_response`

Receive a raw response Modbus PDU.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `nmbs` | `@nmbs_t` | pointer to the nmbs_t instance |
| `data_out` | `@uint8_t` | response data. It's up to the caller to convert this data to host byte order. Can be NULL. |
| `data_out_len` | `uint8_t` | number of bytes to receive |

**LMX result type:** `nmbs_error`.

```c
nmbs_error nmbs_receive_raw_pdu_response ( nmbs_t * nmbs , uint8_t * data_out , uint8_t data_out_len )
```

**Result:** NMBS_ERROR_NONE if successful, other errors otherwise.

**Call shape [`nmbs_receive_raw_pdu_response`](../net.lm2#L27494):**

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

**C implementation:** [nanomodbus.c:2390](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.c&lang=en#line-2390)

Source: [nanomodbus.h:531](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=en#line-531) · [LMX adapter: net.lm2:27482](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-27482) · [nanomodbus.h:538](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=en#line-538) · [LMX adapter: net.lm2:27482](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-27482)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modbus](https://en.wikipedia.org/wiki/Modbus) · [C source: nanomodbus.h:538 (nanomodbus: nmbs_receive_raw_pdu_response)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=en#line-538) · [LMX adapter: net.lm2:27482](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-27482)


<a id="method-capi_0b3db436a56508fa"></a>
## `nmbs_send_raw_pdu`

Send a raw Modbus PDU. CRC on RTU will be calculated and sent by this function.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `nmbs` | `@nmbs_t` | pointer to the nmbs_t instance |
| `fc` | `uint8_t` | request function code |
| `data` | `const: @uint8_t` | request data. It's up to the caller to convert this data to network byte order |
| `data_len` | `uint16_t` | length of the data parameter |

**LMX result type:** `nmbs_error`.

```c
nmbs_error nmbs_send_raw_pdu ( nmbs_t * nmbs , uint8_t fc , const uint8_t * data , uint16_t data_len )
```

**Result:** NMBS_ERROR_NONE if successful, other errors otherwise.

**Call shape [`nmbs_send_raw_pdu`](../net.lm2#L27709):**

```lm2
net\modbus\nanomodbus\nmbs_send_raw_pdu(input_nmbs input_fc input_data input_data_len)
```

**C implementation:** [nanomodbus.c:2376](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.c&lang=en#line-2376)

Source: [nanomodbus.h:520](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=en#line-520) · [LMX adapter: net.lm2:27696](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-27696) · [nanomodbus.h:529](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=en#line-529) · [LMX adapter: net.lm2:27696](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-27696)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modbus](https://en.wikipedia.org/wiki/Modbus) · [C source: nanomodbus.h:529 (nanomodbus: nmbs_send_raw_pdu)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=en#line-529) · [LMX adapter: net.lm2:27696](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-27696)


<a id="method-capi_c00a582f5b2df6c3"></a>
## `nmbs_server_create`

Create a new Modbus server.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `nmbs` | `@nmbs_t` | pointer to the nmbs_t instance where the client will be created. |
| `address_rtu` | `uint8_t` | RTU address of this server. Can be 0 if transport is not RTU. |
| `platform_conf` | `const: @nmbs_platform_conf` | nmbs_platform_conf struct with platform configuration. It may be discarded after calling this method. |
| `callbacks` | `const: @nmbs_callbacks` | nmbs_callbacks struct with server request callbacks. It may be discarded after calling this method. |

**LMX result type:** `nmbs_error`.

```c
nmbs_error nmbs_server_create ( nmbs_t * nmbs , uint8_t address_rtu , const nmbs_platform_conf * platform_conf , const nmbs_callbacks * callbacks )
```

**Result:** NMBS_ERROR_NONE if successful, NMBS_ERROR_INVALID_ARGUMENT otherwise.

**Call shape [`nmbs_server_create`](../net.lm2#L27748):**

```lm2
net\modbus\nanomodbus\nmbs_server_create(input_nmbs input_address_rtu input_platform_conf input_callbacks)
```

**C implementation:** [nanomodbus.c:1901](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.c&lang=en#line-1901)

Source: [nanomodbus.h:310](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=en#line-310) · [LMX adapter: net.lm2:27733](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-27733) · [nanomodbus.h:318](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=en#line-318) · [LMX adapter: net.lm2:27733](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-27733)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modbus](https://en.wikipedia.org/wiki/Modbus) · [C source: nanomodbus.h:318 (nanomodbus: nmbs_server_create)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=en#line-318) · [LMX adapter: net.lm2:27733](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-27733)


<a id="method-capi_346021da5466ae43"></a>
## `nmbs_server_poll`

Handle incoming requests to the server. This function should be called in a loop in order to serve any incoming request. Its maximum duration, in case of no received request, is the value set with nmbs_set_read_timeout() (unless set to < 0).

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `nmbs` | `@nmbs_t` | pointer to the nmbs_t instance |

**LMX result type:** `nmbs_error`.

```c
nmbs_error nmbs_server_poll ( nmbs_t * nmbs )
```

**Result:** NMBS_ERROR_NONE if successful, other errors otherwise.

**Call shape [`nmbs_server_poll`](../net.lm2#L27879):**

```lm2
net\modbus\nanomodbus\nmbs_server_poll(input_nmbs)
```

**C implementation:** [nanomodbus.c:1920](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.c&lang=en#line-1920)

Source: [nanomodbus.h:321](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=en#line-321) · [LMX adapter: net.lm2:27870](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-27870) · [nanomodbus.h:328](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=en#line-328) · [LMX adapter: net.lm2:27870](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-27870)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Wikipedia: Modbus](https://en.wikipedia.org/wiki/Modbus) · [C source: nanomodbus.h:328 (nanomodbus: nmbs_server_poll)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=en#line-328) · [LMX adapter: net.lm2:27870](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-27870)


<a id="method-capi_e5d2ecb1ab826809"></a>
## `nmbs_set_byte_timeout`

Set the timeout between the reception/transmission of two consecutive bytes.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `nmbs` | `@nmbs_t` | pointer to the nmbs_t instance |
| `timeout_ms` | `int32_t` | timeout in milliseconds. If < 0, the timeout is disabled. |

```c
void nmbs_set_byte_timeout ( nmbs_t * nmbs , int32_t timeout_ms )
```

**Native result:** `void`.

**Call shape [`nmbs_set_byte_timeout`](../net.lm2#L27395):**

```lm2
net\modbus\nanomodbus\nmbs_set_byte_timeout(input_nmbs input_timeout_ms)
```

**C implementation:** [nanomodbus.c:257](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.c&lang=en#line-257)

Source: [nanomodbus.h:287](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=en#line-287) · [LMX adapter: net.lm2:27388](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-27388) · [nanomodbus.h:291](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=en#line-291) · [LMX adapter: net.lm2:27388](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-27388)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modbus](https://en.wikipedia.org/wiki/Modbus) · [C source: nanomodbus.h:291 (nanomodbus: nmbs_set_byte_timeout)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=en#line-291) · [LMX adapter: net.lm2:27388](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-27388)


<a id="method-capi_ef6d0e3a2b01d6ec"></a>
## `nmbs_set_callbacks_arg`

Set the pointer to user data argument passed to server request callbacks.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `nmbs` | `@nmbs_t` | pointer to the nmbs_t instance |
| `arg` | `@` | user data argument |

```c
void nmbs_set_callbacks_arg ( nmbs_t * nmbs , void * arg )
```

**Native result:** `void`.

**Call shape [`nmbs_set_callbacks_arg`](../net.lm2#L27416):**

```lm2
net\modbus\nanomodbus\nmbs_set_callbacks_arg(input_nmbs input_arg)
```

**C implementation:** [nanomodbus.c:1954](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.c&lang=en#line-1954)

Source: [nanomodbus.h:330](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=en#line-330) · [LMX adapter: net.lm2:27409](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-27409) · [nanomodbus.h:334](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=en#line-334) · [LMX adapter: net.lm2:27409](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-27409)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modbus](https://en.wikipedia.org/wiki/Modbus) · [C source: nanomodbus.h:334 (nanomodbus: nmbs_set_callbacks_arg)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=en#line-334) · [LMX adapter: net.lm2:27409](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-27409)


<a id="method-capi_9843b2b70f975cfa"></a>
## `nmbs_set_destination_rtu_address`

Set the recipient server address of the next request on RTU transport.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `nmbs` | `@nmbs_t` | pointer to the nmbs_t instance |
| `address` | `uint8_t` | server address |

```c
void nmbs_set_destination_rtu_address ( nmbs_t * nmbs , uint8_t address )
```

**Native result:** `void`.

**Call shape [`nmbs_set_destination_rtu_address`](../net.lm2#L27691):**

```lm2
net\modbus\nanomodbus\nmbs_set_destination_rtu_address(input_nmbs input_address)
```

**C implementation:** [nanomodbus.c:271](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.c&lang=en#line-271)

Source: [nanomodbus.h:346](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=en#line-346) · [LMX adapter: net.lm2:27684](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-27684) · [nanomodbus.h:350](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=en#line-350) · [LMX adapter: net.lm2:27684](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-27684)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modbus](https://en.wikipedia.org/wiki/Modbus) · [C source: nanomodbus.h:350 (nanomodbus: nmbs_set_destination_rtu_address)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=en#line-350) · [LMX adapter: net.lm2:27684](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-27684)


<a id="method-capi_c0fef3744b773109"></a>
## `nmbs_set_platform_arg`

Set the pointer to user data argument passed to platform functions.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `nmbs` | `@nmbs_t` | pointer to the nmbs_t instance |
| `arg` | `@` | user data argument |

```c
void nmbs_set_platform_arg ( nmbs_t * nmbs , void * arg )
```

**Native result:** `void`.

**Call shape [`nmbs_set_platform_arg`](../net.lm2#L27423):**

```lm2
net\modbus\nanomodbus\nmbs_set_platform_arg(input_nmbs input_arg)
```

**C implementation:** [nanomodbus.c:276](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.c&lang=en#line-276)

Source: [nanomodbus.h:298](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=en#line-298) · [LMX adapter: net.lm2:27409](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-27409) · [nanomodbus.h:302](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=en#line-302) · [LMX adapter: net.lm2:27409](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-27409)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modbus](https://en.wikipedia.org/wiki/Modbus) · [C source: nanomodbus.h:302 (nanomodbus: nmbs_set_platform_arg)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=en#line-302) · [LMX adapter: net.lm2:27409](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-27409)


<a id="method-capi_649c240b0b841837"></a>
## `nmbs_set_read_timeout`

Set the request/response timeout. If the target instance is a server, sets the timeout of the nmbs_server_poll() function. If the target instance is a client, sets the response timeout after sending a request. In case of timeout, the called method will return NMBS_ERROR_TIMEOUT.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `nmbs` | `@nmbs_t` | pointer to the nmbs_t instance |
| `timeout_ms` | `int32_t` | timeout in milliseconds. If < 0, the timeout is disabled. |

```c
void nmbs_set_read_timeout ( nmbs_t * nmbs , int32_t timeout_ms )
```

**Native result:** `void`.

**Call shape [`nmbs_set_read_timeout`](../net.lm2#L27404):**

```lm2
net\modbus\nanomodbus\nmbs_set_read_timeout(input_nmbs input_timeout_ms)
```

**C implementation:** [nanomodbus.c:252](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.c&lang=en#line-252)

Source: [nanomodbus.h:278](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=en#line-278) · [LMX adapter: net.lm2:27388](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-27388) · [nanomodbus.h:285](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=en#line-285) · [LMX adapter: net.lm2:27388](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-27388)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modbus](https://en.wikipedia.org/wiki/Modbus) · [C source: nanomodbus.h:285 (nanomodbus: nmbs_set_read_timeout)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=en#line-285) · [LMX adapter: net.lm2:27388](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-27388)


<a id="method-capi_3ba89788dff69a56"></a>
## `nmbs_strerror`

Convert a nmbs_error to string

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `error` | `nmbs_error` | error to be converted |

**LMX result type:** `const: @char`.

```c
const char * nmbs_strerror ( nmbs_error error )
```

**Result:** string representation of the error

**Call shape [`nmbs_strerror`](../net.lm2#L27821):**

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

**C implementation:** [nanomodbus.c:2418](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.c&lang=en#line-2418)

Source: [nanomodbus.h:549](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=en#line-549) · [LMX adapter: net.lm2:27814](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-27814) · [nanomodbus.h:554](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=en#line-554) · [LMX adapter: net.lm2:27814](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-27814)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modbus](https://en.wikipedia.org/wiki/Modbus) · [C source: nanomodbus.h:554 (nanomodbus: nmbs_strerror)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=en#line-554) · [LMX adapter: net.lm2:27814](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-27814)


<a id="method-capi_79551df3b5374d3f"></a>
## `nmbs_write_file_record`

Send a FC 21 (0x15) Write File Record

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `nmbs` | `@nmbs_t` | pointer to the nmbs_t instance |
| `file_number` | `uint16_t` | file number (1 to 65535) |
| `record_number` | `uint16_t` | record number from file (0000 to 9999) |
| `registers` | `const: @uint16_t` | array of registers to write |
| `count` | `uint16_t` | count of registers |

**LMX result type:** `nmbs_error`.

```c
nmbs_error nmbs_write_file_record ( nmbs_t * nmbs , uint16_t file_number , uint16_t record_number , const uint16_t * registers , uint16_t count )
```

**Result:** NMBS_ERROR_NONE if successful, other errors otherwise.

**Call shape [`nmbs_write_file_record`](../net.lm2#L27578):**

```lm2
net\modbus\nanomodbus\nmbs_write_file_record(input_nmbs input_file_number input_record_number input_registers input_count)
```

**C implementation:** [nanomodbus.c:2171](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.c&lang=en#line-2171)

Source: [nanomodbus.h:442](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=en#line-442) · [LMX adapter: net.lm2:27564](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-27564) · [nanomodbus.h:451](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=en#line-451) · [LMX adapter: net.lm2:27564](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-27564)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modbus](https://en.wikipedia.org/wiki/Modbus) · [C source: nanomodbus.h:451 (nanomodbus: nmbs_write_file_record)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=en#line-451) · [LMX adapter: net.lm2:27564](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-27564)


<a id="method-capi_5869c1097fc90d25"></a>
## `nmbs_write_multiple_coils`

Send a FC 15 (0x0F) Write Multiple Coils

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `nmbs` | `@nmbs_t` | pointer to the nmbs_t instance |
| `address` | `uint16_t` | starting address |
| `quantity` | `uint16_t` | quantity of coils |
| `coils` | `const: nmbs_bitfield` | bitfield of coils values |

**LMX result type:** `nmbs_error`.

```c
nmbs_error nmbs_write_multiple_coils ( nmbs_t * nmbs , uint16_t address , uint16_t quantity , const nmbs_bitfield coils )
```

**Result:** NMBS_ERROR_NONE if successful, other errors otherwise.

**Call shape [`nmbs_write_multiple_coils`](../net.lm2#L27542):**

```lm2
net\modbus\nanomodbus\nmbs_write_multiple_coils(input_nmbs input_address input_quantity input_coils)
```

**C implementation:** [nanomodbus.c:2073](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.c&lang=en#line-2073)

Source: [nanomodbus.h:410](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=en#line-410) · [LMX adapter: net.lm2:27530](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-27530) · [nanomodbus.h:418](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=en#line-418) · [LMX adapter: net.lm2:27530](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-27530)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modbus](https://en.wikipedia.org/wiki/Modbus) · [C source: nanomodbus.h:418 (nanomodbus: nmbs_write_multiple_coils)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=en#line-418) · [LMX adapter: net.lm2:27530](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-27530)


<a id="method-capi_d598ed73619d0437"></a>
## `nmbs_write_multiple_registers`

Send a FC 16 (0x10) Write Multiple Registers

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `nmbs` | `@nmbs_t` | pointer to the nmbs_t instance |
| `address` | `uint16_t` | starting address |
| `quantity` | `uint16_t` | quantity of registers |
| `registers` | `const: @uint16_t` | array of registers values |

**LMX result type:** `nmbs_error`.

```c
nmbs_error nmbs_write_multiple_registers ( nmbs_t * nmbs , uint16_t address , uint16_t quantity , const uint16_t * registers )
```

**Result:** NMBS_ERROR_NONE if successful, other errors otherwise.

**Call shape [`nmbs_write_multiple_registers`](../net.lm2#L27559):**

```lm2
net\modbus\nanomodbus\nmbs_write_multiple_registers(input_nmbs input_address input_quantity input_registers)
```

**C implementation:** [nanomodbus.c:2107](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.c&lang=en#line-2107)

Source: [nanomodbus.h:420](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=en#line-420) · [LMX adapter: net.lm2:27547](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-27547) · [nanomodbus.h:428](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=en#line-428) · [LMX adapter: net.lm2:27547](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-27547)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modbus](https://en.wikipedia.org/wiki/Modbus) · [C source: nanomodbus.h:428 (nanomodbus: nmbs_write_multiple_registers)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=en#line-428) · [LMX adapter: net.lm2:27547](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-27547)


<a id="method-capi_429f92611ca5076b"></a>
## `nmbs_write_single_coil`

Send a FC 05 (0x05) Write Single Coil request

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `nmbs` | `@nmbs_t` | pointer to the nmbs_t instance |
| `address` | `uint16_t` | coil address |
| `value` | `native_bool` | coil value |

**LMX result type:** `nmbs_error`.

```c
nmbs_error nmbs_write_single_coil ( nmbs_t * nmbs , uint16_t address , bool value )
```

**Result:** NMBS_ERROR_NONE if successful, other errors otherwise.

**Call shape [`nmbs_write_single_coil`](../net.lm2#L27510):**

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

**C implementation:** [nanomodbus.c:2031](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.c&lang=en#line-2031)

Source: [nanomodbus.h:392](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=en#line-392) · [LMX adapter: net.lm2:27499](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-27499) · [nanomodbus.h:399](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=en#line-399) · [LMX adapter: net.lm2:27499](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-27499)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modbus](https://en.wikipedia.org/wiki/Modbus) · [C source: nanomodbus.h:399 (nanomodbus: nmbs_write_single_coil)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=en#line-399) · [LMX adapter: net.lm2:27499](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-27499)


<a id="method-capi_9660b78995c131cb"></a>
## `nmbs_write_single_register`

Send a FC 06 (0x06) Write Single Register request

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `nmbs` | `@nmbs_t` | pointer to the nmbs_t instance |
| `address` | `uint16_t` | register address |
| `value` | `uint16_t` | register value |

**LMX result type:** `nmbs_error`.

```c
nmbs_error nmbs_write_single_register ( nmbs_t * nmbs , uint16_t address , uint16_t value )
```

**Result:** NMBS_ERROR_NONE if successful, other errors otherwise.

**Call shape [`nmbs_write_single_register`](../net.lm2#L27525):**

```lm2
net\modbus\nanomodbus\nmbs_write_single_register(input_nmbs input_address input_value)
```

**C implementation:** [nanomodbus.c:2053](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.c&lang=en#line-2053)

Source: [nanomodbus.h:401](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=en#line-401) · [LMX adapter: net.lm2:27515](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-27515) · [nanomodbus.h:408](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=en#line-408) · [LMX adapter: net.lm2:27515](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-27515)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modbus](https://en.wikipedia.org/wiki/Modbus) · [C source: nanomodbus.h:408 (nanomodbus: nmbs_write_single_register)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=en#line-408) · [LMX adapter: net.lm2:27515](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-27515)
