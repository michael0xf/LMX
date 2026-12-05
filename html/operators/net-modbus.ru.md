# Обмен данными Modbus

Обмен данными Modbus — библиотека nanoMODBUS.

[Все группы операторов](../operators.ru.md)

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

- `net\modbus\nmbs_read_coils` — Отправить Modbus FC 01 (0x01): чтение дискретных выходов.
- `net\modbus\nmbs_read_device_identification` — Отправить Modbus FC 43 / 14 (0x2B / 0x0E) для чтения одного идентификатора объекта устройства; код Read Device ID — 4.
- `net\modbus\nmbs_read_device_identification_basic` — Отправить Modbus FC 43 / 14 (0x2B / 0x0E) для чтения всех базовых идентификаторов объектов устройства; код Read Device ID — 1.
- `net\modbus\nmbs_read_device_identification_extended` — Отправить Modbus FC 43 / 14 (0x2B / 0x0E) для чтения всех расширенных идентификаторов объектов устройства; код Read Device ID — 3.
- `net\modbus\nmbs_read_device_identification_regular` — Отправить Modbus FC 43 / 14 (0x2B / 0x0E) для чтения всех обычных идентификаторов объектов устройства; код Read Device ID — 2.
- `net\modbus\nmbs_read_discrete_inputs` — Отправить Modbus FC 02 (0x02): чтение дискретных входов.
- `net\modbus\nmbs_read_file_record` — Отправить Modbus FC 20 (0x14): чтение записи файла.
- `net\modbus\nmbs_read_holding_registers` — Отправить Modbus FC 03 (0x03): чтение регистров хранения.
- `net\modbus\nmbs_read_input_registers` — Отправить Modbus FC 04 (0x04): чтение входных регистров.
- `net\modbus\nmbs_read_write_registers` — Отправить Modbus FC 23 (0x17): чтение и запись нескольких регистров.
- `net\modbus\nmbs_receive_raw_pdu_response` — Принять сырой ответ Modbus PDU.
- `net\modbus\nmbs_set_read_timeout` — Задать тайм-аут запроса и ответа.

<a id="purpose-write"></a>
## Запись регистров и битов

Запись передаёт адрес назначения и одно значение либо диапазон значений.

- `net\modbus\nmbs_send_raw_pdu` — Отправить сырой Modbus PDU.
- `net\modbus\nmbs_write_file_record` — Отправить Modbus FC 21 (0x15): записать файловую запись.
- `net\modbus\nmbs_write_multiple_coils` — Отправить Modbus FC 15 (0x0F): запись нескольких дискретных выходов.
- `net\modbus\nmbs_write_multiple_registers` — Отправить Modbus FC 16 (0x10): запись нескольких регистров.
- `net\modbus\nmbs_write_single_coil` — Отправить Modbus FC 05 (0x05): запись одного дискретного выхода.
- `net\modbus\nmbs_write_single_register` — Отправить Modbus FC 06 (0x06): запись одного регистра.

<a id="purpose-connection"></a>
## Соединение, адресация и параметры

Контекст связывает transport callback, адрес узла и параметры ожидания.

- `net\modbus\nmbs_callbacks_create` — Создать структуру `nmbs_callbacks`.
- `net\modbus\nmbs_client_create` — Создать клиента Modbus.
- `net\modbus\nmbs_crc_calc` — Вычислить Modbus CRC данных.
- `net\modbus\nmbs_platform_conf_create` — Создать структуру `nmbs_platform_conf`.
- `net\modbus\nmbs_server_create` — Создать сервер Modbus.
- `net\modbus\nmbs_server_poll` — Обработать входящие запросы к серверу.
- `net\modbus\nmbs_set_byte_timeout` — Задать тайм-аут между приёмом или передачей двух последовательных байтов.
- `net\modbus\nmbs_set_callbacks_arg` — Задать указатель пользовательских данных, передаваемый callback запросов сервера.
- `net\modbus\nmbs_set_destination_rtu_address` — Задать адрес сервера-получателя следующего запроса на транспорте RTU.
- `net\modbus\nmbs_set_platform_arg` — Задать указатель пользовательских данных, передаваемый платформенным функциям.
- `net\modbus\nmbs_strerror` — Преобразовать `nmbs_error` в строку.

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
