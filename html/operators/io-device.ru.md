# Устройства

Устройства — библиотека SDL 3.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `io\device`.

Устройства HID передают кнопки, оси и другие значения в отчётах — байтовых блоках заданного устройством формата. Начните с перечисления и открытия устройства, затем принимайте входные отчёты, отправляйте выходные и читайте или меняйте feature reports.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/io.lm2#L5) | Платформенные службы, ввод, звук, графика и переносимые операции стандартной библиотеки. |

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

- [`io\device\hid_get_input_report`](../../docs/core_catalog/bindings/io.lm2#L161)

  Получите отчет о входных данных с устройства HID.

  **Результат:** количество прочитанных byte плюс один для отчета ID (который все еще находится в первом byte) или -1 при сбое; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_hid_get_input_report`](../../docs/core_catalog/bindings/io.lm2#L161):**

  ```lm2
  io\device\sdl\hid_get_input_report(input_dev input_data input_length)
  ```

  <a id="worked-capi_52c8bc95baeec7cc"></a>
  **Пример на LMX · `SDL_hid_get_input_report`**

  Сверим ответ `hid_get_input_report` с контрольным значением `expected` того же типа.

  ```lm2
  int: observed io\device\sdl\hid_get_input_report(dev data length)
  int: matches observed = expected
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Установите первый byte `data` в отчет ID отчета, который нужно прочитать.
  Обязательно оставьте место для этого дополнительного byte в `data`. По возвращении первый byte по-прежнему будет содержать отчет ID, а данные отчета начнутся с data[1].

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_hidapi.c:1623](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fhidapi%2FSDL_hidapi.c&lang=ru#line-1623)

  Источник: [SDL_hidapi.h:441](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_hidapi.h#L441) · [SDL_hidapi.h:462](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_hidapi.h#L462)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_52c8bc95baeec7cc).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_hid_get_input_report](https://wiki.libsdl.org/SDL3/SDL_hid_get_input_report) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\device\hid_get_report_descriptor`](../../docs/core_catalog/bindings/io.lm2#L129)

  Получите descriptor отчета с устройства HID.

  **Результат:** количество фактически скопированных byte или -1 в случае сбоя; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_hid_get_report_descriptor`](../../docs/core_catalog/bindings/io.lm2#L129):**

  ```lm2
  io\device\sdl\hid_get_report_descriptor(input_dev input_buf input_buf_size)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Пользователь должен предоставить предварительно выделенный buffer, в который будет скопирован descriptor. Рекомендуемый размер предварительно выделенного buffer — 4096 byte.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_hidapi.c:1683](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fhidapi%2FSDL_hidapi.c&lang=ru#line-1683)

  Источник: [SDL_hidapi.h:540](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_hidapi.h#L540) · [SDL_hidapi.h:554](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_hidapi.h#L554)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_02e93c1250e57912).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_hid_get_report_descriptor](https://wiki.libsdl.org/SDL3/SDL_hid_get_report_descriptor) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\device\hid_read`](../../docs/core_catalog/bindings/io.lm2#L172)

  Прочтите отчет о вводе с устройства HID.

  **Результат:** фактическое количество прочитанных byte и -1 при сбое; позвоните SDL_GetError() для получения дополнительной информации. Если ни один packet не был доступен для чтения и handle находится в неблокирующем режиме, эта function возвращает 0.

  **Форма вызова [`SDL_hid_read`](../../docs/core_catalog/bindings/io.lm2#L172):**

  ```lm2
  io\device\sdl\hid_read(input_dev input_data input_length)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Отчеты о вводе возвращаются на хост через INTERRUPT IN endpoint.
  Первый byte будет содержать номер отчета, если устройство использует нумерованные отчеты.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_hidapi.c:1595](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fhidapi%2FSDL_hidapi.c&lang=ru#line-1595)

  Источник: [SDL_hidapi.h:353](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_hidapi.h#L353) · [SDL_hidapi.h:372](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_hidapi.h#L372)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f0c71d80cac7b5db).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_hid_read](https://wiki.libsdl.org/SDL3/SDL_hid_read) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\device\hid_read_timeout`](../../docs/core_catalog/bindings/io.lm2#L192)

  Прочтите отчет о вводе с устройства HID с timeout.

  **Результат:** фактическое количество прочитанных byte и включение -1 в случае сбоя; позвоните SDL_GetError() для получения дополнительной информации. Если ни один packet не был доступен для чтения в течение периода ожидания, эта function возвращает 0.

  **Форма вызова [`SDL_hid_read_timeout`](../../docs/core_catalog/bindings/io.lm2#L192):**

  ```lm2
  io\device\sdl\hid_read_timeout(input_dev input_data input_length input_milliseconds)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Отчеты о вводе возвращаются на хост через INTERRUPT IN endpoint.
  Первый byte будет содержать номер отчета, если устройство использует нумерованные отчеты.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_hidapi.c:1588](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fhidapi%2FSDL_hidapi.c&lang=ru#line-1588)

  Источник: [SDL_hidapi.h:332](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_hidapi.h#L332) · [SDL_hidapi.h:351](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_hidapi.h#L351)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1ba930e6a7821a3a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_hid_read_timeout](https://wiki.libsdl.org/SDL3/SDL_hid_read_timeout) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

<a id="purpose-writing"></a>
## Запись

Запись передаёт подготовленные данные и сообщает о выполненной части операции.

| Аргументы | Назначение и применение |
| --- | --- |
| `dev` | Открытое HID-устройство назначения. |
| `data`, `length` | Входной отчёт и его размер в байтах, включая идентификатор отчёта в data[0]. Для отчёта без номера первым байтом передают 0. |

- [`io\device\hid_send_feature_report`](../../docs/core_catalog/bindings/io.lm2#L72)

  Отправьте отчет о функции на устройство.

  **Результат:** фактическое количество записанных byte и -1 при сбое; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_hid_send_feature_report`](../../docs/core_catalog/bindings/io.lm2#L72):**

  ```lm2
  io\device\sdl\hid_send_feature_report(input_dev input_data input_length)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Отчеты о функциях отправляются через конечную точку управления как передача Set_Report. Первый byte `data` должен содержать отчет ID. Для устройств, которые поддерживают только один отчет, необходимо установить значение 0x0. Остальные byte содержат данные отчета. Поскольку отчет ID является обязательным, вызовы SDL_hid_send_feature_report() всегда будут содержать на один byte больше, чем содержится в отчете. Например, если длина скрытого отчета составляет 16 byte, byte 17 должны быть переданы в SDL_hid_send_feature_report(): отчет ID (или 0x0 для устройств, которые не используют нумерованные отчеты), за которыми следуют данные отчета (byte 16). В этом примере переданная длина будет 17.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_hidapi.c:1609](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fhidapi%2FSDL_hidapi.c&lang=ru#line-1609)

  Источник: [SDL_hidapi.h:393](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_hidapi.h#L393) · [SDL_hidapi.h:416](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_hidapi.h#L416)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_03559425693b43f5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_hid_send_feature_report](https://wiki.libsdl.org/SDL3/SDL_hid_send_feature_report) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\device\hid_write`](../../docs/core_catalog/bindings/io.lm2#L81)

  Напишите отчет о выводе на устройство HID.

  **Результат:** фактическое количество записанных byte и включение -1 в случае сбоя; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_hid_write`](../../docs/core_catalog/bindings/io.lm2#L81):**

  ```lm2
  io\device\sdl\hid_write(input_dev input_data input_length)
  ```

  <a id="worked-capi_8fbd36be6838c0d6"></a>
  **Пример на LMX · `SDL_hid_write`**

  Сверим ответ `hid_write` с контрольным значением `expected` того же типа.

  ```lm2
  int: observed io\device\sdl\hid_write(dev data length)
  int: matches observed = expected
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

  Источник: [SDL_hidapi.h:305](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_hidapi.h#L305) · [SDL_hidapi.h:330](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_hidapi.h#L330)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8fbd36be6838c0d6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_hid_write](https://wiki.libsdl.org/SDL3/SDL_hid_write) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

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

- [`io\device\hid_ble_scan`](../../docs/core_catalog/bindings/io.lm2#L253)

  Запустите или остановите сканирование BLE на iOS и tvOS для сопряжения контроллеров Steam.

  **Форма вызова [`SDL_hid_ble_scan`](../../docs/core_catalog/bindings/io.lm2#L253):**

  ```lm2
  io\device\sdl\hid_ble_scan(input_active)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_hidapi.c:1690](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fhidapi%2FSDL_hidapi.c&lang=ru#line-1690)

  Источник: [SDL_hidapi.h:556](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_hidapi.h#L556) · [SDL_hidapi.h:563](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_hidapi.h#L563)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_fb18ed571759d8b6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_hid_ble_scan](https://wiki.libsdl.org/SDL3/SDL_hid_ble_scan) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\device\hid_close`](../../docs/core_catalog/bindings/io.lm2#L305)

  Закройте устройство HID.

  **Результат:** 0 в случае успеха или отрицательный error code в случае неудачи; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_hid_close`](../../docs/core_catalog/bindings/io.lm2#L305):**

  ```lm2
  io\device\sdl\hid_close(input_dev)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_hidapi.c:1630](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fhidapi%2FSDL_hidapi.c&lang=ru#line-1630)

  Источник: [SDL_hidapi.h:464](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_hidapi.h#L464) · [SDL_hidapi.h:473](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_hidapi.h#L473)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b4d54f4f91eefd37).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_hid_close](https://wiki.libsdl.org/SDL3/SDL_hid_close) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\device\hid_device_change_count`](../../docs/core_catalog/bindings/io.lm2#L265)

  Проверьте, были ли добавлены или удалены устройства.

  **Результат:** счетчик изменений, который увеличивается при каждом потенциальном изменении устройства, или 0, если обнаружение изменения устройства недоступно.

  **Форма вызова [`SDL_hid_device_change_count`](../../docs/core_catalog/bindings/io.lm2#L265):**

  ```lm2
  io\device\sdl\hid_device_change_count()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Перечисление устройств HID — дорогостоящая операция, поэтому вы можете вызвать ее, чтобы узнать, произошли ли какие-либо изменения в системных устройствах с момента последнего вызова этой function. Изменение возвращаемого счетчика не обязательно означает, что что-то изменилось, но вы можете вызвать SDL_hid_enumerate(), чтобы получить обновленный список устройств.

  Вызов этой function в первый раз может привести к выделению thread или другого системного ресурса для отслеживания уведомлений об изменении устройства.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_hid_enumerate

  </details>

  **Реализация C:** [SDL_hidapi.c:1320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fhidapi%2FSDL_hidapi.c&lang=ru#line-1320)

  Источник: [SDL_hidapi.h:194](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_hidapi.h#L194) · [SDL_hidapi.h:213](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_hidapi.h#L213)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7dc3ac42d9858536).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_hid_device_change_count](https://wiki.libsdl.org/SDL3/SDL_hid_device_change_count) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\device\hid_enumerate`](../../docs/core_catalog/bindings/io.lm2#L343)

  Перечислите устройства HID.

  **Результат:** pointer на связанный список type SDL_hid_device_info, содержащий информацию о подключенных к системе устройствах HID, или NULL в случае сбоя. Освободите этот связанный список, вызвав SDL_hid_free_enumeration().

  **Форма вызова [`SDL_hid_enumerate`](../../docs/core_catalog/bindings/io.lm2#L343):**

  ```lm2
  io\device\sdl\hid_enumerate(input_vendor_id input_product_id)
  ```

  <a id="worked-capi_1951b67f3cebbbd8"></a>
  **Пример на LMX · `SDL_hid_enumerate`**

  Сохраним адрес, возвращённый `hid_enumerate`, и проверим его перед обращением к данным.

  ```lm2
  @io\device\sdl\SDL_hid_device_info: address io\device\sdl\hid_enumerate(vendor_id product_id)
  int: hasAddress address != 0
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

  Источник: [SDL_hidapi.h:215](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_hidapi.h#L215) · [SDL_hidapi.h:241](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_hidapi.h#L241)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1951b67f3cebbbd8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_hid_enumerate](https://wiki.libsdl.org/SDL3/SDL_hid_enumerate) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\device\hid_exit`](../../docs/core_catalog/bindings/io.lm2#L275)

  Завершите работу над библиотекой HIDAPI.

  **Результат:** 0 в случае успеха или отрицательный error code в случае неудачи; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_hid_exit`](../../docs/core_catalog/bindings/io.lm2#L275):**

  ```lm2
  io\device\sdl\hid_exit()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function освобождает все статические данные, связанные с HIDAPI. Его следует вызывать в конце выполнения, чтобы избежать утечек memory.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_hid_init

  </details>

  **Реализация C:** [SDL_hidapi.c:1275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fhidapi%2FSDL_hidapi.c&lang=ru#line-1275)

  Источник: [SDL_hidapi.h:179](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_hidapi.h#L179) · [SDL_hidapi.h:192](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_hidapi.h#L192)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3946230861bc0584).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_hid_exit](https://wiki.libsdl.org/SDL3/SDL_hid_exit) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\device\hid_free_enumeration`](../../docs/core_catalog/bindings/io.lm2#L327)

  Освободите связанный список перечисления.

  **Форма вызова [`SDL_hid_free_enumeration`](../../docs/core_catalog/bindings/io.lm2#L327):**

  ```lm2
  io\device\sdl\hid_free_enumeration(input_devs)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function освобождает связанный список, созданный SDL_hid_enumerate().

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_hidapi.c:1476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fhidapi%2FSDL_hidapi.c&lang=ru#line-1476)

  Источник: [SDL_hidapi.h:243](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_hidapi.h#L243) · [SDL_hidapi.h:253](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_hidapi.h#L253)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5bf5a74159897a17).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_hid_free_enumeration](https://wiki.libsdl.org/SDL3/SDL_hid_free_enumeration) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\device\hid_get_device_info`](../../docs/core_catalog/bindings/io.lm2#L317)

  Получите информацию об устройстве с устройства HID.

  **Результат:** pointer на SDL_hid_device_info для этого hid_device или NULL в случае сбоя; вызовите SDL_GetError() для получения дополнительной информации. Эта структура действительна до тех пор, пока устройство не будет закрыто с помощью SDL_hid_close().

  **Форма вызова [`SDL_hid_get_device_info`](../../docs/core_catalog/bindings/io.lm2#L317):**

  ```lm2
  io\device\sdl\hid_get_device_info(input_dev)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_hidapi.c:1668](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fhidapi%2FSDL_hidapi.c&lang=ru#line-1668)

  Источник: [SDL_hidapi.h:528](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_hidapi.h#L528) · [SDL_hidapi.h:538](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_hidapi.h#L538)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c51ea612764c4e66).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_hid_get_device_info](https://wiki.libsdl.org/SDL3/SDL_hid_get_device_info) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\device\hid_get_feature_report`](../../docs/core_catalog/bindings/io.lm2#L148)

  Получите отчет о функциях устройства HID.

  **Результат:** количество прочитанных byte плюс один для отчета ID (который все еще находится в первом byte) или -1 при сбое; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_hid_get_feature_report`](../../docs/core_catalog/bindings/io.lm2#L148):**

  ```lm2
  io\device\sdl\hid_get_feature_report(input_dev input_data input_length)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Установите первый byte `data` в отчет ID отчета, который нужно прочитать.
  Обязательно оставьте место для этого дополнительного byte в `data`. По возвращении первый byte по-прежнему будет содержать отчет ID, а данные отчета начнутся с data[1].

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_hidapi.c:1616](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fhidapi%2FSDL_hidapi.c&lang=ru#line-1616)

  Источник: [SDL_hidapi.h:418](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_hidapi.h#L418) · [SDL_hidapi.h:439](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_hidapi.h#L439)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_efc010c3e4ba20dc).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_hid_get_feature_report](https://wiki.libsdl.org/SDL3/SDL_hid_get_feature_report) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\device\hid_get_indexed_string`](../../docs/core_catalog/bindings/io.lm2#L113)

  Получите string от устройства HID на основе его строкового index.

  **Результат:** 0 в случае успеха или отрицательный error code в случае неудачи; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_hid_get_indexed_string`](../../docs/core_catalog/bindings/io.lm2#L113):**

  ```lm2
  io\device\sdl\hid_get_indexed_string(input_dev input_string_index input_string input_maxlen)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_hidapi.c:1661](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fhidapi%2FSDL_hidapi.c&lang=ru#line-1661)

  Источник: [SDL_hidapi.h:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_hidapi.h#L514) · [SDL_hidapi.h:526](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_hidapi.h#L526)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_97adcbe6ce69b39b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_hid_get_indexed_string](https://wiki.libsdl.org/SDL3/SDL_hid_get_indexed_string) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\device\hid_get_manufacturer_string`](../../docs/core_catalog/bindings/io.lm2#L208)

  Получите string производителя с устройства HID.

  **Результат:** 0 в случае успеха или отрицательный error code в случае неудачи; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_hid_get_manufacturer_string`](../../docs/core_catalog/bindings/io.lm2#L208):**

  ```lm2
  io\device\sdl\hid_get_manufacturer_string(input_dev input_string input_maxlen)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_hidapi.c:1640](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fhidapi%2FSDL_hidapi.c&lang=ru#line-1640)

  Источник: [SDL_hidapi.h:475](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_hidapi.h#L475) · [SDL_hidapi.h:486](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_hidapi.h#L486)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9b67b2a31ff5a56a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_hid_get_manufacturer_string](https://wiki.libsdl.org/SDL3/SDL_hid_get_manufacturer_string) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\device\hid_get_product_string`](../../docs/core_catalog/bindings/io.lm2#L217)

  Получите string продукта с устройства HID.

  **Результат:** 0 в случае успеха или отрицательный error code в случае неудачи; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_hid_get_product_string`](../../docs/core_catalog/bindings/io.lm2#L217):**

  ```lm2
  io\device\sdl\hid_get_product_string(input_dev input_string input_maxlen)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_hidapi.c:1647](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fhidapi%2FSDL_hidapi.c&lang=ru#line-1647)

  Источник: [SDL_hidapi.h:488](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_hidapi.h#L488) · [SDL_hidapi.h:499](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_hidapi.h#L499)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_57f8d82559a34ec9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_hid_get_product_string](https://wiki.libsdl.org/SDL3/SDL_hid_get_product_string) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\device\hid_get_properties`](../../docs/core_catalog/bindings/io.lm2#L294)

  Получите свойства, связанные с SDL_hid_device.

  **Результат:** допустимое свойство ID в случае успеха или 0 в случае неудачи; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_hid_get_properties`](../../docs/core_catalog/bindings/io.lm2#L294):**

  ```lm2
  io\device\sdl\hid_get_properties(input_dev)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Следующие свойства, доступные read-only, предоставляются SDL:

  - `SDL_PROP_HIDAPI_LIBUSB_DEVICE_HANDLE_POINTER`:  — libusb_device_handle, связанным с устройством, если оно было открыто с помощью libusb.

  с: Эта function доступна с SDL 3.4.0..

  </details>

  **Реализация C:** [SDL_hidapi.c:1571](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fhidapi%2FSDL_hidapi.c&lang=ru#line-1571)

  Источник: [SDL_hidapi.h:287](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_hidapi.h#L287) · [SDL_hidapi.h:301](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_hidapi.h#L301)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_290fb28b0b8e66cf).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_hid_get_properties](https://wiki.libsdl.org/SDL3/SDL_hid_get_properties) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\device\hid_get_serial_number_string`](../../docs/core_catalog/bindings/io.lm2#L226)

  Получите string серийного номера с устройства HID.

  **Результат:** 0 в случае успеха или отрицательный error code в случае неудачи; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_hid_get_serial_number_string`](../../docs/core_catalog/bindings/io.lm2#L226):**

  ```lm2
  io\device\sdl\hid_get_serial_number_string(input_dev input_string input_maxlen)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_hidapi.c:1654](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fhidapi%2FSDL_hidapi.c&lang=ru#line-1654)

  Источник: [SDL_hidapi.h:501](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_hidapi.h#L501) · [SDL_hidapi.h:512](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_hidapi.h#L512)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2a2aded1b6ed32a8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_hid_get_serial_number_string](https://wiki.libsdl.org/SDL3/SDL_hid_get_serial_number_string) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\device\hid_init`](../../docs/core_catalog/bindings/io.lm2#L282)

  Инициализируйте библиотеку HIDAPI.

  **Результат:** 0 в случае успеха или отрицательный error code в случае неудачи; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_hid_init`](../../docs/core_catalog/bindings/io.lm2#L282):**

  ```lm2
  io\device\sdl\hid_init()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function инициализирует библиотеку HIDAPI. Его вызов не является строго обязательным, поскольку он будет вызван автоматически SDL_hid_enumerate() и любой из function SDL_hid_open_*(), если это необходимо. Однако эту function следует вызывать в начале выполнения, если есть вероятность одновременного открытия handle HIDAPI разными thread.

  Каждый вызов этой function должен иметь соответствующий вызов SDL_hid_exit().

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_hid_exit

  </details>

  **Реализация C:** [SDL_hidapi.c:1205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fhidapi%2FSDL_hidapi.c&lang=ru#line-1205)

  Источник: [SDL_hidapi.h:159](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_hidapi.h#L159) · [SDL_hidapi.h:177](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_hidapi.h#L177)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_58d415123058211b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_hid_init](https://wiki.libsdl.org/SDL3/SDL_hid_init) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\device\hid_open`](../../docs/core_catalog/bindings/io.lm2#L243)

  Откройте устройство HID, используя продукт ID (VID),  от производителя ID (PID)  и, при необходимости, серийный номер.

  **Результат:** pointer на object SDL_hid_device в случае успеха или NULL в случае неудачи; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_hid_open`](../../docs/core_catalog/bindings/io.lm2#L243):**

  ```lm2
  io\device\sdl\hid_open(input_vendor_id input_product_id input_serial_number)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если `serial_number` — NULL, открывается первое устройство с указанными VID и PID.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_hidapi.c:1489](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fhidapi%2FSDL_hidapi.c&lang=ru#line-1489)

  Источник: [SDL_hidapi.h:255](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_hidapi.h#L255) · [SDL_hidapi.h:271](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_hidapi.h#L271)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_66a104d18d2902a3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_hid_open](https://wiki.libsdl.org/SDL3/SDL_hid_open) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\device\hid_open_path`](../../docs/core_catalog/bindings/io.lm2#L56)

  Откройте устройство HID по его пути.

  **Результат:** pointer на object SDL_hid_device в случае успеха или NULL в случае неудачи; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_hid_open_path`](../../docs/core_catalog/bindings/io.lm2#L56):**

  ```lm2
  io\device\sdl\hid_open_path(input_path)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Имя пути определяется путем вызова SDL_hid_enumerate(), или можно использовать имя пути, зависящее от платформы (например: /dev/hidraw0 в Linux).

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_hidapi.c:1530](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fhidapi%2FSDL_hidapi.c&lang=ru#line-1530)

  Источник: [SDL_hidapi.h:273](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_hidapi.h#L273) · [SDL_hidapi.h:285](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_hidapi.h#L285)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_08eac81d3fb4233d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_hid_open_path](https://wiki.libsdl.org/SDL3/SDL_hid_open_path) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\device\hid_set_nonblocking`](../../docs/core_catalog/bindings/io.lm2#L95)

  Установите неблокирующий handle устройства.

  **Результат:** 0 в случае успеха или отрицательный error code в случае неудачи; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_hid_set_nonblocking`](../../docs/core_catalog/bindings/io.lm2#L95):**

  ```lm2
  io\device\sdl\hid_set_nonblocking(input_dev input_nonblock)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  В неблокирующем режиме вызовы SDL_hid_read() немедленно вернут результат со значением 0, если нет данных для чтения. В режиме блокировки SDL_hid_read() будет ждать (блокироваться), пока не появятся данные для чтения, прежде чем вернуться.

  Неблокировку можно включить и выключить в любой момент.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_hidapi.c:1602](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fhidapi%2FSDL_hidapi.c&lang=ru#line-1602)

  Источник: [SDL_hidapi.h:374](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_hidapi.h#L374) · [SDL_hidapi.h:391](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_hidapi.h#L391)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_eed71aaba108679e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_hid_set_nonblocking](https://wiki.libsdl.org/SDL3/SDL_hid_set_nonblocking) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

[Все группы операторов](../operators.ru.md)
