# Устройства

Устройства — библиотека SDL 3.

[Все группы операторов](../operators.ru.md)

Группа: `io\device`.

Устройства HID передают кнопки, оси и другие значения в отчётах — байтовых блоках заданного устройством формата. Начните с перечисления и открытия устройства, затем принимайте входные отчёты, отправляйте выходные и читайте или меняйте feature reports.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3) | Платформенные службы, ввод, звук, графика и переносимые операции стандартной библиотеки. |

## Содержание

- [Чтение](#purpose-reading)
- [Запись](#purpose-writing)
- [Открытие, устройства и параметры](#purpose-devices)

<a id="purpose-reading"></a>
## Чтение

Чтение возвращает данные и фактически полученную длину; конец входа и ошибка обрабатываются по результату метода.

- `io\device\SDL_hid_get_input_report` — Получить входной отчёт устройства HID.
- `io\device\SDL_hid_get_report_descriptor` — Получить дескриптор отчёта устройства HID.
- `io\device\SDL_hid_read` — Прочитать входной отчёт устройства HID.
- `io\device\SDL_hid_read_timeout` — Прочитать входной отчёт устройства HID с ограничением времени ожидания.

<a id="purpose-writing"></a>
## Запись

Запись передаёт подготовленные данные и сообщает о выполненной части операции.

- `io\device\SDL_hid_send_feature_report`
- `io\device\SDL_hid_write` — Записать выходной отчёт в устройство HID.

<a id="purpose-devices"></a>
## Открытие, устройства и параметры

Открытие выбирает источник или назначение и создаёт состояние последующих операций.

- `io\device\SDL_hid_ble_scan` — Начать или остановить поиск BLE на iOS и tvOS для сопряжения Steam Controller.
- `io\device\SDL_hid_close` — Закрыть устройство HID.
- `io\device\SDL_hid_device_change_count` — Проверить, могли ли устройства быть добавлены или удалены.
- `io\device\SDL_hid_enumerate` — Перечислить устройства HID.
- `io\device\SDL_hid_exit` — Завершить работу библиотеки HIDAPI.
- `io\device\SDL_hid_free_enumeration` — Освободить связный список перечисленных устройств.
- `io\device\SDL_hid_get_device_info` — Получить сведения об устройстве HID.
- `io\device\SDL_hid_get_feature_report` — Получить Feature Report устройства HID.
- `io\device\SDL_hid_get_indexed_string` — Получить строку устройства HID по её индексу.
- `io\device\SDL_hid_get_manufacturer_string` — Получить строку производителя устройства HID.
- `io\device\SDL_hid_get_product_string` — Получить строку названия продукта устройства HID.
- `io\device\SDL_hid_get_properties` — Получить свойства `SDL_hid_device`.
- `io\device\SDL_hid_get_serial_number_string` — Получить строку серийного номера устройства HID.
- `io\device\SDL_hid_init` — Инициализировать библиотеку HIDAPI.
- `io\device\SDL_hid_open` — Открыть устройство HID по Vendor ID (VID), Product ID (PID) и необязательному серийному номеру.
- `io\device\SDL_hid_open_path` — Открыть устройство HID по пути.
- `io\device\SDL_hid_set_nonblocking` — Перевести дескриптор устройства в неблокирующий режим.

[Все группы операторов](../operators.ru.md)
