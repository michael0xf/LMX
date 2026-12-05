# Устройства

Устройства — библиотека SDL 3.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `io\device`.

Устройства HID передают кнопки, оси и другие значения в отчётах — байтовых блоках заданного устройством формата. Начните с перечисления и открытия устройства, затем принимайте входные отчёты, отправляйте выходные и читайте или меняйте feature reports.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/io.lm2#L12) | Платформенные службы, ввод, звук, графика и переносимые операции стандартной библиотеки. |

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

- [`io\device\hid_get_input_report`](../../docs/core_catalog/bindings/io.lm2#L456) — Получить входной отчёт устройства HID.
- [`io\device\hid_get_report_descriptor`](../../docs/core_catalog/bindings/io.lm2#L460) — Получить дескриптор отчёта устройства HID.
- [`io\device\hid_read`](../../docs/core_catalog/bindings/io.lm2#L465) — Прочитать входной отчёт устройства HID.
- [`io\device\hid_read_timeout`](../../docs/core_catalog/bindings/io.lm2#L466) — Прочитать входной отчёт устройства HID с ограничением времени ожидания.

<a id="purpose-writing"></a>
## Запись

Запись передаёт подготовленные данные и сообщает о выполненной части операции.

| Аргументы | Назначение и применение |
| --- | --- |
| `dev` | Открытое HID-устройство назначения. |
| `data`, `length` | Входной отчёт и его размер в байтах, включая идентификатор отчёта в data[0]. Для отчёта без номера первым байтом передают 0. |

- [`io\device\hid_send_feature_report`](../../docs/core_catalog/bindings/io.lm2#L467)
- [`io\device\hid_write`](../../docs/core_catalog/bindings/io.lm2#L469) — Записать выходной отчёт в устройство HID.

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

- [`io\device\hid_ble_scan`](../../docs/core_catalog/bindings/io.lm2#L447) — Начать или остановить поиск BLE на iOS и tvOS для сопряжения Steam Controller.
- [`io\device\hid_close`](../../docs/core_catalog/bindings/io.lm2#L448) — Закрыть устройство HID.
- [`io\device\hid_device_change_count`](../../docs/core_catalog/bindings/io.lm2#L449) — Проверить, могли ли устройства быть добавлены или удалены.
- [`io\device\hid_enumerate`](../../docs/core_catalog/bindings/io.lm2#L450) — Перечислить устройства HID.
- [`io\device\hid_exit`](../../docs/core_catalog/bindings/io.lm2#L451) — Завершить работу библиотеки HIDAPI.
- [`io\device\hid_free_enumeration`](../../docs/core_catalog/bindings/io.lm2#L452) — Освободить связный список перечисленных устройств.
- [`io\device\hid_get_device_info`](../../docs/core_catalog/bindings/io.lm2#L453) — Получить сведения об устройстве HID.
- [`io\device\hid_get_feature_report`](../../docs/core_catalog/bindings/io.lm2#L454) — Получить Feature Report устройства HID.
- [`io\device\hid_get_indexed_string`](../../docs/core_catalog/bindings/io.lm2#L455) — Получить строку устройства HID по её индексу.
- [`io\device\hid_get_manufacturer_string`](../../docs/core_catalog/bindings/io.lm2#L457) — Получить строку производителя устройства HID.
- [`io\device\hid_get_product_string`](../../docs/core_catalog/bindings/io.lm2#L458) — Получить строку названия продукта устройства HID.
- [`io\device\hid_get_properties`](../../docs/core_catalog/bindings/io.lm2#L459) — Получить свойства `SDL_hid_device`.
- [`io\device\hid_get_serial_number_string`](../../docs/core_catalog/bindings/io.lm2#L461) — Получить строку серийного номера устройства HID.
- [`io\device\hid_init`](../../docs/core_catalog/bindings/io.lm2#L462) — Инициализировать библиотеку HIDAPI.
- [`io\device\hid_open`](../../docs/core_catalog/bindings/io.lm2#L463) — Открыть устройство HID по Vendor ID (VID), Product ID (PID) и необязательному серийному номеру.
- [`io\device\hid_open_path`](../../docs/core_catalog/bindings/io.lm2#L464) — Открыть устройство HID по пути.
- [`io\device\hid_set_nonblocking`](../../docs/core_catalog/bindings/io.lm2#L468) — Перевести дескриптор устройства в неблокирующий режим.

[Все группы операторов](../operators.ru.md)
