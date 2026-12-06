# Устройства

Устройства — библиотека SDL 3.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `io\device`.

Устройства HID передают кнопки, оси и другие значения в отчётах — байтовых блоках заданного устройством формата. Начните с перечисления и открытия устройства, затем принимайте входные отчёты, отправляйте выходные и читайте или меняйте feature reports.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/io.lm2#L5) | Платформенные службы, ввод, звук, графика и переносимые операции стандартной библиотеки. |

## Содержание

- [Чтение](#purpose-reading)
- [Запись](#purpose-writing)
- [Открытие, устройства и параметры](#purpose-devices)

<a id="purpose-reading"></a>
## Чтение

Чтение возвращает данные и фактически полученную длину; конец входа и ошибка обрабатываются по результату метода.

| Аргументы | Назначение и применение |
| --- | --- |
| `dev` | HID-устройство, открытое SDL_hid_open/open_path. |
| `data`, `length` | Выходной буфер на length байтов. Для get_input_report сначала задают идентификатор отчёта в data[0], включая 0 для отчёта без номера; read получает следующий входной отчёт. |
| `buf`, `buf_size` | Буфер для двоичного дескриптора отчёта и его ёмкость в байтах. |
| `milliseconds` | Предел ожидания read_timeout в миллисекундах; -1 означает блокирующее ожидание. |

- [`io\device\hid_get_input_report`](../../docs/core_catalog/bindings/io.lm2#L132)

  Get an input report from a HID device.

  **Результат:** the number of bytes read plus one for the report ID (which is
  still in the first byte), or -1 on on failure; call SDL_GetError()
  for more information.

  **Форма вызова:**

  ```lm2
  io\device\sdl\hid_get_input_report(dev := input_dev; data := input_data; length := input_length)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_hidapi.h:441](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_hidapi.h#L441) · [SDL_hidapi.h:462](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_hidapi.h#L462)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_52c8bc95baeec7cc).

- [`io\device\hid_get_report_descriptor`](../../docs/core_catalog/bindings/io.lm2#L100)

  Get a report descriptor from a HID device.

  **Результат:** the number of bytes actually copied or -1 on failure; call
  SDL_GetError() for more information.

  **Форма вызова:**

  ```lm2
  io\device\sdl\hid_get_report_descriptor(dev := input_dev; buf := input_buf; buf_size := input_buf_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_hidapi.h:540](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_hidapi.h#L540) · [SDL_hidapi.h:554](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_hidapi.h#L554)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_02e93c1250e57912).

- [`io\device\hid_read`](../../docs/core_catalog/bindings/io.lm2#L143)

  Read an Input report from a HID device.

  **Результат:** the actual number of bytes read and -1 on failure; call
  SDL_GetError() for more information. If no packet was available to
  be read and the handle is in non-blocking mode, this function
  returns 0.

  **Форма вызова:**

  ```lm2
  io\device\sdl\hid_read(dev := input_dev; data := input_data; length := input_length)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_hidapi.h:353](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_hidapi.h#L353) · [SDL_hidapi.h:372](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_hidapi.h#L372)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f0c71d80cac7b5db).

- [`io\device\hid_read_timeout`](../../docs/core_catalog/bindings/io.lm2#L163)

  Read an Input report from a HID device with timeout.

  **Результат:** the actual number of bytes read and -1 on on failure; call
  SDL_GetError() for more information. If no packet was available to
  be read within the timeout period, this function returns 0.

  **Форма вызова:**

  ```lm2
  io\device\sdl\hid_read_timeout(dev := input_dev; data := input_data; length := input_length; milliseconds := input_milliseconds)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_hidapi.h:332](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_hidapi.h#L332) · [SDL_hidapi.h:351](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_hidapi.h#L351)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1ba930e6a7821a3a).

<a id="purpose-writing"></a>
## Запись

Запись передаёт подготовленные данные и сообщает о выполненной части операции.

| Аргументы | Назначение и применение |
| --- | --- |
| `dev` | Открытое HID-устройство назначения. |
| `data`, `length` | Входной отчёт и его размер в байтах, включая идентификатор отчёта в data[0]. Для отчёта без номера первым байтом передают 0. |

- [`io\device\hid_send_feature_report`](../../docs/core_catalog/bindings/io.lm2#L75)

  Send a Feature report to the device.

  **Результат:** the actual number of bytes written and -1 on failure; call
  SDL_GetError() for more information.

  **Форма вызова:**

  ```lm2
  io\device\sdl\hid_send_feature_report(dev := input_dev; data := input_data; length := input_length)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_hidapi.h:393](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_hidapi.h#L393) · [SDL_hidapi.h:416](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_hidapi.h#L416)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_03559425693b43f5).

- [`io\device\hid_write`](../../docs/core_catalog/bindings/io.lm2#L84)

  Write an Output report to a HID device.

  **Результат:** the actual number of bytes written and -1 on on failure; call
  SDL_GetError() for more information.

  **Форма вызова:**

  ```lm2
  io\device\sdl\hid_write(dev := input_dev; data := input_data; length := input_length)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_hidapi.h:305](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_hidapi.h#L305) · [SDL_hidapi.h:330](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_hidapi.h#L330)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8fbd36be6838c0d6).

<a id="purpose-devices"></a>
## Открытие, устройства и параметры

Открытие выбирает источник или назначение и создаёт состояние последующих операций.

| Аргументы | Назначение и применение |
| --- | --- |
| `dev` | Открытое HID-устройство для запроса свойств, изменения режима или закрытия. |
| `vendor_id`, `product_id`, `serial_number`, `path` | Open выбирает VID/PID и необязательный серийный номер; open_path — путь. В enumerate нулевые VID/PID снимают соответствующий фильтр. |
| `devs` | Список устройств, полученный enumerate и передаваемый free_enumeration для освобождения. |
| `data`, `length` | Get_feature_report заполняет буфер на length байтов. До вызова data[0] содержит идентификатор отчёта либо 0 для отчёта без номера. |
| `string_index`, `string`, `maxlen` | String_index выбирает строковый дескриптор; string — выходной буфер, maxlen — его ёмкость в элементах wchar_t. |
| `active`, `nonblock` | Active включает поиск BLE-устройств; nonblock = 1 включает неблокирующее чтение выбранного dev. |

Init/exit управляют подсистемой HID без аргументов; device_change_count возвращает счётчик изменений списка устройств.

- [`io\device\hid_ble_scan`](../../docs/core_catalog/bindings/io.lm2#L13)

  Start or stop a BLE scan on iOS and tvOS to pair Steam Controllers.

  **Форма вызова:**

  ```lm2
  io\device\sdl\hid_ble_scan(active := input_active)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_hidapi.h:556](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_hidapi.h#L556) · [SDL_hidapi.h:563](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_hidapi.h#L563)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_fb18ed571759d8b6).

- [`io\device\hid_close`](../../docs/core_catalog/bindings/io.lm2#L281)

  Close a HID device.

  **Результат:** 0 on success or a negative error code on failure; call
  SDL_GetError() for more information.

  **Форма вызова:**

  ```lm2
  io\device\sdl\hid_close(dev := input_dev)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_hidapi.h:464](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_hidapi.h#L464) · [SDL_hidapi.h:473](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_hidapi.h#L473)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b4d54f4f91eefd37).

- [`io\device\hid_device_change_count`](../../docs/core_catalog/bindings/io.lm2#L241)

  Check to see if devices may have been added or removed.

  **Результат:** a change counter that is incremented with each potential device
  change, or 0 if device change detection isn't available.

  **Форма вызова:**

  ```lm2
  io\device\sdl\hid_device_change_count()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [SDL_hidapi.h:194](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_hidapi.h#L194) · [SDL_hidapi.h:213](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_hidapi.h#L213)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7dc3ac42d9858536).

- [`io\device\hid_enumerate`](../../docs/core_catalog/bindings/io.lm2#L42)

  Enumerate the HID Devices.

  **Результат:** a pointer to a linked list of type SDL_hid_device_info, containing
  information about the HID devices attached to the system, or NULL
  in the case of failure. Free this linked list by calling
  SDL_hid_free_enumeration().

  **Форма вызова:**

  ```lm2
  io\device\sdl\hid_enumerate(vendor_id := input_vendor_id; product_id := input_product_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_hidapi.h:215](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_hidapi.h#L215) · [SDL_hidapi.h:241](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_hidapi.h#L241)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1951b67f3cebbbd8).

- [`io\device\hid_exit`](../../docs/core_catalog/bindings/io.lm2#L251)

  Finalize the HIDAPI library.

  **Результат:** 0 on success or a negative error code on failure; call
  SDL_GetError() for more information.

  **Форма вызова:**

  ```lm2
  io\device\sdl\hid_exit()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [SDL_hidapi.h:179](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_hidapi.h#L179) · [SDL_hidapi.h:192](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_hidapi.h#L192)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3946230861bc0584).

- [`io\device\hid_free_enumeration`](../../docs/core_catalog/bindings/io.lm2#L303)

  Free an enumeration linked list.

  **Форма вызова:**

  ```lm2
  io\device\sdl\hid_free_enumeration(devs := input_devs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_hidapi.h:243](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_hidapi.h#L243) · [SDL_hidapi.h:253](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_hidapi.h#L253)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5bf5a74159897a17).

- [`io\device\hid_get_device_info`](../../docs/core_catalog/bindings/io.lm2#L293)

  Get the device info from a HID device.

  **Результат:** a pointer to the SDL_hid_device_info for this hid_device or NULL
  on failure; call SDL_GetError() for more information. This struct
  is valid until the device is closed with SDL_hid_close().

  **Форма вызова:**

  ```lm2
  io\device\sdl\hid_get_device_info(dev := input_dev)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_hidapi.h:528](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_hidapi.h#L528) · [SDL_hidapi.h:538](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_hidapi.h#L538)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c51ea612764c4e66).

- [`io\device\hid_get_feature_report`](../../docs/core_catalog/bindings/io.lm2#L119)

  Get a feature report from a HID device.

  **Результат:** the number of bytes read plus one for the report ID (which is
  still in the first byte), or -1 on on failure; call SDL_GetError()
  for more information.

  **Форма вызова:**

  ```lm2
  io\device\sdl\hid_get_feature_report(dev := input_dev; data := input_data; length := input_length)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_hidapi.h:418](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_hidapi.h#L418) · [SDL_hidapi.h:439](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_hidapi.h#L439)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_efc010c3e4ba20dc).

- [`io\device\hid_get_indexed_string`](../../docs/core_catalog/bindings/io.lm2#L195)

  Get a string from a HID device, based on its string index.

  **Результат:** 0 on success or a negative error code on failure; call
  SDL_GetError() for more information.

  **Форма вызова:**

  ```lm2
  io\device\sdl\hid_get_indexed_string(dev := input_dev; string_index := input_string_index; string := input_string; maxlen := input_maxlen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_hidapi.h:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_hidapi.h#L514) · [SDL_hidapi.h:526](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_hidapi.h#L526)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_97adcbe6ce69b39b).

- [`io\device\hid_get_manufacturer_string`](../../docs/core_catalog/bindings/io.lm2#L211)

  Get The Manufacturer String from a HID device.

  **Результат:** 0 on success or a negative error code on failure; call
  SDL_GetError() for more information.

  **Форма вызова:**

  ```lm2
  io\device\sdl\hid_get_manufacturer_string(dev := input_dev; string := input_string; maxlen := input_maxlen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_hidapi.h:475](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_hidapi.h#L475) · [SDL_hidapi.h:486](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_hidapi.h#L486)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9b67b2a31ff5a56a).

- [`io\device\hid_get_product_string`](../../docs/core_catalog/bindings/io.lm2#L220)

  Get The Product String from a HID device.

  **Результат:** 0 on success or a negative error code on failure; call
  SDL_GetError() for more information.

  **Форма вызова:**

  ```lm2
  io\device\sdl\hid_get_product_string(dev := input_dev; string := input_string; maxlen := input_maxlen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_hidapi.h:488](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_hidapi.h#L488) · [SDL_hidapi.h:499](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_hidapi.h#L499)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_57f8d82559a34ec9).

- [`io\device\hid_get_properties`](../../docs/core_catalog/bindings/io.lm2#L270)

  Get the properties associated with an SDL_hid_device.

  **Результат:** a valid property ID on success or 0 on failure; call
  SDL_GetError() for more information.

  **Форма вызова:**

  ```lm2
  io\device\sdl\hid_get_properties(dev := input_dev)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_hidapi.h:287](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_hidapi.h#L287) · [SDL_hidapi.h:301](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_hidapi.h#L301)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_290fb28b0b8e66cf).

- [`io\device\hid_get_serial_number_string`](../../docs/core_catalog/bindings/io.lm2#L229)

  Get The Serial Number String from a HID device.

  **Результат:** 0 on success or a negative error code on failure; call
  SDL_GetError() for more information.

  **Форма вызова:**

  ```lm2
  io\device\sdl\hid_get_serial_number_string(dev := input_dev; string := input_string; maxlen := input_maxlen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_hidapi.h:501](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_hidapi.h#L501) · [SDL_hidapi.h:512](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_hidapi.h#L512)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2a2aded1b6ed32a8).

- [`io\device\hid_init`](../../docs/core_catalog/bindings/io.lm2#L258)

  Initialize the HIDAPI library.

  **Результат:** 0 on success or a negative error code on failure; call
  SDL_GetError() for more information.

  **Форма вызова:**

  ```lm2
  io\device\sdl\hid_init()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [SDL_hidapi.h:159](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_hidapi.h#L159) · [SDL_hidapi.h:177](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_hidapi.h#L177)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_58d415123058211b).

- [`io\device\hid_open`](../../docs/core_catalog/bindings/io.lm2#L59)

  Open a HID device using a Vendor ID (VID), Product ID (PID) and optionally a serial number.

  **Результат:** a pointer to a SDL_hid_device object on success or NULL on
  failure; call SDL_GetError() for more information.

  **Форма вызова:**

  ```lm2
  io\device\sdl\hid_open(vendor_id := input_vendor_id; product_id := input_product_id; serial_number := input_serial_number)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_hidapi.h:255](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_hidapi.h#L255) · [SDL_hidapi.h:271](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_hidapi.h#L271)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_66a104d18d2902a3).

- [`io\device\hid_open_path`](../../docs/core_catalog/bindings/io.lm2#L26)

  Open a HID device by its path name.

  **Результат:** a pointer to a SDL_hid_device object on success or NULL on
  failure; call SDL_GetError() for more information.

  **Форма вызова:**

  ```lm2
  io\device\sdl\hid_open_path(path := input_path)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_hidapi.h:273](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_hidapi.h#L273) · [SDL_hidapi.h:285](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_hidapi.h#L285)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_08eac81d3fb4233d).

- [`io\device\hid_set_nonblocking`](../../docs/core_catalog/bindings/io.lm2#L177)

  Set the device handle to be non-blocking.

  **Результат:** 0 on success or a negative error code on failure; call
  SDL_GetError() for more information.

  **Форма вызова:**

  ```lm2
  io\device\sdl\hid_set_nonblocking(dev := input_dev; nonblock := input_nonblock)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_hidapi.h:374](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_hidapi.h#L374) · [SDL_hidapi.h:391](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_hidapi.h#L391)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_eed71aaba108679e).

[Все группы операторов](../operators.ru.md)
