# control_extra:nanomodbus — справка по методам

Закреплённая версия исходников: `snapshot 91d6782930ee`. Лицензия: MIT.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

<a id="method-capi_63c99a8e5a69fb81"></a>
## `nmbs_callbacks_create`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `callbacks` | `nmbs_callbacks *` | pointer на instance nmbs_callbacks |

```c
void nmbs_callbacks_create ( nmbs_callbacks * callbacks )
```

Создайте новую структуру nmbs_callbacks.

**Native result:** `void`.

**Форма вызова:**

```lm2
net\modbus\nanomodbus\nmbs_callbacks_create(callbacks := input_callbacks)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nanomodbus.h:305](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L305) · [nanomodbus.h:308](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L308)


<a id="method-capi_fa0c996e9eac46f4"></a>
## `nmbs_client_create`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `nmbs` | `nmbs_t *` | pointer на instance nmbs_t, где будет создан клиент. |
| `platform_conf` | `const nmbs_platform_conf *` | Структура nmbs_platform_conf с конфигурацией платформы. Он может быть отброшен после вызова этого method. |

```c
nmbs_error nmbs_client_create ( nmbs_t * nmbs , const nmbs_platform_conf * platform_conf )
```

Создайте нового клиента Modbus.

**Результат:** NMBS_ERROR_NONE в случае успеха, NMBS_ERROR_INVALID_ARGUMENT в противном случае.

**Форма вызова:**

```lm2
net\modbus\nanomodbus\nmbs_client_create(nmbs := input_nmbs; platform_conf := input_platform_conf)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nanomodbus.h:338](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L338) · [nanomodbus.h:344](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L344)


<a id="method-capi_bce7824b23c58671"></a>
## `nmbs_crc_calc`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `data` | `const uint8_t *` | Данные |
| `length` | `uint32_t` | Длина данных |
| `arg` | `void *` | Необязательный argument (передается при использовании в качестве function платформы) |

```c
uint16_t nmbs_crc_calc ( const uint8_t * data , uint32_t length , void * arg )
```

Рассчитайте Modbus CRC некоторых данных.

**Native result:** `uint16_t`.

**Форма вызова:**

```lm2
net\modbus\nanomodbus\nmbs_crc_calc(data := input_data; length := input_length; arg := input_arg)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nanomodbus.h:541](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L541) · [nanomodbus.h:546](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L546)


<a id="method-capi_148e00fd8ed9464d"></a>
## `nmbs_platform_conf_create`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `platform_conf` | `nmbs_platform_conf *` | pointer на instance nmbs_platform_conf |

```c
void nmbs_platform_conf_create ( nmbs_platform_conf * platform_conf )
```

Создайте новую структуру nmbs_platform_conf.

**Native result:** `void`.

**Форма вызова:**

```lm2
net\modbus\nanomodbus\nmbs_platform_conf_create(platform_conf := input_platform_conf)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nanomodbus.h:293](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L293) · [nanomodbus.h:296](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L296)


<a id="method-capi_6333411f696f30d9"></a>
## `nmbs_read_coils`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `nmbs` | `nmbs_t *` | pointer на instance nmbs_t |
| `address` | `uint16_t` | начальный адрес |
| `quantity` | `uint16_t` | количество катушек |
| `coils_out` | `nmbs_bitfield` | nmbs_bitfield, где будут храниться катушки |

```c
nmbs_error nmbs_read_coils ( nmbs_t * nmbs , uint16_t address , uint16_t quantity , nmbs_bitfield coils_out )
```

Отправьте FC 01 (0x01) запрос на чтение катушек.

**Результат:** NMBS_ERROR_NONE в случае успеха, в противном случае — другие ошибки.

**Форма вызова:**

