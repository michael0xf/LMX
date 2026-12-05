# Обмен данными Modbus

Обмен данными Modbus — библиотека nanoMODBUS.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `net\modbus`.

Modbus обращается к битам и регистрам устройства по адресу и номеру функции. Выберите транспорт и адрес узла, затем задайте диапазон чтения или записи. Параметры ожидания и контрольная сумма относятся к обмену, а не к значению регистра.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| nanoMODBUS | [Справка](../../docs/core_catalog/bindings/control_extra_nanomodbus.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/control_extra_nanomodbus.lm3) | Клиентские и серверные операции Modbus RTU/TCP с транспортными функциями приложения. |

## Содержание

- [Чтение регистров и битов](#purpose-read)
- [Запись регистров и битов](#purpose-write)
- [Соединение, адресация и параметры](#purpose-connection)

<a id="purpose-read"></a>
## Чтение регистров и битов

Укажите начальный адрес и число элементов; ответ возвращает значения выбранного диапазона.

| Аргументы | Назначение и применение |
| --- | --- |
| `nmbs`, `address`, `quantity`, `read_address`, `read_quantity`, `write_address`, `write_quantity` | Nmbs — клиент Modbus. Address и quantity задают первый bit/register и количество. Read_write_registers отдельно задаёт диапазон чтения и диапазон записи. |
| `coils_out`, `inputs_out`, `registers_out`, `registers`, `file_number`, `record_number`, `count` | Read заполняет выходной bitfield или массив 16-битных registers; у read_write_registers registers — вход записи. File_number/record_number выбирает запись файла, count — число 16-битных регистров. |
| `object_id`, `object_id_start`, `buffer`, `buffer_length`, `vendor_name`, `product_code`, `major_minor_revision`, `buffers_length`, `vendor_url`, `product_name`, `model_name`, `user_application_name` | Идентификация читает выбранные Object IDs и записывает строки в выходные буферы; buffer_length/buffers_length задаёт ёмкость каждой строки в байтах. |
| `ids`, `buffers`, `ids_length`, `objects_count_out` | Extended заполняет массив IDs и соответствующие буферы строк. Ids_length — ёмкость массивов в элементах; objects_count_out получает число возвращённых объектов. |
| `data_out`, `data_out_len`, `timeout_ms` | Raw response записывает data_out_len байтов в data_out. Timeout_ms задаёт ожидание ответа в миллисекундах. |

- [`net\modbus\nmbs_read_coils`](../../docs/core_catalog/bindings/control_extra_nanomodbus.lm3#L321) — Отправить Modbus FC 01 (0x01): чтение дискретных выходов.
- [`net\modbus\nmbs_read_device_identification`](../../docs/core_catalog/bindings/control_extra_nanomodbus.lm3#L336) — Отправить Modbus FC 43 / 14 (0x2B / 0x0E) для чтения одного идентификатора объекта устройства; код Read Device ID — 4.
- [`net\modbus\nmbs_read_device_identification_basic`](../../docs/core_catalog/bindings/control_extra_nanomodbus.lm3#L351) — Отправить Modbus FC 43 / 14 (0x2B / 0x0E) для чтения всех базовых идентификаторов объектов устройства; код Read Device ID — 1.
- [`net\modbus\nmbs_read_device_identification_extended`](../../docs/core_catalog/bindings/control_extra_nanomodbus.lm3#L367) — Отправить Modbus FC 43 / 14 (0x2B / 0x0E) для чтения всех расширенных идентификаторов объектов устройства; код Read Device ID — 3.
- [`net\modbus\nmbs_read_device_identification_regular`](../../docs/core_catalog/bindings/control_extra_nanomodbus.lm3#L385) — Отправить Modbus FC 43 / 14 (0x2B / 0x0E) для чтения всех обычных идентификаторов объектов устройства; код Read Device ID — 2.
- [`net\modbus\nmbs_read_discrete_inputs`](../../docs/core_catalog/bindings/control_extra_nanomodbus.lm3#L402) — Отправить Modbus FC 02 (0x02): чтение дискретных входов.
- [`net\modbus\nmbs_read_file_record`](../../docs/core_catalog/bindings/control_extra_nanomodbus.lm3#L417) — Отправить Modbus FC 20 (0x14): чтение записи файла.
- [`net\modbus\nmbs_read_holding_registers`](../../docs/core_catalog/bindings/control_extra_nanomodbus.lm3#L433) — Отправить Modbus FC 03 (0x03): чтение регистров хранения.
- [`net\modbus\nmbs_read_input_registers`](../../docs/core_catalog/bindings/control_extra_nanomodbus.lm3#L448) — Отправить Modbus FC 04 (0x04): чтение входных регистров.
- [`net\modbus\nmbs_read_write_registers`](../../docs/core_catalog/bindings/control_extra_nanomodbus.lm3#L463) — Отправить Modbus FC 23 (0x17): чтение и запись нескольких регистров.
- [`net\modbus\nmbs_receive_raw_pdu_response`](../../docs/core_catalog/bindings/control_extra_nanomodbus.lm3#L481) — Принять сырой ответ Modbus PDU.
- [`net\modbus\nmbs_set_read_timeout`](../../docs/core_catalog/bindings/control_extra_nanomodbus.lm3#L589) — Задать тайм-аут запроса и ответа.

<a id="purpose-write"></a>
## Запись регистров и битов

Запись передаёт адрес назначения и одно значение либо диапазон значений.

| Аргументы | Назначение и применение |
| --- | --- |
| `nmbs`, `address`, `quantity`, `file_number`, `record_number`, `count` | Nmbs — клиент. Address/quantity выбирает диапазон coils/registers; file_number/record_number — запись файла с count 16-битными регистрами. |
| `coils`, `registers`, `value`, `fc`, `data`, `data_len` | Coils/registers — входные значения, value — одно значение. Raw PDU передаёт function code fc и data_len байтов data. |

- [`net\modbus\nmbs_send_raw_pdu`](../../docs/core_catalog/bindings/control_extra_nanomodbus.lm3#L495) — Отправить сырой Modbus PDU.
- [`net\modbus\nmbs_write_file_record`](../../docs/core_catalog/bindings/control_extra_nanomodbus.lm3#L614) — Отправить Modbus FC 21 (0x15): записать файловую запись.
- [`net\modbus\nmbs_write_multiple_coils`](../../docs/core_catalog/bindings/control_extra_nanomodbus.lm3#L630) — Отправить Modbus FC 15 (0x0F): запись нескольких дискретных выходов.
- [`net\modbus\nmbs_write_multiple_registers`](../../docs/core_catalog/bindings/control_extra_nanomodbus.lm3#L645) — Отправить Modbus FC 16 (0x10): запись нескольких регистров.
- [`net\modbus\nmbs_write_single_coil`](../../docs/core_catalog/bindings/control_extra_nanomodbus.lm3#L660) — Отправить Modbus FC 05 (0x05): запись одного дискретного выхода.
- [`net\modbus\nmbs_write_single_register`](../../docs/core_catalog/bindings/control_extra_nanomodbus.lm3#L674) — Отправить Modbus FC 06 (0x06): запись одного регистра.

<a id="purpose-connection"></a>
## Соединение, адресация и параметры

Контекст связывает transport callback, адрес узла и параметры ожидания.

| Аргументы | Назначение и применение |
| --- | --- |
| `nmbs`, `platform_conf`, `callbacks`, `arg` | Nmbs хранит состояние клиента/сервера. Platform_conf задаёт транспортные callbacks, callbacks — обработчики сервера. Create инициализирует соответствующий объект; arg связывает пользовательские данные с выбранным набором callbacks. |
| `address_rtu`, `address`, `timeout_ms` | Address_rtu задаёт RTU unit сервера; address у set_destination_rtu_address — адрес удалённого RTU unit. Timeout_ms ограничивает ожидание следующего байта в миллисекундах. |
| `data`, `length`, `error` | Crc_calc читает length байтов data; error выбирает сообщение strerror. |

- [`net\modbus\nmbs_callbacks_create`](../../docs/core_catalog/bindings/control_extra_nanomodbus.lm3#L270) — Создать структуру `nmbs_callbacks`.
- [`net\modbus\nmbs_client_create`](../../docs/core_catalog/bindings/control_extra_nanomodbus.lm3#L282) — Создать клиента Modbus.
- [`net\modbus\nmbs_crc_calc`](../../docs/core_catalog/bindings/control_extra_nanomodbus.lm3#L295) — Вычислить Modbus CRC данных.
- [`net\modbus\nmbs_platform_conf_create`](../../docs/core_catalog/bindings/control_extra_nanomodbus.lm3#L309) — Создать структуру `nmbs_platform_conf`.
- [`net\modbus\nmbs_server_create`](../../docs/core_catalog/bindings/control_extra_nanomodbus.lm3#L510) — Создать сервер Modbus.
- [`net\modbus\nmbs_server_poll`](../../docs/core_catalog/bindings/control_extra_nanomodbus.lm3#L525) — Обработать входящие запросы к серверу.
- [`net\modbus\nmbs_set_byte_timeout`](../../docs/core_catalog/bindings/control_extra_nanomodbus.lm3#L537) — Задать тайм-аут между приёмом или передачей двух последовательных байтов.
- [`net\modbus\nmbs_set_callbacks_arg`](../../docs/core_catalog/bindings/control_extra_nanomodbus.lm3#L550) — Задать указатель пользовательских данных, передаваемый callback запросов сервера.
- [`net\modbus\nmbs_set_destination_rtu_address`](../../docs/core_catalog/bindings/control_extra_nanomodbus.lm3#L563) — Задать адрес сервера-получателя следующего запроса на транспорте RTU.
- [`net\modbus\nmbs_set_platform_arg`](../../docs/core_catalog/bindings/control_extra_nanomodbus.lm3#L576) — Задать указатель пользовательских данных, передаваемый платформенным функциям.
- [`net\modbus\nmbs_strerror`](../../docs/core_catalog/bindings/control_extra_nanomodbus.lm3#L602) — Преобразовать `nmbs_error` в строку.

<a id="example-capi_bce7824b23c58671"></a>
### Пример: `net\modbus\nmbs_crc_calc`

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
| `data` | `"123456789"` — Доступный для чтения входной буфер из девяти ASCII-байтов. |
| `length` | `9` — Длина входа в байтах без завершающего символа. |
| `arg` | `0` — Неиспользуемый нативный указатель пользовательских данных. |

В проверке примера ожидается: `14155`.

[Пример на LMX](../../docs/core_catalog/bindings/control_extra_nanomodbus.help.lmx#L52) · [Тест на LMX](../../docs/core_catalog/bindings/control_extra_nanomodbus.help.lmx#L69)


[Все группы операторов](../operators.ru.md)
