# Обмен данными Modbus

Обмен данными Modbus — библиотека nanoMODBUS.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `net\modbus`.

Modbus обращается к битам и регистрам устройства по адресу и номеру функции. Выберите транспорт и адрес узла, затем задайте диапазон чтения или записи. Параметры ожидания и контрольная сумма относятся к обмену, а не к значению регистра.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| nanoMODBUS | [Справка](../../docs/core_catalog/bindings/control_extra_nanomodbus.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/control_extra_nanomodbus.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/net.lm2#L27370) | Клиентские и серверные операции Modbus RTU/TCP с транспортными функциями приложения. |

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

- [`net\modbus\nmbs_read_coils`](../../docs/core_catalog/bindings/net.lm2#L27595)

  Отправьте FC 01 (0x01) запрос на чтение катушек.

  **Результат:** NMBS_ERROR_NONE в случае успеха, в противном случае — другие ошибки.

  **Форма вызова [`nmbs_read_coils`](../../docs/core_catalog/bindings/net.lm2#L27595):**

  ```lm2
  net\modbus\nanomodbus\nmbs_read_coils(input_nmbs input_address input_quantity input_coils_out)
  ```

  **Реализация C:** [nanomodbus.c:1989](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.c&lang=ru#line-1989)

  Источник: [nanomodbus.h:352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=ru#line-352) · [Адаптер LMX: net.lm2:27583](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27583) · [nanomodbus.h:360](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=ru#line-360) · [Адаптер LMX: net.lm2:27583](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27583)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_nanomodbus.ru.md#method-capi_6333411f696f30d9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Modbus](https://ru.wikipedia.org/wiki/Modbus) · [Исходник C: nanomodbus.h:360 (nanomodbus: nmbs_read_coils)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=ru#line-360) · [Адаптер LMX: net.lm2:27583](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27583)

- [`net\modbus\nmbs_read_device_identification`](../../docs/core_catalog/bindings/net.lm2#L27728)

  Отправьте FC 43 / 14 (0x2B / 0x0E) Считайте идентификатор устройства, чтобы получить одно значение идентификатора object (прочитайте код устройства ID 4)

  **Результат:** NMBS_ERROR_NONE в случае успеха, в противном случае — другие ошибки.

  **Форма вызова [`nmbs_read_device_identification`](../../docs/core_catalog/bindings/net.lm2#L27728):**

  ```lm2
  net\modbus\nanomodbus\nmbs_read_device_identification(input_nmbs input_object_id input_buffer input_buffer_length)
  ```

  **Реализация C:** [nanomodbus.c:2357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.c&lang=ru#line-2357)

  Источник: [nanomodbus.h:510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=ru#line-510) · [Адаптер LMX: net.lm2:27714](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27714) · [nanomodbus.h:518](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=ru#line-518) · [Адаптер LMX: net.lm2:27714](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27714)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_nanomodbus.ru.md#method-capi_16c74b04ce969c29).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Modbus](https://ru.wikipedia.org/wiki/Modbus) · [Исходник C: nanomodbus.h:518 (nanomodbus: nmbs_read_device_identification)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=ru#line-518) · [Адаптер LMX: net.lm2:27714](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27714)

- [`net\modbus\nmbs_read_device_identification_basic`](../../docs/core_catalog/bindings/net.lm2#L27462)

  Отправьте FC 43 / 14 (0x2B / 0x0E) Считайте идентификатор устройства, чтобы прочитать все значения идентификатора базового object (прочитайте код устройства ID 1)

  **Результат:** NMBS_ERROR_NONE в случае успеха, в противном случае — другие ошибки.

  **Форма вызова [`nmbs_read_device_identification_basic`](../../docs/core_catalog/bindings/net.lm2#L27462):**

  ```lm2
  net\modbus\nanomodbus\nmbs_read_device_identification_basic(input_nmbs input_vendor_name input_product_code input_major_minor_revision input_buffers_length)
  ```

  **Реализация C:** [nanomodbus.c:2249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.c&lang=ru#line-2249)

  Источник: [nanomodbus.h:469](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=ru#line-469) · [Адаптер LMX: net.lm2:27448](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27448) · [nanomodbus.h:478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=ru#line-478) · [Адаптер LMX: net.lm2:27448](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27448)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_nanomodbus.ru.md#method-capi_ffb2855e26f471c4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Modbus](https://ru.wikipedia.org/wiki/Modbus) · [Исходник C: nanomodbus.h:478 (nanomodbus: nmbs_read_device_identification_basic)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=ru#line-478) · [Адаптер LMX: net.lm2:27448](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27448)

- [`net\modbus\nmbs_read_device_identification_extended`](../../docs/core_catalog/bindings/net.lm2#L27773)

  Отправьте FC 43 / 14 (0x2B / 0x0E) Считайте идентификатор устройства, чтобы прочитать все значения расширенного идентификатора object (прочитайте код устройства ID 3)

  **Результат:** NMBS_ERROR_NONE в случае успеха, NMBS_INVALID_ARGUMENT, если buffers_count меньше количества полученных идентификаторов object, в противном случае — другие ошибки.

  **Форма вызова [`nmbs_read_device_identification_extended`](../../docs/core_catalog/bindings/net.lm2#L27773):**

  ```lm2
  net\modbus\nanomodbus\nmbs_read_device_identification_extended(input_nmbs input_object_id_start input_ids input_buffers input_ids_length input_buffer_length input_objects_count_out)
  ```

  **Реализация C:** [nanomodbus.c:2321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.c&lang=ru#line-2321)

  Источник: [nanomodbus.h:494](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=ru#line-494) · [Адаптер LMX: net.lm2:27753](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27753) · [nanomodbus.h:506](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=ru#line-506) · [Адаптер LMX: net.lm2:27753](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27753)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_nanomodbus.ru.md#method-capi_78416b4a0135c0fb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Modbus](https://ru.wikipedia.org/wiki/Modbus) · [Исходник C: nanomodbus.h:506 (nanomodbus: nmbs_read_device_identification_extended)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=ru#line-506) · [Адаптер LMX: net.lm2:27753](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27753)

- [`net\modbus\nmbs_read_device_identification_regular`](../../docs/core_catalog/bindings/net.lm2#L27443)

  Отправьте FC 43 / 14 (0x2B / 0x0E) Считайте идентификатор устройства, чтобы прочитать все значения идентификатора обычного object (прочитайте код устройства ID 2)

  **Результат:** NMBS_ERROR_NONE в случае успеха, в противном случае — другие ошибки.

  **Форма вызова [`nmbs_read_device_identification_regular`](../../docs/core_catalog/bindings/net.lm2#L27443):**

  ```lm2
  net\modbus\nanomodbus\nmbs_read_device_identification_regular(input_nmbs input_vendor_url input_product_name input_model_name input_user_application_name input_buffers_length)
  ```

  **Реализация C:** [nanomodbus.c:2285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.c&lang=ru#line-2285)

  Источник: [nanomodbus.h:481](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=ru#line-481) · [Адаптер LMX: net.lm2:27428](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27428) · [nanomodbus.h:491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=ru#line-491) · [Адаптер LMX: net.lm2:27428](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27428)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_nanomodbus.ru.md#method-capi_eaa752d188749f18).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Modbus](https://ru.wikipedia.org/wiki/Modbus) · [Исходник C: nanomodbus.h:491 (nanomodbus: nmbs_read_device_identification_regular)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=ru#line-491) · [Адаптер LMX: net.lm2:27428](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27428)

- [`net\modbus\nmbs_read_discrete_inputs`](../../docs/core_catalog/bindings/net.lm2#L27611)

  Отправьте запрос FC 02 (0x02) Чтение дискретных входов

  **Результат:** NMBS_ERROR_NONE в случае успеха, в противном случае — другие ошибки.

  **Форма вызова [`nmbs_read_discrete_inputs`](../../docs/core_catalog/bindings/net.lm2#L27611):**

  ```lm2
  net\modbus\nanomodbus\nmbs_read_discrete_inputs(input_nmbs input_address input_quantity input_inputs_out)
  ```

  **Реализация C:** [nanomodbus.c:1994](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.c&lang=ru#line-1994)

  Источник: [nanomodbus.h:362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=ru#line-362) · [Адаптер LMX: net.lm2:27599](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27599) · [nanomodbus.h:370](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=ru#line-370) · [Адаптер LMX: net.lm2:27599](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27599)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_nanomodbus.ru.md#method-capi_896bc9e7db416b69).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Modbus](https://ru.wikipedia.org/wiki/Modbus) · [Исходник C: nanomodbus.h:370 (nanomodbus: nmbs_read_discrete_inputs)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=ru#line-370) · [Адаптер LMX: net.lm2:27599](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27599)

- [`net\modbus\nmbs_read_file_record`](../../docs/core_catalog/bindings/net.lm2#L27657)

  Отправьте FC 20 (0x14) Чтение record файла.

  **Результат:** NMBS_ERROR_NONE в случае успеха, в противном случае — другие ошибки.

  **Форма вызова [`nmbs_read_file_record`](../../docs/core_catalog/bindings/net.lm2#L27657):**

  ```lm2
  net\modbus\nanomodbus\nmbs_read_file_record(input_nmbs input_file_number input_record_number input_registers input_count)
  ```

  **Реализация C:** [nanomodbus.c:2141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.c&lang=ru#line-2141)

  Источник: [nanomodbus.h:430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=ru#line-430) · [Адаптер LMX: net.lm2:27643](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27643) · [nanomodbus.h:439](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=ru#line-439) · [Адаптер LMX: net.lm2:27643](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27643)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_nanomodbus.ru.md#method-capi_9e0077755d086aae).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Modbus](https://ru.wikipedia.org/wiki/Modbus) · [Исходник C: nanomodbus.h:439 (nanomodbus: nmbs_read_file_record)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=ru#line-439) · [Адаптер LMX: net.lm2:27643](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27643)

- [`net\modbus\nmbs_read_holding_registers`](../../docs/core_catalog/bindings/net.lm2#L27628)

  Отправьте запрос FC 03 (0x03) на чтение регистров временного хранения.

  **Результат:** NMBS_ERROR_NONE в случае успеха, в противном случае — другие ошибки.

  **Форма вызова [`nmbs_read_holding_registers`](../../docs/core_catalog/bindings/net.lm2#L27628):**

  ```lm2
  net\modbus\nanomodbus\nmbs_read_holding_registers(input_nmbs input_address input_quantity input_registers_out)
  ```

  **Реализация C:** [nanomodbus.c:2021](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.c&lang=ru#line-2021)

  Источник: [nanomodbus.h:372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=ru#line-372) · [Адаптер LMX: net.lm2:27616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27616) · [nanomodbus.h:380](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=ru#line-380) · [Адаптер LMX: net.lm2:27616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27616)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_nanomodbus.ru.md#method-capi_3c2112b0822b51ca).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Modbus](https://ru.wikipedia.org/wiki/Modbus) · [Исходник C: nanomodbus.h:380 (nanomodbus: nmbs_read_holding_registers)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=ru#line-380) · [Адаптер LMX: net.lm2:27616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27616)

- [`net\modbus\nmbs_read_input_registers`](../../docs/core_catalog/bindings/net.lm2#L27638)

  Отправьте запрос FC 04 (0x04) на чтение входных регистров.

  **Результат:** NMBS_ERROR_NONE в случае успеха, в противном случае — другие ошибки.

  **Форма вызова [`nmbs_read_input_registers`](../../docs/core_catalog/bindings/net.lm2#L27638):**

  ```lm2
  net\modbus\nanomodbus\nmbs_read_input_registers(input_nmbs input_address input_quantity input_registers_out)
  ```

  **Реализация C:** [nanomodbus.c:2026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.c&lang=ru#line-2026)

  Источник: [nanomodbus.h:382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=ru#line-382) · [Адаптер LMX: net.lm2:27616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27616) · [nanomodbus.h:390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=ru#line-390) · [Адаптер LMX: net.lm2:27616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27616)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_nanomodbus.ru.md#method-capi_8743e02e095efe8b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Modbus](https://ru.wikipedia.org/wiki/Modbus) · [Исходник C: nanomodbus.h:390 (nanomodbus: nmbs_read_input_registers)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=ru#line-390) · [Адаптер LMX: net.lm2:27616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27616)

- [`net\modbus\nmbs_read_write_registers`](../../docs/core_catalog/bindings/net.lm2#L27679)

  Отправьте FC 23 (0x17) Чтение Запись нескольких регистров

  **Результат:** NMBS_ERROR_NONE в случае успеха, в противном случае — другие ошибки.

  **Форма вызова [`nmbs_read_write_registers`](../../docs/core_catalog/bindings/net.lm2#L27679):**

  ```lm2
  net\modbus\nanomodbus\nmbs_read_write_registers(input_nmbs input_read_address input_read_quantity input_registers_out input_write_address input_write_quantity input_registers)
  ```

  **Реализация C:** [nanomodbus.c:2206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.c&lang=ru#line-2206)

  Источник: [nanomodbus.h:454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=ru#line-454) · [Адаптер LMX: net.lm2:27662](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27662) · [nanomodbus.h:465](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=ru#line-465) · [Адаптер LMX: net.lm2:27662](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27662)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_nanomodbus.ru.md#method-capi_14ee930cb1545d43).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Modbus](https://ru.wikipedia.org/wiki/Modbus) · [Исходник C: nanomodbus.h:465 (nanomodbus: nmbs_read_write_registers)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=ru#line-465) · [Адаптер LMX: net.lm2:27662](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27662)

- [`net\modbus\nmbs_receive_raw_pdu_response`](../../docs/core_catalog/bindings/net.lm2#L27494)

  Получите необработанный ответ Modbus PDU.

  **Результат:** NMBS_ERROR_NONE в случае успеха, в противном случае — другие ошибки.

  **Форма вызова [`nmbs_receive_raw_pdu_response`](../../docs/core_catalog/bindings/net.lm2#L27494):**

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

  **Реализация C:** [nanomodbus.c:2390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.c&lang=ru#line-2390)

  Источник: [nanomodbus.h:531](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=ru#line-531) · [Адаптер LMX: net.lm2:27482](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27482) · [nanomodbus.h:538](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=ru#line-538) · [Адаптер LMX: net.lm2:27482](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27482)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_nanomodbus.ru.md#method-capi_c6ee27c00e06ebbe).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Modbus](https://ru.wikipedia.org/wiki/Modbus) · [Исходник C: nanomodbus.h:538 (nanomodbus: nmbs_receive_raw_pdu_response)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=ru#line-538) · [Адаптер LMX: net.lm2:27482](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27482)

- [`net\modbus\nmbs_set_read_timeout`](../../docs/core_catalog/bindings/net.lm2#L27404)

  Установите timeout запроса/ответа. Если целевой instance является сервером, устанавливает timeout function nmbs_server_poll(). Если целевой instance является клиентом, устанавливает timeout ответа после отправки запроса. В случае timeout вызванный method вернет NMBS_ERROR_TIMEOUT.

  **Форма вызова [`nmbs_set_read_timeout`](../../docs/core_catalog/bindings/net.lm2#L27404):**

  ```lm2
  net\modbus\nanomodbus\nmbs_set_read_timeout(input_nmbs input_timeout_ms)
  ```

  **Реализация C:** [nanomodbus.c:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.c&lang=ru#line-252)

  Источник: [nanomodbus.h:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=ru#line-278) · [Адаптер LMX: net.lm2:27388](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27388) · [nanomodbus.h:285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=ru#line-285) · [Адаптер LMX: net.lm2:27388](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27388)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_nanomodbus.ru.md#method-capi_649c240b0b841837).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Modbus](https://ru.wikipedia.org/wiki/Modbus) · [Исходник C: nanomodbus.h:285 (nanomodbus: nmbs_set_read_timeout)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=ru#line-285) · [Адаптер LMX: net.lm2:27388](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27388)

<a id="purpose-write"></a>
## Запись регистров и битов

Запись передаёт адрес назначения и одно значение либо диапазон значений.

| Аргументы | Назначение и применение |
| --- | --- |
| `nmbs`, `address`, `quantity`, `file_number`, `record_number`, `count` | Nmbs — клиент. Address/quantity выбирает диапазон coils/registers; file_number/record_number — запись файла с count 16-битными регистрами. |
| `coils`, `registers`, `value`, `fc`, `data`, `data_len` | Coils/registers — входные значения, value — одно значение. Raw PDU передаёт function code fc и data_len байтов data. |

- [`net\modbus\nmbs_send_raw_pdu`](../../docs/core_catalog/bindings/net.lm2#L27709)

  Отправка необработанного сигнала Modbus PDU. CRC on RTU будет рассчитана и отправлена этой function.

  **Результат:** NMBS_ERROR_NONE в случае успеха, в противном случае — другие ошибки.

  **Форма вызова [`nmbs_send_raw_pdu`](../../docs/core_catalog/bindings/net.lm2#L27709):**

  ```lm2
  net\modbus\nanomodbus\nmbs_send_raw_pdu(input_nmbs input_fc input_data input_data_len)
  ```

  **Реализация C:** [nanomodbus.c:2376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.c&lang=ru#line-2376)

  Источник: [nanomodbus.h:520](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=ru#line-520) · [Адаптер LMX: net.lm2:27696](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27696) · [nanomodbus.h:529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=ru#line-529) · [Адаптер LMX: net.lm2:27696](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27696)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_nanomodbus.ru.md#method-capi_0b3db436a56508fa).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Modbus](https://ru.wikipedia.org/wiki/Modbus) · [Исходник C: nanomodbus.h:529 (nanomodbus: nmbs_send_raw_pdu)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=ru#line-529) · [Адаптер LMX: net.lm2:27696](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27696)

- [`net\modbus\nmbs_write_file_record`](../../docs/core_catalog/bindings/net.lm2#L27578)

  Отправьте FC 21 (0x15) Запись файла.

  **Результат:** NMBS_ERROR_NONE в случае успеха, в противном случае — другие ошибки.

  **Форма вызова [`nmbs_write_file_record`](../../docs/core_catalog/bindings/net.lm2#L27578):**

  ```lm2
  net\modbus\nanomodbus\nmbs_write_file_record(input_nmbs input_file_number input_record_number input_registers input_count)
  ```

  **Реализация C:** [nanomodbus.c:2171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.c&lang=ru#line-2171)

  Источник: [nanomodbus.h:442](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=ru#line-442) · [Адаптер LMX: net.lm2:27564](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27564) · [nanomodbus.h:451](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=ru#line-451) · [Адаптер LMX: net.lm2:27564](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27564)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_nanomodbus.ru.md#method-capi_79551df3b5374d3f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Modbus](https://ru.wikipedia.org/wiki/Modbus) · [Исходник C: nanomodbus.h:451 (nanomodbus: nmbs_write_file_record)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=ru#line-451) · [Адаптер LMX: net.lm2:27564](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27564)

- [`net\modbus\nmbs_write_multiple_coils`](../../docs/core_catalog/bindings/net.lm2#L27542)

  Отправьте FC 15 (0x0F) Запишите несколько катушек

  **Результат:** NMBS_ERROR_NONE в случае успеха, в противном случае — другие ошибки.

  **Форма вызова [`nmbs_write_multiple_coils`](../../docs/core_catalog/bindings/net.lm2#L27542):**

  ```lm2
  net\modbus\nanomodbus\nmbs_write_multiple_coils(input_nmbs input_address input_quantity input_coils)
  ```

  **Реализация C:** [nanomodbus.c:2073](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.c&lang=ru#line-2073)

  Источник: [nanomodbus.h:410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=ru#line-410) · [Адаптер LMX: net.lm2:27530](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27530) · [nanomodbus.h:418](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=ru#line-418) · [Адаптер LMX: net.lm2:27530](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27530)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_nanomodbus.ru.md#method-capi_5869c1097fc90d25).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Modbus](https://ru.wikipedia.org/wiki/Modbus) · [Исходник C: nanomodbus.h:418 (nanomodbus: nmbs_write_multiple_coils)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=ru#line-418) · [Адаптер LMX: net.lm2:27530](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27530)

- [`net\modbus\nmbs_write_multiple_registers`](../../docs/core_catalog/bindings/net.lm2#L27559)

  Отправьте FC 16 (0x10) Запишите несколько регистров

  **Результат:** NMBS_ERROR_NONE в случае успеха, в противном случае — другие ошибки.

  **Форма вызова [`nmbs_write_multiple_registers`](../../docs/core_catalog/bindings/net.lm2#L27559):**

  ```lm2
  net\modbus\nanomodbus\nmbs_write_multiple_registers(input_nmbs input_address input_quantity input_registers)
  ```

  **Реализация C:** [nanomodbus.c:2107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.c&lang=ru#line-2107)

  Источник: [nanomodbus.h:420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=ru#line-420) · [Адаптер LMX: net.lm2:27547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27547) · [nanomodbus.h:428](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=ru#line-428) · [Адаптер LMX: net.lm2:27547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27547)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_nanomodbus.ru.md#method-capi_d598ed73619d0437).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Modbus](https://ru.wikipedia.org/wiki/Modbus) · [Исходник C: nanomodbus.h:428 (nanomodbus: nmbs_write_multiple_registers)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=ru#line-428) · [Адаптер LMX: net.lm2:27547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27547)

- [`net\modbus\nmbs_write_single_coil`](../../docs/core_catalog/bindings/net.lm2#L27510)

  Отправьте FC 05 (0x05) запрос на запись одной катушки.

  **Результат:** NMBS_ERROR_NONE в случае успеха, в противном случае — другие ошибки.

  **Форма вызова [`nmbs_write_single_coil`](../../docs/core_catalog/bindings/net.lm2#L27510):**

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

  **Реализация C:** [nanomodbus.c:2031](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.c&lang=ru#line-2031)

  Источник: [nanomodbus.h:392](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=ru#line-392) · [Адаптер LMX: net.lm2:27499](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27499) · [nanomodbus.h:399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=ru#line-399) · [Адаптер LMX: net.lm2:27499](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27499)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_nanomodbus.ru.md#method-capi_429f92611ca5076b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Modbus](https://ru.wikipedia.org/wiki/Modbus) · [Исходник C: nanomodbus.h:399 (nanomodbus: nmbs_write_single_coil)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=ru#line-399) · [Адаптер LMX: net.lm2:27499](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27499)

- [`net\modbus\nmbs_write_single_register`](../../docs/core_catalog/bindings/net.lm2#L27525)

  Отправьте FC 06 (0x06) запрос на запись одного регистра.

  **Результат:** NMBS_ERROR_NONE в случае успеха, в противном случае — другие ошибки.

  **Форма вызова [`nmbs_write_single_register`](../../docs/core_catalog/bindings/net.lm2#L27525):**

  ```lm2
  net\modbus\nanomodbus\nmbs_write_single_register(input_nmbs input_address input_value)
  ```

  **Реализация C:** [nanomodbus.c:2053](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.c&lang=ru#line-2053)

  Источник: [nanomodbus.h:401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=ru#line-401) · [Адаптер LMX: net.lm2:27515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27515) · [nanomodbus.h:408](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=ru#line-408) · [Адаптер LMX: net.lm2:27515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27515)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_nanomodbus.ru.md#method-capi_9660b78995c131cb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Modbus](https://ru.wikipedia.org/wiki/Modbus) · [Исходник C: nanomodbus.h:408 (nanomodbus: nmbs_write_single_register)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=ru#line-408) · [Адаптер LMX: net.lm2:27515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27515)

<a id="purpose-connection"></a>
## Соединение, адресация и параметры

Контекст связывает transport callback, адрес узла и параметры ожидания.

| Аргументы | Назначение и применение |
| --- | --- |
| `nmbs`, `platform_conf`, `callbacks`, `arg` | Nmbs хранит состояние клиента/сервера. Platform_conf задаёт транспортные callbacks, callbacks — обработчики сервера. Create инициализирует соответствующий объект; arg связывает пользовательские данные с выбранным набором callbacks. |
| `address_rtu`, `address`, `timeout_ms` | Address_rtu задаёт RTU unit сервера; address у set_destination_rtu_address — адрес удалённого RTU unit. Timeout_ms ограничивает ожидание следующего байта в миллисекундах. |
| `data`, `length`, `error` | Crc_calc читает length байтов data; error выбирает сообщение strerror. |

- [`net\modbus\nmbs_callbacks_create`](../../docs/core_catalog/bindings/net.lm2#L27855)

  Создайте новую структуру nmbs_callbacks.

  **Форма вызова [`nmbs_callbacks_create`](../../docs/core_catalog/bindings/net.lm2#L27855):**

  ```lm2
  net\modbus\nanomodbus\nmbs_callbacks_create(input_callbacks)
  ```

  **Реализация C:** [nanomodbus.c:1895](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.c&lang=ru#line-1895)

  Источник: [nanomodbus.h:305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=ru#line-305) · [Адаптер LMX: net.lm2:27850](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27850) · [nanomodbus.h:308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=ru#line-308) · [Адаптер LMX: net.lm2:27850](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27850)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_nanomodbus.ru.md#method-capi_63c99a8e5a69fb81).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Modbus](https://ru.wikipedia.org/wiki/Modbus) · [Исходник C: nanomodbus.h:308 (nanomodbus: nmbs_callbacks_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=ru#line-308) · [Адаптер LMX: net.lm2:27850](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27850)

- [`net\modbus\nmbs_client_create`](../../docs/core_catalog/bindings/net.lm2#L27477)

  Создайте нового клиента Modbus.

  **Результат:** NMBS_ERROR_NONE в случае успеха, NMBS_ERROR_INVALID_ARGUMENT в противном случае.

  **Форма вызова [`nmbs_client_create`](../../docs/core_catalog/bindings/net.lm2#L27477):**

  ```lm2
  net\modbus\nanomodbus\nmbs_client_create(input_nmbs input_platform_conf)
  ```

  **Реализация C:** [nanomodbus.c:1961](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.c&lang=ru#line-1961)

  Источник: [nanomodbus.h:338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=ru#line-338) · [Адаптер LMX: net.lm2:27467](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27467) · [nanomodbus.h:344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=ru#line-344) · [Адаптер LMX: net.lm2:27467](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27467)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_nanomodbus.ru.md#method-capi_fa0c996e9eac46f4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Modbus](https://ru.wikipedia.org/wiki/Modbus) · [Исходник C: nanomodbus.h:344 (nanomodbus: nmbs_client_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=ru#line-344) · [Адаптер LMX: net.lm2:27467](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27467)

- [`net\modbus\nmbs_crc_calc`](../../docs/core_catalog/bindings/net.lm2#L27383)

  Рассчитайте Modbus CRC некоторых данных.

  **Форма вызова [`nmbs_crc_calc`](../../docs/core_catalog/bindings/net.lm2#L27383):**

  ```lm2
  net\modbus\nanomodbus\nmbs_crc_calc(input_data input_length input_arg)
  ```

  **Реализация C:** [nanomodbus.c:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.c&lang=ru#line-281)

  Источник: [nanomodbus.h:541](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=ru#line-541) · [Адаптер LMX: net.lm2:27373](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27373) · [nanomodbus.h:546](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=ru#line-546) · [Адаптер LMX: net.lm2:27373](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27373)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_nanomodbus.ru.md#method-capi_bce7824b23c58671).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Modbus](https://ru.wikipedia.org/wiki/Modbus) · [Исходник C: nanomodbus.h:546 (nanomodbus: nmbs_crc_calc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=ru#line-546) · [Адаптер LMX: net.lm2:27373](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27373)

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

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_modbus_crc.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_modbus_crc.lm3&lang=ru&ref=main#line-1)

- [`net\modbus\nmbs_platform_conf_create`](../../docs/core_catalog/bindings/net.lm2#L27865)

  Создайте новую структуру nmbs_platform_conf.

  **Форма вызова [`nmbs_platform_conf_create`](../../docs/core_catalog/bindings/net.lm2#L27865):**

  ```lm2
  net\modbus\nanomodbus\nmbs_platform_conf_create(input_platform_conf)
  ```

  **Реализация C:** [nanomodbus.c:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.c&lang=ru#line-262)

  Источник: [nanomodbus.h:293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=ru#line-293) · [Адаптер LMX: net.lm2:27860](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27860) · [nanomodbus.h:296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=ru#line-296) · [Адаптер LMX: net.lm2:27860](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27860)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_nanomodbus.ru.md#method-capi_148e00fd8ed9464d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Modbus](https://ru.wikipedia.org/wiki/Modbus) · [Исходник C: nanomodbus.h:296 (nanomodbus: nmbs_platform_conf_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=ru#line-296) · [Адаптер LMX: net.lm2:27860](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27860)

- [`net\modbus\nmbs_server_create`](../../docs/core_catalog/bindings/net.lm2#L27748)

  Создайте новый сервер Modbus.

  **Результат:** NMBS_ERROR_NONE в случае успеха, NMBS_ERROR_INVALID_ARGUMENT в противном случае.

  **Форма вызова [`nmbs_server_create`](../../docs/core_catalog/bindings/net.lm2#L27748):**

  ```lm2
  net\modbus\nanomodbus\nmbs_server_create(input_nmbs input_address_rtu input_platform_conf input_callbacks)
  ```

  **Реализация C:** [nanomodbus.c:1901](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.c&lang=ru#line-1901)

  Источник: [nanomodbus.h:310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=ru#line-310) · [Адаптер LMX: net.lm2:27733](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27733) · [nanomodbus.h:318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=ru#line-318) · [Адаптер LMX: net.lm2:27733](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27733)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_nanomodbus.ru.md#method-capi_c00a582f5b2df6c3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Modbus](https://ru.wikipedia.org/wiki/Modbus) · [Исходник C: nanomodbus.h:318 (nanomodbus: nmbs_server_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=ru#line-318) · [Адаптер LMX: net.lm2:27733](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27733)

- [`net\modbus\nmbs_server_poll`](../../docs/core_catalog/bindings/net.lm2#L27879)

  Обрабатывать входящие запросы к серверу. Эту function следует вызывать в цикле, чтобы обработать любой входящий запрос. Его максимальная продолжительность, в случае отсутствия полученного запроса, равна значению, установленному с помощью nmbs_set_read_timeout() (если не установлено значение < 0).

  **Результат:** NMBS_ERROR_NONE в случае успеха, в противном случае — другие ошибки.

  **Форма вызова [`nmbs_server_poll`](../../docs/core_catalog/bindings/net.lm2#L27879):**

  ```lm2
  net\modbus\nanomodbus\nmbs_server_poll(input_nmbs)
  ```

  **Реализация C:** [nanomodbus.c:1920](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.c&lang=ru#line-1920)

  Источник: [nanomodbus.h:321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=ru#line-321) · [Адаптер LMX: net.lm2:27870](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27870) · [nanomodbus.h:328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=ru#line-328) · [Адаптер LMX: net.lm2:27870](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27870)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_nanomodbus.ru.md#method-capi_346021da5466ae43).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Википедия: Modbus](https://ru.wikipedia.org/wiki/Modbus) · [Исходник C: nanomodbus.h:328 (nanomodbus: nmbs_server_poll)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=ru#line-328) · [Адаптер LMX: net.lm2:27870](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27870)

- [`net\modbus\nmbs_set_byte_timeout`](../../docs/core_catalog/bindings/net.lm2#L27395)

  Установите timeout между приемом/передачей двух последовательных byte.

  **Форма вызова [`nmbs_set_byte_timeout`](../../docs/core_catalog/bindings/net.lm2#L27395):**

  ```lm2
  net\modbus\nanomodbus\nmbs_set_byte_timeout(input_nmbs input_timeout_ms)
  ```

  **Реализация C:** [nanomodbus.c:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.c&lang=ru#line-257)

  Источник: [nanomodbus.h:287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=ru#line-287) · [Адаптер LMX: net.lm2:27388](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27388) · [nanomodbus.h:291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=ru#line-291) · [Адаптер LMX: net.lm2:27388](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27388)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_nanomodbus.ru.md#method-capi_e5d2ecb1ab826809).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Modbus](https://ru.wikipedia.org/wiki/Modbus) · [Исходник C: nanomodbus.h:291 (nanomodbus: nmbs_set_byte_timeout)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=ru#line-291) · [Адаптер LMX: net.lm2:27388](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27388)

- [`net\modbus\nmbs_set_callbacks_arg`](../../docs/core_catalog/bindings/net.lm2#L27416)

  Установите pointer на argument пользовательских данных, передаваемый в callback запроса сервера.

  **Форма вызова [`nmbs_set_callbacks_arg`](../../docs/core_catalog/bindings/net.lm2#L27416):**

  ```lm2
  net\modbus\nanomodbus\nmbs_set_callbacks_arg(input_nmbs input_arg)
  ```

  **Реализация C:** [nanomodbus.c:1954](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.c&lang=ru#line-1954)

  Источник: [nanomodbus.h:330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=ru#line-330) · [Адаптер LMX: net.lm2:27409](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27409) · [nanomodbus.h:334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=ru#line-334) · [Адаптер LMX: net.lm2:27409](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27409)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_nanomodbus.ru.md#method-capi_ef6d0e3a2b01d6ec).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Modbus](https://ru.wikipedia.org/wiki/Modbus) · [Исходник C: nanomodbus.h:334 (nanomodbus: nmbs_set_callbacks_arg)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=ru#line-334) · [Адаптер LMX: net.lm2:27409](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27409)

- [`net\modbus\nmbs_set_destination_rtu_address`](../../docs/core_catalog/bindings/net.lm2#L27691)

  Установите адрес сервера-получателя следующего запроса на транспорте RTU.

  **Форма вызова [`nmbs_set_destination_rtu_address`](../../docs/core_catalog/bindings/net.lm2#L27691):**

  ```lm2
  net\modbus\nanomodbus\nmbs_set_destination_rtu_address(input_nmbs input_address)
  ```

  **Реализация C:** [nanomodbus.c:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.c&lang=ru#line-271)

  Источник: [nanomodbus.h:346](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=ru#line-346) · [Адаптер LMX: net.lm2:27684](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27684) · [nanomodbus.h:350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=ru#line-350) · [Адаптер LMX: net.lm2:27684](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27684)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_nanomodbus.ru.md#method-capi_9843b2b70f975cfa).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Modbus](https://ru.wikipedia.org/wiki/Modbus) · [Исходник C: nanomodbus.h:350 (nanomodbus: nmbs_set_destination_rtu_address)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=ru#line-350) · [Адаптер LMX: net.lm2:27684](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27684)

- [`net\modbus\nmbs_set_platform_arg`](../../docs/core_catalog/bindings/net.lm2#L27423)

  Установите pointer на argument пользовательских данных, передаваемый function платформы.

  **Форма вызова [`nmbs_set_platform_arg`](../../docs/core_catalog/bindings/net.lm2#L27423):**

  ```lm2
  net\modbus\nanomodbus\nmbs_set_platform_arg(input_nmbs input_arg)
  ```

  **Реализация C:** [nanomodbus.c:276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.c&lang=ru#line-276)

  Источник: [nanomodbus.h:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=ru#line-298) · [Адаптер LMX: net.lm2:27409](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27409) · [nanomodbus.h:302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=ru#line-302) · [Адаптер LMX: net.lm2:27409](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27409)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_nanomodbus.ru.md#method-capi_c0fef3744b773109).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Modbus](https://ru.wikipedia.org/wiki/Modbus) · [Исходник C: nanomodbus.h:302 (nanomodbus: nmbs_set_platform_arg)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=ru#line-302) · [Адаптер LMX: net.lm2:27409](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27409)

- [`net\modbus\nmbs_strerror`](../../docs/core_catalog/bindings/net.lm2#L27821)

  Преобразование nmbs_error в string

  **Результат:** строковое представление ошибки

  **Форма вызова [`nmbs_strerror`](../../docs/core_catalog/bindings/net.lm2#L27821):**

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

  **Реализация C:** [nanomodbus.c:2418](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.c&lang=ru#line-2418)

  Источник: [nanomodbus.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=ru#line-549) · [Адаптер LMX: net.lm2:27814](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27814) · [nanomodbus.h:554](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=ru#line-554) · [Адаптер LMX: net.lm2:27814](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27814)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_nanomodbus.ru.md#method-capi_3ba89788dff69a56).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Modbus](https://ru.wikipedia.org/wiki/Modbus) · [Исходник C: nanomodbus.h:554 (nanomodbus: nmbs_strerror)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanomodbus%2Fnanomodbus.h&lang=ru#line-554) · [Адаптер LMX: net.lm2:27814](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27814)

<a id="example-capi_bce7824b23c58671"></a>
### Пример на LMX · `nmbs_crc_calc`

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

[`nmbs_crc_calc`](../../docs/core_catalog/bindings/help/control_extra_nanomodbus.ru.md#method-capi_bce7824b23c58671) · [Исходные данные](../../docs/core_catalog/bindings/control_extra_nanomodbus.help.lm2#L65) · [Проверка вызова](../../docs/core_catalog/bindings/control_extra_nanomodbus.help.lm2#L81)

**Практические примеры**

- [Проверить контрольную сумму запроса Modbus](../../docs/core_catalog/bindings/help/control_extra_nanomodbus.ru.md#scenario-more_systems_modbus_crc)