```lm2
net\modbus\nanomodbus\nmbs_read_coils(nmbs := input_nmbs; address := input_address; quantity := input_quantity; coils_out := input_coils_out)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nanomodbus.h:352](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L352) · [nanomodbus.h:360](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L360)


<a id="method-capi_16c74b04ce969c29"></a>
## `nmbs_read_device_identification`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `nmbs` | `nmbs_t *` | pointer на instance nmbs_t |
| `object_id` | `uint8_t` | запрошенный идентификатор object |
| `buffer` | `char *` | char array, в котором будет храниться результирующее значение. |
| `buffer_length` | `uint8_t` | длина array char |

```c
nmbs_error nmbs_read_device_identification ( nmbs_t * nmbs , uint8_t object_id , char * buffer , uint8_t buffer_length )
```

Отправьте FC 43 / 14 (0x2B / 0x0E) Считайте идентификатор устройства, чтобы получить одно значение идентификатора object (прочитайте код устройства ID 4)

**Результат:** NMBS_ERROR_NONE в случае успеха, в противном случае — другие ошибки.

**Форма вызова:**

```lm2
net\modbus\nanomodbus\nmbs_read_device_identification(nmbs := input_nmbs; object_id := input_object_id; buffer := input_buffer; buffer_length := input_buffer_length)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nanomodbus.h:510](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L510) · [nanomodbus.h:518](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L518)


<a id="method-capi_ffb2855e26f471c4"></a>
## `nmbs_read_device_identification_basic`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `nmbs` | `nmbs_t *` | pointer на instance nmbs_t |
| `vendor_name` | `char *` | array char, в котором будет храниться прочитанное значение VendorName. |
| `product_code` | `char *` | array char, в котором будет храниться прочитанное значение ProductCode. |
| `major_minor_revision` | `char *` | array char, в котором будет храниться прочитанное значение MajorMinorRevision. |
| `buffers_length` | `uint8_t` | длина каждого array char |

```c
nmbs_error nmbs_read_device_identification_basic ( nmbs_t * nmbs , char * vendor_name , char * product_code , char * major_minor_revision , uint8_t buffers_length )
```

Отправьте FC 43 / 14 (0x2B / 0x0E) Считайте идентификатор устройства, чтобы прочитать все значения идентификатора базового object (прочитайте код устройства ID 1)

**Результат:** NMBS_ERROR_NONE в случае успеха, в противном случае — другие ошибки.

**Форма вызова:**

```lm2
net\modbus\nanomodbus\nmbs_read_device_identification_basic(nmbs := input_nmbs; vendor_name := input_vendor_name; product_code := input_product_code; major_minor_revision := input_major_minor_revision; buffers_length := input_buffers_length)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nanomodbus.h:469](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L469) · [nanomodbus.h:478](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L478)


<a id="method-capi_78416b4a0135c0fb"></a>
## `nmbs_read_device_identification_extended`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `nmbs` | `nmbs_t *` | pointer на instance nmbs_t |
| `object_id_start` | `uint8_t` | Идентификатор object, с которого нужно начать чтение |
| `ids` | `uint8_t *` | array, в котором будут храниться идентификаторы прочитанных object |
| `buffers` | `char * *` | array array char, в котором будут храниться прочитанные значения |
| `ids_length` | `uint8_t` | длина array идентификаторов и array buffer |
| `buffer_length` | `uint8_t` | длина каждого array char |
| `objects_count_out` | `uint8_t *` | количество полученных идентификаторов object |

```c
nmbs_error nmbs_read_device_identification_extended ( nmbs_t * nmbs , uint8_t object_id_start , uint8_t * ids , char * * buffers , uint8_t ids_length , uint8_t buffer_length , uint8_t * objects_count_out )
```

Отправьте FC 43 / 14 (0x2B / 0x0E) Считайте идентификатор устройства, чтобы прочитать все значения расширенного идентификатора object (прочитайте код устройства ID 3)

**Результат:** NMBS_ERROR_NONE в случае успеха, NMBS_INVALID_ARGUMENT, если buffers_count меньше количества полученных идентификаторов object, в противном случае — другие ошибки.

**Форма вызова:**

```lm2
net\modbus\nanomodbus\nmbs_read_device_identification_extended(nmbs := input_nmbs; object_id_start := input_object_id_start; ids := input_ids; buffers := input_buffers; ids_length := input_ids_length; buffer_length := input_buffer_length; objects_count_out := input_objects_count_out)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nanomodbus.h:494](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L494) · [nanomodbus.h:506](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L506)


