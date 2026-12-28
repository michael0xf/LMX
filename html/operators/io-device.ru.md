# Устройства

Устройства — библиотека SDL 3.

[Все группы операторов](../operators.ru.md)

**Adapter** — метод LMX, который передаёт аргументы функции внешней библиотеки. Таблицы используют имена её параметров. [Имена полей LMX, вызов и результат adapter](../operators.ru.md#adapter-use).

Группа: `io.device`.

Устройства HID передают кнопки, оси и другие значения в отчётах — байтовых блоках заданного устройством формата. Начните с перечисления и открытия устройства, затем принимайте входные отчёты, отправляйте выходные и читайте или меняйте feature reports.

| Библиотека | Справка | Adapters | Что делает |
| --- | --- | --- | --- |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/io.lm2#L4) | Платформенные службы, ввод, звук, графика и переносимые операции стандартной библиотеки. |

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

- [`io.device\hid_get_input_report`](../../docs/core_catalog/bindings/io.lm2#L161)

  Получите отчет о входных данных с устройства HID.

  **Результат:** количество прочитанных byte плюс один для отчета ID (который все еще находится в первом byte) или -1 при сбое; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_hid_get_input_report`](../../docs/core_catalog/bindings/io.lm2#L161):**

  ```lm2
  io.device\sdl\hid_get_input_report(input_dev input_data input_length)
  ```

  <a id="worked-capi_52c8bc95baeec7cc"></a>
  **Пример на LMX · `SDL_hid_get_input_report`**

  Сверим ответ `hid_get_input_report` с контрольным значением `expected` того же типа.

  ```lm2
  int:
      observed := io.device\sdl\hid_get_input_report(dev data length)
      matches := observed = expected
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Установите первый byte `data` в отчет ID отчета, который нужно прочитать.
  Обязательно оставьте место для этого дополнительного byte в `data`. По возвращении первый byte по-прежнему будет содержать отчет ID, а данные отчета начнутся с data[1].

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_hidapi.c:1623](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fhidapi%2FSDL_hidapi.c&lang=ru#line-1623)

  Источник: [SDL_hidapi.h:441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_hidapi.h&lang=ru#line-441) · [LMX adapter: io.lm2:133](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-133) · [SDL_hidapi.h:462](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_hidapi.h&lang=ru#line-462) · [LMX adapter: io.lm2:133](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-133)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_52c8bc95baeec7cc).

  <a id="reading-method-capi_52c8bc95baeec7cc"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`io.device\hid_get_report_descriptor`](../../docs/core_catalog/bindings/io.lm2#L129)

  Получите descriptor отчета с устройства HID.

  **Результат:** количество фактически скопированных byte или -1 в случае сбоя; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_hid_get_report_descriptor`](../../docs/core_catalog/bindings/io.lm2#L129):**

  ```lm2
  io.device\sdl\hid_get_report_descriptor(input_dev input_buf input_buf_size)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Пользователь должен предоставить предварительно выделенный buffer, в который будет скопирован descriptor. Рекомендуемый размер предварительно выделенного buffer — 4096 byte.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_hidapi.c:1683](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fhidapi%2FSDL_hidapi.c&lang=ru#line-1683)

  Источник: [SDL_hidapi.h:540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_hidapi.h&lang=ru#line-540) · [LMX adapter: io.lm2:118](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-118) · [SDL_hidapi.h:554](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_hidapi.h&lang=ru#line-554) · [LMX adapter: io.lm2:118](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-118)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_02e93c1250e57912).

  <a id="reading-method-capi_02e93c1250e57912"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`io.device\hid_read`](../../docs/core_catalog/bindings/io.lm2#L172)

  Прочтите отчет о вводе с устройства HID.

  **Результат:** фактическое количество прочитанных byte и -1 при сбое; позвоните SDL_GetError() для получения дополнительной информации. Если ни один packet не был доступен для чтения и handle находится в неблокирующем режиме, эта function возвращает 0.

  **Форма вызова [`SDL_hid_read`](../../docs/core_catalog/bindings/io.lm2#L172):**

  ```lm2
  io.device\sdl\hid_read(input_dev input_data input_length)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Отчеты о вводе возвращаются на хост через INTERRUPT IN endpoint.
  Первый byte будет содержать номер отчета, если устройство использует нумерованные отчеты.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_hidapi.c:1595](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fhidapi%2FSDL_hidapi.c&lang=ru#line-1595)

  Источник: [SDL_hidapi.h:353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_hidapi.h&lang=ru#line-353) · [LMX adapter: io.lm2:133](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-133) · [SDL_hidapi.h:372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_hidapi.h&lang=ru#line-372) · [LMX adapter: io.lm2:133](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-133)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f0c71d80cac7b5db).

  <a id="reading-method-capi_f0c71d80cac7b5db"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`io.device\hid_read_timeout`](../../docs/core_catalog/bindings/io.lm2#L192)

  Прочтите отчет о вводе с устройства HID с timeout.

  **Результат:** фактическое количество прочитанных byte и включение -1 в случае сбоя; позвоните SDL_GetError() для получения дополнительной информации. Если ни один packet не был доступен для чтения в течение периода ожидания, эта function возвращает 0.

  **Форма вызова [`SDL_hid_read_timeout`](../../docs/core_catalog/bindings/io.lm2#L192):**

  ```lm2
  io.device\sdl\hid_read_timeout(input_dev input_data input_length input_milliseconds)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Отчеты о вводе возвращаются на хост через INTERRUPT IN endpoint.
  Первый byte будет содержать номер отчета, если устройство использует нумерованные отчеты.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_hidapi.c:1588](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fhidapi%2FSDL_hidapi.c&lang=ru#line-1588)

  Источник: [SDL_hidapi.h:332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_hidapi.h&lang=ru#line-332) · [LMX adapter: io.lm2:177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-177) · [SDL_hidapi.h:351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_hidapi.h&lang=ru#line-351) · [LMX adapter: io.lm2:177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-177)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1ba930e6a7821a3a).

  <a id="reading-method-capi_1ba930e6a7821a3a"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

<a id="purpose-writing"></a>
## Запись

Запись передаёт подготовленные данные и сообщает о выполненной части операции.

| Аргументы | Назначение и применение |
| --- | --- |
| `dev` | Открытое HID-устройство назначения. |
| `data`, `length` | Входной отчёт и его размер в байтах, включая идентификатор отчёта в data[0]. Для отчёта без номера первым байтом передают 0. |

- [`io.device\hid_send_feature_report`](../../docs/core_catalog/bindings/io.lm2#L72)

  Отправьте отчет о функции на устройство.

  **Результат:** фактическое количество записанных byte и -1 при сбое; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_hid_send_feature_report`](../../docs/core_catalog/bindings/io.lm2#L72):**

  ```lm2
  io.device\sdl\hid_send_feature_report(input_dev input_data input_length)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Отчеты о функциях отправляются через конечную точку управления как передача Set_Report. Первый byte `data` должен содержать отчет ID. Для устройств, которые поддерживают только один отчет, необходимо установить значение 0x0. Остальные byte содержат данные отчета. Поскольку отчет ID является обязательным, вызовы SDL_hid_send_feature_report() всегда будут содержать на один byte больше, чем содержится в отчете. Например, если длина скрытого отчета составляет 16 byte, byte 17 должны быть переданы в SDL_hid_send_feature_report(): отчет ID (или 0x0 для устройств, которые не используют нумерованные отчеты), за которыми следуют данные отчета (byte 16). В этом примере переданная длина будет 17.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_hidapi.c:1609](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fhidapi%2FSDL_hidapi.c&lang=ru#line-1609)

  Источник: [SDL_hidapi.h:393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_hidapi.h&lang=ru#line-393) · [LMX adapter: io.lm2:61](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-61) · [SDL_hidapi.h:416](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_hidapi.h&lang=ru#line-416) · [LMX adapter: io.lm2:61](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-61)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_03559425693b43f5).

  <a id="reading-method-capi_03559425693b43f5"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`io.device\hid_write`](../../docs/core_catalog/bindings/io.lm2#L81)

  Напишите отчет о выводе на устройство HID.

  **Результат:** фактическое количество записанных byte и включение -1 в случае сбоя; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_hid_write`](../../docs/core_catalog/bindings/io.lm2#L81):**

  ```lm2
  io.device\sdl\hid_write(input_dev input_data input_length)
  ```

  <a id="worked-capi_8fbd36be6838c0d6"></a>
  **Пример на LMX · `SDL_hid_write`**

  Сверим ответ `hid_write` с контрольным значением `expected` того же типа.

  ```lm2
  int:
      observed := io.device\sdl\hid_write(dev data length), matches := observed = expected
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Первый byte `data` должен содержать отчет ID. Для устройств, которые поддерживают только один отчет, необходимо установить значение 0x0. Остальные byte содержат данные отчета. Поскольку отчет ID является обязательным, вызовы SDL_hid_write() всегда будут содержать на один byte больше, чем содержится в отчете.
  Например, если длина скрытого отчета составляет 16 byte, byte 17 должны быть переданы в SDL_hid_write(), отчет ID (или 0x0 для устройств с одним отчетом), а затем данные отчета (byte 16). В этом примере переданная длина будет равна 17.

  SDL_hid_write() . Данные будут отправлены в первую конечную точку OUT, если таковая существует. Если этого не произойдет, данные будут отправлены через конечную точку управления (конечная точка 0).

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_hidapi.c:1581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fhidapi%2FSDL_hidapi.c&lang=ru#line-1581)

  Источник: [SDL_hidapi.h:305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_hidapi.h&lang=ru#line-305) · [LMX adapter: io.lm2:61](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-61) · [SDL_hidapi.h:330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_hidapi.h&lang=ru#line-330) · [LMX adapter: io.lm2:61](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-61)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8fbd36be6838c0d6).

  <a id="reading-method-capi_8fbd36be6838c0d6"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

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

- [`io.device\hid_ble_scan`](../../docs/core_catalog/bindings/io.lm2#L252)

  Запустите или остановите сканирование BLE на iOS и tvOS для сопряжения контроллеров Steam.

  **Форма вызова [`SDL_hid_ble_scan`](../../docs/core_catalog/bindings/io.lm2#L252):**

  ```lm2
  io.device\sdl\hid_ble_scan(input_active)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_hidapi.c:1690](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fhidapi%2FSDL_hidapi.c&lang=ru#line-1690)

  Источник: [SDL_hidapi.h:556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_hidapi.h&lang=ru#line-556) · [LMX adapter: io.lm2:247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-247) · [SDL_hidapi.h:563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_hidapi.h&lang=ru#line-563) · [LMX adapter: io.lm2:247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-247)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_fb18ed571759d8b6).

  <a id="reading-method-capi_fb18ed571759d8b6"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`io.device\hid_close`](../../docs/core_catalog/bindings/io.lm2#L304)

  Закройте устройство HID.

  **Результат:** 0 в случае успеха или отрицательный error code в случае неудачи; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_hid_close`](../../docs/core_catalog/bindings/io.lm2#L304):**

  ```lm2
  io.device\sdl\hid_close(input_dev)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_hidapi.c:1630](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fhidapi%2FSDL_hidapi.c&lang=ru#line-1630)

  Источник: [SDL_hidapi.h:464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_hidapi.h&lang=ru#line-464) · [LMX adapter: io.lm2:297](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-297) · [SDL_hidapi.h:473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_hidapi.h&lang=ru#line-473) · [LMX adapter: io.lm2:297](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-297)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b4d54f4f91eefd37).

  <a id="reading-method-capi_b4d54f4f91eefd37"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`io.device\hid_device_change_count`](../../docs/core_catalog/bindings/io.lm2#L264)

  Проверьте, были ли добавлены или удалены устройства.

  **Результат:** счетчик изменений, который увеличивается при каждом потенциальном изменении устройства, или 0, если обнаружение изменения устройства недоступно.

  **Форма вызова [`SDL_hid_device_change_count`](../../docs/core_catalog/bindings/io.lm2#L264):**

  ```lm2
  io.device\sdl\hid_device_change_count()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Перечисление устройств HID — дорогостоящая операция, поэтому вы можете вызвать ее, чтобы узнать, произошли ли какие-либо изменения в системных устройствах с момента последнего вызова этой function. Изменение возвращаемого счетчика не обязательно означает, что что-то изменилось, но вы можете вызвать SDL_hid_enumerate(), чтобы получить обновленный список устройств.

  Вызов этой function в первый раз может привести к выделению thread или другого системного ресурса для отслеживания уведомлений об изменении устройства.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_hid_enumerate

  </details>

  **Реализация C:** [SDL_hidapi.c:1320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fhidapi%2FSDL_hidapi.c&lang=ru#line-1320)

  Источник: [SDL_hidapi.h:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_hidapi.h&lang=ru#line-194) · [LMX adapter: io.lm2:256](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-256) · [SDL_hidapi.h:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_hidapi.h&lang=ru#line-213) · [LMX adapter: io.lm2:256](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-256)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7dc3ac42d9858536).

  <a id="reading-method-capi_7dc3ac42d9858536"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`io.device\hid_enumerate`](../../docs/core_catalog/bindings/io.lm2#L341)

  Перечислите устройства HID.

  **Результат:** pointer на связанный список type SDL_hid_device_info, содержащий информацию о подключенных к системе устройствах HID, или NULL в случае сбоя. Освободите этот связанный список, вызвав SDL_hid_free_enumeration().

  **Форма вызова [`SDL_hid_enumerate`](../../docs/core_catalog/bindings/io.lm2#L341):**

  ```lm2
  io.device\sdl\hid_enumerate(input_vendor_id input_product_id)
  ```

  <a id="worked-capi_1951b67f3cebbbd8"></a>
  **Пример на LMX · `SDL_hid_enumerate`**

  Сохраним адрес, возвращённый `hid_enumerate`, и проверим его перед обращением к данным.

  ```lm2
  address :@io.device\sdl\SDL_hid_device_info io.device\sdl\hid_enumerate(vendor_id product_id)
  hasAddress :int (address != 0)
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function возвращает связанный список всех устройств HID, подключенных к системе, которые соответствуют vendor_id и product_id. Если для `vendor_id` установлено значение 0, то подойдет любой поставщик. Если для `product_id` установлено значение 0, то подойдет любой продукт. Если для `vendor_id` и `product_id` установлено значение 0, то будут возвращены все устройства HID.

  По умолчанию SDL будет перечислять только контроллеры, чтобы снизить риск зависания или сбоя из-за плохих драйверов, но для SDL_HINT_HIDAPI_ENUMERATE_ONLY_CONTROLLERS можно установить значение "0" для перечисления всех устройств HID.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_hid_device_change_count

  </details>

  **Реализация C:** [SDL_hidapi.c:1400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fhidapi%2FSDL_hidapi.c&lang=ru#line-1400)

  Источник: [SDL_hidapi.h:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_hidapi.h&lang=ru#line-215) · [LMX adapter: io.lm2:331](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-331) · [SDL_hidapi.h:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_hidapi.h&lang=ru#line-241) · [LMX adapter: io.lm2:331](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-331)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1951b67f3cebbbd8).

  <a id="reading-method-capi_1951b67f3cebbbd8"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`io.device\hid_exit`](../../docs/core_catalog/bindings/io.lm2#L274)

  Завершите работу над библиотекой HIDAPI.

  **Результат:** 0 в случае успеха или отрицательный error code в случае неудачи; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_hid_exit`](../../docs/core_catalog/bindings/io.lm2#L274):**

  ```lm2
  io.device\sdl\hid_exit()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function освобождает все статические данные, связанные с HIDAPI. Его следует вызывать в конце выполнения, чтобы избежать утечек memory.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_hid_init

  </details>

  **Реализация C:** [SDL_hidapi.c:1275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fhidapi%2FSDL_hidapi.c&lang=ru#line-1275)

  Источник: [SDL_hidapi.h:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_hidapi.h&lang=ru#line-179) · [LMX adapter: io.lm2:267](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-267) · [SDL_hidapi.h:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_hidapi.h&lang=ru#line-192) · [LMX adapter: io.lm2:267](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-267)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3946230861bc0584).

  <a id="reading-method-capi_3946230861bc0584"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`io.device\hid_free_enumeration`](../../docs/core_catalog/bindings/io.lm2#L326)

  Освободите связанный список перечисления.

  **Форма вызова [`SDL_hid_free_enumeration`](../../docs/core_catalog/bindings/io.lm2#L326):**

  ```lm2
  io.device\sdl\hid_free_enumeration(input_devs)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function освобождает связанный список, созданный SDL_hid_enumerate().

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_hidapi.c:1476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fhidapi%2FSDL_hidapi.c&lang=ru#line-1476)

  Источник: [SDL_hidapi.h:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_hidapi.h&lang=ru#line-243) · [LMX adapter: io.lm2:321](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-321) · [SDL_hidapi.h:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_hidapi.h&lang=ru#line-253) · [LMX adapter: io.lm2:321](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-321)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5bf5a74159897a17).

  <a id="reading-method-capi_5bf5a74159897a17"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`io.device\hid_get_device_info`](../../docs/core_catalog/bindings/io.lm2#L316)

  Получите информацию об устройстве с устройства HID.

  **Результат:** pointer на SDL_hid_device_info для этого hid_device или NULL в случае сбоя; вызовите SDL_GetError() для получения дополнительной информации. Эта структура действительна до тех пор, пока устройство не будет закрыто с помощью SDL_hid_close().

  **Форма вызова [`SDL_hid_get_device_info`](../../docs/core_catalog/bindings/io.lm2#L316):**

  ```lm2
  io.device\sdl\hid_get_device_info(input_dev)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_hidapi.c:1668](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fhidapi%2FSDL_hidapi.c&lang=ru#line-1668)

  Источник: [SDL_hidapi.h:528](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_hidapi.h&lang=ru#line-528) · [LMX adapter: io.lm2:308](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-308) · [SDL_hidapi.h:538](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_hidapi.h&lang=ru#line-538) · [LMX adapter: io.lm2:308](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-308)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c51ea612764c4e66).

  <a id="reading-method-capi_c51ea612764c4e66"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`io.device\hid_get_feature_report`](../../docs/core_catalog/bindings/io.lm2#L148)

  Получите отчет о функциях устройства HID.

  **Результат:** количество прочитанных byte плюс один для отчета ID (который все еще находится в первом byte) или -1 при сбое; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_hid_get_feature_report`](../../docs/core_catalog/bindings/io.lm2#L148):**

  ```lm2
  io.device\sdl\hid_get_feature_report(input_dev input_data input_length)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Установите первый byte `data` в отчет ID отчета, который нужно прочитать.
  Обязательно оставьте место для этого дополнительного byte в `data`. По возвращении первый byte по-прежнему будет содержать отчет ID, а данные отчета начнутся с data[1].

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_hidapi.c:1616](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fhidapi%2FSDL_hidapi.c&lang=ru#line-1616)

  Источник: [SDL_hidapi.h:418](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_hidapi.h&lang=ru#line-418) · [LMX adapter: io.lm2:133](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-133) · [SDL_hidapi.h:439](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_hidapi.h&lang=ru#line-439) · [LMX adapter: io.lm2:133](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-133)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_efc010c3e4ba20dc).

  <a id="reading-method-capi_efc010c3e4ba20dc"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`io.device\hid_get_indexed_string`](../../docs/core_catalog/bindings/io.lm2#L113)

  Получите string от устройства HID на основе его строкового index.

  **Результат:** 0 в случае успеха или отрицательный error code в случае неудачи; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_hid_get_indexed_string`](../../docs/core_catalog/bindings/io.lm2#L113):**

  ```lm2
  io.device\sdl\hid_get_indexed_string(input_dev input_string_index input_string input_maxlen)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_hidapi.c:1661](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fhidapi%2FSDL_hidapi.c&lang=ru#line-1661)

  Источник: [SDL_hidapi.h:514](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_hidapi.h&lang=ru#line-514) · [LMX adapter: io.lm2:100](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-100) · [SDL_hidapi.h:526](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_hidapi.h&lang=ru#line-526) · [LMX adapter: io.lm2:100](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-100)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_97adcbe6ce69b39b).

  <a id="reading-method-capi_97adcbe6ce69b39b"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`io.device\hid_get_manufacturer_string`](../../docs/core_catalog/bindings/io.lm2#L208)

  Получите string производителя с устройства HID.

  **Результат:** 0 в случае успеха или отрицательный error code в случае неудачи; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_hid_get_manufacturer_string`](../../docs/core_catalog/bindings/io.lm2#L208):**

  ```lm2
  io.device\sdl\hid_get_manufacturer_string(input_dev input_string input_maxlen)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_hidapi.c:1640](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fhidapi%2FSDL_hidapi.c&lang=ru#line-1640)

  Источник: [SDL_hidapi.h:475](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_hidapi.h&lang=ru#line-475) · [LMX adapter: io.lm2:197](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-197) · [SDL_hidapi.h:486](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_hidapi.h&lang=ru#line-486) · [LMX adapter: io.lm2:197](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-197)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9b67b2a31ff5a56a).

  <a id="reading-method-capi_9b67b2a31ff5a56a"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`io.device\hid_get_product_string`](../../docs/core_catalog/bindings/io.lm2#L217)

  Получите string продукта с устройства HID.

  **Результат:** 0 в случае успеха или отрицательный error code в случае неудачи; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_hid_get_product_string`](../../docs/core_catalog/bindings/io.lm2#L217):**

  ```lm2
  io.device\sdl\hid_get_product_string(input_dev input_string input_maxlen)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_hidapi.c:1647](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fhidapi%2FSDL_hidapi.c&lang=ru#line-1647)

  Источник: [SDL_hidapi.h:488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_hidapi.h&lang=ru#line-488) · [LMX adapter: io.lm2:197](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-197) · [SDL_hidapi.h:499](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_hidapi.h&lang=ru#line-499) · [LMX adapter: io.lm2:197](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-197)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_57f8d82559a34ec9).

  <a id="reading-method-capi_57f8d82559a34ec9"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`io.device\hid_get_properties`](../../docs/core_catalog/bindings/io.lm2#L293)

  Получите свойства, связанные с SDL_hid_device.

  **Результат:** допустимое свойство ID в случае успеха или 0 в случае неудачи; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_hid_get_properties`](../../docs/core_catalog/bindings/io.lm2#L293):**

  ```lm2
  io.device\sdl\hid_get_properties(input_dev)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Следующие свойства, доступные read-only, предоставляются SDL:

  - `SDL_PROP_HIDAPI_LIBUSB_DEVICE_HANDLE_POINTER`:  — libusb_device_handle, связанным с устройством, если оно было открыто с помощью libusb.

  с: Эта function доступна с SDL 3.4.0..

  </details>

  **Реализация C:** [SDL_hidapi.c:1571](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fhidapi%2FSDL_hidapi.c&lang=ru#line-1571)

  Источник: [SDL_hidapi.h:287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_hidapi.h&lang=ru#line-287) · [LMX adapter: io.lm2:286](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-286) · [SDL_hidapi.h:301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_hidapi.h&lang=ru#line-301) · [LMX adapter: io.lm2:286](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-286)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_290fb28b0b8e66cf).

  <a id="reading-method-capi_290fb28b0b8e66cf"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`io.device\hid_get_serial_number_string`](../../docs/core_catalog/bindings/io.lm2#L226)

  Получите string серийного номера с устройства HID.

  **Результат:** 0 в случае успеха или отрицательный error code в случае неудачи; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_hid_get_serial_number_string`](../../docs/core_catalog/bindings/io.lm2#L226):**

  ```lm2
  io.device\sdl\hid_get_serial_number_string(input_dev input_string input_maxlen)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_hidapi.c:1654](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fhidapi%2FSDL_hidapi.c&lang=ru#line-1654)

  Источник: [SDL_hidapi.h:501](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_hidapi.h&lang=ru#line-501) · [LMX adapter: io.lm2:197](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-197) · [SDL_hidapi.h:512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_hidapi.h&lang=ru#line-512) · [LMX adapter: io.lm2:197](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-197)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2a2aded1b6ed32a8).

  <a id="reading-method-capi_2a2aded1b6ed32a8"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`io.device\hid_init`](../../docs/core_catalog/bindings/io.lm2#L281)

  Инициализируйте библиотеку HIDAPI.

  **Результат:** 0 в случае успеха или отрицательный error code в случае неудачи; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_hid_init`](../../docs/core_catalog/bindings/io.lm2#L281):**

  ```lm2
  io.device\sdl\hid_init()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function инициализирует библиотеку HIDAPI. Его вызов не является строго обязательным, поскольку он будет вызван автоматически SDL_hid_enumerate() и любой из function SDL_hid_open_*(), если это необходимо. Однако эту function следует вызывать в начале выполнения, если есть вероятность одновременного открытия handle HIDAPI разными thread.

  Каждый вызов этой function должен иметь соответствующий вызов SDL_hid_exit().

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_hid_exit

  </details>

  **Реализация C:** [SDL_hidapi.c:1205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fhidapi%2FSDL_hidapi.c&lang=ru#line-1205)

  Источник: [SDL_hidapi.h:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_hidapi.h&lang=ru#line-159) · [LMX adapter: io.lm2:267](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-267) · [SDL_hidapi.h:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_hidapi.h&lang=ru#line-177) · [LMX adapter: io.lm2:267](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-267)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_58d415123058211b).

  <a id="reading-method-capi_58d415123058211b"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`io.device\hid_open`](../../docs/core_catalog/bindings/io.lm2#L242)

  Откройте устройство HID, используя продукт ID (VID),  от производителя ID (PID)  и, при необходимости, серийный номер.

  **Результат:** pointer на object SDL_hid_device в случае успеха или NULL в случае неудачи; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_hid_open`](../../docs/core_catalog/bindings/io.lm2#L242):**

  ```lm2
  io.device\sdl\hid_open(input_vendor_id input_product_id input_serial_number)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если `serial_number` — NULL, открывается первое устройство с указанными VID и PID.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_hidapi.c:1489](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fhidapi%2FSDL_hidapi.c&lang=ru#line-1489)

  Источник: [SDL_hidapi.h:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_hidapi.h&lang=ru#line-255) · [LMX adapter: io.lm2:231](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-231) · [SDL_hidapi.h:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_hidapi.h&lang=ru#line-271) · [LMX adapter: io.lm2:231](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-231)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_66a104d18d2902a3).

  <a id="reading-method-capi_66a104d18d2902a3"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`io.device\hid_open_path`](../../docs/core_catalog/bindings/io.lm2#L56)

  Откройте устройство HID по его пути.

  **Результат:** pointer на object SDL_hid_device в случае успеха или NULL в случае неудачи; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_hid_open_path`](../../docs/core_catalog/bindings/io.lm2#L56):**

  ```lm2
  io.device\sdl\hid_open_path(input_path)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Имя пути определяется путем вызова SDL_hid_enumerate(), или можно использовать имя пути, зависящее от платформы (например: /dev/hidraw0 в Linux).

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_hidapi.c:1530](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fhidapi%2FSDL_hidapi.c&lang=ru#line-1530)

  Источник: [SDL_hidapi.h:273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_hidapi.h&lang=ru#line-273) · [LMX adapter: io.lm2:48](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-48) · [SDL_hidapi.h:285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_hidapi.h&lang=ru#line-285) · [LMX adapter: io.lm2:48](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-48)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_08eac81d3fb4233d).

  <a id="reading-method-capi_08eac81d3fb4233d"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`io.device\hid_set_nonblocking`](../../docs/core_catalog/bindings/io.lm2#L95)

  Установите неблокирующий handle устройства.

  **Результат:** 0 в случае успеха или отрицательный error code в случае неудачи; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_hid_set_nonblocking`](../../docs/core_catalog/bindings/io.lm2#L95):**

  ```lm2
  io.device\sdl\hid_set_nonblocking(input_dev input_nonblock)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  В неблокирующем режиме вызовы SDL_hid_read() немедленно вернут результат со значением 0, если нет данных для чтения. В режиме блокировки SDL_hid_read() будет ждать (блокироваться), пока не появятся данные для чтения, прежде чем вернуться.

  Неблокировку можно включить и выключить в любой момент.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_hidapi.c:1602](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fhidapi%2FSDL_hidapi.c&lang=ru#line-1602)

  Источник: [SDL_hidapi.h:374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_hidapi.h&lang=ru#line-374) · [LMX adapter: io.lm2:86](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-86) · [SDL_hidapi.h:391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_hidapi.h&lang=ru#line-391) · [LMX adapter: io.lm2:86](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-86)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_eed71aaba108679e).

  <a id="reading-method-capi_eed71aaba108679e"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

[Все группы операторов](../operators.ru.md)
