# Устройства

Устройства — библиотека SDL 3.

[Все группы операторов](../operators.ru.md)

Группа: `io\device`.

| Библиотека | Справка | Адаптеры | Каталог |
| --- | --- | --- | --- |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3) | [Каталог](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx) |

## Содержание

- [Чтение](#purpose-reading)
- [Запись](#purpose-writing)
- [Открытие, устройства и параметры](#purpose-devices)

<a id="purpose-reading"></a>
## Чтение

- [`io\device\SDL_hid_get_input_report`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6245) — Получить входной отчёт устройства HID.
- [`io\device\SDL_hid_get_report_descriptor`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6249) — Получить дескриптор отчёта устройства HID.
- [`io\device\SDL_hid_read`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6254) — Прочитать входной отчёт устройства HID.
- [`io\device\SDL_hid_read_timeout`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6255) — Прочитать входной отчёт устройства HID с ограничением времени ожидания.

<a id="purpose-writing"></a>
## Запись

- [`io\device\SDL_hid_send_feature_report`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6256)
- [`io\device\SDL_hid_write`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6258) — Записать выходной отчёт в устройство HID.

<a id="purpose-devices"></a>
## Открытие, устройства и параметры

- [`io\device\SDL_hid_ble_scan`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6236) — Начать или остановить поиск BLE на iOS и tvOS для сопряжения Steam Controller.
- [`io\device\SDL_hid_close`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6237) — Закрыть устройство HID.
- [`io\device\SDL_hid_device_change_count`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6238) — Проверить, могли ли устройства быть добавлены или удалены.
- [`io\device\SDL_hid_enumerate`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6239) — Перечислить устройства HID.
- [`io\device\SDL_hid_exit`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6240) — Завершить работу библиотеки HIDAPI.
- [`io\device\SDL_hid_free_enumeration`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6241) — Освободить связный список перечисленных устройств.
- [`io\device\SDL_hid_get_device_info`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6242) — Получить сведения об устройстве HID.
- [`io\device\SDL_hid_get_feature_report`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6243) — Получить Feature Report устройства HID.
- [`io\device\SDL_hid_get_indexed_string`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6244) — Получить строку устройства HID по её индексу.
- [`io\device\SDL_hid_get_manufacturer_string`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6246) — Получить строку производителя устройства HID.
- [`io\device\SDL_hid_get_product_string`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6247) — Получить строку названия продукта устройства HID.
- [`io\device\SDL_hid_get_properties`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6248) — Получить свойства `SDL_hid_device`.
- [`io\device\SDL_hid_get_serial_number_string`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6250) — Получить строку серийного номера устройства HID.
- [`io\device\SDL_hid_init`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6251) — Инициализировать библиотеку HIDAPI.
- [`io\device\SDL_hid_open`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6252) — Открыть устройство HID по Vendor ID (VID), Product ID (PID) и необязательному серийному номеру.
- [`io\device\SDL_hid_open_path`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6253) — Открыть устройство HID по пути.
- [`io\device\SDL_hid_set_nonblocking`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6257) — Перевести дескриптор устройства в неблокирующий режим.

[Все группы операторов](../operators.ru.md)