<a id="method-capi_eaa752d188749f18"></a>
## `nmbs_read_device_identification_regular`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `nmbs` | `nmbs_t *` | pointer на instance nmbs_t |
| `vendor_url` | `char *` | array char, в котором будет храниться прочитанное значение VendorUrl. |
| `product_name` | `char *` | array char, в котором будет храниться прочитанное значение ProductName. |
| `model_name` | `char *` | array char, в котором будет храниться прочитанное значение ModelName. |
| `user_application_name` | `char *` | array char, в котором будет храниться прочитанное значение UserApplicationName. |
| `buffers_length` | `uint8_t` | длина каждого array char |

```c
nmbs_error nmbs_read_device_identification_regular ( nmbs_t * nmbs , char * vendor_url , char * product_name , char * model_name , char * user_application_name , uint8_t buffers_length )
```

Отправьте FC 43 / 14 (0x2B / 0x0E) Считайте идентификатор устройства, чтобы прочитать все значения идентификатора обычного object (прочитайте код устройства ID 2)

**Результат:** NMBS_ERROR_NONE в случае успеха, в противном случае — другие ошибки.

**Форма вызова:**

```lm2
net\modbus\nanomodbus\nmbs_read_device_identification_regular(nmbs := input_nmbs; vendor_url := input_vendor_url; product_name := input_product_name; model_name := input_model_name; user_application_name := input_user_application_name; buffers_length := input_buffers_length)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nanomodbus.h:481](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L481) · [nanomodbus.h:491](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L491)


<a id="method-capi_896bc9e7db416b69"></a>
## `nmbs_read_discrete_inputs`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `nmbs` | `nmbs_t *` | pointer на instance nmbs_t |
| `address` | `uint16_t` | начальный адрес |
| `quantity` | `uint16_t` | количество входов |
| `inputs_out` | `nmbs_bitfield` | nmbs_bitfield, где будут храниться дискретные входы. |

```c
nmbs_error nmbs_read_discrete_inputs ( nmbs_t * nmbs , uint16_t address , uint16_t quantity , nmbs_bitfield inputs_out )
```

Отправьте запрос FC 02 (0x02) Чтение дискретных входов

**Результат:** NMBS_ERROR_NONE в случае успеха, в противном случае — другие ошибки.

**Форма вызова:**

```lm2
net\modbus\nanomodbus\nmbs_read_discrete_inputs(nmbs := input_nmbs; address := input_address; quantity := input_quantity; inputs_out := input_inputs_out)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nanomodbus.h:362](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L362) · [nanomodbus.h:370](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L370)


<a id="method-capi_9e0077755d086aae"></a>
## `nmbs_read_file_record`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `nmbs` | `nmbs_t *` | pointer на instance nmbs_t |
| `file_number` | `uint16_t` | номер файла (от 1 до 65535) |
| `record_number` | `uint16_t` | номер record из файла (от 0000 до 9999) |
| `registers` | `uint16_t *` | array регистров для чтения |
| `count` | `uint16_t` | количество регистров |

```c
nmbs_error nmbs_read_file_record ( nmbs_t * nmbs , uint16_t file_number , uint16_t record_number , uint16_t * registers , uint16_t count )
```

Отправьте FC 20 (0x14) Чтение record файла.

**Результат:** NMBS_ERROR_NONE в случае успеха, в противном случае — другие ошибки.

**Форма вызова:**

