# control_extra:nanomodbus — справка по методам

Закреплённая версия исходников: `snapshot 91d6782930ee`. Лицензия: MIT.

<a id="example"></a>
## Пример на LMX · `nmbs_crc_calc`

Вычислим контрольную сумму Modbus для девяти байтов ASCII `123456789`. Дополнительный контекст не используется, передадим пустой указатель C.

```lm2
ModbusChecksum:
    const: @uint8_t: digits
    @: context
    return: uint16_t
    run:
        uint32_t: length := 9
        return: net\modbus\nanomodbus\nmbs_crc_calc(digits length context)
```

В принятом библиотекой порядке байтов результат равен 14155. При сравнении с другой реализацией сначала согласуйте порядок байтов.

[`nmbs_crc_calc`](#method-capi_bce7824b23c58671)

## Практические примеры

- [Проверить контрольную сумму запроса Modbus](#scenario-more_systems_modbus_crc)

## Примеры вызовов

[`nmbs_receive_raw_pdu_response`](#worked-capi_c6ee27c00e06ebbe) · [`nmbs_strerror`](#worked-capi_3ba89788dff69a56) · [`nmbs_write_single_coil`](#worked-capi_429f92611ca5076b)

## Как читать справку

В форме вызова `input_` обозначает значение из таблицы аргументов. До вызова подготовьте объекты и буферы. Сохраняйте их, пока библиотека ими пользуется.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

<a id="method-capi_63c99a8e5a69fb81"></a>
## `nmbs_callbacks_create`

Создайте новую структуру nmbs_callbacks.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `callbacks` | `@nmbs_callbacks` | pointer на instance nmbs_callbacks |

```c
void nmbs_callbacks_create ( nmbs_callbacks * callbacks )
```

**Нативный результат:** `void`.

**Форма вызова [`nmbs_callbacks_create`](../net.lm2#L27855):**

```lm2
net\modbus\nanomodbus\nmbs_callbacks_create(input_callbacks)
```

**Реализация C:** [nanomodbus.c:1895](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.c&lang=ru#line-1895)

Источник: [nanomodbus.h:305](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=ru#line-305) · [Адаптер LMX: net.lm2:27850](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27850) · [nanomodbus.h:308](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=ru#line-308) · [Адаптер LMX: net.lm2:27850](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27850)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Modbus](https://ru.wikipedia.org/wiki/Modbus) · [Исходник C: nanomodbus.h:308 (nanomodbus: nmbs_callbacks_create)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=ru#line-308) · [Адаптер LMX: net.lm2:27850](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27850)


<a id="method-capi_fa0c996e9eac46f4"></a>
## `nmbs_client_create`

Создайте нового клиента Modbus.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `nmbs` | `@nmbs_t` | pointer на instance nmbs_t, где будет создан клиент. |
| `platform_conf` | `const: @nmbs_platform_conf` | Структура nmbs_platform_conf с конфигурацией платформы. Он может быть отброшен после вызова этого method. |

**Тип результата LMX:** `nmbs_error`.

```c
nmbs_error nmbs_client_create ( nmbs_t * nmbs , const nmbs_platform_conf * platform_conf )
```

**Результат:** NMBS_ERROR_NONE в случае успеха, NMBS_ERROR_INVALID_ARGUMENT в противном случае.

**Форма вызова [`nmbs_client_create`](../net.lm2#L27477):**

```lm2
net\modbus\nanomodbus\nmbs_client_create(input_nmbs input_platform_conf)
```

**Реализация C:** [nanomodbus.c:1961](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.c&lang=ru#line-1961)

Источник: [nanomodbus.h:338](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=ru#line-338) · [Адаптер LMX: net.lm2:27467](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27467) · [nanomodbus.h:344](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=ru#line-344) · [Адаптер LMX: net.lm2:27467](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27467)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Modbus](https://ru.wikipedia.org/wiki/Modbus) · [Исходник C: nanomodbus.h:344 (nanomodbus: nmbs_client_create)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=ru#line-344) · [Адаптер LMX: net.lm2:27467](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27467)


<a id="method-capi_bce7824b23c58671"></a>
## `nmbs_crc_calc`

Рассчитайте Modbus CRC некоторых данных.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `const: @uint8_t` | Данные |
| `length` | `uint32_t` | Длина данных |
| `arg` | `@` | Необязательный argument (передается при использовании в качестве function платформы) |

**Тип результата LMX:** `uint16_t`.

```c
uint16_t nmbs_crc_calc ( const uint8_t * data , uint32_t length , void * arg )
```

**Нативный результат:** `uint16_t`.

**Форма вызова [`nmbs_crc_calc`](../net.lm2#L27383):**

```lm2
net\modbus\nanomodbus\nmbs_crc_calc(input_data input_length input_arg)
```

**Реализация C:** [nanomodbus.c:281](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.c&lang=ru#line-281)

Источник: [nanomodbus.h:541](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=ru#line-541) · [Адаптер LMX: net.lm2:27373](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27373) · [nanomodbus.h:546](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=ru#line-546) · [Адаптер LMX: net.lm2:27373](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27373)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Modbus](https://ru.wikipedia.org/wiki/Modbus) · [Исходник C: nanomodbus.h:546 (nanomodbus: nmbs_crc_calc)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=ru#line-546) · [Адаптер LMX: net.lm2:27373](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27373)

<a id="scenario-more_systems_modbus_crc"></a>
**Проверить контрольную сумму запроса Modbus**

Возьмём RTU-запрос чтения десяти регистров у устройства 1: байты 01 03 00 00 00 0A. CRC обнаруживает изменение байтов при передаче.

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

Для исходного запроса nanomodbus возвращает 0xC5CD: старший байт результата отправляется первым. Изменение количества регистров меняет сумму.

[Прототип C99](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_modbus_crc.c&lang=ru&ref=main#line-1) · [Пример LMX](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_modbus_crc.lm3&lang=ru&ref=main#line-1)


<a id="method-capi_148e00fd8ed9464d"></a>
## `nmbs_platform_conf_create`

Создайте новую структуру nmbs_platform_conf.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `platform_conf` | `@nmbs_platform_conf` | pointer на instance nmbs_platform_conf |

```c
void nmbs_platform_conf_create ( nmbs_platform_conf * platform_conf )
```

**Нативный результат:** `void`.

**Форма вызова [`nmbs_platform_conf_create`](../net.lm2#L27865):**

```lm2
net\modbus\nanomodbus\nmbs_platform_conf_create(input_platform_conf)
```

**Реализация C:** [nanomodbus.c:262](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.c&lang=ru#line-262)

Источник: [nanomodbus.h:293](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=ru#line-293) · [Адаптер LMX: net.lm2:27860](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27860) · [nanomodbus.h:296](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=ru#line-296) · [Адаптер LMX: net.lm2:27860](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27860)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Modbus](https://ru.wikipedia.org/wiki/Modbus) · [Исходник C: nanomodbus.h:296 (nanomodbus: nmbs_platform_conf_create)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=ru#line-296) · [Адаптер LMX: net.lm2:27860](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27860)


<a id="method-capi_6333411f696f30d9"></a>
## `nmbs_read_coils`

Отправьте FC 01 (0x01) запрос на чтение катушек.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `nmbs` | `@nmbs_t` | pointer на instance nmbs_t |
| `address` | `uint16_t` | начальный адрес |
| `quantity` | `uint16_t` | количество катушек |
| `coils_out` | `nmbs_bitfield` | nmbs_bitfield, где будут храниться катушки |

**Тип результата LMX:** `nmbs_error`.

```c
nmbs_error nmbs_read_coils ( nmbs_t * nmbs , uint16_t address , uint16_t quantity , nmbs_bitfield coils_out )
```

**Результат:** NMBS_ERROR_NONE в случае успеха, в противном случае — другие ошибки.

**Форма вызова [`nmbs_read_coils`](../net.lm2#L27595):**

```lm2
net\modbus\nanomodbus\nmbs_read_coils(input_nmbs input_address input_quantity input_coils_out)
```

**Реализация C:** [nanomodbus.c:1989](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.c&lang=ru#line-1989)

Источник: [nanomodbus.h:352](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=ru#line-352) · [Адаптер LMX: net.lm2:27583](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27583) · [nanomodbus.h:360](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=ru#line-360) · [Адаптер LMX: net.lm2:27583](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27583)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Modbus](https://ru.wikipedia.org/wiki/Modbus) · [Исходник C: nanomodbus.h:360 (nanomodbus: nmbs_read_coils)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=ru#line-360) · [Адаптер LMX: net.lm2:27583](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27583)


<a id="method-capi_16c74b04ce969c29"></a>
## `nmbs_read_device_identification`

Отправьте FC 43 / 14 (0x2B / 0x0E) Считайте идентификатор устройства, чтобы получить одно значение идентификатора object (прочитайте код устройства ID 4)

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `nmbs` | `@nmbs_t` | pointer на instance nmbs_t |
| `object_id` | `uint8_t` | запрошенный идентификатор object |
| `buffer` | `@char` | char array, в котором будет храниться результирующее значение. |
| `buffer_length` | `uint8_t` | длина array char |

**Тип результата LMX:** `nmbs_error`.

```c
nmbs_error nmbs_read_device_identification ( nmbs_t * nmbs , uint8_t object_id , char * buffer , uint8_t buffer_length )
```

**Результат:** NMBS_ERROR_NONE в случае успеха, в противном случае — другие ошибки.

**Форма вызова [`nmbs_read_device_identification`](../net.lm2#L27728):**

```lm2
net\modbus\nanomodbus\nmbs_read_device_identification(input_nmbs input_object_id input_buffer input_buffer_length)
```

**Реализация C:** [nanomodbus.c:2357](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.c&lang=ru#line-2357)

Источник: [nanomodbus.h:510](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=ru#line-510) · [Адаптер LMX: net.lm2:27714](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27714) · [nanomodbus.h:518](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=ru#line-518) · [Адаптер LMX: net.lm2:27714](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27714)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Modbus](https://ru.wikipedia.org/wiki/Modbus) · [Исходник C: nanomodbus.h:518 (nanomodbus: nmbs_read_device_identification)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=ru#line-518) · [Адаптер LMX: net.lm2:27714](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27714)


<a id="method-capi_ffb2855e26f471c4"></a>
## `nmbs_read_device_identification_basic`

Отправьте FC 43 / 14 (0x2B / 0x0E) Считайте идентификатор устройства, чтобы прочитать все значения идентификатора базового object (прочитайте код устройства ID 1)

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `nmbs` | `@nmbs_t` | pointer на instance nmbs_t |
| `vendor_name` | `@char` | array char, в котором будет храниться прочитанное значение VendorName. |
| `product_code` | `@char` | array char, в котором будет храниться прочитанное значение ProductCode. |
| `major_minor_revision` | `@char` | array char, в котором будет храниться прочитанное значение MajorMinorRevision. |
| `buffers_length` | `uint8_t` | длина каждого array char |

**Тип результата LMX:** `nmbs_error`.

```c
nmbs_error nmbs_read_device_identification_basic ( nmbs_t * nmbs , char * vendor_name , char * product_code , char * major_minor_revision , uint8_t buffers_length )
```

**Результат:** NMBS_ERROR_NONE в случае успеха, в противном случае — другие ошибки.

**Форма вызова [`nmbs_read_device_identification_basic`](../net.lm2#L27462):**

```lm2
net\modbus\nanomodbus\nmbs_read_device_identification_basic(input_nmbs input_vendor_name input_product_code input_major_minor_revision input_buffers_length)
```

**Реализация C:** [nanomodbus.c:2249](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.c&lang=ru#line-2249)

Источник: [nanomodbus.h:469](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=ru#line-469) · [Адаптер LMX: net.lm2:27448](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27448) · [nanomodbus.h:478](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=ru#line-478) · [Адаптер LMX: net.lm2:27448](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27448)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Modbus](https://ru.wikipedia.org/wiki/Modbus) · [Исходник C: nanomodbus.h:478 (nanomodbus: nmbs_read_device_identification_basic)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=ru#line-478) · [Адаптер LMX: net.lm2:27448](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27448)


<a id="method-capi_78416b4a0135c0fb"></a>
## `nmbs_read_device_identification_extended`

Отправьте FC 43 / 14 (0x2B / 0x0E) Считайте идентификатор устройства, чтобы прочитать все значения расширенного идентификатора object (прочитайте код устройства ID 3)

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `nmbs` | `@nmbs_t` | pointer на instance nmbs_t |
| `object_id_start` | `uint8_t` | Идентификатор object, с которого нужно начать чтение |
| `ids` | `@uint8_t` | array, в котором будут храниться идентификаторы прочитанных object |
| `buffers` | `@@char` | array array char, в котором будут храниться прочитанные значения |
| `ids_length` | `uint8_t` | длина array идентификаторов и array buffer |
| `buffer_length` | `uint8_t` | длина каждого array char |
| `objects_count_out` | `@uint8_t` | количество полученных идентификаторов object |

**Тип результата LMX:** `nmbs_error`.

```c
nmbs_error nmbs_read_device_identification_extended ( nmbs_t * nmbs , uint8_t object_id_start , uint8_t * ids , char * * buffers , uint8_t ids_length , uint8_t buffer_length , uint8_t * objects_count_out )
```

**Результат:** NMBS_ERROR_NONE в случае успеха, NMBS_INVALID_ARGUMENT, если buffers_count меньше количества полученных идентификаторов object, в противном случае — другие ошибки.

**Форма вызова [`nmbs_read_device_identification_extended`](../net.lm2#L27773):**

```lm2
net\modbus\nanomodbus\nmbs_read_device_identification_extended(input_nmbs input_object_id_start input_ids input_buffers input_ids_length input_buffer_length input_objects_count_out)
```

**Реализация C:** [nanomodbus.c:2321](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.c&lang=ru#line-2321)

Источник: [nanomodbus.h:494](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=ru#line-494) · [Адаптер LMX: net.lm2:27753](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27753) · [nanomodbus.h:506](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=ru#line-506) · [Адаптер LMX: net.lm2:27753](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27753)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Modbus](https://ru.wikipedia.org/wiki/Modbus) · [Исходник C: nanomodbus.h:506 (nanomodbus: nmbs_read_device_identification_extended)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=ru#line-506) · [Адаптер LMX: net.lm2:27753](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27753)


<a id="method-capi_eaa752d188749f18"></a>
## `nmbs_read_device_identification_regular`

Отправьте FC 43 / 14 (0x2B / 0x0E) Считайте идентификатор устройства, чтобы прочитать все значения идентификатора обычного object (прочитайте код устройства ID 2)

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `nmbs` | `@nmbs_t` | pointer на instance nmbs_t |
| `vendor_url` | `@char` | array char, в котором будет храниться прочитанное значение VendorUrl. |
| `product_name` | `@char` | array char, в котором будет храниться прочитанное значение ProductName. |
| `model_name` | `@char` | array char, в котором будет храниться прочитанное значение ModelName. |
| `user_application_name` | `@char` | array char, в котором будет храниться прочитанное значение UserApplicationName. |
| `buffers_length` | `uint8_t` | длина каждого array char |

**Тип результата LMX:** `nmbs_error`.

```c
nmbs_error nmbs_read_device_identification_regular ( nmbs_t * nmbs , char * vendor_url , char * product_name , char * model_name , char * user_application_name , uint8_t buffers_length )
```

**Результат:** NMBS_ERROR_NONE в случае успеха, в противном случае — другие ошибки.

**Форма вызова [`nmbs_read_device_identification_regular`](../net.lm2#L27443):**

```lm2
net\modbus\nanomodbus\nmbs_read_device_identification_regular(input_nmbs input_vendor_url input_product_name input_model_name input_user_application_name input_buffers_length)
```

**Реализация C:** [nanomodbus.c:2285](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.c&lang=ru#line-2285)

Источник: [nanomodbus.h:481](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=ru#line-481) · [Адаптер LMX: net.lm2:27428](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27428) · [nanomodbus.h:491](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=ru#line-491) · [Адаптер LMX: net.lm2:27428](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27428)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Modbus](https://ru.wikipedia.org/wiki/Modbus) · [Исходник C: nanomodbus.h:491 (nanomodbus: nmbs_read_device_identification_regular)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=ru#line-491) · [Адаптер LMX: net.lm2:27428](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27428)


<a id="method-capi_896bc9e7db416b69"></a>
## `nmbs_read_discrete_inputs`

Отправьте запрос FC 02 (0x02) Чтение дискретных входов

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `nmbs` | `@nmbs_t` | pointer на instance nmbs_t |
| `address` | `uint16_t` | начальный адрес |
| `quantity` | `uint16_t` | количество входов |
| `inputs_out` | `nmbs_bitfield` | nmbs_bitfield, где будут храниться дискретные входы. |

**Тип результата LMX:** `nmbs_error`.

```c
nmbs_error nmbs_read_discrete_inputs ( nmbs_t * nmbs , uint16_t address , uint16_t quantity , nmbs_bitfield inputs_out )
```

**Результат:** NMBS_ERROR_NONE в случае успеха, в противном случае — другие ошибки.

**Форма вызова [`nmbs_read_discrete_inputs`](../net.lm2#L27611):**

```lm2
net\modbus\nanomodbus\nmbs_read_discrete_inputs(input_nmbs input_address input_quantity input_inputs_out)
```

**Реализация C:** [nanomodbus.c:1994](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.c&lang=ru#line-1994)

Источник: [nanomodbus.h:362](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=ru#line-362) · [Адаптер LMX: net.lm2:27599](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27599) · [nanomodbus.h:370](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=ru#line-370) · [Адаптер LMX: net.lm2:27599](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27599)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Modbus](https://ru.wikipedia.org/wiki/Modbus) · [Исходник C: nanomodbus.h:370 (nanomodbus: nmbs_read_discrete_inputs)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=ru#line-370) · [Адаптер LMX: net.lm2:27599](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27599)


<a id="method-capi_9e0077755d086aae"></a>
## `nmbs_read_file_record`

Отправьте FC 20 (0x14) Чтение record файла.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `nmbs` | `@nmbs_t` | pointer на instance nmbs_t |
| `file_number` | `uint16_t` | номер файла (от 1 до 65535) |
| `record_number` | `uint16_t` | номер record из файла (от 0000 до 9999) |
| `registers` | `@uint16_t` | array регистров для чтения |
| `count` | `uint16_t` | количество регистров |

**Тип результата LMX:** `nmbs_error`.

```c
nmbs_error nmbs_read_file_record ( nmbs_t * nmbs , uint16_t file_number , uint16_t record_number , uint16_t * registers , uint16_t count )
```

**Результат:** NMBS_ERROR_NONE в случае успеха, в противном случае — другие ошибки.

**Форма вызова [`nmbs_read_file_record`](../net.lm2#L27657):**

```lm2
net\modbus\nanomodbus\nmbs_read_file_record(input_nmbs input_file_number input_record_number input_registers input_count)
```

**Реализация C:** [nanomodbus.c:2141](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.c&lang=ru#line-2141)

Источник: [nanomodbus.h:430](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=ru#line-430) · [Адаптер LMX: net.lm2:27643](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27643) · [nanomodbus.h:439](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=ru#line-439) · [Адаптер LMX: net.lm2:27643](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27643)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Modbus](https://ru.wikipedia.org/wiki/Modbus) · [Исходник C: nanomodbus.h:439 (nanomodbus: nmbs_read_file_record)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=ru#line-439) · [Адаптер LMX: net.lm2:27643](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27643)


<a id="method-capi_3c2112b0822b51ca"></a>
## `nmbs_read_holding_registers`

Отправьте запрос FC 03 (0x03) на чтение регистров временного хранения.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `nmbs` | `@nmbs_t` | pointer на instance nmbs_t |
| `address` | `uint16_t` | начальный адрес |
| `quantity` | `uint16_t` | количество регистров |
| `registers_out` | `@uint16_t` | array, в котором будут храниться регистры |

**Тип результата LMX:** `nmbs_error`.

```c
nmbs_error nmbs_read_holding_registers ( nmbs_t * nmbs , uint16_t address , uint16_t quantity , uint16_t * registers_out )
```

**Результат:** NMBS_ERROR_NONE в случае успеха, в противном случае — другие ошибки.

**Форма вызова [`nmbs_read_holding_registers`](../net.lm2#L27628):**

```lm2
net\modbus\nanomodbus\nmbs_read_holding_registers(input_nmbs input_address input_quantity input_registers_out)
```

**Реализация C:** [nanomodbus.c:2021](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.c&lang=ru#line-2021)

Источник: [nanomodbus.h:372](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=ru#line-372) · [Адаптер LMX: net.lm2:27616](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27616) · [nanomodbus.h:380](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=ru#line-380) · [Адаптер LMX: net.lm2:27616](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27616)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Modbus](https://ru.wikipedia.org/wiki/Modbus) · [Исходник C: nanomodbus.h:380 (nanomodbus: nmbs_read_holding_registers)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=ru#line-380) · [Адаптер LMX: net.lm2:27616](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27616)


<a id="method-capi_8743e02e095efe8b"></a>
## `nmbs_read_input_registers`

Отправьте запрос FC 04 (0x04) на чтение входных регистров.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `nmbs` | `@nmbs_t` | pointer на instance nmbs_t |
| `address` | `uint16_t` | начальный адрес |
| `quantity` | `uint16_t` | количество регистров |
| `registers_out` | `@uint16_t` | array, в котором будут храниться регистры |

**Тип результата LMX:** `nmbs_error`.

```c
nmbs_error nmbs_read_input_registers ( nmbs_t * nmbs , uint16_t address , uint16_t quantity , uint16_t * registers_out )
```

**Результат:** NMBS_ERROR_NONE в случае успеха, в противном случае — другие ошибки.

**Форма вызова [`nmbs_read_input_registers`](../net.lm2#L27638):**

```lm2
net\modbus\nanomodbus\nmbs_read_input_registers(input_nmbs input_address input_quantity input_registers_out)
```

**Реализация C:** [nanomodbus.c:2026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.c&lang=ru#line-2026)

Источник: [nanomodbus.h:382](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=ru#line-382) · [Адаптер LMX: net.lm2:27616](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27616) · [nanomodbus.h:390](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=ru#line-390) · [Адаптер LMX: net.lm2:27616](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27616)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Modbus](https://ru.wikipedia.org/wiki/Modbus) · [Исходник C: nanomodbus.h:390 (nanomodbus: nmbs_read_input_registers)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=ru#line-390) · [Адаптер LMX: net.lm2:27616](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27616)


<a id="method-capi_14ee930cb1545d43"></a>
## `nmbs_read_write_registers`

Отправьте FC 23 (0x17) Чтение Запись нескольких регистров

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `nmbs` | `@nmbs_t` | pointer на instance nmbs_t |
| `read_address` | `uint16_t` | начальный адрес чтения |
| `read_quantity` | `uint16_t` | количество регистров для чтения |
| `registers_out` | `@uint16_t` | array, в котором будут храниться регистры чтения |
| `write_address` | `uint16_t` | начальный адрес записи |
| `write_quantity` | `uint16_t` | количество регистров для записи |
| `registers` | `const: @uint16_t` | array значений регистров для записи |

**Тип результата LMX:** `nmbs_error`.

```c
nmbs_error nmbs_read_write_registers ( nmbs_t * nmbs , uint16_t read_address , uint16_t read_quantity , uint16_t * registers_out , uint16_t write_address , uint16_t write_quantity , const uint16_t * registers )
```

**Результат:** NMBS_ERROR_NONE в случае успеха, в противном случае — другие ошибки.

**Форма вызова [`nmbs_read_write_registers`](../net.lm2#L27679):**

```lm2
net\modbus\nanomodbus\nmbs_read_write_registers(input_nmbs input_read_address input_read_quantity input_registers_out input_write_address input_write_quantity input_registers)
```

**Реализация C:** [nanomodbus.c:2206](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.c&lang=ru#line-2206)

Источник: [nanomodbus.h:454](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=ru#line-454) · [Адаптер LMX: net.lm2:27662](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27662) · [nanomodbus.h:465](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=ru#line-465) · [Адаптер LMX: net.lm2:27662](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27662)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Modbus](https://ru.wikipedia.org/wiki/Modbus) · [Исходник C: nanomodbus.h:465 (nanomodbus: nmbs_read_write_registers)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=ru#line-465) · [Адаптер LMX: net.lm2:27662](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27662)


<a id="method-capi_c6ee27c00e06ebbe"></a>
## `nmbs_receive_raw_pdu_response`

Получите необработанный ответ Modbus PDU.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `nmbs` | `@nmbs_t` | pointer на instance nmbs_t |
| `data_out` | `@uint8_t` | данные ответа. Вызывающая сторона должна преобразовать эти данные в byte order хоста. Может быть NULL. |
| `data_out_len` | `uint8_t` | количество byte для получения |

**Тип результата LMX:** `nmbs_error`.

```c
nmbs_error nmbs_receive_raw_pdu_response ( nmbs_t * nmbs , uint8_t * data_out , uint8_t data_out_len )
```

**Результат:** NMBS_ERROR_NONE в случае успеха, в противном случае — другие ошибки.

**Форма вызова [`nmbs_receive_raw_pdu_response`](../net.lm2#L27494):**

```lm2
net\modbus\nanomodbus\nmbs_receive_raw_pdu_response(input_nmbs input_data_out input_data_out_len)
```

<a id="worked-capi_c6ee27c00e06ebbe"></a>
**Пример на LMX · `nmbs_receive_raw_pdu_response`**

Соберём входные данные для `nmbs_receive_raw_pdu_response` в одном описании метода.

```lm2
ReadNmbsReceiveRawPduResponse:
    @net\modbus\nanomodbus\nmbs_t: nmbs
    @uint8_t: data_out
    uint8_t: data_out_len
    return: net\modbus\nanomodbus\nmbs_error
    run:
        return: net\modbus\nanomodbus\nmbs_receive_raw_pdu_response(nmbs data_out data_out_len)
```

При вызове `run` получим значение типа `nmbs_error`. Его можно передать следующему методу с таким же типом входа.

**Реализация C:** [nanomodbus.c:2390](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.c&lang=ru#line-2390)

Источник: [nanomodbus.h:531](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=ru#line-531) · [Адаптер LMX: net.lm2:27482](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27482) · [nanomodbus.h:538](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=ru#line-538) · [Адаптер LMX: net.lm2:27482](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27482)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Modbus](https://ru.wikipedia.org/wiki/Modbus) · [Исходник C: nanomodbus.h:538 (nanomodbus: nmbs_receive_raw_pdu_response)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=ru#line-538) · [Адаптер LMX: net.lm2:27482](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27482)


<a id="method-capi_0b3db436a56508fa"></a>
## `nmbs_send_raw_pdu`

Отправка необработанного сигнала Modbus PDU. CRC on RTU будет рассчитана и отправлена этой function.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `nmbs` | `@nmbs_t` | pointer на instance nmbs_t |
| `fc` | `uint8_t` | запрос кода function |
| `data` | `const: @uint8_t` | запросить данные. Вызывающая сторона должна преобразовать эти данные в сетевой byte order. |
| `data_len` | `uint16_t` | длина parameter данных |

**Тип результата LMX:** `nmbs_error`.

```c
nmbs_error nmbs_send_raw_pdu ( nmbs_t * nmbs , uint8_t fc , const uint8_t * data , uint16_t data_len )
```

**Результат:** NMBS_ERROR_NONE в случае успеха, в противном случае — другие ошибки.

**Форма вызова [`nmbs_send_raw_pdu`](../net.lm2#L27709):**

```lm2
net\modbus\nanomodbus\nmbs_send_raw_pdu(input_nmbs input_fc input_data input_data_len)
```

**Реализация C:** [nanomodbus.c:2376](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.c&lang=ru#line-2376)

Источник: [nanomodbus.h:520](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=ru#line-520) · [Адаптер LMX: net.lm2:27696](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27696) · [nanomodbus.h:529](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=ru#line-529) · [Адаптер LMX: net.lm2:27696](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27696)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Modbus](https://ru.wikipedia.org/wiki/Modbus) · [Исходник C: nanomodbus.h:529 (nanomodbus: nmbs_send_raw_pdu)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=ru#line-529) · [Адаптер LMX: net.lm2:27696](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27696)


<a id="method-capi_c00a582f5b2df6c3"></a>
## `nmbs_server_create`

Создайте новый сервер Modbus.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `nmbs` | `@nmbs_t` | pointer на instance nmbs_t, где будет создан клиент. |
| `address_rtu` | `uint8_t` | RTU адрес этого сервера. Может быть 0, если транспортировка отличается от RTU. |
| `platform_conf` | `const: @nmbs_platform_conf` | Структура nmbs_platform_conf с конфигурацией платформы. Он может быть отброшен после вызова этого method. |
| `callbacks` | `const: @nmbs_callbacks` | Структура nmbs_callbacks с callback запросов сервера. Он может быть отброшен после вызова этого method. |

**Тип результата LMX:** `nmbs_error`.

```c
nmbs_error nmbs_server_create ( nmbs_t * nmbs , uint8_t address_rtu , const nmbs_platform_conf * platform_conf , const nmbs_callbacks * callbacks )
```

**Результат:** NMBS_ERROR_NONE в случае успеха, NMBS_ERROR_INVALID_ARGUMENT в противном случае.

**Форма вызова [`nmbs_server_create`](../net.lm2#L27748):**

```lm2
net\modbus\nanomodbus\nmbs_server_create(input_nmbs input_address_rtu input_platform_conf input_callbacks)
```

**Реализация C:** [nanomodbus.c:1901](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.c&lang=ru#line-1901)

Источник: [nanomodbus.h:310](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=ru#line-310) · [Адаптер LMX: net.lm2:27733](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27733) · [nanomodbus.h:318](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=ru#line-318) · [Адаптер LMX: net.lm2:27733](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27733)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Modbus](https://ru.wikipedia.org/wiki/Modbus) · [Исходник C: nanomodbus.h:318 (nanomodbus: nmbs_server_create)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=ru#line-318) · [Адаптер LMX: net.lm2:27733](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27733)


<a id="method-capi_346021da5466ae43"></a>
## `nmbs_server_poll`

Обрабатывать входящие запросы к серверу. Эту function следует вызывать в цикле, чтобы обработать любой входящий запрос. Его максимальная продолжительность, в случае отсутствия полученного запроса, равна значению, установленному с помощью nmbs_set_read_timeout() (если не установлено значение < 0).

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `nmbs` | `@nmbs_t` | pointer на instance nmbs_t |

**Тип результата LMX:** `nmbs_error`.

```c
nmbs_error nmbs_server_poll ( nmbs_t * nmbs )
```

**Результат:** NMBS_ERROR_NONE в случае успеха, в противном случае — другие ошибки.

**Форма вызова [`nmbs_server_poll`](../net.lm2#L27879):**

```lm2
net\modbus\nanomodbus\nmbs_server_poll(input_nmbs)
```

**Реализация C:** [nanomodbus.c:1920](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.c&lang=ru#line-1920)

Источник: [nanomodbus.h:321](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=ru#line-321) · [Адаптер LMX: net.lm2:27870](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27870) · [nanomodbus.h:328](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=ru#line-328) · [Адаптер LMX: net.lm2:27870](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27870)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Википедия: Modbus](https://ru.wikipedia.org/wiki/Modbus) · [Исходник C: nanomodbus.h:328 (nanomodbus: nmbs_server_poll)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=ru#line-328) · [Адаптер LMX: net.lm2:27870](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27870)


<a id="method-capi_e5d2ecb1ab826809"></a>
## `nmbs_set_byte_timeout`

Установите timeout между приемом/передачей двух последовательных byte.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `nmbs` | `@nmbs_t` | pointer на instance nmbs_t |
| `timeout_ms` | `int32_t` | timeout в миллисекундах. Если < 0, timeout отключен. |

```c
void nmbs_set_byte_timeout ( nmbs_t * nmbs , int32_t timeout_ms )
```

**Нативный результат:** `void`.

**Форма вызова [`nmbs_set_byte_timeout`](../net.lm2#L27395):**

```lm2
net\modbus\nanomodbus\nmbs_set_byte_timeout(input_nmbs input_timeout_ms)
```

**Реализация C:** [nanomodbus.c:257](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.c&lang=ru#line-257)

Источник: [nanomodbus.h:287](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=ru#line-287) · [Адаптер LMX: net.lm2:27388](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27388) · [nanomodbus.h:291](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=ru#line-291) · [Адаптер LMX: net.lm2:27388](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27388)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Modbus](https://ru.wikipedia.org/wiki/Modbus) · [Исходник C: nanomodbus.h:291 (nanomodbus: nmbs_set_byte_timeout)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=ru#line-291) · [Адаптер LMX: net.lm2:27388](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27388)


<a id="method-capi_ef6d0e3a2b01d6ec"></a>
## `nmbs_set_callbacks_arg`

Установите pointer на argument пользовательских данных, передаваемый в callback запроса сервера.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `nmbs` | `@nmbs_t` | pointer на instance nmbs_t |
| `arg` | `@` | argument пользовательских данных |

```c
void nmbs_set_callbacks_arg ( nmbs_t * nmbs , void * arg )
```

**Нативный результат:** `void`.

**Форма вызова [`nmbs_set_callbacks_arg`](../net.lm2#L27416):**

```lm2
net\modbus\nanomodbus\nmbs_set_callbacks_arg(input_nmbs input_arg)
```

**Реализация C:** [nanomodbus.c:1954](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.c&lang=ru#line-1954)

Источник: [nanomodbus.h:330](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=ru#line-330) · [Адаптер LMX: net.lm2:27409](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27409) · [nanomodbus.h:334](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=ru#line-334) · [Адаптер LMX: net.lm2:27409](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27409)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Modbus](https://ru.wikipedia.org/wiki/Modbus) · [Исходник C: nanomodbus.h:334 (nanomodbus: nmbs_set_callbacks_arg)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=ru#line-334) · [Адаптер LMX: net.lm2:27409](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27409)


<a id="method-capi_9843b2b70f975cfa"></a>
## `nmbs_set_destination_rtu_address`

Установите адрес сервера-получателя следующего запроса на транспорте RTU.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `nmbs` | `@nmbs_t` | pointer на instance nmbs_t |
| `address` | `uint8_t` | адрес сервера |

```c
void nmbs_set_destination_rtu_address ( nmbs_t * nmbs , uint8_t address )
```

**Нативный результат:** `void`.

**Форма вызова [`nmbs_set_destination_rtu_address`](../net.lm2#L27691):**

```lm2
net\modbus\nanomodbus\nmbs_set_destination_rtu_address(input_nmbs input_address)
```

**Реализация C:** [nanomodbus.c:271](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.c&lang=ru#line-271)

Источник: [nanomodbus.h:346](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=ru#line-346) · [Адаптер LMX: net.lm2:27684](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27684) · [nanomodbus.h:350](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=ru#line-350) · [Адаптер LMX: net.lm2:27684](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27684)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Modbus](https://ru.wikipedia.org/wiki/Modbus) · [Исходник C: nanomodbus.h:350 (nanomodbus: nmbs_set_destination_rtu_address)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=ru#line-350) · [Адаптер LMX: net.lm2:27684](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27684)


<a id="method-capi_c0fef3744b773109"></a>
## `nmbs_set_platform_arg`

Установите pointer на argument пользовательских данных, передаваемый function платформы.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `nmbs` | `@nmbs_t` | pointer на instance nmbs_t |
| `arg` | `@` | argument пользовательских данных |

```c
void nmbs_set_platform_arg ( nmbs_t * nmbs , void * arg )
```

**Нативный результат:** `void`.

**Форма вызова [`nmbs_set_platform_arg`](../net.lm2#L27423):**

```lm2
net\modbus\nanomodbus\nmbs_set_platform_arg(input_nmbs input_arg)
```

**Реализация C:** [nanomodbus.c:276](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.c&lang=ru#line-276)

Источник: [nanomodbus.h:298](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=ru#line-298) · [Адаптер LMX: net.lm2:27409](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27409) · [nanomodbus.h:302](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=ru#line-302) · [Адаптер LMX: net.lm2:27409](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27409)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Modbus](https://ru.wikipedia.org/wiki/Modbus) · [Исходник C: nanomodbus.h:302 (nanomodbus: nmbs_set_platform_arg)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=ru#line-302) · [Адаптер LMX: net.lm2:27409](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27409)


<a id="method-capi_649c240b0b841837"></a>
## `nmbs_set_read_timeout`

Установите timeout запроса/ответа. Если целевой instance является сервером, устанавливает timeout function nmbs_server_poll(). Если целевой instance является клиентом, устанавливает timeout ответа после отправки запроса. В случае timeout вызванный method вернет NMBS_ERROR_TIMEOUT.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `nmbs` | `@nmbs_t` | pointer на instance nmbs_t |
| `timeout_ms` | `int32_t` | timeout в миллисекундах. Если < 0, timeout отключен. |

```c
void nmbs_set_read_timeout ( nmbs_t * nmbs , int32_t timeout_ms )
```

**Нативный результат:** `void`.

**Форма вызова [`nmbs_set_read_timeout`](../net.lm2#L27404):**

```lm2
net\modbus\nanomodbus\nmbs_set_read_timeout(input_nmbs input_timeout_ms)
```

**Реализация C:** [nanomodbus.c:252](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.c&lang=ru#line-252)

Источник: [nanomodbus.h:278](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=ru#line-278) · [Адаптер LMX: net.lm2:27388](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27388) · [nanomodbus.h:285](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=ru#line-285) · [Адаптер LMX: net.lm2:27388](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27388)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Modbus](https://ru.wikipedia.org/wiki/Modbus) · [Исходник C: nanomodbus.h:285 (nanomodbus: nmbs_set_read_timeout)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=ru#line-285) · [Адаптер LMX: net.lm2:27388](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27388)


<a id="method-capi_3ba89788dff69a56"></a>
## `nmbs_strerror`

Преобразование nmbs_error в string

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `error` | `nmbs_error` | ошибка, которую нужно преобразовать |

**Тип результата LMX:** `const: @char`.

```c
const char * nmbs_strerror ( nmbs_error error )
```

**Результат:** строковое представление ошибки

**Форма вызова [`nmbs_strerror`](../net.lm2#L27821):**

```lm2
net\modbus\nanomodbus\nmbs_strerror(input_error)
```

<a id="worked-capi_3ba89788dff69a56"></a>
**Пример на LMX · `nmbs_strerror`**

Сохраним адрес, возвращённый `nmbs_strerror`, и проверим его перед обращением к данным.

```lm2
const: @char: address := net\modbus\nanomodbus\nmbs_strerror(givenError)
int: hasAddress := address != 0
```

Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

**Реализация C:** [nanomodbus.c:2418](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.c&lang=ru#line-2418)

Источник: [nanomodbus.h:549](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=ru#line-549) · [Адаптер LMX: net.lm2:27814](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27814) · [nanomodbus.h:554](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=ru#line-554) · [Адаптер LMX: net.lm2:27814](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27814)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Modbus](https://ru.wikipedia.org/wiki/Modbus) · [Исходник C: nanomodbus.h:554 (nanomodbus: nmbs_strerror)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=ru#line-554) · [Адаптер LMX: net.lm2:27814](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27814)


<a id="method-capi_79551df3b5374d3f"></a>
## `nmbs_write_file_record`

Отправьте FC 21 (0x15) Запись файла.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `nmbs` | `@nmbs_t` | pointer на instance nmbs_t |
| `file_number` | `uint16_t` | номер файла (от 1 до 65535) |
| `record_number` | `uint16_t` | номер record из файла (от 0000 до 9999) |
| `registers` | `const: @uint16_t` | array регистров для записи |
| `count` | `uint16_t` | количество регистров |

**Тип результата LMX:** `nmbs_error`.

```c
nmbs_error nmbs_write_file_record ( nmbs_t * nmbs , uint16_t file_number , uint16_t record_number , const uint16_t * registers , uint16_t count )
```

**Результат:** NMBS_ERROR_NONE в случае успеха, в противном случае — другие ошибки.

**Форма вызова [`nmbs_write_file_record`](../net.lm2#L27578):**

```lm2
net\modbus\nanomodbus\nmbs_write_file_record(input_nmbs input_file_number input_record_number input_registers input_count)
```

**Реализация C:** [nanomodbus.c:2171](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.c&lang=ru#line-2171)

Источник: [nanomodbus.h:442](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=ru#line-442) · [Адаптер LMX: net.lm2:27564](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27564) · [nanomodbus.h:451](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=ru#line-451) · [Адаптер LMX: net.lm2:27564](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27564)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Modbus](https://ru.wikipedia.org/wiki/Modbus) · [Исходник C: nanomodbus.h:451 (nanomodbus: nmbs_write_file_record)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=ru#line-451) · [Адаптер LMX: net.lm2:27564](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27564)


<a id="method-capi_5869c1097fc90d25"></a>
## `nmbs_write_multiple_coils`

Отправьте FC 15 (0x0F) Запишите несколько катушек

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `nmbs` | `@nmbs_t` | pointer на instance nmbs_t |
| `address` | `uint16_t` | начальный адрес |
| `quantity` | `uint16_t` | количество катушек |
| `coils` | `const: nmbs_bitfield` | битовое поле значений катушек |

**Тип результата LMX:** `nmbs_error`.

```c
nmbs_error nmbs_write_multiple_coils ( nmbs_t * nmbs , uint16_t address , uint16_t quantity , const nmbs_bitfield coils )
```

**Результат:** NMBS_ERROR_NONE в случае успеха, в противном случае — другие ошибки.

**Форма вызова [`nmbs_write_multiple_coils`](../net.lm2#L27542):**

```lm2
net\modbus\nanomodbus\nmbs_write_multiple_coils(input_nmbs input_address input_quantity input_coils)
```

**Реализация C:** [nanomodbus.c:2073](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.c&lang=ru#line-2073)

Источник: [nanomodbus.h:410](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=ru#line-410) · [Адаптер LMX: net.lm2:27530](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27530) · [nanomodbus.h:418](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=ru#line-418) · [Адаптер LMX: net.lm2:27530](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27530)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Modbus](https://ru.wikipedia.org/wiki/Modbus) · [Исходник C: nanomodbus.h:418 (nanomodbus: nmbs_write_multiple_coils)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=ru#line-418) · [Адаптер LMX: net.lm2:27530](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27530)


<a id="method-capi_d598ed73619d0437"></a>
## `nmbs_write_multiple_registers`

Отправьте FC 16 (0x10) Запишите несколько регистров

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `nmbs` | `@nmbs_t` | pointer на instance nmbs_t |
| `address` | `uint16_t` | начальный адрес |
| `quantity` | `uint16_t` | количество регистров |
| `registers` | `const: @uint16_t` | array значений регистров |

**Тип результата LMX:** `nmbs_error`.

```c
nmbs_error nmbs_write_multiple_registers ( nmbs_t * nmbs , uint16_t address , uint16_t quantity , const uint16_t * registers )
```

**Результат:** NMBS_ERROR_NONE в случае успеха, в противном случае — другие ошибки.

**Форма вызова [`nmbs_write_multiple_registers`](../net.lm2#L27559):**

```lm2
net\modbus\nanomodbus\nmbs_write_multiple_registers(input_nmbs input_address input_quantity input_registers)
```

**Реализация C:** [nanomodbus.c:2107](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.c&lang=ru#line-2107)

Источник: [nanomodbus.h:420](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=ru#line-420) · [Адаптер LMX: net.lm2:27547](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27547) · [nanomodbus.h:428](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=ru#line-428) · [Адаптер LMX: net.lm2:27547](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27547)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Modbus](https://ru.wikipedia.org/wiki/Modbus) · [Исходник C: nanomodbus.h:428 (nanomodbus: nmbs_write_multiple_registers)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=ru#line-428) · [Адаптер LMX: net.lm2:27547](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27547)


<a id="method-capi_429f92611ca5076b"></a>
## `nmbs_write_single_coil`

Отправьте FC 05 (0x05) запрос на запись одной катушки.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `nmbs` | `@nmbs_t` | pointer на instance nmbs_t |
| `address` | `uint16_t` | адрес катушки |
| `value` | `native_bool` | значение катушки |

**Тип результата LMX:** `nmbs_error`.

```c
nmbs_error nmbs_write_single_coil ( nmbs_t * nmbs , uint16_t address , bool value )
```

**Результат:** NMBS_ERROR_NONE в случае успеха, в противном случае — другие ошибки.

**Форма вызова [`nmbs_write_single_coil`](../net.lm2#L27510):**

```lm2
net\modbus\nanomodbus\nmbs_write_single_coil(input_nmbs input_address input_value)
```

<a id="worked-capi_429f92611ca5076b"></a>
**Пример на LMX · `nmbs_write_single_coil`**

Соберём входные данные для `nmbs_write_single_coil` в одном описании метода.

```lm2
ReadNmbsWriteSingleCoil:
    @net\modbus\nanomodbus\nmbs_t: nmbs
    uint16_t: address
    native_bool: givenValue
    return: net\modbus\nanomodbus\nmbs_error
    run:
        return: net\modbus\nanomodbus\nmbs_write_single_coil(nmbs address givenValue)
```

При вызове `run` получим значение типа `nmbs_error`. Его можно передать следующему методу с таким же типом входа.

**Реализация C:** [nanomodbus.c:2031](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.c&lang=ru#line-2031)

Источник: [nanomodbus.h:392](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=ru#line-392) · [Адаптер LMX: net.lm2:27499](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27499) · [nanomodbus.h:399](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=ru#line-399) · [Адаптер LMX: net.lm2:27499](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27499)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Modbus](https://ru.wikipedia.org/wiki/Modbus) · [Исходник C: nanomodbus.h:399 (nanomodbus: nmbs_write_single_coil)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=ru#line-399) · [Адаптер LMX: net.lm2:27499](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27499)


<a id="method-capi_9660b78995c131cb"></a>
## `nmbs_write_single_register`

Отправьте FC 06 (0x06) запрос на запись одного регистра.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `nmbs` | `@nmbs_t` | pointer на instance nmbs_t |
| `address` | `uint16_t` | адрес регистрации |
| `value` | `uint16_t` | регистровое значение |

**Тип результата LMX:** `nmbs_error`.

```c
nmbs_error nmbs_write_single_register ( nmbs_t * nmbs , uint16_t address , uint16_t value )
```

**Результат:** NMBS_ERROR_NONE в случае успеха, в противном случае — другие ошибки.

**Форма вызова [`nmbs_write_single_register`](../net.lm2#L27525):**

```lm2
net\modbus\nanomodbus\nmbs_write_single_register(input_nmbs input_address input_value)
```

**Реализация C:** [nanomodbus.c:2053](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.c&lang=ru#line-2053)

Источник: [nanomodbus.h:401](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=ru#line-401) · [Адаптер LMX: net.lm2:27515](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27515) · [nanomodbus.h:408](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=ru#line-408) · [Адаптер LMX: net.lm2:27515](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27515)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Modbus](https://ru.wikipedia.org/wiki/Modbus) · [Исходник C: nanomodbus.h:408 (nanomodbus: nmbs_write_single_register)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=ru#line-408) · [Адаптер LMX: net.lm2:27515](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27515)
