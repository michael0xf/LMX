# Обмен данными Modbus

Обмен данными Modbus — библиотека nanoMODBUS.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `net\modbus`.

Modbus обращается к битам и регистрам устройства по адресу и номеру функции. Выберите транспорт и адрес узла, затем задайте диапазон чтения или записи. Параметры ожидания и контрольная сумма относятся к обмену, а не к значению регистра.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| nanoMODBUS | [Справка](../../docs/core_catalog/bindings/control_extra_nanomodbus.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/net.lm2#L22126) | Клиентские и серверные операции Modbus RTU/TCP с транспортными функциями приложения. |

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

- [`net\modbus\nmbs_read_coils`](../../docs/core_catalog/bindings/net.lm2#L22293)

  Отправьте FC 01 (0x01) запрос на чтение катушек.

  **Результат:** NMBS_ERROR_NONE в случае успеха, в противном случае — другие ошибки.

  **Форма вызова [`nmbs_read_coils`](../../docs/core_catalog/bindings/net.lm2#L22293):**

  ```lm2
  net\modbus\nanomodbus\nmbs_read_coils(input_nmbs input_address input_quantity input_coils_out)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [nanomodbus.h:352](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L352) · [nanomodbus.h:360](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L360)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_nanomodbus.ru.md#method-capi_6333411f696f30d9).

- [`net\modbus\nmbs_read_device_identification`](../../docs/core_catalog/bindings/net.lm2#L22477)

  Отправьте FC 43 / 14 (0x2B / 0x0E) Считайте идентификатор устройства, чтобы получить одно значение идентификатора object (прочитайте код устройства ID 4)

  **Результат:** NMBS_ERROR_NONE в случае успеха, в противном случае — другие ошибки.

  **Форма вызова [`nmbs_read_device_identification`](../../docs/core_catalog/bindings/net.lm2#L22477):**

  ```lm2
  net\modbus\nanomodbus\nmbs_read_device_identification(input_nmbs input_object_id input_buffer input_buffer_length)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [nanomodbus.h:510](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L510) · [nanomodbus.h:518](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L518)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_nanomodbus.ru.md#method-capi_16c74b04ce969c29).

- [`net\modbus\nmbs_read_device_identification_basic`](../../docs/core_catalog/bindings/net.lm2#L22534)

  Отправьте FC 43 / 14 (0x2B / 0x0E) Считайте идентификатор устройства, чтобы прочитать все значения идентификатора базового object (прочитайте код устройства ID 1)

  **Результат:** NMBS_ERROR_NONE в случае успеха, в противном случае — другие ошибки.

  **Форма вызова [`nmbs_read_device_identification_basic`](../../docs/core_catalog/bindings/net.lm2#L22534):**

  ```lm2
  net\modbus\nanomodbus\nmbs_read_device_identification_basic(input_nmbs input_vendor_name input_product_code input_major_minor_revision input_buffers_length)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [nanomodbus.h:469](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L469) · [nanomodbus.h:478](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L478)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_nanomodbus.ru.md#method-capi_ffb2855e26f471c4).

- [`net\modbus\nmbs_read_device_identification_extended`](../../docs/core_catalog/bindings/net.lm2#L22458)

  Отправьте FC 43 / 14 (0x2B / 0x0E) Считайте идентификатор устройства, чтобы прочитать все значения расширенного идентификатора object (прочитайте код устройства ID 3)

  **Результат:** NMBS_ERROR_NONE в случае успеха, NMBS_INVALID_ARGUMENT, если buffers_count меньше количества полученных идентификаторов object, в противном случае — другие ошибки.

  **Форма вызова [`nmbs_read_device_identification_extended`](../../docs/core_catalog/bindings/net.lm2#L22458):**

  ```lm2
  net\modbus\nanomodbus\nmbs_read_device_identification_extended(input_nmbs input_object_id_start input_ids input_buffers input_ids_length input_buffer_length input_objects_count_out)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [nanomodbus.h:494](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L494) · [nanomodbus.h:506](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L506)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_nanomodbus.ru.md#method-capi_78416b4a0135c0fb).

- [`net\modbus\nmbs_read_device_identification_regular`](../../docs/core_catalog/bindings/net.lm2#L22557)

  Отправьте FC 43 / 14 (0x2B / 0x0E) Считайте идентификатор устройства, чтобы прочитать все значения идентификатора обычного object (прочитайте код устройства ID 2)

  **Результат:** NMBS_ERROR_NONE в случае успеха, в противном случае — другие ошибки.

  **Форма вызова [`nmbs_read_device_identification_regular`](../../docs/core_catalog/bindings/net.lm2#L22557):**

  ```lm2
  net\modbus\nanomodbus\nmbs_read_device_identification_regular(input_nmbs input_vendor_url input_product_name input_model_name input_user_application_name input_buffers_length)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [nanomodbus.h:481](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L481) · [nanomodbus.h:491](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L491)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_nanomodbus.ru.md#method-capi_eaa752d188749f18).

- [`net\modbus\nmbs_read_discrete_inputs`](../../docs/core_catalog/bindings/net.lm2#L22310)

  Отправьте запрос FC 02 (0x02) Чтение дискретных входов

  **Результат:** NMBS_ERROR_NONE в случае успеха, в противном случае — другие ошибки.

  **Форма вызова [`nmbs_read_discrete_inputs`](../../docs/core_catalog/bindings/net.lm2#L22310):**

  ```lm2
  net\modbus\nanomodbus\nmbs_read_discrete_inputs(input_nmbs input_address input_quantity input_inputs_out)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [nanomodbus.h:362](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L362) · [nanomodbus.h:370](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L370)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_nanomodbus.ru.md#method-capi_896bc9e7db416b69).

- [`net\modbus\nmbs_read_file_record`](../../docs/core_catalog/bindings/net.lm2#L22358)

  Отправьте FC 20 (0x14) Чтение record файла.

  **Результат:** NMBS_ERROR_NONE в случае успеха, в противном случае — другие ошибки.

  **Форма вызова [`nmbs_read_file_record`](../../docs/core_catalog/bindings/net.lm2#L22358):**

  ```lm2
  net\modbus\nanomodbus\nmbs_read_file_record(input_nmbs input_file_number input_record_number input_registers input_count)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [nanomodbus.h:430](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L430) · [nanomodbus.h:439](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L439)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_nanomodbus.ru.md#method-capi_9e0077755d086aae).

- [`net\modbus\nmbs_read_holding_registers`](../../docs/core_catalog/bindings/net.lm2#L22328)

  Отправьте запрос FC 03 (0x03) на чтение регистров временного хранения.

  **Результат:** NMBS_ERROR_NONE в случае успеха, в противном случае — другие ошибки.

  **Форма вызова [`nmbs_read_holding_registers`](../../docs/core_catalog/bindings/net.lm2#L22328):**

  ```lm2
  net\modbus\nanomodbus\nmbs_read_holding_registers(input_nmbs input_address input_quantity input_registers_out)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [nanomodbus.h:372](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L372) · [nanomodbus.h:380](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L380)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_nanomodbus.ru.md#method-capi_3c2112b0822b51ca).

- [`net\modbus\nmbs_read_input_registers`](../../docs/core_catalog/bindings/net.lm2#L22338)

  Отправьте запрос FC 04 (0x04) на чтение входных регистров.

  **Результат:** NMBS_ERROR_NONE в случае успеха, в противном случае — другие ошибки.

  **Форма вызова [`nmbs_read_input_registers`](../../docs/core_catalog/bindings/net.lm2#L22338):**

  ```lm2
  net\modbus\nanomodbus\nmbs_read_input_registers(input_nmbs input_address input_quantity input_registers_out)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [nanomodbus.h:382](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L382) · [nanomodbus.h:390](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L390)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_nanomodbus.ru.md#method-capi_8743e02e095efe8b).

- [`net\modbus\nmbs_read_write_registers`](../../docs/core_catalog/bindings/net.lm2#L22382)

  Отправьте FC 23 (0x17) Чтение Запись нескольких регистров

  **Результат:** NMBS_ERROR_NONE в случае успеха, в противном случае — другие ошибки.

  **Форма вызова [`nmbs_read_write_registers`](../../docs/core_catalog/bindings/net.lm2#L22382):**

  ```lm2
  net\modbus\nanomodbus\nmbs_read_write_registers(input_nmbs input_read_address input_read_quantity input_registers_out input_write_address input_write_quantity input_registers)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [nanomodbus.h:454](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L454) · [nanomodbus.h:465](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L465)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_nanomodbus.ru.md#method-capi_14ee930cb1545d43).

- [`net\modbus\nmbs_receive_raw_pdu_response`](../../docs/core_catalog/bindings/net.lm2#L22513)

  Получите необработанный ответ Modbus PDU.

  **Результат:** NMBS_ERROR_NONE в случае успеха, в противном случае — другие ошибки.

  **Форма вызова [`nmbs_receive_raw_pdu_response`](../../docs/core_catalog/bindings/net.lm2#L22513):**

  ```lm2
  net\modbus\nanomodbus\nmbs_receive_raw_pdu_response(input_nmbs input_data_out input_data_out_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [nanomodbus.h:531](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L531) · [nanomodbus.h:538](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L538)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_nanomodbus.ru.md#method-capi_c6ee27c00e06ebbe).

- [`net\modbus\nmbs_set_read_timeout`](../../docs/core_catalog/bindings/net.lm2#L22172)

  Установите timeout запроса/ответа. Если целевой instance является сервером, устанавливает timeout function nmbs_server_poll(). Если целевой instance является клиентом, устанавливает timeout ответа после отправки запроса. В случае timeout вызванный method вернет NMBS_ERROR_TIMEOUT.

  **Форма вызова [`nmbs_set_read_timeout`](../../docs/core_catalog/bindings/net.lm2#L22172):**

  ```lm2
  net\modbus\nanomodbus\nmbs_set_read_timeout(input_nmbs input_timeout_ms)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [nanomodbus.h:278](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L278) · [nanomodbus.h:285](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L285)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_nanomodbus.ru.md#method-capi_649c240b0b841837).

<a id="purpose-write"></a>
## Запись регистров и битов

Запись передаёт адрес назначения и одно значение либо диапазон значений.

| Аргументы | Назначение и применение |
| --- | --- |
| `nmbs`, `address`, `quantity`, `file_number`, `record_number`, `count` | Nmbs — клиент. Address/quantity выбирает диапазон coils/registers; file_number/record_number — запись файла с count 16-битными регистрами. |
| `coils`, `registers`, `value`, `fc`, `data`, `data_len` | Coils/registers — входные значения, value — одно значение. Raw PDU передаёт function code fc и data_len байтов data. |

- [`net\modbus\nmbs_send_raw_pdu`](../../docs/core_catalog/bindings/net.lm2#L22412)

  Отправка необработанного сигнала Modbus PDU. CRC on RTU будет рассчитана и отправлена этой function.

  **Результат:** NMBS_ERROR_NONE в случае успеха, в противном случае — другие ошибки.

  **Форма вызова [`nmbs_send_raw_pdu`](../../docs/core_catalog/bindings/net.lm2#L22412):**

  ```lm2
  net\modbus\nanomodbus\nmbs_send_raw_pdu(input_nmbs input_fc input_data input_data_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [nanomodbus.h:520](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L520) · [nanomodbus.h:529](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L529)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_nanomodbus.ru.md#method-capi_0b3db436a56508fa).

- [`net\modbus\nmbs_write_file_record`](../../docs/core_catalog/bindings/net.lm2#L22257)

  Отправьте FC 21 (0x15) Запись файла.

  **Результат:** NMBS_ERROR_NONE в случае успеха, в противном случае — другие ошибки.

  **Форма вызова [`nmbs_write_file_record`](../../docs/core_catalog/bindings/net.lm2#L22257):**

  ```lm2
  net\modbus\nanomodbus\nmbs_write_file_record(input_nmbs input_file_number input_record_number input_registers input_count)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [nanomodbus.h:442](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L442) · [nanomodbus.h:451](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L451)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_nanomodbus.ru.md#method-capi_79551df3b5374d3f).

- [`net\modbus\nmbs_write_multiple_coils`](../../docs/core_catalog/bindings/net.lm2#L22237)

  Отправьте FC 15 (0x0F) Запишите несколько катушек

  **Результат:** NMBS_ERROR_NONE в случае успеха, в противном случае — другие ошибки.

  **Форма вызова [`nmbs_write_multiple_coils`](../../docs/core_catalog/bindings/net.lm2#L22237):**

  ```lm2
  net\modbus\nanomodbus\nmbs_write_multiple_coils(input_nmbs input_address input_quantity input_coils)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [nanomodbus.h:410](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L410) · [nanomodbus.h:418](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L418)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_nanomodbus.ru.md#method-capi_5869c1097fc90d25).

- [`net\modbus\nmbs_write_multiple_registers`](../../docs/core_catalog/bindings/net.lm2#L22275)

  Отправьте FC 16 (0x10) Запишите несколько регистров

  **Результат:** NMBS_ERROR_NONE в случае успеха, в противном случае — другие ошибки.

  **Форма вызова [`nmbs_write_multiple_registers`](../../docs/core_catalog/bindings/net.lm2#L22275):**

  ```lm2
  net\modbus\nanomodbus\nmbs_write_multiple_registers(input_nmbs input_address input_quantity input_registers)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [nanomodbus.h:420](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L420) · [nanomodbus.h:428](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L428)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_nanomodbus.ru.md#method-capi_d598ed73619d0437).

- [`net\modbus\nmbs_write_single_coil`](../../docs/core_catalog/bindings/net.lm2#L22203)

  Отправьте FC 05 (0x05) запрос на запись одной катушки.

  **Результат:** NMBS_ERROR_NONE в случае успеха, в противном случае — другие ошибки.

  **Форма вызова [`nmbs_write_single_coil`](../../docs/core_catalog/bindings/net.lm2#L22203):**

  ```lm2
  net\modbus\nanomodbus\nmbs_write_single_coil(input_nmbs input_address input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [nanomodbus.h:392](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L392) · [nanomodbus.h:399](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L399)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_nanomodbus.ru.md#method-capi_429f92611ca5076b).

- [`net\modbus\nmbs_write_single_register`](../../docs/core_catalog/bindings/net.lm2#L22219)

  Отправьте FC 06 (0x06) запрос на запись одного регистра.

  **Результат:** NMBS_ERROR_NONE в случае успеха, в противном случае — другие ошибки.

  **Форма вызова [`nmbs_write_single_register`](../../docs/core_catalog/bindings/net.lm2#L22219):**

  ```lm2
  net\modbus\nanomodbus\nmbs_write_single_register(input_nmbs input_address input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [nanomodbus.h:401](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L401) · [nanomodbus.h:408](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L408)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_nanomodbus.ru.md#method-capi_9660b78995c131cb).

<a id="purpose-connection"></a>
## Соединение, адресация и параметры

Контекст связывает transport callback, адрес узла и параметры ожидания.

| Аргументы | Назначение и применение |
| --- | --- |
| `nmbs`, `platform_conf`, `callbacks`, `arg` | Nmbs хранит состояние клиента/сервера. Platform_conf задаёт транспортные callbacks, callbacks — обработчики сервера. Create инициализирует соответствующий объект; arg связывает пользовательские данные с выбранным набором callbacks. |
| `address_rtu`, `address`, `timeout_ms` | Address_rtu задаёт RTU unit сервера; address у set_destination_rtu_address — адрес удалённого RTU unit. Timeout_ms ограничивает ожидание следующего байта в миллисекундах. |
| `data`, `length`, `error` | Crc_calc читает length байтов data; error выбирает сообщение strerror. |

- [`net\modbus\nmbs_callbacks_create`](../../docs/core_catalog/bindings/net.lm2#L22567)

  Создайте новую структуру nmbs_callbacks.

  **Форма вызова [`nmbs_callbacks_create`](../../docs/core_catalog/bindings/net.lm2#L22567):**

  ```lm2
  net\modbus\nanomodbus\nmbs_callbacks_create(input_callbacks)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [nanomodbus.h:305](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L305) · [nanomodbus.h:308](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L308)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_nanomodbus.ru.md#method-capi_63c99a8e5a69fb81).

- [`net\modbus\nmbs_client_create`](../../docs/core_catalog/bindings/net.lm2#L22187)

  Создайте нового клиента Modbus.

  **Результат:** NMBS_ERROR_NONE в случае успеха, NMBS_ERROR_INVALID_ARGUMENT в противном случае.

  **Форма вызова [`nmbs_client_create`](../../docs/core_catalog/bindings/net.lm2#L22187):**

  ```lm2
  net\modbus\nanomodbus\nmbs_client_create(input_nmbs input_platform_conf)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [nanomodbus.h:338](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L338) · [nanomodbus.h:344](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L344)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_nanomodbus.ru.md#method-capi_fa0c996e9eac46f4).

- [`net\modbus\nmbs_crc_calc`](../../docs/core_catalog/bindings/net.lm2#L22151)

  Рассчитайте Modbus CRC некоторых данных.

  **Форма вызова [`nmbs_crc_calc`](../../docs/core_catalog/bindings/net.lm2#L22151):**

  ```lm2
  net\modbus\nanomodbus\nmbs_crc_calc(input_data input_length input_arg)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [nanomodbus.h:541](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L541) · [nanomodbus.h:546](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L546)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_nanomodbus.ru.md#method-capi_bce7824b23c58671).

- [`net\modbus\nmbs_platform_conf_create`](../../docs/core_catalog/bindings/net.lm2#L22577)

  Создайте новую структуру nmbs_platform_conf.

  **Форма вызова [`nmbs_platform_conf_create`](../../docs/core_catalog/bindings/net.lm2#L22577):**

  ```lm2
  net\modbus\nanomodbus\nmbs_platform_conf_create(input_platform_conf)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [nanomodbus.h:293](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L293) · [nanomodbus.h:296](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L296)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_nanomodbus.ru.md#method-capi_148e00fd8ed9464d).

- [`net\modbus\nmbs_server_create`](../../docs/core_catalog/bindings/net.lm2#L22432)

  Создайте новый сервер Modbus.

  **Результат:** NMBS_ERROR_NONE в случае успеха, NMBS_ERROR_INVALID_ARGUMENT в противном случае.

  **Форма вызова [`nmbs_server_create`](../../docs/core_catalog/bindings/net.lm2#L22432):**

  ```lm2
  net\modbus\nanomodbus\nmbs_server_create(input_nmbs input_address_rtu input_platform_conf input_callbacks)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [nanomodbus.h:310](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L310) · [nanomodbus.h:318](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L318)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_nanomodbus.ru.md#method-capi_c00a582f5b2df6c3).

- [`net\modbus\nmbs_server_poll`](../../docs/core_catalog/bindings/net.lm2#L22591)

  Обрабатывать входящие запросы к серверу. Эту function следует вызывать в цикле, чтобы обработать любой входящий запрос. Его максимальная продолжительность, в случае отсутствия полученного запроса, равна значению, установленному с помощью nmbs_set_read_timeout() (если не установлено значение < 0).

  **Результат:** NMBS_ERROR_NONE в случае успеха, в противном случае — другие ошибки.

  **Форма вызова [`nmbs_server_poll`](../../docs/core_catalog/bindings/net.lm2#L22591):**

  ```lm2
  net\modbus\nanomodbus\nmbs_server_poll(input_nmbs)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [nanomodbus.h:321](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L321) · [nanomodbus.h:328](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L328)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_nanomodbus.ru.md#method-capi_346021da5466ae43).

- [`net\modbus\nmbs_set_byte_timeout`](../../docs/core_catalog/bindings/net.lm2#L22163)

  Установите timeout между приемом/передачей двух последовательных byte.

  **Форма вызова [`nmbs_set_byte_timeout`](../../docs/core_catalog/bindings/net.lm2#L22163):**

  ```lm2
  net\modbus\nanomodbus\nmbs_set_byte_timeout(input_nmbs input_timeout_ms)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [nanomodbus.h:287](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L287) · [nanomodbus.h:291](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L291)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_nanomodbus.ru.md#method-capi_e5d2ecb1ab826809).

- [`net\modbus\nmbs_set_callbacks_arg`](../../docs/core_catalog/bindings/net.lm2#L22489)

  Установите pointer на argument пользовательских данных, передаваемый в callback запроса сервера.

  **Форма вызова [`nmbs_set_callbacks_arg`](../../docs/core_catalog/bindings/net.lm2#L22489):**

  ```lm2
  net\modbus\nanomodbus\nmbs_set_callbacks_arg(input_nmbs input_arg)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [nanomodbus.h:330](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L330) · [nanomodbus.h:334](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L334)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_nanomodbus.ru.md#method-capi_ef6d0e3a2b01d6ec).

- [`net\modbus\nmbs_set_destination_rtu_address`](../../docs/core_catalog/bindings/net.lm2#L22394)

  Установите адрес сервера-получателя следующего запроса на транспорте RTU.

  **Форма вызова [`nmbs_set_destination_rtu_address`](../../docs/core_catalog/bindings/net.lm2#L22394):**

  ```lm2
  net\modbus\nanomodbus\nmbs_set_destination_rtu_address(input_nmbs input_address)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [nanomodbus.h:346](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L346) · [nanomodbus.h:350](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L350)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_nanomodbus.ru.md#method-capi_9843b2b70f975cfa).

- [`net\modbus\nmbs_set_platform_arg`](../../docs/core_catalog/bindings/net.lm2#L22496)

  Установите pointer на argument пользовательских данных, передаваемый function платформы.

  **Форма вызова [`nmbs_set_platform_arg`](../../docs/core_catalog/bindings/net.lm2#L22496):**

  ```lm2
  net\modbus\nanomodbus\nmbs_set_platform_arg(input_nmbs input_arg)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [nanomodbus.h:298](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L298) · [nanomodbus.h:302](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L302)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_nanomodbus.ru.md#method-capi_c0fef3744b773109).

- [`net\modbus\nmbs_strerror`](../../docs/core_catalog/bindings/net.lm2#L22136)

  Преобразование nmbs_error в string

  **Результат:** строковое представление ошибки

  **Форма вызова [`nmbs_strerror`](../../docs/core_catalog/bindings/net.lm2#L22136):**

  ```lm2
  net\modbus\nanomodbus\nmbs_strerror(input_error)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [nanomodbus.h:549](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L549) · [nanomodbus.h:554](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L554)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_nanomodbus.ru.md#method-capi_3ba89788dff69a56).

<a id="example-capi_bce7824b23c58671"></a>
### Шаблон вызова: `net\modbus\nmbs_crc_calc`

Вычисление CRC байтов 123456789 в порядке байтов, принятом библиотекой для передачи.

Для этого вызова вызывающий код подготавливает значения DATA, описанные ниже. Шаблон использует уже созданные нативные ресурсы и буферы; их время жизни охватывает вызов.

```lm2
Examples:
    usage:
        c.lmx_control_extra_nanomodbus_readonly_uint8_t_67413b0e44: data
        c.uint32_t: length
        @: arg
        return: c.uint16_t
        run:
            return: net\modbus\nmbs_crc_calc(data length arg)
```

Нативные входы этого примера:

| Аргумент | Значение и смысл |
| --- | --- |
| `data` | `"123456789"` — A readable nine-byte ASCII input buffer. |
| `length` | `9` — Input byte length, excluding a terminator. |
| `arg` | `0` — Unused native user-data pointer. |

Проверка ожидает нативный результат: `14155`.

[Пример LMX](../../docs/core_catalog/bindings/control_extra_nanomodbus.help.lm2#L56) · [Проверка LMX](../../docs/core_catalog/bindings/control_extra_nanomodbus.help.lm2#L71)

Статус исполнения проверок: `NOT_RUN`.