```lm2
net\modbus\nanomodbus\nmbs_read_file_record(nmbs := input_nmbs; file_number := input_file_number; record_number := input_record_number; registers := input_registers; count := input_count)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nanomodbus.h:430](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L430) · [nanomodbus.h:439](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L439)


<a id="method-capi_3c2112b0822b51ca"></a>
## `nmbs_read_holding_registers`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `nmbs` | `nmbs_t *` | pointer на instance nmbs_t |
| `address` | `uint16_t` | начальный адрес |
| `quantity` | `uint16_t` | количество регистров |
| `registers_out` | `uint16_t *` | array, в котором будут храниться регистры |

```c
nmbs_error nmbs_read_holding_registers ( nmbs_t * nmbs , uint16_t address , uint16_t quantity , uint16_t * registers_out )
```

Отправьте запрос FC 03 (0x03) на чтение регистров временного хранения.

**Результат:** NMBS_ERROR_NONE в случае успеха, в противном случае — другие ошибки.

**Форма вызова:**

```lm2
net\modbus\nanomodbus\nmbs_read_holding_registers(nmbs := input_nmbs; address := input_address; quantity := input_quantity; registers_out := input_registers_out)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nanomodbus.h:372](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L372) · [nanomodbus.h:380](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L380)


<a id="method-capi_8743e02e095efe8b"></a>
## `nmbs_read_input_registers`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `nmbs` | `nmbs_t *` | pointer на instance nmbs_t |
| `address` | `uint16_t` | начальный адрес |
| `quantity` | `uint16_t` | количество регистров |
| `registers_out` | `uint16_t *` | array, в котором будут храниться регистры |

```c
nmbs_error nmbs_read_input_registers ( nmbs_t * nmbs , uint16_t address , uint16_t quantity , uint16_t * registers_out )
```

Отправьте запрос FC 04 (0x04) на чтение входных регистров.

**Результат:** NMBS_ERROR_NONE в случае успеха, в противном случае — другие ошибки.

**Форма вызова:**

```lm2
net\modbus\nanomodbus\nmbs_read_input_registers(nmbs := input_nmbs; address := input_address; quantity := input_quantity; registers_out := input_registers_out)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nanomodbus.h:382](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L382) · [nanomodbus.h:390](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L390)


<a id="method-capi_14ee930cb1545d43"></a>
## `nmbs_read_write_registers`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `nmbs` | `nmbs_t *` | pointer на instance nmbs_t |
| `read_address` | `uint16_t` | начальный адрес чтения |
| `read_quantity` | `uint16_t` | количество регистров для чтения |
| `registers_out` | `uint16_t *` | array, в котором будут храниться регистры чтения |
| `write_address` | `uint16_t` | начальный адрес записи |
| `write_quantity` | `uint16_t` | количество регистров для записи |
| `registers` | `const uint16_t *` | array значений регистров для записи |

```c
nmbs_error nmbs_read_write_registers ( nmbs_t * nmbs , uint16_t read_address , uint16_t read_quantity , uint16_t * registers_out , uint16_t write_address , uint16_t write_quantity , const uint16_t * registers )
```

Отправьте FC 23 (0x17) Чтение Запись нескольких регистров

**Результат:** NMBS_ERROR_NONE в случае успеха, в противном случае — другие ошибки.

**Форма вызова:**

```lm2
net\modbus\nanomodbus\nmbs_read_write_registers(nmbs := input_nmbs; read_address := input_read_address; read_quantity := input_read_quantity; registers_out := input_registers_out; write_address := input_write_address; write_quantity := input_write_quantity; registers := input_registers)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nanomodbus.h:454](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L454) · [nanomodbus.h:465](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L465)


<a id="method-capi_c6ee27c00e06ebbe"></a>
## `nmbs_receive_raw_pdu_response`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `nmbs` | `nmbs_t *` | pointer на instance nmbs_t |
| `data_out` | `uint8_t *` | данные ответа. Вызывающая сторона должна преобразовать эти данные в byte order хоста. Может быть NULL. |
| `data_out_len` | `uint8_t` | количество byte для получения |

```c
nmbs_error nmbs_receive_raw_pdu_response ( nmbs_t * nmbs , uint8_t * data_out , uint8_t data_out_len )
```

Получите необработанный ответ Modbus PDU.

**Результат:** NMBS_ERROR_NONE в случае успеха, в противном случае — другие ошибки.

**Форма вызова:**

