# Modbus

[Все группы операторов](../operators.ru.md)

Группа: `net\modbus`.

<a id="library-control-extra-nanomodbus"></a>
## nanomodbus

Клиентские и серверные операции Modbus RTU/TCP с транспортными callbacks приложения. CRC вычисляется локально без последовательного порта или сокета.

[Справка библиотеки](../../docs/core_catalog/bindings/control_extra_nanomodbus.help.lmx) · [Адаптеры LMX](../../docs/core_catalog/bindings/control_extra_nanomodbus.lm3) · [Каталог операций](../../docs/core_catalog/catalog/control_extra_nanomodbus.lmx)

### Пример

Вычисление CRC байтов 123456789 в порядке байтов, принятом библиотекой для передачи.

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

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `data` | `"123456789"` — A readable nine-byte ASCII input buffer. |
| `length` | `9` — Input byte length, excluding a terminator. |
| `arg` | `0` — Unused native user-data pointer. |

В проверке примера ожидается: `14155`.

[Пример, проверка результата и источники](../../docs/core_catalog/bindings/control_extra_nanomodbus.help.lmx)

### Операции

В первом столбце указан путь из каталога; сигнатура описывает интерфейс C.

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`net\modbus\nmbs_callbacks_create`](../../third_party/lmx_c99_compact/vendor/nanomodbus/nanomodbus.h#L308) | Create a new nmbs\_callbacks struct. `void nmbs_callbacks_create ( nmbs_callbacks * callbacks )` |
| [`net\modbus\nmbs_client_create`](../../third_party/lmx_c99_compact/vendor/nanomodbus/nanomodbus.h#L344) | Create a new Modbus client. `nmbs_error nmbs_client_create ( nmbs_t * nmbs , const nmbs_platform_conf * platform_conf )` |
| [`net\modbus\nmbs_crc_calc`](../../third_party/lmx_c99_compact/vendor/nanomodbus/nanomodbus.h#L546) | Calculate the Modbus CRC of some data. `uint16_t nmbs_crc_calc ( const uint8_t * data , uint32_t length , void * arg )` |
| [`net\modbus\nmbs_platform_conf_create`](../../third_party/lmx_c99_compact/vendor/nanomodbus/nanomodbus.h#L296) | Create a new nmbs\_platform\_conf struct. `void nmbs_platform_conf_create ( nmbs_platform_conf * platform_conf )` |
| [`net\modbus\nmbs_read_coils`](../../third_party/lmx_c99_compact/vendor/nanomodbus/nanomodbus.h#L360) | Send a FC 01 (0x01) Read Coils request `nmbs_error nmbs_read_coils ( nmbs_t * nmbs , uint16_t address , uint16_t quantity , nmbs_bitfield coils_out )` |
| [`net\modbus\nmbs_read_device_identification`](../../third_party/lmx_c99_compact/vendor/nanomodbus/nanomodbus.h#L518) | Send a FC 43 / 14 (0x2B / 0x0E) Read Device Identification to retrieve a single Object Id value (Read Device ID code 4) `nmbs_error nmbs_read_device_identification ( nmbs_t * nmbs , uint8_t object_id , char * buffer , uint8_t buffer_length )` |
| [`net\modbus\nmbs_read_device_identification_basic`](../../third_party/lmx_c99_compact/vendor/nanomodbus/nanomodbus.h#L478) | Send a FC 43 / 14 (0x2B / 0x0E) Read Device Identification to read all Basic Object Id values (Read Device ID code 1) `nmbs_error nmbs_read_device_identification_basic ( nmbs_t * nmbs , char * vendor_name , char * product_code , char * major_minor_revision , uint8_t buffers_length )` |
| [`net\modbus\nmbs_read_device_identification_extended`](../../third_party/lmx_c99_compact/vendor/nanomodbus/nanomodbus.h#L506) | Send a FC 43 / 14 (0x2B / 0x0E) Read Device Identification to read all Extended Object Id values (Read Device ID code 3) `nmbs_error nmbs_read_device_identification_extended ( nmbs_t * nmbs , uint8_t object_id_start , uint8_t * ids , char * * buffers , uint8_t ids_length , uint8_t buffer_length , uint8_t * objects_count_out )` |
| [`net\modbus\nmbs_read_device_identification_regular`](../../third_party/lmx_c99_compact/vendor/nanomodbus/nanomodbus.h#L491) | Send a FC 43 / 14 (0x2B / 0x0E) Read Device Identification to read all Regular Object Id values (Read Device ID code 2) `nmbs_error nmbs_read_device_identification_regular ( nmbs_t * nmbs , char * vendor_url , char * product_name , char * model_name , char * user_application_name , uint8_t buffers_length )` |
| [`net\modbus\nmbs_read_discrete_inputs`](../../third_party/lmx_c99_compact/vendor/nanomodbus/nanomodbus.h#L370) | Send a FC 02 (0x02) Read Discrete Inputs request `nmbs_error nmbs_read_discrete_inputs ( nmbs_t * nmbs , uint16_t address , uint16_t quantity , nmbs_bitfield inputs_out )` |
| [`net\modbus\nmbs_read_file_record`](../../third_party/lmx_c99_compact/vendor/nanomodbus/nanomodbus.h#L439) | Send a FC 20 (0x14) Read File Record `nmbs_error nmbs_read_file_record ( nmbs_t * nmbs , uint16_t file_number , uint16_t record_number , uint16_t * registers , uint16_t count )` |
| [`net\modbus\nmbs_read_holding_registers`](../../third_party/lmx_c99_compact/vendor/nanomodbus/nanomodbus.h#L380) | Send a FC 03 (0x03) Read Holding Registers request `nmbs_error nmbs_read_holding_registers ( nmbs_t * nmbs , uint16_t address , uint16_t quantity , uint16_t * registers_out )` |
| [`net\modbus\nmbs_read_input_registers`](../../third_party/lmx_c99_compact/vendor/nanomodbus/nanomodbus.h#L390) | Send a FC 04 (0x04) Read Input Registers request `nmbs_error nmbs_read_input_registers ( nmbs_t * nmbs , uint16_t address , uint16_t quantity , uint16_t * registers_out )` |
| [`net\modbus\nmbs_read_write_registers`](../../third_party/lmx_c99_compact/vendor/nanomodbus/nanomodbus.h#L465) | Send a FC 23 (0x17) Read Write Multiple registers `nmbs_error nmbs_read_write_registers ( nmbs_t * nmbs , uint16_t read_address , uint16_t read_quantity , uint16_t * registers_out , uint16_t write_address , uint16_t write_quantity , const uint16_t * registers )` |
| [`net\modbus\nmbs_receive_raw_pdu_response`](../../third_party/lmx_c99_compact/vendor/nanomodbus/nanomodbus.h#L538) | Receive a raw response Modbus PDU. `nmbs_error nmbs_receive_raw_pdu_response ( nmbs_t * nmbs , uint8_t * data_out , uint8_t data_out_len )` |
| [`net\modbus\nmbs_send_raw_pdu`](../../third_party/lmx_c99_compact/vendor/nanomodbus/nanomodbus.h#L529) | Send a raw Modbus PDU. `nmbs_error nmbs_send_raw_pdu ( nmbs_t * nmbs , uint8_t fc , const uint8_t * data , uint16_t data_len )` |
| [`net\modbus\nmbs_server_create`](../../third_party/lmx_c99_compact/vendor/nanomodbus/nanomodbus.h#L318) | Create a new Modbus server. `nmbs_error nmbs_server_create ( nmbs_t * nmbs , uint8_t address_rtu , const nmbs_platform_conf * platform_conf , const nmbs_callbacks * callbacks )` |
| [`net\modbus\nmbs_server_poll`](../../third_party/lmx_c99_compact/vendor/nanomodbus/nanomodbus.h#L328) | Handle incoming requests to the server. `nmbs_error nmbs_server_poll ( nmbs_t * nmbs )` |
| [`net\modbus\nmbs_set_byte_timeout`](../../third_party/lmx_c99_compact/vendor/nanomodbus/nanomodbus.h#L291) | Set the timeout between the reception/transmission of two consecutive bytes. `void nmbs_set_byte_timeout ( nmbs_t * nmbs , int32_t timeout_ms )` |
| [`net\modbus\nmbs_set_callbacks_arg`](../../third_party/lmx_c99_compact/vendor/nanomodbus/nanomodbus.h#L334) | Set the pointer to user data argument passed to server request callbacks. `void nmbs_set_callbacks_arg ( nmbs_t * nmbs , void * arg )` |
| [`net\modbus\nmbs_set_destination_rtu_address`](../../third_party/lmx_c99_compact/vendor/nanomodbus/nanomodbus.h#L350) | Set the recipient server address of the next request on RTU transport. `void nmbs_set_destination_rtu_address ( nmbs_t * nmbs , uint8_t address )` |
| [`net\modbus\nmbs_set_platform_arg`](../../third_party/lmx_c99_compact/vendor/nanomodbus/nanomodbus.h#L302) | Set the pointer to user data argument passed to platform functions. `void nmbs_set_platform_arg ( nmbs_t * nmbs , void * arg )` |
| [`net\modbus\nmbs_set_read_timeout`](../../third_party/lmx_c99_compact/vendor/nanomodbus/nanomodbus.h#L285) | Set the request/response timeout. `void nmbs_set_read_timeout ( nmbs_t * nmbs , int32_t timeout_ms )` |
| [`net\modbus\nmbs_strerror`](../../third_party/lmx_c99_compact/vendor/nanomodbus/nanomodbus.h#L554) | Convert a nmbs\_error to string `const char * nmbs_strerror ( nmbs_error error )` |
| [`net\modbus\nmbs_write_file_record`](../../third_party/lmx_c99_compact/vendor/nanomodbus/nanomodbus.h#L451) | Send a FC 21 (0x15) Write File Record `nmbs_error nmbs_write_file_record ( nmbs_t * nmbs , uint16_t file_number , uint16_t record_number , const uint16_t * registers , uint16_t count )` |
| [`net\modbus\nmbs_write_multiple_coils`](../../third_party/lmx_c99_compact/vendor/nanomodbus/nanomodbus.h#L418) | Send a FC 15 (0x0F) Write Multiple Coils `nmbs_error nmbs_write_multiple_coils ( nmbs_t * nmbs , uint16_t address , uint16_t quantity , const nmbs_bitfield coils )` |
| [`net\modbus\nmbs_write_multiple_registers`](../../third_party/lmx_c99_compact/vendor/nanomodbus/nanomodbus.h#L428) | Send a FC 16 (0x10) Write Multiple Registers `nmbs_error nmbs_write_multiple_registers ( nmbs_t * nmbs , uint16_t address , uint16_t quantity , const uint16_t * registers )` |
| [`net\modbus\nmbs_write_single_coil`](../../third_party/lmx_c99_compact/vendor/nanomodbus/nanomodbus.h#L399) | Send a FC 05 (0x05) Write Single Coil request `nmbs_error nmbs_write_single_coil ( nmbs_t * nmbs , uint16_t address , bool value )` |
| [`net\modbus\nmbs_write_single_register`](../../third_party/lmx_c99_compact/vendor/nanomodbus/nanomodbus.h#L408) | Send a FC 06 (0x06) Write Single Register request `nmbs_error nmbs_write_single_register ( nmbs_t * nmbs , uint16_t address , uint16_t value )` |

[Все группы операторов](../operators.ru.md)
