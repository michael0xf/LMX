# Обмен данными Modbus

Обмен данными Modbus — библиотека nanoMODBUS.

[Все группы операторов](../operators.ru.md)

Группа: `net\modbus`.

| Библиотека | Справка | Адаптеры | Каталог |
| --- | --- | --- | --- |
| nanoMODBUS | [Справка](../../docs/core_catalog/bindings/control_extra_nanomodbus.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/control_extra_nanomodbus.lm3) | [Каталог](../../docs/core_catalog/catalog/control_extra_nanomodbus.lmx) |

## Содержание

- [Чтение регистров и битов](#purpose-read)
- [Запись регистров и битов](#purpose-write)
- [Соединение, адресация и параметры](#purpose-connection)

<a id="purpose-read"></a>
## Чтение регистров и битов

- [`net\modbus\nmbs_read_coils`](../../docs/core_catalog/catalog/control_extra_nanomodbus.lmx#L55) — Отправить Modbus FC 01 (0x01): чтение дискретных выходов.
- [`net\modbus\nmbs_read_device_identification`](../../docs/core_catalog/catalog/control_extra_nanomodbus.lmx#L56) — Отправить Modbus FC 43 / 14 (0x2B / 0x0E) для чтения одного идентификатора объекта устройства; код Read Device ID — 4.
- [`net\modbus\nmbs_read_device_identification_basic`](../../docs/core_catalog/catalog/control_extra_nanomodbus.lmx#L57) — Отправить Modbus FC 43 / 14 (0x2B / 0x0E) для чтения всех базовых идентификаторов объектов устройства; код Read Device ID — 1.
- [`net\modbus\nmbs_read_device_identification_extended`](../../docs/core_catalog/catalog/control_extra_nanomodbus.lmx#L58) — Отправить Modbus FC 43 / 14 (0x2B / 0x0E) для чтения всех расширенных идентификаторов объектов устройства; код Read Device ID — 3.
- [`net\modbus\nmbs_read_device_identification_regular`](../../docs/core_catalog/catalog/control_extra_nanomodbus.lmx#L59) — Отправить Modbus FC 43 / 14 (0x2B / 0x0E) для чтения всех обычных идентификаторов объектов устройства; код Read Device ID — 2.
- [`net\modbus\nmbs_read_discrete_inputs`](../../docs/core_catalog/catalog/control_extra_nanomodbus.lmx#L60) — Отправить Modbus FC 02 (0x02): чтение дискретных входов.
- [`net\modbus\nmbs_read_file_record`](../../docs/core_catalog/catalog/control_extra_nanomodbus.lmx#L61) — Отправить Modbus FC 20 (0x14): чтение записи файла.
- [`net\modbus\nmbs_read_holding_registers`](../../docs/core_catalog/catalog/control_extra_nanomodbus.lmx#L62) — Отправить Modbus FC 03 (0x03): чтение регистров хранения.
- [`net\modbus\nmbs_read_input_registers`](../../docs/core_catalog/catalog/control_extra_nanomodbus.lmx#L63) — Отправить Modbus FC 04 (0x04): чтение входных регистров.
- [`net\modbus\nmbs_read_write_registers`](../../docs/core_catalog/catalog/control_extra_nanomodbus.lmx#L64) — Отправить Modbus FC 23 (0x17): чтение и запись нескольких регистров.
- [`net\modbus\nmbs_receive_raw_pdu_response`](../../docs/core_catalog/catalog/control_extra_nanomodbus.lmx#L65) — Принять сырой ответ Modbus PDU.
- [`net\modbus\nmbs_set_read_timeout`](../../docs/core_catalog/catalog/control_extra_nanomodbus.lmx#L73) — Задать тайм-аут запроса и ответа.

<a id="purpose-write"></a>
## Запись регистров и битов

- [`net\modbus\nmbs_send_raw_pdu`](../../docs/core_catalog/catalog/control_extra_nanomodbus.lmx#L66) — Отправить сырой Modbus PDU.
- [`net\modbus\nmbs_write_file_record`](../../docs/core_catalog/catalog/control_extra_nanomodbus.lmx#L75) — Отправить Modbus FC 21 (0x15): записать файловую запись.
- [`net\modbus\nmbs_write_multiple_coils`](../../docs/core_catalog/catalog/control_extra_nanomodbus.lmx#L76) — Отправить Modbus FC 15 (0x0F): запись нескольких дискретных выходов.
- [`net\modbus\nmbs_write_multiple_registers`](../../docs/core_catalog/catalog/control_extra_nanomodbus.lmx#L77) — Отправить Modbus FC 16 (0x10): запись нескольких регистров.
- [`net\modbus\nmbs_write_single_coil`](../../docs/core_catalog/catalog/control_extra_nanomodbus.lmx#L78) — Отправить Modbus FC 05 (0x05): запись одного дискретного выхода.
- [`net\modbus\nmbs_write_single_register`](../../docs/core_catalog/catalog/control_extra_nanomodbus.lmx#L79) — Отправить Modbus FC 06 (0x06): запись одного регистра.

<a id="purpose-connection"></a>
## Соединение, адресация и параметры

- [`net\modbus\nmbs_callbacks_create`](../../docs/core_catalog/catalog/control_extra_nanomodbus.lmx#L50) — Создать структуру `nmbs_callbacks`.
- [`net\modbus\nmbs_client_create`](../../docs/core_catalog/catalog/control_extra_nanomodbus.lmx#L51) — Создать клиента Modbus.
- [`net\modbus\nmbs_crc_calc`](../../docs/core_catalog/catalog/control_extra_nanomodbus.lmx#L52) — Вычислить Modbus CRC данных.
- [`net\modbus\nmbs_platform_conf_create`](../../docs/core_catalog/catalog/control_extra_nanomodbus.lmx#L54) — Создать структуру `nmbs_platform_conf`.
- [`net\modbus\nmbs_server_create`](../../docs/core_catalog/catalog/control_extra_nanomodbus.lmx#L67) — Создать сервер Modbus.
- [`net\modbus\nmbs_server_poll`](../../docs/core_catalog/catalog/control_extra_nanomodbus.lmx#L68) — Обработать входящие запросы к серверу.
- [`net\modbus\nmbs_set_byte_timeout`](../../docs/core_catalog/catalog/control_extra_nanomodbus.lmx#L69) — Задать тайм-аут между приёмом или передачей двух последовательных байтов.
- [`net\modbus\nmbs_set_callbacks_arg`](../../docs/core_catalog/catalog/control_extra_nanomodbus.lmx#L70) — Задать указатель пользовательских данных, передаваемый callback запросов сервера.
- [`net\modbus\nmbs_set_destination_rtu_address`](../../docs/core_catalog/catalog/control_extra_nanomodbus.lmx#L71) — Задать адрес сервера-получателя следующего запроса на транспорте RTU.
- [`net\modbus\nmbs_set_platform_arg`](../../docs/core_catalog/catalog/control_extra_nanomodbus.lmx#L72) — Задать указатель пользовательских данных, передаваемый платформенным функциям.
- [`net\modbus\nmbs_strerror`](../../docs/core_catalog/catalog/control_extra_nanomodbus.lmx#L74) — Преобразовать `nmbs_error` в строку.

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

[Пример и проверка результата](../../docs/core_catalog/bindings/control_extra_nanomodbus.help.lmx)

[Все группы операторов](../operators.ru.md)