```lm2
net\modbus\nanomodbus\nmbs_receive_raw_pdu_response(nmbs := input_nmbs; data_out := input_data_out; data_out_len := input_data_out_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nanomodbus.h:531](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L531) · [nanomodbus.h:538](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L538)


<a id="method-capi_0b3db436a56508fa"></a>
## `nmbs_send_raw_pdu`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `nmbs` | `nmbs_t *` | pointer на instance nmbs_t |
| `fc` | `uint8_t` | запрос кода function |
| `data` | `const uint8_t *` | запросить данные. Вызывающая сторона должна преобразовать эти данные в сетевой byte order. |
| `data_len` | `uint16_t` | длина parameter данных |

```c
nmbs_error nmbs_send_raw_pdu ( nmbs_t * nmbs , uint8_t fc , const uint8_t * data , uint16_t data_len )
```

Отправка необработанного сигнала Modbus PDU. CRC on RTU будет рассчитана и отправлена этой function.

**Результат:** NMBS_ERROR_NONE в случае успеха, в противном случае — другие ошибки.

**Форма вызова:**

```lm2
net\modbus\nanomodbus\nmbs_send_raw_pdu(nmbs := input_nmbs; fc := input_fc; data := input_data; data_len := input_data_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nanomodbus.h:520](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L520) · [nanomodbus.h:529](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L529)


<a id="method-capi_c00a582f5b2df6c3"></a>
## `nmbs_server_create`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `nmbs` | `nmbs_t *` | pointer на instance nmbs_t, где будет создан клиент. |
| `address_rtu` | `uint8_t` | RTU адрес этого сервера. Может быть 0, если транспортировка отличается от RTU. |
| `platform_conf` | `const nmbs_platform_conf *` | Структура nmbs_platform_conf с конфигурацией платформы. Он может быть отброшен после вызова этого method. |
| `callbacks` | `const nmbs_callbacks *` | Структура nmbs_callbacks с callback запросов сервера. Он может быть отброшен после вызова этого method. |

```c
nmbs_error nmbs_server_create ( nmbs_t * nmbs , uint8_t address_rtu , const nmbs_platform_conf * platform_conf , const nmbs_callbacks * callbacks )
```

Создайте новый сервер Modbus.

**Результат:** NMBS_ERROR_NONE в случае успеха, NMBS_ERROR_INVALID_ARGUMENT в противном случае.

**Форма вызова:**

```lm2
net\modbus\nanomodbus\nmbs_server_create(nmbs := input_nmbs; address_rtu := input_address_rtu; platform_conf := input_platform_conf; callbacks := input_callbacks)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nanomodbus.h:310](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L310) · [nanomodbus.h:318](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L318)


<a id="method-capi_346021da5466ae43"></a>
## `nmbs_server_poll`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `nmbs` | `nmbs_t *` | pointer на instance nmbs_t |

```c
nmbs_error nmbs_server_poll ( nmbs_t * nmbs )
```

Обрабатывать входящие запросы к серверу. Эту function следует вызывать в цикле, чтобы обработать любой входящий запрос. Его максимальная продолжительность, в случае отсутствия полученного запроса, равна значению, установленному с помощью nmbs_set_read_timeout() (если не установлено значение < 0).

**Результат:** NMBS_ERROR_NONE в случае успеха, в противном случае — другие ошибки.

**Форма вызова:**

```lm2
net\modbus\nanomodbus\nmbs_server_poll(nmbs := input_nmbs)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nanomodbus.h:321](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L321) · [nanomodbus.h:328](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L328)


<a id="method-capi_e5d2ecb1ab826809"></a>
## `nmbs_set_byte_timeout`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `nmbs` | `nmbs_t *` | pointer на instance nmbs_t |
| `timeout_ms` | `int32_t` | timeout в миллисекундах. Если < 0, timeout отключен. |

```c
void nmbs_set_byte_timeout ( nmbs_t * nmbs , int32_t timeout_ms )
```

Установите timeout между приемом/передачей двух последовательных byte.

**Native result:** `void`.

**Форма вызова:**

