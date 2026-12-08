# Обмен данными Modbus

Обмен данными Modbus — библиотека nanoMODBUS.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `net\modbus`.

Modbus обращается к битам и регистрам устройства по адресу и номеру функции. Выберите транспорт и адрес узла, затем задайте диапазон чтения или записи. Параметры ожидания и контрольная сумма относятся к обмену, а не к значению регистра.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| nanoMODBUS | [Справка](../../docs/core_catalog/bindings/control_extra_nanomodbus.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/net.lm2#L26776) | Клиентские и серверные операции Modbus RTU/TCP с транспортными функциями приложения. |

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

- [`net\modbus\nmbs_read_coils`](../../docs/core_catalog/bindings/net.lm2#L27041)

  Отправьте FC 01 (0x01) запрос на чтение катушек.

  **Результат:** NMBS_ERROR_NONE в случае успеха, в противном случае — другие ошибки.

  **Форма вызова [`nmbs_read_coils`](../../docs/core_catalog/bindings/net.lm2#L27041):**

  ```lm2
  net\modbus\nanomodbus\nmbs_read_coils(input_nmbs input_address input_quantity input_coils_out)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nanomodbus.c:1989](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.c&lang=ru#line-1989)

  Источник: [nanomodbus.h:352](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L352) · [nanomodbus.h:360](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L360)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_nanomodbus.ru.md#method-capi_6333411f696f30d9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Modbus](https://ru.wikipedia.org/wiki/Modbus) · [Репозиторий: nanomodbus: nmbs_read_coils](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L360)

- [`net\modbus\nmbs_read_device_identification`](../../docs/core_catalog/bindings/net.lm2#L27179)

  Отправьте FC 43 / 14 (0x2B / 0x0E) Считайте идентификатор устройства, чтобы получить одно значение идентификатора object (прочитайте код устройства ID 4)

  **Результат:** NMBS_ERROR_NONE в случае успеха, в противном случае — другие ошибки.

  **Форма вызова [`nmbs_read_device_identification`](../../docs/core_catalog/bindings/net.lm2#L27179):**

  ```lm2
  net\modbus\nanomodbus\nmbs_read_device_identification(input_nmbs input_object_id input_buffer input_buffer_length)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nanomodbus.c:2357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.c&lang=ru#line-2357)

  Источник: [nanomodbus.h:510](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L510) · [nanomodbus.h:518](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L518)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_nanomodbus.ru.md#method-capi_16c74b04ce969c29).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Modbus](https://ru.wikipedia.org/wiki/Modbus) · [Репозиторий: nanomodbus: nmbs_read_device_identification](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L518)

- [`net\modbus\nmbs_read_device_identification_basic`](../../docs/core_catalog/bindings/net.lm2#L26903)

  Отправьте FC 43 / 14 (0x2B / 0x0E) Считайте идентификатор устройства, чтобы прочитать все значения идентификатора базового object (прочитайте код устройства ID 1)

  **Результат:** NMBS_ERROR_NONE в случае успеха, в противном случае — другие ошибки.

  **Форма вызова [`nmbs_read_device_identification_basic`](../../docs/core_catalog/bindings/net.lm2#L26903):**

  ```lm2
  net\modbus\nanomodbus\nmbs_read_device_identification_basic(input_nmbs input_vendor_name input_product_code input_major_minor_revision input_buffers_length)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nanomodbus.c:2249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.c&lang=ru#line-2249)

  Источник: [nanomodbus.h:469](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L469) · [nanomodbus.h:478](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L478)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_nanomodbus.ru.md#method-capi_ffb2855e26f471c4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Modbus](https://ru.wikipedia.org/wiki/Modbus) · [Репозиторий: nanomodbus: nmbs_read_device_identification_basic](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L478)

- [`net\modbus\nmbs_read_device_identification_extended`](../../docs/core_catalog/bindings/net.lm2#L27225)

  Отправьте FC 43 / 14 (0x2B / 0x0E) Считайте идентификатор устройства, чтобы прочитать все значения расширенного идентификатора object (прочитайте код устройства ID 3)

  **Результат:** NMBS_ERROR_NONE в случае успеха, NMBS_INVALID_ARGUMENT, если buffers_count меньше количества полученных идентификаторов object, в противном случае — другие ошибки.

  **Форма вызова [`nmbs_read_device_identification_extended`](../../docs/core_catalog/bindings/net.lm2#L27225):**

  ```lm2
  net\modbus\nanomodbus\nmbs_read_device_identification_extended(input_nmbs input_object_id_start input_ids input_buffers input_ids_length input_buffer_length input_objects_count_out)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nanomodbus.c:2321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.c&lang=ru#line-2321)

  Источник: [nanomodbus.h:494](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L494) · [nanomodbus.h:506](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L506)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_nanomodbus.ru.md#method-capi_78416b4a0135c0fb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Modbus](https://ru.wikipedia.org/wiki/Modbus) · [Репозиторий: nanomodbus: nmbs_read_device_identification_extended](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L506)

- [`net\modbus\nmbs_read_device_identification_regular`](../../docs/core_catalog/bindings/net.lm2#L26882)

  Отправьте FC 43 / 14 (0x2B / 0x0E) Считайте идентификатор устройства, чтобы прочитать все значения идентификатора обычного object (прочитайте код устройства ID 2)

  **Результат:** NMBS_ERROR_NONE в случае успеха, в противном случае — другие ошибки.

  **Форма вызова [`nmbs_read_device_identification_regular`](../../docs/core_catalog/bindings/net.lm2#L26882):**

  ```lm2
  net\modbus\nanomodbus\nmbs_read_device_identification_regular(input_nmbs input_vendor_url input_product_name input_model_name input_user_application_name input_buffers_length)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nanomodbus.c:2285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.c&lang=ru#line-2285)

  Источник: [nanomodbus.h:481](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L481) · [nanomodbus.h:491](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L491)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_nanomodbus.ru.md#method-capi_eaa752d188749f18).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Modbus](https://ru.wikipedia.org/wiki/Modbus) · [Репозиторий: nanomodbus: nmbs_read_device_identification_regular](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L491)

- [`net\modbus\nmbs_read_discrete_inputs`](../../docs/core_catalog/bindings/net.lm2#L27058)

  Отправьте запрос FC 02 (0x02) Чтение дискретных входов

  **Результат:** NMBS_ERROR_NONE в случае успеха, в противном случае — другие ошибки.

  **Форма вызова [`nmbs_read_discrete_inputs`](../../docs/core_catalog/bindings/net.lm2#L27058):**

  ```lm2
  net\modbus\nanomodbus\nmbs_read_discrete_inputs(input_nmbs input_address input_quantity input_inputs_out)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nanomodbus.c:1994](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.c&lang=ru#line-1994)

  Источник: [nanomodbus.h:362](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L362) · [nanomodbus.h:370](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L370)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_nanomodbus.ru.md#method-capi_896bc9e7db416b69).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Modbus](https://ru.wikipedia.org/wiki/Modbus) · [Репозиторий: nanomodbus: nmbs_read_discrete_inputs](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L370)

- [`net\modbus\nmbs_read_file_record`](../../docs/core_catalog/bindings/net.lm2#L27106)

  Отправьте FC 20 (0x14) Чтение record файла.

  **Результат:** NMBS_ERROR_NONE в случае успеха, в противном случае — другие ошибки.

  **Форма вызова [`nmbs_read_file_record`](../../docs/core_catalog/bindings/net.lm2#L27106):**

  ```lm2
  net\modbus\nanomodbus\nmbs_read_file_record(input_nmbs input_file_number input_record_number input_registers input_count)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nanomodbus.c:2141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.c&lang=ru#line-2141)

  Источник: [nanomodbus.h:430](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L430) · [nanomodbus.h:439](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L439)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_nanomodbus.ru.md#method-capi_9e0077755d086aae).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Modbus](https://ru.wikipedia.org/wiki/Modbus) · [Репозиторий: nanomodbus: nmbs_read_file_record](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L439)

- [`net\modbus\nmbs_read_holding_registers`](../../docs/core_catalog/bindings/net.lm2#L27076)

  Отправьте запрос FC 03 (0x03) на чтение регистров временного хранения.

  **Результат:** NMBS_ERROR_NONE в случае успеха, в противном случае — другие ошибки.

  **Форма вызова [`nmbs_read_holding_registers`](../../docs/core_catalog/bindings/net.lm2#L27076):**

  ```lm2
  net\modbus\nanomodbus\nmbs_read_holding_registers(input_nmbs input_address input_quantity input_registers_out)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nanomodbus.c:2021](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.c&lang=ru#line-2021)

  Источник: [nanomodbus.h:372](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L372) · [nanomodbus.h:380](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L380)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_nanomodbus.ru.md#method-capi_3c2112b0822b51ca).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Modbus](https://ru.wikipedia.org/wiki/Modbus) · [Репозиторий: nanomodbus: nmbs_read_holding_registers](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L380)

- [`net\modbus\nmbs_read_input_registers`](../../docs/core_catalog/bindings/net.lm2#L27086)

  Отправьте запрос FC 04 (0x04) на чтение входных регистров.

  **Результат:** NMBS_ERROR_NONE в случае успеха, в противном случае — другие ошибки.

  **Форма вызова [`nmbs_read_input_registers`](../../docs/core_catalog/bindings/net.lm2#L27086):**

  ```lm2
  net\modbus\nanomodbus\nmbs_read_input_registers(input_nmbs input_address input_quantity input_registers_out)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nanomodbus.c:2026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.c&lang=ru#line-2026)

  Источник: [nanomodbus.h:382](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L382) · [nanomodbus.h:390](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L390)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_nanomodbus.ru.md#method-capi_8743e02e095efe8b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Modbus](https://ru.wikipedia.org/wiki/Modbus) · [Репозиторий: nanomodbus: nmbs_read_input_registers](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L390)

- [`net\modbus\nmbs_read_write_registers`](../../docs/core_catalog/bindings/net.lm2#L27130)

  Отправьте FC 23 (0x17) Чтение Запись нескольких регистров

  **Результат:** NMBS_ERROR_NONE в случае успеха, в противном случае — другие ошибки.

  **Форма вызова [`nmbs_read_write_registers`](../../docs/core_catalog/bindings/net.lm2#L27130):**

  ```lm2
  net\modbus\nanomodbus\nmbs_read_write_registers(input_nmbs input_read_address input_read_quantity input_registers_out input_write_address input_write_quantity input_registers)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nanomodbus.c:2206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.c&lang=ru#line-2206)

  Источник: [nanomodbus.h:454](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L454) · [nanomodbus.h:465](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L465)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_nanomodbus.ru.md#method-capi_14ee930cb1545d43).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Modbus](https://ru.wikipedia.org/wiki/Modbus) · [Репозиторий: nanomodbus: nmbs_read_write_registers](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L465)

- [`net\modbus\nmbs_receive_raw_pdu_response`](../../docs/core_catalog/bindings/net.lm2#L26935)

  Получите необработанный ответ Modbus PDU.

  **Результат:** NMBS_ERROR_NONE в случае успеха, в противном случае — другие ошибки.

  **Форма вызова [`nmbs_receive_raw_pdu_response`](../../docs/core_catalog/bindings/net.lm2#L26935):**

  ```lm2
  net\modbus\nanomodbus\nmbs_receive_raw_pdu_response(input_nmbs input_data_out input_data_out_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nanomodbus.c:2390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.c&lang=ru#line-2390)

  Источник: [nanomodbus.h:531](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L531) · [nanomodbus.h:538](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L538)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_nanomodbus.ru.md#method-capi_c6ee27c00e06ebbe).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Modbus](https://ru.wikipedia.org/wiki/Modbus) · [Репозиторий: nanomodbus: nmbs_receive_raw_pdu_response](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L538)

- [`net\modbus\nmbs_set_read_timeout`](../../docs/core_catalog/bindings/net.lm2#L26840)

  Установите timeout запроса/ответа. Если целевой instance является сервером, устанавливает timeout function nmbs_server_poll(). Если целевой instance является клиентом, устанавливает timeout ответа после отправки запроса. В случае timeout вызванный method вернет NMBS_ERROR_TIMEOUT.

  **Форма вызова [`nmbs_set_read_timeout`](../../docs/core_catalog/bindings/net.lm2#L26840):**

  ```lm2
  net\modbus\nanomodbus\nmbs_set_read_timeout(input_nmbs input_timeout_ms)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nanomodbus.c:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.c&lang=ru#line-252)

  Источник: [nanomodbus.h:278](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L278) · [nanomodbus.h:285](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L285)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_nanomodbus.ru.md#method-capi_649c240b0b841837).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Modbus](https://ru.wikipedia.org/wiki/Modbus) · [Репозиторий: nanomodbus: nmbs_set_read_timeout](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L285)

<a id="purpose-write"></a>
## Запись регистров и битов

Запись передаёт адрес назначения и одно значение либо диапазон значений.

| Аргументы | Назначение и применение |
| --- | --- |
| `nmbs`, `address`, `quantity`, `file_number`, `record_number`, `count` | Nmbs — клиент. Address/quantity выбирает диапазон coils/registers; file_number/record_number — запись файла с count 16-битными регистрами. |
| `coils`, `registers`, `value`, `fc`, `data`, `data_len` | Coils/registers — входные значения, value — одно значение. Raw PDU передаёт function code fc и data_len байтов data. |

- [`net\modbus\nmbs_send_raw_pdu`](../../docs/core_catalog/bindings/net.lm2#L27160)

  Отправка необработанного сигнала Modbus PDU. CRC on RTU будет рассчитана и отправлена этой function.

  **Результат:** NMBS_ERROR_NONE в случае успеха, в противном случае — другие ошибки.

  **Форма вызова [`nmbs_send_raw_pdu`](../../docs/core_catalog/bindings/net.lm2#L27160):**

  ```lm2
  net\modbus\nanomodbus\nmbs_send_raw_pdu(input_nmbs input_fc input_data input_data_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nanomodbus.c:2376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.c&lang=ru#line-2376)

  Источник: [nanomodbus.h:520](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L520) · [nanomodbus.h:529](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L529)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_nanomodbus.ru.md#method-capi_0b3db436a56508fa).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Modbus](https://ru.wikipedia.org/wiki/Modbus) · [Репозиторий: nanomodbus: nmbs_send_raw_pdu](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L529)

- [`net\modbus\nmbs_write_file_record`](../../docs/core_catalog/bindings/net.lm2#L27023)

  Отправьте FC 21 (0x15) Запись файла.

  **Результат:** NMBS_ERROR_NONE в случае успеха, в противном случае — другие ошибки.

  **Форма вызова [`nmbs_write_file_record`](../../docs/core_catalog/bindings/net.lm2#L27023):**

  ```lm2
  net\modbus\nanomodbus\nmbs_write_file_record(input_nmbs input_file_number input_record_number input_registers input_count)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nanomodbus.c:2171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.c&lang=ru#line-2171)

  Источник: [nanomodbus.h:442](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L442) · [nanomodbus.h:451](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L451)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_nanomodbus.ru.md#method-capi_79551df3b5374d3f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Modbus](https://ru.wikipedia.org/wiki/Modbus) · [Репозиторий: nanomodbus: nmbs_write_file_record](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L451)

- [`net\modbus\nmbs_write_multiple_coils`](../../docs/core_catalog/bindings/net.lm2#L26985)

  Отправьте FC 15 (0x0F) Запишите несколько катушек

  **Результат:** NMBS_ERROR_NONE в случае успеха, в противном случае — другие ошибки.

  **Форма вызова [`nmbs_write_multiple_coils`](../../docs/core_catalog/bindings/net.lm2#L26985):**

  ```lm2
  net\modbus\nanomodbus\nmbs_write_multiple_coils(input_nmbs input_address input_quantity input_coils)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nanomodbus.c:2073](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.c&lang=ru#line-2073)

  Источник: [nanomodbus.h:410](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L410) · [nanomodbus.h:418](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L418)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_nanomodbus.ru.md#method-capi_5869c1097fc90d25).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Modbus](https://ru.wikipedia.org/wiki/Modbus) · [Репозиторий: nanomodbus: nmbs_write_multiple_coils](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L418)

- [`net\modbus\nmbs_write_multiple_registers`](../../docs/core_catalog/bindings/net.lm2#L27003)

  Отправьте FC 16 (0x10) Запишите несколько регистров

  **Результат:** NMBS_ERROR_NONE в случае успеха, в противном случае — другие ошибки.

  **Форма вызова [`nmbs_write_multiple_registers`](../../docs/core_catalog/bindings/net.lm2#L27003):**

  ```lm2
  net\modbus\nanomodbus\nmbs_write_multiple_registers(input_nmbs input_address input_quantity input_registers)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nanomodbus.c:2107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.c&lang=ru#line-2107)

  Источник: [nanomodbus.h:420](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L420) · [nanomodbus.h:428](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L428)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_nanomodbus.ru.md#method-capi_d598ed73619d0437).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Modbus](https://ru.wikipedia.org/wiki/Modbus) · [Репозиторий: nanomodbus: nmbs_write_multiple_registers](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L428)

- [`net\modbus\nmbs_write_single_coil`](../../docs/core_catalog/bindings/net.lm2#L26951)

  Отправьте FC 05 (0x05) запрос на запись одной катушки.

  **Результат:** NMBS_ERROR_NONE в случае успеха, в противном случае — другие ошибки.

  **Форма вызова [`nmbs_write_single_coil`](../../docs/core_catalog/bindings/net.lm2#L26951):**

  ```lm2
  net\modbus\nanomodbus\nmbs_write_single_coil(input_nmbs input_address input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nanomodbus.c:2031](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.c&lang=ru#line-2031)

  Источник: [nanomodbus.h:392](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L392) · [nanomodbus.h:399](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L399)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_nanomodbus.ru.md#method-capi_429f92611ca5076b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Modbus](https://ru.wikipedia.org/wiki/Modbus) · [Репозиторий: nanomodbus: nmbs_write_single_coil](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L399)

- [`net\modbus\nmbs_write_single_register`](../../docs/core_catalog/bindings/net.lm2#L26967)

  Отправьте FC 06 (0x06) запрос на запись одного регистра.

  **Результат:** NMBS_ERROR_NONE в случае успеха, в противном случае — другие ошибки.

  **Форма вызова [`nmbs_write_single_register`](../../docs/core_catalog/bindings/net.lm2#L26967):**

  ```lm2
  net\modbus\nanomodbus\nmbs_write_single_register(input_nmbs input_address input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nanomodbus.c:2053](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.c&lang=ru#line-2053)

  Источник: [nanomodbus.h:401](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L401) · [nanomodbus.h:408](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L408)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_nanomodbus.ru.md#method-capi_9660b78995c131cb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Modbus](https://ru.wikipedia.org/wiki/Modbus) · [Репозиторий: nanomodbus: nmbs_write_single_register](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L408)

<a id="purpose-connection"></a>
## Соединение, адресация и параметры

Контекст связывает transport callback, адрес узла и параметры ожидания.

| Аргументы | Назначение и применение |
| --- | --- |
| `nmbs`, `platform_conf`, `callbacks`, `arg` | Nmbs хранит состояние клиента/сервера. Platform_conf задаёт транспортные callbacks, callbacks — обработчики сервера. Create инициализирует соответствующий объект; arg связывает пользовательские данные с выбранным набором callbacks. |
| `address_rtu`, `address`, `timeout_ms` | Address_rtu задаёт RTU unit сервера; address у set_destination_rtu_address — адрес удалённого RTU unit. Timeout_ms ограничивает ожидание следующего байта в миллисекундах. |
| `data`, `length`, `error` | Crc_calc читает length байтов data; error выбирает сообщение strerror. |

- [`net\modbus\nmbs_callbacks_create`](../../docs/core_catalog/bindings/net.lm2#L27297)

  Создайте новую структуру nmbs_callbacks.

  **Форма вызова [`nmbs_callbacks_create`](../../docs/core_catalog/bindings/net.lm2#L27297):**

  ```lm2
  net\modbus\nanomodbus\nmbs_callbacks_create(input_callbacks)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nanomodbus.c:1895](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.c&lang=ru#line-1895)

  Источник: [nanomodbus.h:305](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L305) · [nanomodbus.h:308](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L308)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_nanomodbus.ru.md#method-capi_63c99a8e5a69fb81).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Modbus](https://ru.wikipedia.org/wiki/Modbus) · [Репозиторий: nanomodbus: nmbs_callbacks_create](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L308)

- [`net\modbus\nmbs_client_create`](../../docs/core_catalog/bindings/net.lm2#L26918)

  Создайте нового клиента Modbus.

  **Результат:** NMBS_ERROR_NONE в случае успеха, NMBS_ERROR_INVALID_ARGUMENT в противном случае.

  **Форма вызова [`nmbs_client_create`](../../docs/core_catalog/bindings/net.lm2#L26918):**

  ```lm2
  net\modbus\nanomodbus\nmbs_client_create(input_nmbs input_platform_conf)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nanomodbus.c:1961](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.c&lang=ru#line-1961)

  Источник: [nanomodbus.h:338](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L338) · [nanomodbus.h:344](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L344)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_nanomodbus.ru.md#method-capi_fa0c996e9eac46f4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Modbus](https://ru.wikipedia.org/wiki/Modbus) · [Репозиторий: nanomodbus: nmbs_client_create](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L344)

- [`net\modbus\nmbs_crc_calc`](../../docs/core_catalog/bindings/net.lm2#L26819)

  Рассчитайте Modbus CRC некоторых данных.

  **Форма вызова [`nmbs_crc_calc`](../../docs/core_catalog/bindings/net.lm2#L26819):**

  ```lm2
  net\modbus\nanomodbus\nmbs_crc_calc(input_data input_length input_arg)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nanomodbus.c:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.c&lang=ru#line-281)

  Источник: [nanomodbus.h:541](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L541) · [nanomodbus.h:546](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L546)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_nanomodbus.ru.md#method-capi_bce7824b23c58671).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Modbus](https://ru.wikipedia.org/wiki/Modbus) · [Репозиторий: nanomodbus: nmbs_crc_calc](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L546)

- [`net\modbus\nmbs_platform_conf_create`](../../docs/core_catalog/bindings/net.lm2#L27307)

  Создайте новую структуру nmbs_platform_conf.

  **Форма вызова [`nmbs_platform_conf_create`](../../docs/core_catalog/bindings/net.lm2#L27307):**

  ```lm2
  net\modbus\nanomodbus\nmbs_platform_conf_create(input_platform_conf)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nanomodbus.c:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.c&lang=ru#line-262)

  Источник: [nanomodbus.h:293](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L293) · [nanomodbus.h:296](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L296)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_nanomodbus.ru.md#method-capi_148e00fd8ed9464d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Modbus](https://ru.wikipedia.org/wiki/Modbus) · [Репозиторий: nanomodbus: nmbs_platform_conf_create](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L296)

- [`net\modbus\nmbs_server_create`](../../docs/core_catalog/bindings/net.lm2#L27199)

  Создайте новый сервер Modbus.

  **Результат:** NMBS_ERROR_NONE в случае успеха, NMBS_ERROR_INVALID_ARGUMENT в противном случае.

  **Форма вызова [`nmbs_server_create`](../../docs/core_catalog/bindings/net.lm2#L27199):**

  ```lm2
  net\modbus\nanomodbus\nmbs_server_create(input_nmbs input_address_rtu input_platform_conf input_callbacks)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nanomodbus.c:1901](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.c&lang=ru#line-1901)

  Источник: [nanomodbus.h:310](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L310) · [nanomodbus.h:318](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L318)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_nanomodbus.ru.md#method-capi_c00a582f5b2df6c3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Modbus](https://ru.wikipedia.org/wiki/Modbus) · [Репозиторий: nanomodbus: nmbs_server_create](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L318)

- [`net\modbus\nmbs_server_poll`](../../docs/core_catalog/bindings/net.lm2#L27321)

  Обрабатывать входящие запросы к серверу. Эту function следует вызывать в цикле, чтобы обработать любой входящий запрос. Его максимальная продолжительность, в случае отсутствия полученного запроса, равна значению, установленному с помощью nmbs_set_read_timeout() (если не установлено значение < 0).

  **Результат:** NMBS_ERROR_NONE в случае успеха, в противном случае — другие ошибки.

  **Форма вызова [`nmbs_server_poll`](../../docs/core_catalog/bindings/net.lm2#L27321):**

  ```lm2
  net\modbus\nanomodbus\nmbs_server_poll(input_nmbs)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nanomodbus.c:1920](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.c&lang=ru#line-1920)

  Источник: [nanomodbus.h:321](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L321) · [nanomodbus.h:328](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L328)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_nanomodbus.ru.md#method-capi_346021da5466ae43).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Википедия: Modbus](https://ru.wikipedia.org/wiki/Modbus) · [Репозиторий: nanomodbus: nmbs_server_poll](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L328)

- [`net\modbus\nmbs_set_byte_timeout`](../../docs/core_catalog/bindings/net.lm2#L26831)

  Установите timeout между приемом/передачей двух последовательных byte.

  **Форма вызова [`nmbs_set_byte_timeout`](../../docs/core_catalog/bindings/net.lm2#L26831):**

  ```lm2
  net\modbus\nanomodbus\nmbs_set_byte_timeout(input_nmbs input_timeout_ms)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nanomodbus.c:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.c&lang=ru#line-257)

  Источник: [nanomodbus.h:287](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L287) · [nanomodbus.h:291](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L291)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_nanomodbus.ru.md#method-capi_e5d2ecb1ab826809).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Modbus](https://ru.wikipedia.org/wiki/Modbus) · [Репозиторий: nanomodbus: nmbs_set_byte_timeout](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L291)

- [`net\modbus\nmbs_set_callbacks_arg`](../../docs/core_catalog/bindings/net.lm2#L26852)

  Установите pointer на argument пользовательских данных, передаваемый в callback запроса сервера.

  **Форма вызова [`nmbs_set_callbacks_arg`](../../docs/core_catalog/bindings/net.lm2#L26852):**

  ```lm2
  net\modbus\nanomodbus\nmbs_set_callbacks_arg(input_nmbs input_arg)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nanomodbus.c:1954](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.c&lang=ru#line-1954)

  Источник: [nanomodbus.h:330](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L330) · [nanomodbus.h:334](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L334)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_nanomodbus.ru.md#method-capi_ef6d0e3a2b01d6ec).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Modbus](https://ru.wikipedia.org/wiki/Modbus) · [Репозиторий: nanomodbus: nmbs_set_callbacks_arg](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L334)

- [`net\modbus\nmbs_set_destination_rtu_address`](../../docs/core_catalog/bindings/net.lm2#L27142)

  Установите адрес сервера-получателя следующего запроса на транспорте RTU.

  **Форма вызова [`nmbs_set_destination_rtu_address`](../../docs/core_catalog/bindings/net.lm2#L27142):**

  ```lm2
  net\modbus\nanomodbus\nmbs_set_destination_rtu_address(input_nmbs input_address)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nanomodbus.c:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.c&lang=ru#line-271)

  Источник: [nanomodbus.h:346](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L346) · [nanomodbus.h:350](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L350)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_nanomodbus.ru.md#method-capi_9843b2b70f975cfa).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Modbus](https://ru.wikipedia.org/wiki/Modbus) · [Репозиторий: nanomodbus: nmbs_set_destination_rtu_address](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L350)

- [`net\modbus\nmbs_set_platform_arg`](../../docs/core_catalog/bindings/net.lm2#L26859)

  Установите pointer на argument пользовательских данных, передаваемый function платформы.

  **Форма вызова [`nmbs_set_platform_arg`](../../docs/core_catalog/bindings/net.lm2#L26859):**

  ```lm2
  net\modbus\nanomodbus\nmbs_set_platform_arg(input_nmbs input_arg)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nanomodbus.c:276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.c&lang=ru#line-276)

  Источник: [nanomodbus.h:298](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L298) · [nanomodbus.h:302](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L302)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_nanomodbus.ru.md#method-capi_c0fef3744b773109).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Modbus](https://ru.wikipedia.org/wiki/Modbus) · [Репозиторий: nanomodbus: nmbs_set_platform_arg](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L302)

- [`net\modbus\nmbs_strerror`](../../docs/core_catalog/bindings/net.lm2#L27267)

  Преобразование nmbs_error в string

  **Результат:** строковое представление ошибки

  **Форма вызова [`nmbs_strerror`](../../docs/core_catalog/bindings/net.lm2#L27267):**

  ```lm2
  net\modbus\nanomodbus\nmbs_strerror(input_error)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nanomodbus.c:2418](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.c&lang=ru#line-2418)

  Источник: [nanomodbus.h:549](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L549) · [nanomodbus.h:554](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L554)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_nanomodbus.ru.md#method-capi_3ba89788dff69a56).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Modbus](https://ru.wikipedia.org/wiki/Modbus) · [Репозиторий: nanomodbus: nmbs_strerror](https://github.com/debevv/nanoMODBUS/blob/91d6782930ee263bc760f27b0cbc5b82773c5f0d/nanomodbus.h#L554)

<a id="example-capi_bce7824b23c58671"></a>
### Шаблон вызова: `net\modbus\nmbs_crc_calc`

Вычисление CRC байтов 123456789 в порядке байтов, принятом библиотекой для передачи.

Для этого вызова вызывающий код подготавливает значения DATA, описанные ниже. Шаблон использует уже созданные нативные ресурсы и буферы; их время жизни охватывает вызов.

```lm2
Examples:
    usage:
        const_uint8_t_ptr: data
        uint32_t: length
        @: arg
        return: uint16_t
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

[Пример LMX](../../docs/core_catalog/bindings/control_extra_nanomodbus.help.lm2#L57) · [Проверка LMX](../../docs/core_catalog/bindings/control_extra_nanomodbus.help.lm2#L72)

Статус исполнения проверок: `NOT_RUN`.
