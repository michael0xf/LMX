# control_extra:nanomodbus — method reference

Pinned source version: `snapshot 91d6782930ee`. License: MIT.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

<a id="method-capi_63c99a8e5a69fb81"></a>
## `nmbs_callbacks_create`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `callbacks` | `@nmbs_callbacks` | pointer to the nmbs_callbacks instance |

```c
void nmbs_callbacks_create ( nmbs_callbacks * callbacks )
```

Create a new nmbs_callbacks struct.

**Native result:** `void`.

**Call shape [`nmbs_callbacks_create`](../net.lm2#L27297):**

```lm2
net\modbus\nanomodbus\nmbs_callbacks_create(input_callbacks)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nanomodbus.c:1895](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.c&lang=en#line-1895)

Source: [nanomodbus.h:305](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L305) · [nanomodbus.h:308](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L308)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modbus](https://en.wikipedia.org/wiki/Modbus) · [Repository: nanomodbus: nmbs_callbacks_create](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L308)


<a id="method-capi_fa0c996e9eac46f4"></a>
## `nmbs_client_create`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `nmbs` | `@nmbs_t` | pointer to the nmbs_t instance where the client will be created. |
| `platform_conf` | `@const_nmbs_platform_conf` | nmbs_platform_conf struct with platform configuration. It may be discarded after calling this method. |

**LMX result type:** `nmbs_error`.

```c
nmbs_error nmbs_client_create ( nmbs_t * nmbs , const nmbs_platform_conf * platform_conf )
```

Create a new Modbus client.

**Result:** NMBS_ERROR_NONE if successful, NMBS_ERROR_INVALID_ARGUMENT otherwise.

**Call shape [`nmbs_client_create`](../net.lm2#L26918):**

```lm2
net\modbus\nanomodbus\nmbs_client_create(input_nmbs input_platform_conf)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nanomodbus.c:1961](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.c&lang=en#line-1961)

Source: [nanomodbus.h:338](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L338) · [nanomodbus.h:344](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L344)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modbus](https://en.wikipedia.org/wiki/Modbus) · [Repository: nanomodbus: nmbs_client_create](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L344)


<a id="method-capi_bce7824b23c58671"></a>
## `nmbs_crc_calc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `const_uint8_t_ptr` | Data |
| `length` | `uint32_t` | Length of the data |
| `arg` | `@` | Optional argument (passed when used as a platform function) |

**LMX result type:** `uint16_t`.

```c
uint16_t nmbs_crc_calc ( const uint8_t * data , uint32_t length , void * arg )
```

Calculate the Modbus CRC of some data.

**Native result:** `uint16_t`.

**Call shape [`nmbs_crc_calc`](../net.lm2#L26819):**

```lm2
net\modbus\nanomodbus\nmbs_crc_calc(input_data input_length input_arg)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nanomodbus.c:281](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.c&lang=en#line-281)

Source: [nanomodbus.h:541](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L541) · [nanomodbus.h:546](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L546)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modbus](https://en.wikipedia.org/wiki/Modbus) · [Repository: nanomodbus: nmbs_crc_calc](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L546)


<a id="method-capi_148e00fd8ed9464d"></a>
## `nmbs_platform_conf_create`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `platform_conf` | `@nmbs_platform_conf` | pointer to the nmbs_platform_conf instance |

```c
void nmbs_platform_conf_create ( nmbs_platform_conf * platform_conf )
```

Create a new nmbs_platform_conf struct.

**Native result:** `void`.

**Call shape [`nmbs_platform_conf_create`](../net.lm2#L27307):**

```lm2
net\modbus\nanomodbus\nmbs_platform_conf_create(input_platform_conf)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nanomodbus.c:262](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.c&lang=en#line-262)

Source: [nanomodbus.h:293](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L293) · [nanomodbus.h:296](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L296)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modbus](https://en.wikipedia.org/wiki/Modbus) · [Repository: nanomodbus: nmbs_platform_conf_create](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L296)


<a id="method-capi_6333411f696f30d9"></a>
## `nmbs_read_coils`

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

Send a FC 01 (0x01) Read Coils request

**Result:** NMBS_ERROR_NONE if successful, other errors otherwise.

**Call shape [`nmbs_read_coils`](../net.lm2#L27041):**

```lm2
net\modbus\nanomodbus\nmbs_read_coils(input_nmbs input_address input_quantity input_coils_out)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nanomodbus.c:1989](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.c&lang=en#line-1989)

Source: [nanomodbus.h:352](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L352) · [nanomodbus.h:360](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L360)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modbus](https://en.wikipedia.org/wiki/Modbus) · [Repository: nanomodbus: nmbs_read_coils](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L360)


<a id="method-capi_16c74b04ce969c29"></a>
## `nmbs_read_device_identification`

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

Send a FC 43 / 14 (0x2B / 0x0E) Read Device Identification to retrieve a single Object Id value (Read Device ID code 4)

**Result:** NMBS_ERROR_NONE if successful, other errors otherwise.

**Call shape [`nmbs_read_device_identification`](../net.lm2#L27179):**

```lm2
net\modbus\nanomodbus\nmbs_read_device_identification(input_nmbs input_object_id input_buffer input_buffer_length)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nanomodbus.c:2357](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.c&lang=en#line-2357)

Source: [nanomodbus.h:510](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L510) · [nanomodbus.h:518](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L518)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modbus](https://en.wikipedia.org/wiki/Modbus) · [Repository: nanomodbus: nmbs_read_device_identification](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L518)


<a id="method-capi_ffb2855e26f471c4"></a>
## `nmbs_read_device_identification_basic`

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

Send a FC 43 / 14 (0x2B / 0x0E) Read Device Identification to read all Basic Object Id values (Read Device ID code 1)

**Result:** NMBS_ERROR_NONE if successful, other errors otherwise.

**Call shape [`nmbs_read_device_identification_basic`](../net.lm2#L26903):**

```lm2
net\modbus\nanomodbus\nmbs_read_device_identification_basic(input_nmbs input_vendor_name input_product_code input_major_minor_revision input_buffers_length)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nanomodbus.c:2249](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.c&lang=en#line-2249)

Source: [nanomodbus.h:469](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L469) · [nanomodbus.h:478](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L478)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modbus](https://en.wikipedia.org/wiki/Modbus) · [Repository: nanomodbus: nmbs_read_device_identification_basic](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L478)


<a id="method-capi_78416b4a0135c0fb"></a>
## `nmbs_read_device_identification_extended`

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

Send a FC 43 / 14 (0x2B / 0x0E) Read Device Identification to read all Extended Object Id values (Read Device ID code 3)

**Result:** NMBS_ERROR_NONE if successful, NMBS_INVALID_ARGUMENT if buffers_count is less than retrieved Object Ids count,
other errors otherwise.

**Call shape [`nmbs_read_device_identification_extended`](../net.lm2#L27225):**

```lm2
net\modbus\nanomodbus\nmbs_read_device_identification_extended(input_nmbs input_object_id_start input_ids input_buffers input_ids_length input_buffer_length input_objects_count_out)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nanomodbus.c:2321](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.c&lang=en#line-2321)

Source: [nanomodbus.h:494](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L494) · [nanomodbus.h:506](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L506)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modbus](https://en.wikipedia.org/wiki/Modbus) · [Repository: nanomodbus: nmbs_read_device_identification_extended](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L506)


<a id="method-capi_eaa752d188749f18"></a>
## `nmbs_read_device_identification_regular`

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

Send a FC 43 / 14 (0x2B / 0x0E) Read Device Identification to read all Regular Object Id values (Read Device ID code 2)

**Result:** NMBS_ERROR_NONE if successful, other errors otherwise.

**Call shape [`nmbs_read_device_identification_regular`](../net.lm2#L26882):**

```lm2
net\modbus\nanomodbus\nmbs_read_device_identification_regular(input_nmbs input_vendor_url input_product_name input_model_name input_user_application_name input_buffers_length)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nanomodbus.c:2285](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.c&lang=en#line-2285)

Source: [nanomodbus.h:481](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L481) · [nanomodbus.h:491](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L491)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modbus](https://en.wikipedia.org/wiki/Modbus) · [Repository: nanomodbus: nmbs_read_device_identification_regular](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L491)


<a id="method-capi_896bc9e7db416b69"></a>
## `nmbs_read_discrete_inputs`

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

Send a FC 02 (0x02) Read Discrete Inputs request

**Result:** NMBS_ERROR_NONE if successful, other errors otherwise.

**Call shape [`nmbs_read_discrete_inputs`](../net.lm2#L27058):**

```lm2
net\modbus\nanomodbus\nmbs_read_discrete_inputs(input_nmbs input_address input_quantity input_inputs_out)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nanomodbus.c:1994](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.c&lang=en#line-1994)

Source: [nanomodbus.h:362](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L362) · [nanomodbus.h:370](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L370)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modbus](https://en.wikipedia.org/wiki/Modbus) · [Repository: nanomodbus: nmbs_read_discrete_inputs](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L370)


<a id="method-capi_9e0077755d086aae"></a>
## `nmbs_read_file_record`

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

Send a FC 20 (0x14) Read File Record

**Result:** NMBS_ERROR_NONE if successful, other errors otherwise.

**Call shape [`nmbs_read_file_record`](../net.lm2#L27106):**

```lm2
net\modbus\nanomodbus\nmbs_read_file_record(input_nmbs input_file_number input_record_number input_registers input_count)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nanomodbus.c:2141](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.c&lang=en#line-2141)

Source: [nanomodbus.h:430](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L430) · [nanomodbus.h:439](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L439)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modbus](https://en.wikipedia.org/wiki/Modbus) · [Repository: nanomodbus: nmbs_read_file_record](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L439)


<a id="method-capi_3c2112b0822b51ca"></a>
## `nmbs_read_holding_registers`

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

Send a FC 03 (0x03) Read Holding Registers request

**Result:** NMBS_ERROR_NONE if successful, other errors otherwise.

**Call shape [`nmbs_read_holding_registers`](../net.lm2#L27076):**

```lm2
net\modbus\nanomodbus\nmbs_read_holding_registers(input_nmbs input_address input_quantity input_registers_out)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nanomodbus.c:2021](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.c&lang=en#line-2021)

Source: [nanomodbus.h:372](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L372) · [nanomodbus.h:380](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L380)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modbus](https://en.wikipedia.org/wiki/Modbus) · [Repository: nanomodbus: nmbs_read_holding_registers](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L380)


<a id="method-capi_8743e02e095efe8b"></a>
## `nmbs_read_input_registers`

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

Send a FC 04 (0x04) Read Input Registers request

**Result:** NMBS_ERROR_NONE if successful, other errors otherwise.

**Call shape [`nmbs_read_input_registers`](../net.lm2#L27086):**

```lm2
net\modbus\nanomodbus\nmbs_read_input_registers(input_nmbs input_address input_quantity input_registers_out)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nanomodbus.c:2026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.c&lang=en#line-2026)

Source: [nanomodbus.h:382](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L382) · [nanomodbus.h:390](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L390)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modbus](https://en.wikipedia.org/wiki/Modbus) · [Repository: nanomodbus: nmbs_read_input_registers](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L390)


<a id="method-capi_14ee930cb1545d43"></a>
## `nmbs_read_write_registers`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `nmbs` | `@nmbs_t` | pointer to the nmbs_t instance |
| `read_address` | `uint16_t` | starting read address |
| `read_quantity` | `uint16_t` | quantity of registers to read |
| `registers_out` | `@uint16_t` | array where the read registers will be stored |
| `write_address` | `uint16_t` | starting write address |
| `write_quantity` | `uint16_t` | quantity of registers to write |
| `registers` | `const_uint16_t_ptr` | array of registers values to write |

**LMX result type:** `nmbs_error`.

```c
nmbs_error nmbs_read_write_registers ( nmbs_t * nmbs , uint16_t read_address , uint16_t read_quantity , uint16_t * registers_out , uint16_t write_address , uint16_t write_quantity , const uint16_t * registers )
```

Send a FC 23 (0x17) Read Write Multiple registers

**Result:** NMBS_ERROR_NONE if successful, other errors otherwise.

**Call shape [`nmbs_read_write_registers`](../net.lm2#L27130):**

```lm2
net\modbus\nanomodbus\nmbs_read_write_registers(input_nmbs input_read_address input_read_quantity input_registers_out input_write_address input_write_quantity input_registers)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nanomodbus.c:2206](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.c&lang=en#line-2206)

Source: [nanomodbus.h:454](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L454) · [nanomodbus.h:465](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L465)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modbus](https://en.wikipedia.org/wiki/Modbus) · [Repository: nanomodbus: nmbs_read_write_registers](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L465)


<a id="method-capi_c6ee27c00e06ebbe"></a>
## `nmbs_receive_raw_pdu_response`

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

Receive a raw response Modbus PDU.

**Result:** NMBS_ERROR_NONE if successful, other errors otherwise.

**Call shape [`nmbs_receive_raw_pdu_response`](../net.lm2#L26935):**

```lm2
net\modbus\nanomodbus\nmbs_receive_raw_pdu_response(input_nmbs input_data_out input_data_out_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nanomodbus.c:2390](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.c&lang=en#line-2390)

Source: [nanomodbus.h:531](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L531) · [nanomodbus.h:538](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L538)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modbus](https://en.wikipedia.org/wiki/Modbus) · [Repository: nanomodbus: nmbs_receive_raw_pdu_response](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L538)


<a id="method-capi_0b3db436a56508fa"></a>
## `nmbs_send_raw_pdu`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `nmbs` | `@nmbs_t` | pointer to the nmbs_t instance |
| `fc` | `uint8_t` | request function code |
| `data` | `const_uint8_t_ptr` | request data. It's up to the caller to convert this data to network byte order |
| `data_len` | `uint16_t` | length of the data parameter |

**LMX result type:** `nmbs_error`.

```c
nmbs_error nmbs_send_raw_pdu ( nmbs_t * nmbs , uint8_t fc , const uint8_t * data , uint16_t data_len )
```

Send a raw Modbus PDU. CRC on RTU will be calculated and sent by this function.

**Result:** NMBS_ERROR_NONE if successful, other errors otherwise.

**Call shape [`nmbs_send_raw_pdu`](../net.lm2#L27160):**

```lm2
net\modbus\nanomodbus\nmbs_send_raw_pdu(input_nmbs input_fc input_data input_data_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nanomodbus.c:2376](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.c&lang=en#line-2376)

Source: [nanomodbus.h:520](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L520) · [nanomodbus.h:529](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L529)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modbus](https://en.wikipedia.org/wiki/Modbus) · [Repository: nanomodbus: nmbs_send_raw_pdu](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L529)


<a id="method-capi_c00a582f5b2df6c3"></a>
## `nmbs_server_create`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `nmbs` | `@nmbs_t` | pointer to the nmbs_t instance where the client will be created. |
| `address_rtu` | `uint8_t` | RTU address of this server. Can be 0 if transport is not RTU. |
| `platform_conf` | `@const_nmbs_platform_conf` | nmbs_platform_conf struct with platform configuration. It may be discarded after calling this method. |
| `callbacks` | `@const_nmbs_callbacks` | nmbs_callbacks struct with server request callbacks. It may be discarded after calling this method. |

**LMX result type:** `nmbs_error`.

```c
nmbs_error nmbs_server_create ( nmbs_t * nmbs , uint8_t address_rtu , const nmbs_platform_conf * platform_conf , const nmbs_callbacks * callbacks )
```

Create a new Modbus server.

**Result:** NMBS_ERROR_NONE if successful, NMBS_ERROR_INVALID_ARGUMENT otherwise.

**Call shape [`nmbs_server_create`](../net.lm2#L27199):**

```lm2
net\modbus\nanomodbus\nmbs_server_create(input_nmbs input_address_rtu input_platform_conf input_callbacks)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nanomodbus.c:1901](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.c&lang=en#line-1901)

Source: [nanomodbus.h:310](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L310) · [nanomodbus.h:318](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L318)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modbus](https://en.wikipedia.org/wiki/Modbus) · [Repository: nanomodbus: nmbs_server_create](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L318)


<a id="method-capi_346021da5466ae43"></a>
## `nmbs_server_poll`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `nmbs` | `@nmbs_t` | pointer to the nmbs_t instance |

**LMX result type:** `nmbs_error`.

```c
nmbs_error nmbs_server_poll ( nmbs_t * nmbs )
```

Handle incoming requests to the server. This function should be called in a loop in order to serve any incoming request. Its maximum duration, in case of no received request, is the value set with nmbs_set_read_timeout() (unless set to < 0).

**Result:** NMBS_ERROR_NONE if successful, other errors otherwise.

**Call shape [`nmbs_server_poll`](../net.lm2#L27321):**

```lm2
net\modbus\nanomodbus\nmbs_server_poll(input_nmbs)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nanomodbus.c:1920](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.c&lang=en#line-1920)

Source: [nanomodbus.h:321](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L321) · [nanomodbus.h:328](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L328)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Wikipedia: Modbus](https://en.wikipedia.org/wiki/Modbus) · [Repository: nanomodbus: nmbs_server_poll](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L328)


<a id="method-capi_e5d2ecb1ab826809"></a>
## `nmbs_set_byte_timeout`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `nmbs` | `@nmbs_t` | pointer to the nmbs_t instance |
| `timeout_ms` | `int32_t` | timeout in milliseconds. If < 0, the timeout is disabled. |

```c
void nmbs_set_byte_timeout ( nmbs_t * nmbs , int32_t timeout_ms )
```

Set the timeout between the reception/transmission of two consecutive bytes.

**Native result:** `void`.

**Call shape [`nmbs_set_byte_timeout`](../net.lm2#L26831):**

```lm2
net\modbus\nanomodbus\nmbs_set_byte_timeout(input_nmbs input_timeout_ms)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nanomodbus.c:257](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.c&lang=en#line-257)

Source: [nanomodbus.h:287](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L287) · [nanomodbus.h:291](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L291)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modbus](https://en.wikipedia.org/wiki/Modbus) · [Repository: nanomodbus: nmbs_set_byte_timeout](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L291)


<a id="method-capi_ef6d0e3a2b01d6ec"></a>
## `nmbs_set_callbacks_arg`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `nmbs` | `@nmbs_t` | pointer to the nmbs_t instance |
| `arg` | `@` | user data argument |

```c
void nmbs_set_callbacks_arg ( nmbs_t * nmbs , void * arg )
```

Set the pointer to user data argument passed to server request callbacks.

**Native result:** `void`.

**Call shape [`nmbs_set_callbacks_arg`](../net.lm2#L26852):**

```lm2
net\modbus\nanomodbus\nmbs_set_callbacks_arg(input_nmbs input_arg)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nanomodbus.c:1954](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.c&lang=en#line-1954)

Source: [nanomodbus.h:330](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L330) · [nanomodbus.h:334](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L334)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modbus](https://en.wikipedia.org/wiki/Modbus) · [Repository: nanomodbus: nmbs_set_callbacks_arg](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L334)


<a id="method-capi_9843b2b70f975cfa"></a>
## `nmbs_set_destination_rtu_address`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `nmbs` | `@nmbs_t` | pointer to the nmbs_t instance |
| `address` | `uint8_t` | server address |

```c
void nmbs_set_destination_rtu_address ( nmbs_t * nmbs , uint8_t address )
```

Set the recipient server address of the next request on RTU transport.

**Native result:** `void`.

**Call shape [`nmbs_set_destination_rtu_address`](../net.lm2#L27142):**

```lm2
net\modbus\nanomodbus\nmbs_set_destination_rtu_address(input_nmbs input_address)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nanomodbus.c:271](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.c&lang=en#line-271)

Source: [nanomodbus.h:346](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L346) · [nanomodbus.h:350](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L350)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modbus](https://en.wikipedia.org/wiki/Modbus) · [Repository: nanomodbus: nmbs_set_destination_rtu_address](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L350)


<a id="method-capi_c0fef3744b773109"></a>
## `nmbs_set_platform_arg`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `nmbs` | `@nmbs_t` | pointer to the nmbs_t instance |
| `arg` | `@` | user data argument |

```c
void nmbs_set_platform_arg ( nmbs_t * nmbs , void * arg )
```

Set the pointer to user data argument passed to platform functions.

**Native result:** `void`.

**Call shape [`nmbs_set_platform_arg`](../net.lm2#L26859):**

```lm2
net\modbus\nanomodbus\nmbs_set_platform_arg(input_nmbs input_arg)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nanomodbus.c:276](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.c&lang=en#line-276)

Source: [nanomodbus.h:298](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L298) · [nanomodbus.h:302](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L302)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modbus](https://en.wikipedia.org/wiki/Modbus) · [Repository: nanomodbus: nmbs_set_platform_arg](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L302)


<a id="method-capi_649c240b0b841837"></a>
## `nmbs_set_read_timeout`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `nmbs` | `@nmbs_t` | pointer to the nmbs_t instance |
| `timeout_ms` | `int32_t` | timeout in milliseconds. If < 0, the timeout is disabled. |

```c
void nmbs_set_read_timeout ( nmbs_t * nmbs , int32_t timeout_ms )
```

Set the request/response timeout. If the target instance is a server, sets the timeout of the nmbs_server_poll() function. If the target instance is a client, sets the response timeout after sending a request. In case of timeout, the called method will return NMBS_ERROR_TIMEOUT.

**Native result:** `void`.

**Call shape [`nmbs_set_read_timeout`](../net.lm2#L26840):**

```lm2
net\modbus\nanomodbus\nmbs_set_read_timeout(input_nmbs input_timeout_ms)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nanomodbus.c:252](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.c&lang=en#line-252)

Source: [nanomodbus.h:278](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L278) · [nanomodbus.h:285](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L285)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modbus](https://en.wikipedia.org/wiki/Modbus) · [Repository: nanomodbus: nmbs_set_read_timeout](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L285)


<a id="method-capi_3ba89788dff69a56"></a>
## `nmbs_strerror`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `error` | `nmbs_error` | error to be converted |

**LMX result type:** `const_char_ptr`.

```c
const char * nmbs_strerror ( nmbs_error error )
```

Convert a nmbs_error to string

**Result:** string representation of the error

**Call shape [`nmbs_strerror`](../net.lm2#L27267):**

```lm2
net\modbus\nanomodbus\nmbs_strerror(input_error)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nanomodbus.c:2418](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.c&lang=en#line-2418)

Source: [nanomodbus.h:549](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L549) · [nanomodbus.h:554](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L554)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modbus](https://en.wikipedia.org/wiki/Modbus) · [Repository: nanomodbus: nmbs_strerror](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L554)


<a id="method-capi_79551df3b5374d3f"></a>
## `nmbs_write_file_record`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `nmbs` | `@nmbs_t` | pointer to the nmbs_t instance |
| `file_number` | `uint16_t` | file number (1 to 65535) |
| `record_number` | `uint16_t` | record number from file (0000 to 9999) |
| `registers` | `const_uint16_t_ptr` | array of registers to write |
| `count` | `uint16_t` | count of registers |

**LMX result type:** `nmbs_error`.

```c
nmbs_error nmbs_write_file_record ( nmbs_t * nmbs , uint16_t file_number , uint16_t record_number , const uint16_t * registers , uint16_t count )
```

Send a FC 21 (0x15) Write File Record

**Result:** NMBS_ERROR_NONE if successful, other errors otherwise.

**Call shape [`nmbs_write_file_record`](../net.lm2#L27023):**

```lm2
net\modbus\nanomodbus\nmbs_write_file_record(input_nmbs input_file_number input_record_number input_registers input_count)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nanomodbus.c:2171](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.c&lang=en#line-2171)

Source: [nanomodbus.h:442](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L442) · [nanomodbus.h:451](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L451)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modbus](https://en.wikipedia.org/wiki/Modbus) · [Repository: nanomodbus: nmbs_write_file_record](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L451)


<a id="method-capi_5869c1097fc90d25"></a>
## `nmbs_write_multiple_coils`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `nmbs` | `@nmbs_t` | pointer to the nmbs_t instance |
| `address` | `uint16_t` | starting address |
| `quantity` | `uint16_t` | quantity of coils |
| `coils` | `const_nmbs_bitfield` | bitfield of coils values |

**LMX result type:** `nmbs_error`.

```c
nmbs_error nmbs_write_multiple_coils ( nmbs_t * nmbs , uint16_t address , uint16_t quantity , const nmbs_bitfield coils )
```

Send a FC 15 (0x0F) Write Multiple Coils

**Result:** NMBS_ERROR_NONE if successful, other errors otherwise.

**Call shape [`nmbs_write_multiple_coils`](../net.lm2#L26985):**

```lm2
net\modbus\nanomodbus\nmbs_write_multiple_coils(input_nmbs input_address input_quantity input_coils)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nanomodbus.c:2073](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.c&lang=en#line-2073)

Source: [nanomodbus.h:410](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L410) · [nanomodbus.h:418](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L418)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modbus](https://en.wikipedia.org/wiki/Modbus) · [Repository: nanomodbus: nmbs_write_multiple_coils](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L418)


<a id="method-capi_d598ed73619d0437"></a>
## `nmbs_write_multiple_registers`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `nmbs` | `@nmbs_t` | pointer to the nmbs_t instance |
| `address` | `uint16_t` | starting address |
| `quantity` | `uint16_t` | quantity of registers |
| `registers` | `const_uint16_t_ptr` | array of registers values |

**LMX result type:** `nmbs_error`.

```c
nmbs_error nmbs_write_multiple_registers ( nmbs_t * nmbs , uint16_t address , uint16_t quantity , const uint16_t * registers )
```

Send a FC 16 (0x10) Write Multiple Registers

**Result:** NMBS_ERROR_NONE if successful, other errors otherwise.

**Call shape [`nmbs_write_multiple_registers`](../net.lm2#L27003):**

```lm2
net\modbus\nanomodbus\nmbs_write_multiple_registers(input_nmbs input_address input_quantity input_registers)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nanomodbus.c:2107](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.c&lang=en#line-2107)

Source: [nanomodbus.h:420](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L420) · [nanomodbus.h:428](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L428)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modbus](https://en.wikipedia.org/wiki/Modbus) · [Repository: nanomodbus: nmbs_write_multiple_registers](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L428)


<a id="method-capi_429f92611ca5076b"></a>
## `nmbs_write_single_coil`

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

Send a FC 05 (0x05) Write Single Coil request

**Result:** NMBS_ERROR_NONE if successful, other errors otherwise.

**Call shape [`nmbs_write_single_coil`](../net.lm2#L26951):**

```lm2
net\modbus\nanomodbus\nmbs_write_single_coil(input_nmbs input_address input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nanomodbus.c:2031](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.c&lang=en#line-2031)

Source: [nanomodbus.h:392](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L392) · [nanomodbus.h:399](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L399)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modbus](https://en.wikipedia.org/wiki/Modbus) · [Repository: nanomodbus: nmbs_write_single_coil](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L399)


<a id="method-capi_9660b78995c131cb"></a>
## `nmbs_write_single_register`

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

Send a FC 06 (0x06) Write Single Register request

**Result:** NMBS_ERROR_NONE if successful, other errors otherwise.

**Call shape [`nmbs_write_single_register`](../net.lm2#L26967):**

```lm2
net\modbus\nanomodbus\nmbs_write_single_register(input_nmbs input_address input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nanomodbus.c:2053](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.c&lang=en#line-2053)

Source: [nanomodbus.h:401](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L401) · [nanomodbus.h:408](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L408)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modbus](https://en.wikipedia.org/wiki/Modbus) · [Repository: nanomodbus: nmbs_write_single_register](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L408)