```lm2
net\modbus\nanomodbus\nmbs_set_byte_timeout(nmbs := input_nmbs; timeout_ms := input_timeout_ms)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nanomodbus.h:287](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L287) · [nanomodbus.h:291](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L291)


<a id="method-capi_ef6d0e3a2b01d6ec"></a>
## `nmbs_set_callbacks_arg`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `nmbs` | `nmbs_t *` | pointer на instance nmbs_t |
| `arg` | `void *` | argument пользовательских данных |

```c
void nmbs_set_callbacks_arg ( nmbs_t * nmbs , void * arg )
```

Установите pointer на argument пользовательских данных, передаваемый в callback запроса сервера.

**Native result:** `void`.

**Форма вызова:**

```lm2
net\modbus\nanomodbus\nmbs_set_callbacks_arg(nmbs := input_nmbs; arg := input_arg)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nanomodbus.h:330](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L330) · [nanomodbus.h:334](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L334)


<a id="method-capi_9843b2b70f975cfa"></a>
## `nmbs_set_destination_rtu_address`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `nmbs` | `nmbs_t *` | pointer на instance nmbs_t |
| `address` | `uint8_t` | адрес сервера |

```c
void nmbs_set_destination_rtu_address ( nmbs_t * nmbs , uint8_t address )
```

Установите адрес сервера-получателя следующего запроса на транспорте RTU.

**Native result:** `void`.

**Форма вызова:**

```lm2
net\modbus\nanomodbus\nmbs_set_destination_rtu_address(nmbs := input_nmbs; address := input_address)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nanomodbus.h:346](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L346) · [nanomodbus.h:350](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L350)


<a id="method-capi_c0fef3744b773109"></a>
## `nmbs_set_platform_arg`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `nmbs` | `nmbs_t *` | pointer на instance nmbs_t |
| `arg` | `void *` | argument пользовательских данных |

```c
void nmbs_set_platform_arg ( nmbs_t * nmbs , void * arg )
```

Установите pointer на argument пользовательских данных, передаваемый function платформы.

**Native result:** `void`.

**Форма вызова:**

```lm2
net\modbus\nanomodbus\nmbs_set_platform_arg(nmbs := input_nmbs; arg := input_arg)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nanomodbus.h:298](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L298) · [nanomodbus.h:302](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L302)


<a id="method-capi_649c240b0b841837"></a>
## `nmbs_set_read_timeout`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `nmbs` | `nmbs_t *` | pointer на instance nmbs_t |
| `timeout_ms` | `int32_t` | timeout в миллисекундах. Если < 0, timeout отключен. |

```c
void nmbs_set_read_timeout ( nmbs_t * nmbs , int32_t timeout_ms )
```

Установите timeout запроса/ответа. Если целевой instance является сервером, устанавливает timeout function nmbs_server_poll(). Если целевой instance является клиентом, устанавливает timeout ответа после отправки запроса. В случае timeout вызванный method вернет NMBS_ERROR_TIMEOUT.

**Native result:** `void`.

**Форма вызова:**

```lm2
net\modbus\nanomodbus\nmbs_set_read_timeout(nmbs := input_nmbs; timeout_ms := input_timeout_ms)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nanomodbus.h:278](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L278) · [nanomodbus.h:285](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L285)


<a id="method-capi_3ba89788dff69a56"></a>
## `nmbs_strerror`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `error` | `nmbs_error` | ошибка, которую нужно преобразовать |

```c
const char * nmbs_strerror ( nmbs_error error )
```

Преобразование nmbs_error в string

**Результат:** строковое представление ошибки

**Форма вызова:**

```lm2
net\modbus\nanomodbus\nmbs_strerror(error := input_error)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nanomodbus.h:549](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L549) · [nanomodbus.h:554](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L554)


<a id="method-capi_79551df3b5374d3f"></a>
## `nmbs_write_file_record`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `nmbs` | `nmbs_t *` | pointer на instance nmbs_t |
| `file_number` | `uint16_t` | номер файла (от 1 до 65535) |
| `record_number` | `uint16_t` | номер record из файла (от 0000 до 9999) |
| `registers` | `const uint16_t *` | array регистров для записи |
| `count` | `uint16_t` | количество регистров |

```c
nmbs_error nmbs_write_file_record ( nmbs_t * nmbs , uint16_t file_number , uint16_t record_number , const uint16_t * registers , uint16_t count )
```

Отправьте FC 21 (0x15) Запись файла.

**Результат:** NMBS_ERROR_NONE в случае успеха, в противном случае — другие ошибки.

**Форма вызова:**

```lm2
net\modbus\nanomodbus\nmbs_write_file_record(nmbs := input_nmbs; file_number := input_file_number; record_number := input_record_number; registers := input_registers; count := input_count)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nanomodbus.h:442](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L442) · [nanomodbus.h:451](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L451)


<a id="method-capi_5869c1097fc90d25"></a>
## `nmbs_write_multiple_coils`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `nmbs` | `nmbs_t *` | pointer на instance nmbs_t |
| `address` | `uint16_t` | начальный адрес |
| `quantity` | `uint16_t` | количество катушек |
| `coils` | `const nmbs_bitfield` | битовое поле значений катушек |

```c
nmbs_error nmbs_write_multiple_coils ( nmbs_t * nmbs , uint16_t address , uint16_t quantity , const nmbs_bitfield coils )
```

Отправьте FC 15 (0x0F) Запишите несколько катушек

**Результат:** NMBS_ERROR_NONE в случае успеха, в противном случае — другие ошибки.

**Форма вызова:**

```lm2
net\modbus\nanomodbus\nmbs_write_multiple_coils(nmbs := input_nmbs; address := input_address; quantity := input_quantity; coils := input_coils)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nanomodbus.h:410](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L410) · [nanomodbus.h:418](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L418)


<a id="method-capi_d598ed73619d0437"></a>
## `nmbs_write_multiple_registers`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `nmbs` | `nmbs_t *` | pointer на instance nmbs_t |
| `address` | `uint16_t` | начальный адрес |
| `quantity` | `uint16_t` | количество регистров |
| `registers` | `const uint16_t *` | array значений регистров |

```c
nmbs_error nmbs_write_multiple_registers ( nmbs_t * nmbs , uint16_t address , uint16_t quantity , const uint16_t * registers )
```

Отправьте FC 16 (0x10) Запишите несколько регистров

**Результат:** NMBS_ERROR_NONE в случае успеха, в противном случае — другие ошибки.

**Форма вызова:**

```lm2
net\modbus\nanomodbus\nmbs_write_multiple_registers(nmbs := input_nmbs; address := input_address; quantity := input_quantity; registers := input_registers)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nanomodbus.h:420](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L420) · [nanomodbus.h:428](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L428)


<a id="method-capi_429f92611ca5076b"></a>
## `nmbs_write_single_coil`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `nmbs` | `nmbs_t *` | pointer на instance nmbs_t |
| `address` | `uint16_t` | адрес катушки |
| `value` | `bool` | значение катушки |

```c
nmbs_error nmbs_write_single_coil ( nmbs_t * nmbs , uint16_t address , bool value )
```

Отправьте FC 05 (0x05) запрос на запись одной катушки.

**Результат:** NMBS_ERROR_NONE в случае успеха, в противном случае — другие ошибки.

**Форма вызова:**

```lm2
net\modbus\nanomodbus\nmbs_write_single_coil(nmbs := input_nmbs; address := input_address; value := input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nanomodbus.h:392](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L392) · [nanomodbus.h:399](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L399)


<a id="method-capi_9660b78995c131cb"></a>
## `nmbs_write_single_register`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `nmbs` | `nmbs_t *` | pointer на instance nmbs_t |
| `address` | `uint16_t` | адрес регистрации |
| `value` | `uint16_t` | регистровое значение |

```c
nmbs_error nmbs_write_single_register ( nmbs_t * nmbs , uint16_t address , uint16_t value )
```

Отправьте FC 06 (0x06) запрос на запись одного регистра.

**Результат:** NMBS_ERROR_NONE в случае успеха, в противном случае — другие ошибки.

**Форма вызова:**

```lm2
net\modbus\nanomodbus\nmbs_write_single_register(nmbs := input_nmbs; address := input_address; value := input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nanomodbus.h:401](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L401) · [nanomodbus.h:408](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L408)
