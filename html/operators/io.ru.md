# Ввод и вывод

Ввод и вывод — библиотека SDL 3.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `io`.

Ввод-вывод связывает программу с потоком данных или устройством. Сначала открывают источник или назначение, затем читают и записывают блоки, учитывая фактически переданное число байтов; после работы ресурс закрывают.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/io.lm2#L4191) | Платформенные службы, ввод, звук, графика и переносимые операции стандартной библиотеки. |

## Связанные группы

- [Устройства](io-device.ru.md) — `io\device`.
- [Устройства ввода](io-input.ru.md) — `io\input`.

## Содержание

- [Чтение](#purpose-reading)
- [Запись](#purpose-writing)
- [Открытие, устройства и параметры](#purpose-devices)
- [Асинхронные операции и результаты](#purpose-async)

<a id="purpose-reading"></a>
## Чтение

Чтение возвращает данные и фактически полученную длину; конец входа и ошибка обрабатываются по результату метода.

| Аргументы | Назначение и применение |
| --- | --- |
| `asyncio`, `context`, `src` | Открытый поток для чтения; AsyncIO выполняет операцию через очередь, IOStream — непосредственно. |
| `ptr`, `offset`, `size` | Ptr — выходной буфер на size байтов. Offset задаёт позицию AsyncIO в байтах; ReadIO читает с текущей позиции и возвращает число прочитанных байтов. |
| `value` | Выход для одного числа. Суффикс U/S задаёт знак, число — разрядность, BE/LE — порядок байтов входа. |
| `queue`, `userdata` | Queue получает результат асинхронной операции вместе с userdata; выходной буфер сохраняют до завершения операции. |

- [`io\ReadAsyncIO`](../../docs/core_catalog/bindings/io.lm2#L4518)

  Запустите асинхронное чтение.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_ReadAsyncIO`](../../docs/core_catalog/bindings/io.lm2#L4518):**

  ```lm2
  io\sdl\ReadAsyncIO(input_asyncio input_ptr input_offset input_size input_queue input_userdata)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function считывает до `size` byte от позиции `offset` в источнике данных до области, на которую указывает `ptr`. Эта function может прочитать меньше byte, чем запрошено.

  Эта function возвращает значение как можно быстрее; он не ждет завершения чтения. В случае успешного возвращения эта работа продолжится в фоновом режиме. Если работа начинается, даже сбой является асинхронным: неудачное return value этой function означает, что работа вообще не может начаться.

  `ptr` должен оставаться доступным до завершения работы, и до этого времени система может получить к нему доступ в любое время. Не размещайте его в stack, так как это может занять больше времени, чем время жизни вызывающей function!

  Необходимо указать SDL_AsyncIOQueue. Вновь созданная задача будет добавлена ​​в нее после завершения своей работы.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_WriteAsyncIO
  са: SDL_CreateAsyncIOQueue

  </details>

  **Реализация C:** [SDL_asyncio.c:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_asyncio.c&lang=ru#line-143)

  Источник: [SDL_asyncio.h:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_asyncio.h&lang=ru#line-243) · [Адаптер LMX: io.lm2:4501](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-4501) · [SDL_asyncio.h:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_asyncio.h&lang=ru#line-279) · [Адаптер LMX: io.lm2:4501](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-4501)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_11cc620499327d45).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_ReadAsyncIO](https://wiki.libsdl.org/SDL3/SDL_ReadAsyncIO) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\ReadIO`](../../docs/core_catalog/bindings/io.lm2#L4935)

  Чтение из источника данных.

  **Результат:** количество прочитанных byte или 0 при конце файла или другом сбое; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_ReadIO`](../../docs/core_catalog/bindings/io.lm2#L4935):**

  ```lm2
  io\sdl\ReadIO(input_context input_ptr input_size)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function считывает byte `size` из источника данных в область, на которую указывает `ptr`. Эта function может прочитать меньше byte, чем запрошено.

  Эта function вернет ноль, когда stream данных будет полностью прочитан, а SDL_GetIOStatus() вернет SDL_IO_STATUS_EOF. Если возвращается ноль и stream не равен EOF, SDL_GetIOStatus() , будет возвращено другое значение ошибки, а SDL_GetError() предложит удобочитаемое сообщение.

  Запрос нулевых byte в допустимом stream немедленно вернет ноль без доступа к stream, поэтому статус stream (EOF, err и т. д.) не изменится.

  Один и тот же SDL_IOStream нельзя использовать одновременно из двух потоков.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_WriteIO
  са: SDL_GetIOStatus

  </details>

  **Реализация C:** [SDL_iostream.c:1438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_iostream.c&lang=ru#line-1438)

  Источник: [SDL_iostream.h:576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_iostream.h&lang=ru#line-576) · [Адаптер LMX: io.lm2:4923](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-4923) · [SDL_iostream.h:604](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_iostream.h&lang=ru#line-604) · [Адаптер LMX: io.lm2:4923](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-4923)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_dedba7e0bab4929f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_ReadIO](https://wiki.libsdl.org/SDL3/SDL_ReadIO) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\ReadS16BE`](../../docs/core_catalog/bindings/io.lm2#L4772)

  Используйте эту function для чтения 16 bit данных с прямым порядком байтов из SDL_IOStream и возврата в собственном format.

  **Результат:** true в случае успешного чтения или false в случае неудачи; вызовите SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_ReadS16BE`](../../docs/core_catalog/bindings/io.lm2#L4772):**

  ```lm2
  io\sdl\ReadS16BE(input_src input_value)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  SDL меняет местами данные только в случае необходимости, поэтому возвращаемые данные будут в собственном byte order.

  Эта function вернет false, когда stream данных будет полностью прочитан, а SDL_GetIOStatus() вернет SDL_IO_STATUS_EOF. Если возвращается false и stream не находится в EOF, SDL_GetIOStatus() , будет возвращено другое значение ошибки, а SDL_GetError() предложит удобочитаемое сообщение.

  Один и тот же SDL_IOStream нельзя использовать одновременно из двух потоков.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_iostream.c:1602](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_iostream.c&lang=ru#line-1602)

  Источник: [SDL_iostream.h:906](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_iostream.h&lang=ru#line-906) · [Адаптер LMX: io.lm2:4763](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-4763) · [SDL_iostream.h:927](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_iostream.h&lang=ru#line-927) · [Адаптер LMX: io.lm2:4763](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-4763)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_fd037440135c9859).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_ReadS16BE](https://wiki.libsdl.org/SDL3/SDL_ReadS16BE) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\ReadS16LE`](../../docs/core_catalog/bindings/io.lm2#L4780)

  Используйте эту function для чтения 16 bit данных с прямым порядком байтов из SDL_IOStream и возврата в собственном format.

  **Результат:** true в случае успешного чтения или false в случае неудачи; вызовите SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_ReadS16LE`](../../docs/core_catalog/bindings/io.lm2#L4780):**

  ```lm2
  io\sdl\ReadS16LE(input_src input_value)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  SDL меняет местами данные только в случае необходимости, поэтому возвращаемые данные будут в собственном byte order.

  Эта function вернет false, когда stream данных будет полностью прочитан, а SDL_GetIOStatus() вернет SDL_IO_STATUS_EOF. Если возвращается false и stream не находится в EOF, SDL_GetIOStatus() , будет возвращено другое значение ошибки, а SDL_GetError() предложит удобочитаемое сообщение.

  Один и тот же SDL_IOStream нельзя использовать одновременно из двух потоков.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_iostream.c:1583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_iostream.c&lang=ru#line-1583)

  Источник: [SDL_iostream.h:860](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_iostream.h&lang=ru#line-860) · [Адаптер LMX: io.lm2:4763](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-4763) · [SDL_iostream.h:881](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_iostream.h&lang=ru#line-881) · [Адаптер LMX: io.lm2:4763](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-4763)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d68c60bf8f91db9c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_ReadS16LE](https://wiki.libsdl.org/SDL3/SDL_ReadS16LE) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\ReadS32BE`](../../docs/core_catalog/bindings/io.lm2#L4794)

  Используйте эту function для чтения 32 bit данных с прямым порядком байтов из SDL_IOStream и возврата в собственном format.

  **Результат:** true в случае успешного чтения или false в случае неудачи; вызовите SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_ReadS32BE`](../../docs/core_catalog/bindings/io.lm2#L4794):**

  ```lm2
  io\sdl\ReadS32BE(input_src input_value)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  SDL меняет местами данные только в случае необходимости, поэтому возвращаемые данные будут в собственном byte order.

  Эта function вернет false, когда stream данных будет полностью прочитан, а SDL_GetIOStatus() вернет SDL_IO_STATUS_EOF. Если возвращается false и stream не находится в EOF, SDL_GetIOStatus() , будет возвращено другое значение ошибки, а SDL_GetError() предложит удобочитаемое сообщение.

  Один и тот же SDL_IOStream нельзя использовать одновременно из двух потоков.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_iostream.c:1640](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_iostream.c&lang=ru#line-1640)

  Источник: [SDL_iostream.h:998](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_iostream.h&lang=ru#line-998) · [Адаптер LMX: io.lm2:4785](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-4785) · [SDL_iostream.h:1019](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_iostream.h&lang=ru#line-1019) · [Адаптер LMX: io.lm2:4785](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-4785)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5c720c815ef896f8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_ReadS32BE](https://wiki.libsdl.org/SDL3/SDL_ReadS32BE) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\ReadS32LE`](../../docs/core_catalog/bindings/io.lm2#L4802)

  Используйте эту function для чтения 32 bit данных с прямым порядком байтов из SDL_IOStream и возврата в собственном format.

  **Результат:** true в случае успешного чтения или false в случае неудачи; вызовите SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_ReadS32LE`](../../docs/core_catalog/bindings/io.lm2#L4802):**

  ```lm2
  io\sdl\ReadS32LE(input_src input_value)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  SDL меняет местами данные только в случае необходимости, поэтому возвращаемые данные будут в собственном byte order.

  Эта function вернет false, когда stream данных будет полностью прочитан, а SDL_GetIOStatus() вернет SDL_IO_STATUS_EOF. Если возвращается false и stream не находится в EOF, SDL_GetIOStatus() , будет возвращено другое значение ошибки, а SDL_GetError() предложит удобочитаемое сообщение.

  Один и тот же SDL_IOStream нельзя использовать одновременно из двух потоков.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_iostream.c:1621](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_iostream.c&lang=ru#line-1621)

  Источник: [SDL_iostream.h:952](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_iostream.h&lang=ru#line-952) · [Адаптер LMX: io.lm2:4785](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-4785) · [SDL_iostream.h:973](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_iostream.h&lang=ru#line-973) · [Адаптер LMX: io.lm2:4785](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-4785)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_86b992e9f88aa2de).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_ReadS32LE](https://wiki.libsdl.org/SDL3/SDL_ReadS32LE) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\ReadS64BE`](../../docs/core_catalog/bindings/io.lm2#L4816)

  Используйте эту function для чтения 64 bit данных с прямым порядком байтов из SDL_IOStream и возврата в собственном format.

  **Результат:** true в случае успешного чтения или false в случае неудачи; вызовите SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_ReadS64BE`](../../docs/core_catalog/bindings/io.lm2#L4816):**

  ```lm2
  io\sdl\ReadS64BE(input_src input_value)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  SDL меняет местами данные только в случае необходимости, поэтому возвращаемые данные будут в собственном byte order.

  Эта function вернет false, когда stream данных будет полностью прочитан, а SDL_GetIOStatus() вернет SDL_IO_STATUS_EOF. Если возвращается false и stream не находится в EOF, SDL_GetIOStatus() , будет возвращено другое значение ошибки, а SDL_GetError() предложит удобочитаемое сообщение.

  Один и тот же SDL_IOStream нельзя использовать одновременно из двух потоков.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_iostream.c:1678](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_iostream.c&lang=ru#line-1678)

  Источник: [SDL_iostream.h:1090](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_iostream.h&lang=ru#line-1090) · [Адаптер LMX: io.lm2:4807](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-4807) · [SDL_iostream.h:1111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_iostream.h&lang=ru#line-1111) · [Адаптер LMX: io.lm2:4807](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-4807)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c1f3ddc584bb9621).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_ReadS64BE](https://wiki.libsdl.org/SDL3/SDL_ReadS64BE) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\ReadS64LE`](../../docs/core_catalog/bindings/io.lm2#L4824)

  Используйте эту function для чтения 64 bit данных с прямым порядком байтов из SDL_IOStream и возврата в собственном format.

  **Результат:** true в случае успешного чтения или false в случае неудачи; вызовите SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_ReadS64LE`](../../docs/core_catalog/bindings/io.lm2#L4824):**

  ```lm2
  io\sdl\ReadS64LE(input_src input_value)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  SDL меняет местами данные только в случае необходимости, поэтому возвращаемые данные будут в собственном byte order.

  Эта function вернет false, когда stream данных будет полностью прочитан, а SDL_GetIOStatus() вернет SDL_IO_STATUS_EOF. Если возвращается false и stream не находится в EOF, SDL_GetIOStatus() , будет возвращено другое значение ошибки, а SDL_GetError() предложит удобочитаемое сообщение.

  Один и тот же SDL_IOStream нельзя использовать одновременно из двух потоков.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_iostream.c:1659](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_iostream.c&lang=ru#line-1659)

  Источник: [SDL_iostream.h:1044](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_iostream.h&lang=ru#line-1044) · [Адаптер LMX: io.lm2:4807](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-4807) · [SDL_iostream.h:1065](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_iostream.h&lang=ru#line-1065) · [Адаптер LMX: io.lm2:4807](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-4807)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_649f94bfa68e4eac).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_ReadS64LE](https://wiki.libsdl.org/SDL3/SDL_ReadS64LE) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\ReadS8`](../../docs/core_catalog/bindings/io.lm2#L4838)

  Используйте эту function для чтения подписанного byte из SDL_IOStream.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_ReadS8`](../../docs/core_catalog/bindings/io.lm2#L4838):**

  ```lm2
  io\sdl\ReadS8(input_src input_value)
  ```

  <a id="worked-capi_88633d986700ea3c"></a>
  **Пример на LMX · `SDL_ReadS8`**

  Сохраним ответ `ReadS8` и отметим его в счётчике истинных ответов.

  ```lm2
  int: matches := 0
  native_bool: flag := io\sdl\ReadS8(src givenValue)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function вернет false, когда stream данных будет полностью прочитан, а SDL_GetIOStatus() вернет SDL_IO_STATUS_EOF. Если возвращается false и stream не находится в EOF, SDL_GetIOStatus() , будет возвращено другое значение ошибки, а SDL_GetError() предложит удобочитаемое сообщение.

  Один и тот же SDL_IOStream нельзя использовать одновременно из двух потоков.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_iostream.c:1555](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_iostream.c&lang=ru#line-1555)

  Источник: [SDL_iostream.h:818](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_iostream.h&lang=ru#line-818) · [Адаптер LMX: io.lm2:4829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-4829) · [SDL_iostream.h:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_iostream.h&lang=ru#line-835) · [Адаптер LMX: io.lm2:4829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-4829)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_88633d986700ea3c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_ReadS8](https://wiki.libsdl.org/SDL3/SDL_ReadS8) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\ReadU16BE`](../../docs/core_catalog/bindings/io.lm2#L4852)

  Используйте эту function для чтения 16 bit данных с прямым порядком байтов из SDL_IOStream и возврата в собственном format.

  **Результат:** true в случае успешного чтения или false в случае неудачи; вызовите SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_ReadU16BE`](../../docs/core_catalog/bindings/io.lm2#L4852):**

  ```lm2
  io\sdl\ReadU16BE(input_src input_value)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  SDL меняет местами данные только в случае необходимости, поэтому возвращаемые данные будут в собственном byte order.

  Эта function вернет false, когда stream данных будет полностью прочитан, а SDL_GetIOStatus() вернет SDL_IO_STATUS_EOF. Если возвращается false и stream не находится в EOF, SDL_GetIOStatus() , будет возвращено другое значение ошибки, а SDL_GetError() предложит удобочитаемое сообщение.

  Один и тот же SDL_IOStream нельзя использовать одновременно из двух потоков.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_iostream.c:1588](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_iostream.c&lang=ru#line-1588)

  Источник: [SDL_iostream.h:883](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_iostream.h&lang=ru#line-883) · [Адаптер LMX: io.lm2:4843](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-4843) · [SDL_iostream.h:904](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_iostream.h&lang=ru#line-904) · [Адаптер LMX: io.lm2:4843](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-4843)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_94624282ec7bc239).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_ReadU16BE](https://wiki.libsdl.org/SDL3/SDL_ReadU16BE) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\ReadU16LE`](../../docs/core_catalog/bindings/io.lm2#L4860)

  Используйте эту function для чтения 16 bit данных с прямым порядком байтов из SDL_IOStream и возврата в собственном format.

  **Результат:** true в случае успешного чтения или false в случае неудачи; вызовите SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_ReadU16LE`](../../docs/core_catalog/bindings/io.lm2#L4860):**

  ```lm2
  io\sdl\ReadU16LE(input_src input_value)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  SDL меняет местами данные только в случае необходимости, поэтому возвращаемые данные будут в собственном byte order.

  Эта function вернет false, когда stream данных будет полностью прочитан, а SDL_GetIOStatus() вернет SDL_IO_STATUS_EOF. Если возвращается false и stream не находится в EOF, SDL_GetIOStatus() , будет возвращено другое значение ошибки, а SDL_GetError() предложит удобочитаемое сообщение.

  Один и тот же SDL_IOStream нельзя использовать одновременно из двух потоков.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_iostream.c:1569](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_iostream.c&lang=ru#line-1569)

  Источник: [SDL_iostream.h:837](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_iostream.h&lang=ru#line-837) · [Адаптер LMX: io.lm2:4843](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-4843) · [SDL_iostream.h:858](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_iostream.h&lang=ru#line-858) · [Адаптер LMX: io.lm2:4843](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-4843)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4bbed713f68a7d61).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_ReadU16LE](https://wiki.libsdl.org/SDL3/SDL_ReadU16LE) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\ReadU32BE`](../../docs/core_catalog/bindings/io.lm2#L4874)

  Используйте эту function для чтения 32 bit данных с прямым порядком байтов из SDL_IOStream и возврата в собственном format.

  **Результат:** true в случае успешного чтения или false в случае неудачи; вызовите SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_ReadU32BE`](../../docs/core_catalog/bindings/io.lm2#L4874):**

  ```lm2
  io\sdl\ReadU32BE(input_src input_value)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  SDL меняет местами данные только в случае необходимости, поэтому возвращаемые данные будут в собственном byte order.

  Эта function вернет false, когда stream данных будет полностью прочитан, а SDL_GetIOStatus() вернет SDL_IO_STATUS_EOF. Если возвращается false и stream не находится в EOF, SDL_GetIOStatus() , будет возвращено другое значение ошибки, а SDL_GetError() предложит удобочитаемое сообщение.

  Один и тот же SDL_IOStream нельзя использовать одновременно из двух потоков.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_iostream.c:1626](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_iostream.c&lang=ru#line-1626)

  Источник: [SDL_iostream.h:975](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_iostream.h&lang=ru#line-975) · [Адаптер LMX: io.lm2:4865](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-4865) · [SDL_iostream.h:996](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_iostream.h&lang=ru#line-996) · [Адаптер LMX: io.lm2:4865](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-4865)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8c0d467cfcd67a76).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_ReadU32BE](https://wiki.libsdl.org/SDL3/SDL_ReadU32BE) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\ReadU32LE`](../../docs/core_catalog/bindings/io.lm2#L4882)

  Используйте эту function для чтения 32 bit данных с прямым порядком байтов из SDL_IOStream и возврата в собственном format.

  **Результат:** true в случае успешного чтения или false в случае неудачи; вызовите SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_ReadU32LE`](../../docs/core_catalog/bindings/io.lm2#L4882):**

  ```lm2
  io\sdl\ReadU32LE(input_src input_value)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  SDL меняет местами данные только в случае необходимости, поэтому возвращаемые данные будут в собственном byte order.

  Эта function вернет false, когда stream данных будет полностью прочитан, а SDL_GetIOStatus() вернет SDL_IO_STATUS_EOF. Если возвращается false и stream не находится в EOF, SDL_GetIOStatus() , будет возвращено другое значение ошибки, а SDL_GetError() предложит удобочитаемое сообщение.

  Один и тот же SDL_IOStream нельзя использовать одновременно из двух потоков.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_iostream.c:1607](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_iostream.c&lang=ru#line-1607)

  Источник: [SDL_iostream.h:929](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_iostream.h&lang=ru#line-929) · [Адаптер LMX: io.lm2:4865](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-4865) · [SDL_iostream.h:950](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_iostream.h&lang=ru#line-950) · [Адаптер LMX: io.lm2:4865](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-4865)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_37193cbd9f7fc12c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_ReadU32LE](https://wiki.libsdl.org/SDL3/SDL_ReadU32LE) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\ReadU64BE`](../../docs/core_catalog/bindings/io.lm2#L4896)

  Используйте эту function для чтения 64 bit данных с прямым порядком байтов из SDL_IOStream и возврата в собственном format.

  **Результат:** true в случае успешного чтения или false в случае неудачи; вызовите SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_ReadU64BE`](../../docs/core_catalog/bindings/io.lm2#L4896):**

  ```lm2
  io\sdl\ReadU64BE(input_src input_value)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  SDL меняет местами данные только в случае необходимости, поэтому возвращаемые данные будут в собственном byte order.

  Эта function вернет false, когда stream данных будет полностью прочитан, а SDL_GetIOStatus() вернет SDL_IO_STATUS_EOF. Если возвращается false и stream не находится в EOF, SDL_GetIOStatus() , будет возвращено другое значение ошибки, а SDL_GetError() предложит удобочитаемое сообщение.

  Один и тот же SDL_IOStream нельзя использовать одновременно из двух потоков.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_iostream.c:1664](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_iostream.c&lang=ru#line-1664)

  Источник: [SDL_iostream.h:1067](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_iostream.h&lang=ru#line-1067) · [Адаптер LMX: io.lm2:4887](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-4887) · [SDL_iostream.h:1088](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_iostream.h&lang=ru#line-1088) · [Адаптер LMX: io.lm2:4887](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-4887)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_43b21d739d06e989).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_ReadU64BE](https://wiki.libsdl.org/SDL3/SDL_ReadU64BE) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\ReadU64LE`](../../docs/core_catalog/bindings/io.lm2#L4904)

  Используйте эту function для чтения 64 bit данных с прямым порядком байтов из SDL_IOStream и возврата в собственном format.

  **Результат:** true в случае успешного чтения или false в случае неудачи; вызовите SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_ReadU64LE`](../../docs/core_catalog/bindings/io.lm2#L4904):**

  ```lm2
  io\sdl\ReadU64LE(input_src input_value)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  SDL меняет местами данные только в случае необходимости, поэтому возвращаемые данные будут в собственном byte order.

  Эта function вернет false, когда stream данных будет полностью прочитан, а SDL_GetIOStatus() вернет SDL_IO_STATUS_EOF. Если возвращается false и stream не находится в EOF, SDL_GetIOStatus() , будет возвращено другое значение ошибки, а SDL_GetError() предложит удобочитаемое сообщение.

  Один и тот же SDL_IOStream нельзя использовать одновременно из двух потоков.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_iostream.c:1645](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_iostream.c&lang=ru#line-1645)

  Источник: [SDL_iostream.h:1021](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_iostream.h&lang=ru#line-1021) · [Адаптер LMX: io.lm2:4887](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-4887) · [SDL_iostream.h:1042](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_iostream.h&lang=ru#line-1042) · [Адаптер LMX: io.lm2:4887](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-4887)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2caa22f9a1394211).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_ReadU64LE](https://wiki.libsdl.org/SDL3/SDL_ReadU64LE) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\ReadU8`](../../docs/core_catalog/bindings/io.lm2#L4918)

  Используйте эту function для чтения byte из SDL_IOStream.

  **Результат:** true в случае успеха или false в случае неудачи или EOF; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_ReadU8`](../../docs/core_catalog/bindings/io.lm2#L4918):**

  ```lm2
  io\sdl\ReadU8(input_src input_value)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function вернет false, когда stream данных будет полностью прочитан, а SDL_GetIOStatus() вернет SDL_IO_STATUS_EOF. Если возвращается false и stream не находится в EOF, SDL_GetIOStatus() , будет возвращено другое значение ошибки, а SDL_GetError() предложит удобочитаемое сообщение.

  function для динамического чтения и записи значений с порядком байтов

  Один и тот же SDL_IOStream нельзя использовать одновременно из двух потоков.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_iostream.c:1541](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_iostream.c&lang=ru#line-1541)

  Источник: [SDL_iostream.c:1539](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_iostream.c&lang=ru#line-1539) · [SDL_iostream.h:799](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_iostream.h&lang=ru#line-799) · [Адаптер LMX: io.lm2:4909](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-4909)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6ecd003aa03a96df).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_ReadU8](https://wiki.libsdl.org/SDL3/SDL_ReadU8) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

<a id="purpose-writing"></a>
## Запись

Запись передаёт подготовленные данные и сообщает о выполненной части операции.

| Аргументы | Назначение и применение |
| --- | --- |
| `context`, `asyncio`, `dst` | Открытый поток назначения; FlushIO передаёт накопленные данные нижележащему потоку. |
| `ptr`, `offset`, `size` | Ptr содержит size входных байтов. AsyncIO записывает их по смещению offset в байтах; WriteIO — с текущей позиции, возвращая число записанных байтов. |
| `value` | Записываемое число передаётся значением; U/S, разрядность и BE/LE в имени выбирают его двоичное представление. |
| `queue`, `userdata` | Queue получает результат и userdata. Буфер ptr сохраняют до завершения асинхронной записи. |

- [`io\FlushIO`](../../docs/core_catalog/bindings/io.lm2#L5091)

  Очистите все буферизованные данные в stream.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_FlushIO`](../../docs/core_catalog/bindings/io.lm2#L5091):**

  ```lm2
  io\sdl\FlushIO(input_context)
  ```

  <a id="worked-capi_4ab739bef53a8ca6"></a>
  **Пример на LMX · `SDL_FlushIO`**

  Сохраним ответ `FlushIO` и отметим его в счётчике истинных ответов.

  ```lm2
  int: matches := 0
  native_bool: flag := io\sdl\FlushIO(context)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function гарантирует, что все буферизованные данные записываются в stream.
  Обычно в этом нет необходимости, но если stream представляет собой канал или socket, это гарантирует отправку любых ожидающих данных.

  Один и тот же SDL_IOStream нельзя использовать одновременно из двух потоков.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_OpenIO
  са: SDL_WriteIO

  </details>

  **Реализация C:** [SDL_iostream.c:1519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_iostream.c&lang=ru#line-1519)

  Источник: [SDL_iostream.h:683](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_iostream.h&lang=ru#line-683) · [Адаптер LMX: io.lm2:5077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-5077) · [SDL_iostream.h:701](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_iostream.h&lang=ru#line-701) · [Адаптер LMX: io.lm2:5077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-5077)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4ab739bef53a8ca6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_FlushIO](https://wiki.libsdl.org/SDL3/SDL_FlushIO) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\WriteAsyncIO`](../../docs/core_catalog/bindings/io.lm2#L4530)

  Запустите асинхронную запись.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_WriteAsyncIO`](../../docs/core_catalog/bindings/io.lm2#L4530):**

  ```lm2
  io\sdl\WriteAsyncIO(input_asyncio input_ptr input_offset input_size input_queue input_userdata)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function записывает byte `size` из позиции `offset` в источнике данных в область, на которую указывает `ptr`.

  Эта function возвращает значение как можно быстрее; он не ждет завершения записи. В случае успешного возвращения эта работа продолжится в фоновом режиме. Если работа начинается, даже сбой является асинхронным: неудачное return value этой function означает, что работа вообще не может начаться.

  `ptr` должен оставаться доступным до завершения работы, и до этого времени система может получить к нему доступ в любое время. Не размещайте его в stack, так как это может занять больше времени, чем время жизни вызывающей function!

  Необходимо указать SDL_AsyncIOQueue. Вновь созданная задача будет добавлена ​​в нее после завершения своей работы.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_ReadAsyncIO
  са: SDL_CreateAsyncIOQueue

  </details>

  **Реализация C:** [SDL_asyncio.c:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_asyncio.c&lang=ru#line-148)

  Источник: [SDL_asyncio.h:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_asyncio.h&lang=ru#line-281) · [Адаптер LMX: io.lm2:4501](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-4501) · [SDL_asyncio.h:316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_asyncio.h&lang=ru#line-316) · [Адаптер LMX: io.lm2:4501](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-4501)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_52b4af241f4bee64).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_WriteAsyncIO](https://wiki.libsdl.org/SDL3/SDL_WriteAsyncIO) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\WriteIO`](../../docs/core_catalog/bindings/io.lm2#L4724)

  Запись в stream данных SDL_IOStream.

  **Результат:** количество записанных byte, которое в случае сбоя будет меньше `size`; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_WriteIO`](../../docs/core_catalog/bindings/io.lm2#L4724):**

  ```lm2
  io\sdl\WriteIO(input_context input_ptr input_size)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function записывает в stream ровно `size` byte из области, на которую указывает `ptr`. Если по какой-либо причине это не удастся, он вернет значение меньше, чем `size`, чтобы продемонстрировать, насколько далеко продвинулась запись. В случае успеха возвращается `size`.

  В случае ошибки эта function по-прежнему пытается записать как можно больше данных, поэтому она может вернуть положительное значение, меньшее запрошенного размера записи.

  Вызывающий может использовать SDL_GetIOStatus(), чтобы определить, можно ли устранить проблему, например, неблокирующую запись, которую можно просто повторить позже, или фатальную ошибку.

  Запрос нулевых byte в допустимом stream немедленно вернет ноль без доступа к stream, поэтому статус stream (EOF, err и т. д.) не изменится.

  Один и тот же SDL_IOStream нельзя использовать одновременно из двух потоков.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_IOprintf
  са: SDL_ReadIO
  са: SDL_SeekIO
  са: SDL_FlushIO
  са: SDL_GetIOStatus

  </details>

  **Реализация C:** [SDL_iostream.c:1461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_iostream.c&lang=ru#line-1461)

  Источник: [SDL_iostream.h:606](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_iostream.h&lang=ru#line-606) · [Адаптер LMX: io.lm2:4712](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-4712) · [SDL_iostream.h:640](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_iostream.h&lang=ru#line-640) · [Адаптер LMX: io.lm2:4712](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-4712)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a7a2c024a8dd7a77).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_WriteIO](https://wiki.libsdl.org/SDL3/SDL_WriteIO) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\WriteS16BE`](../../docs/core_catalog/bindings/io.lm2#L4544)

  Используйте эту function для записи bit 16 в собственном format в SDL_IOStream как данные с прямым порядком байтов.

  **Результат:** true в случае успешной записи или false в случае неудачи; вызовите SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_WriteS16BE`](../../docs/core_catalog/bindings/io.lm2#L4544):**

  ```lm2
  io\sdl\WriteS16BE(input_dst input_value)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  SDL меняет местами данные только в случае необходимости, поэтому приложение всегда указывает собственный format, а записываемые данные будут в format с прямым порядком байтов.

  Один и тот же SDL_IOStream нельзя использовать одновременно из двух потоков.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_iostream.c:1710](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_iostream.c&lang=ru#line-1710)

  Источник: [SDL_iostream.h:1205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_iostream.h&lang=ru#line-1205) · [Адаптер LMX: io.lm2:4535](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-4535) · [SDL_iostream.h:1221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_iostream.h&lang=ru#line-1221) · [Адаптер LMX: io.lm2:4535](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-4535)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8518e7b86c48efd8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_WriteS16BE](https://wiki.libsdl.org/SDL3/SDL_WriteS16BE) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\WriteS16LE`](../../docs/core_catalog/bindings/io.lm2#L4552)

  Используйте эту function для записи bit 16 в собственном format в SDL_IOStream как данные с прямым порядком байтов.

  **Результат:** true в случае успешной записи или false в случае неудачи; вызовите SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_WriteS16LE`](../../docs/core_catalog/bindings/io.lm2#L4552):**

  ```lm2
  io\sdl\WriteS16LE(input_dst input_value)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  SDL меняет местами данные только в случае необходимости, поэтому приложение всегда указывает собственный format, а записанные данные будут в format с прямым порядком байтов.

  Один и тот же SDL_IOStream нельзя использовать одновременно из двух потоков.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_iostream.c:1699](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_iostream.c&lang=ru#line-1699)

  Источник: [SDL_iostream.h:1168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_iostream.h&lang=ru#line-1168) · [Адаптер LMX: io.lm2:4535](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-4535) · [SDL_iostream.h:1185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_iostream.h&lang=ru#line-1185) · [Адаптер LMX: io.lm2:4535](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-4535)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_87fa3289010eeea2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_WriteS16LE](https://wiki.libsdl.org/SDL3/SDL_WriteS16LE) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\WriteS32BE`](../../docs/core_catalog/bindings/io.lm2#L4566)

  Используйте эту function для записи bit 32 в собственном format в SDL_IOStream как данные с прямым порядком байтов.

  **Результат:** true в случае успешной записи или false в случае неудачи; вызовите SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_WriteS32BE`](../../docs/core_catalog/bindings/io.lm2#L4566):**

  ```lm2
  io\sdl\WriteS32BE(input_dst input_value)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  SDL меняет местами данные только в случае необходимости, поэтому приложение всегда указывает собственный format, а записываемые данные будут в format с прямым порядком байтов.

  Один и тот же SDL_IOStream нельзя использовать одновременно из двух потоков.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_iostream.c:1732](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_iostream.c&lang=ru#line-1732)

  Источник: [SDL_iostream.h:1279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_iostream.h&lang=ru#line-1279) · [Адаптер LMX: io.lm2:4557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-4557) · [SDL_iostream.h:1295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_iostream.h&lang=ru#line-1295) · [Адаптер LMX: io.lm2:4557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-4557)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_46c12011a1ad195d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_WriteS32BE](https://wiki.libsdl.org/SDL3/SDL_WriteS32BE) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\WriteS32LE`](../../docs/core_catalog/bindings/io.lm2#L4574)

  Используйте эту function для записи bit 32 в собственном format в SDL_IOStream как данные с прямым порядком байтов.

  **Результат:** true в случае успешной записи или false в случае неудачи; вызовите SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_WriteS32LE`](../../docs/core_catalog/bindings/io.lm2#L4574):**

  ```lm2
  io\sdl\WriteS32LE(input_dst input_value)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  SDL меняет местами данные только в случае необходимости, поэтому приложение всегда указывает собственный format, а записанные данные будут в format с прямым порядком байтов.

  Один и тот же SDL_IOStream нельзя использовать одновременно из двух потоков.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_iostream.c:1721](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_iostream.c&lang=ru#line-1721)

  Источник: [SDL_iostream.h:1242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_iostream.h&lang=ru#line-1242) · [Адаптер LMX: io.lm2:4557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-4557) · [SDL_iostream.h:1259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_iostream.h&lang=ru#line-1259) · [Адаптер LMX: io.lm2:4557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-4557)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0b53546b00ac1af6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_WriteS32LE](https://wiki.libsdl.org/SDL3/SDL_WriteS32LE) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\WriteS64BE`](../../docs/core_catalog/bindings/io.lm2#L4588)

  Используйте эту function для записи bit 64 в собственном format в SDL_IOStream как данные с прямым порядком байтов.

  **Результат:** true в случае успешной записи или false в случае неудачи; вызовите SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_WriteS64BE`](../../docs/core_catalog/bindings/io.lm2#L4588):**

  ```lm2
  io\sdl\WriteS64BE(input_dst input_value)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  SDL меняет местами данные только в случае необходимости, поэтому приложение всегда указывает собственный format, а записываемые данные будут в format с прямым порядком байтов.

  Один и тот же SDL_IOStream нельзя использовать одновременно из двух потоков.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_iostream.c:1754](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_iostream.c&lang=ru#line-1754)

  Источник: [SDL_iostream.h:1353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_iostream.h&lang=ru#line-1353) · [Адаптер LMX: io.lm2:4579](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-4579) · [SDL_iostream.h:1369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_iostream.h&lang=ru#line-1369) · [Адаптер LMX: io.lm2:4579](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-4579)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7afe0cb5cb3b31f8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_WriteS64BE](https://wiki.libsdl.org/SDL3/SDL_WriteS64BE) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\WriteS64LE`](../../docs/core_catalog/bindings/io.lm2#L4596)

  Используйте эту function для записи bit 64 в собственном format в SDL_IOStream как данные с прямым порядком байтов.

  **Результат:** true в случае успешной записи или false в случае неудачи; вызовите SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_WriteS64LE`](../../docs/core_catalog/bindings/io.lm2#L4596):**

  ```lm2
  io\sdl\WriteS64LE(input_dst input_value)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  SDL меняет местами данные только в случае необходимости, поэтому приложение всегда указывает собственный format, а записанные данные будут в format с прямым порядком байтов.

  Один и тот же SDL_IOStream нельзя использовать одновременно из двух потоков.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_iostream.c:1743](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_iostream.c&lang=ru#line-1743)

  Источник: [SDL_iostream.h:1316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_iostream.h&lang=ru#line-1316) · [Адаптер LMX: io.lm2:4579](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-4579) · [SDL_iostream.h:1333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_iostream.h&lang=ru#line-1333) · [Адаптер LMX: io.lm2:4579](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-4579)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_80c80556ccff45f8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_WriteS64LE](https://wiki.libsdl.org/SDL3/SDL_WriteS64LE) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\WriteS8`](../../docs/core_catalog/bindings/io.lm2#L4627)

  Используйте эту function для записи подписанного byte в SDL_IOStream.

  **Результат:** true в случае успешной записи или false в случае неудачи; вызовите SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_WriteS8`](../../docs/core_catalog/bindings/io.lm2#L4627):**

  ```lm2
  io\sdl\WriteS8(input_dst input_value)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Один и тот же SDL_IOStream нельзя использовать одновременно из двух потоков.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_iostream.c:1688](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_iostream.c&lang=ru#line-1688)

  Источник: [SDL_iostream.h:1135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_iostream.h&lang=ru#line-1135) · [Адаптер LMX: io.lm2:4618](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-4618) · [SDL_iostream.h:1147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_iostream.h&lang=ru#line-1147) · [Адаптер LMX: io.lm2:4618](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-4618)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c919777218a34b19).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_WriteS8](https://wiki.libsdl.org/SDL3/SDL_WriteS8) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\WriteU16BE`](../../docs/core_catalog/bindings/io.lm2#L4641)

  Используйте эту function для записи bit 16 в собственном format в SDL_IOStream как данные с прямым порядком байтов.

  **Результат:** true в случае успешной записи или false в случае неудачи; вызовите SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_WriteU16BE`](../../docs/core_catalog/bindings/io.lm2#L4641):**

  ```lm2
  io\sdl\WriteU16BE(input_dst input_value)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  SDL меняет местами данные только в случае необходимости, поэтому приложение всегда указывает собственный format, а записываемые данные будут в format с прямым порядком байтов.

  Один и тот же SDL_IOStream нельзя использовать одновременно из двух потоков.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_iostream.c:1704](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_iostream.c&lang=ru#line-1704)

  Источник: [SDL_iostream.h:1187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_iostream.h&lang=ru#line-1187) · [Адаптер LMX: io.lm2:4632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-4632) · [SDL_iostream.h:1203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_iostream.h&lang=ru#line-1203) · [Адаптер LMX: io.lm2:4632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-4632)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_454dd80b3b660f6c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_WriteU16BE](https://wiki.libsdl.org/SDL3/SDL_WriteU16BE) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\WriteU16LE`](../../docs/core_catalog/bindings/io.lm2#L4649)

  Используйте эту function для записи bit 16 в собственном format в SDL_IOStream как данные с прямым порядком байтов.

  **Результат:** true в случае успешной записи или false в случае неудачи; вызовите SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_WriteU16LE`](../../docs/core_catalog/bindings/io.lm2#L4649):**

  ```lm2
  io\sdl\WriteU16LE(input_dst input_value)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  SDL меняет местами данные только в случае необходимости, поэтому приложение всегда указывает собственный format, а записанные данные будут в format с прямым порядком байтов.

  Один и тот же SDL_IOStream нельзя использовать одновременно из двух потоков.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_iostream.c:1693](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_iostream.c&lang=ru#line-1693)

  Источник: [SDL_iostream.h:1149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_iostream.h&lang=ru#line-1149) · [Адаптер LMX: io.lm2:4632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-4632) · [SDL_iostream.h:1166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_iostream.h&lang=ru#line-1166) · [Адаптер LMX: io.lm2:4632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-4632)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3099b9412f0c01f5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_WriteU16LE](https://wiki.libsdl.org/SDL3/SDL_WriteU16LE) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\WriteU32BE`](../../docs/core_catalog/bindings/io.lm2#L4663)

  Используйте эту function для записи bit 32 в собственном format в SDL_IOStream как данные с прямым порядком байтов.

  **Результат:** true в случае успешной записи или false в случае неудачи; вызовите SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_WriteU32BE`](../../docs/core_catalog/bindings/io.lm2#L4663):**

  ```lm2
  io\sdl\WriteU32BE(input_dst input_value)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  SDL меняет местами данные только в случае необходимости, поэтому приложение всегда указывает собственный format, а записываемые данные будут в format с прямым порядком байтов.

  Один и тот же SDL_IOStream нельзя использовать одновременно из двух потоков.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_iostream.c:1726](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_iostream.c&lang=ru#line-1726)

  Источник: [SDL_iostream.h:1261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_iostream.h&lang=ru#line-1261) · [Адаптер LMX: io.lm2:4654](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-4654) · [SDL_iostream.h:1277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_iostream.h&lang=ru#line-1277) · [Адаптер LMX: io.lm2:4654](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-4654)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f65ea4d2c6d3d241).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_WriteU32BE](https://wiki.libsdl.org/SDL3/SDL_WriteU32BE) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\WriteU32LE`](../../docs/core_catalog/bindings/io.lm2#L4671)

  Используйте эту function для записи bit 32 в собственном format в SDL_IOStream как данные с прямым порядком байтов.

  **Результат:** true в случае успешной записи или false в случае неудачи; вызовите SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_WriteU32LE`](../../docs/core_catalog/bindings/io.lm2#L4671):**

  ```lm2
  io\sdl\WriteU32LE(input_dst input_value)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  SDL меняет местами данные только в случае необходимости, поэтому приложение всегда указывает собственный format, а записанные данные будут в format с прямым порядком байтов.

  Один и тот же SDL_IOStream нельзя использовать одновременно из двух потоков.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_iostream.c:1715](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_iostream.c&lang=ru#line-1715)

  Источник: [SDL_iostream.h:1223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_iostream.h&lang=ru#line-1223) · [Адаптер LMX: io.lm2:4654](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-4654) · [SDL_iostream.h:1240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_iostream.h&lang=ru#line-1240) · [Адаптер LMX: io.lm2:4654](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-4654)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_57eb469431f940ad).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_WriteU32LE](https://wiki.libsdl.org/SDL3/SDL_WriteU32LE) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\WriteU64BE`](../../docs/core_catalog/bindings/io.lm2#L4685)

  Используйте эту function для записи bit 64 в собственном format в SDL_IOStream как данные с прямым порядком байтов.

  **Результат:** true в случае успешной записи или false в случае неудачи; вызовите SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_WriteU64BE`](../../docs/core_catalog/bindings/io.lm2#L4685):**

  ```lm2
  io\sdl\WriteU64BE(input_dst input_value)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  SDL меняет местами данные только в случае необходимости, поэтому приложение всегда указывает собственный format, а записываемые данные будут в format с прямым порядком байтов.

  Один и тот же SDL_IOStream нельзя использовать одновременно из двух потоков.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_iostream.c:1748](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_iostream.c&lang=ru#line-1748)

  Источник: [SDL_iostream.h:1335](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_iostream.h&lang=ru#line-1335) · [Адаптер LMX: io.lm2:4676](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-4676) · [SDL_iostream.h:1351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_iostream.h&lang=ru#line-1351) · [Адаптер LMX: io.lm2:4676](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-4676)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e6010b3f05944bf7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_WriteU64BE](https://wiki.libsdl.org/SDL3/SDL_WriteU64BE) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\WriteU64LE`](../../docs/core_catalog/bindings/io.lm2#L4693)

  Используйте эту function для записи bit 64 в собственном format в SDL_IOStream как данные с прямым порядком байтов.

  **Результат:** true в случае успешной записи или false в случае неудачи; вызовите SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_WriteU64LE`](../../docs/core_catalog/bindings/io.lm2#L4693):**

  ```lm2
  io\sdl\WriteU64LE(input_dst input_value)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  SDL меняет местами данные только в случае необходимости, поэтому приложение всегда указывает собственный format, а записанные данные будут в format с прямым порядком байтов.

  Один и тот же SDL_IOStream нельзя использовать одновременно из двух потоков.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_iostream.c:1737](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_iostream.c&lang=ru#line-1737)

  Источник: [SDL_iostream.h:1297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_iostream.h&lang=ru#line-1297) · [Адаптер LMX: io.lm2:4676](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-4676) · [SDL_iostream.h:1314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_iostream.h&lang=ru#line-1314) · [Адаптер LMX: io.lm2:4676](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-4676)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_90d504700062861e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_WriteU64LE](https://wiki.libsdl.org/SDL3/SDL_WriteU64LE) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\WriteU8`](../../docs/core_catalog/bindings/io.lm2#L4707)

  Используйте эту function для записи byte в SDL_IOStream.

  **Результат:** true в случае успешной записи или false в случае неудачи; вызовите SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_WriteU8`](../../docs/core_catalog/bindings/io.lm2#L4707):**

  ```lm2
  io\sdl\WriteU8(input_dst input_value)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Один и тот же SDL_IOStream нельзя использовать одновременно из двух потоков.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_iostream.c:1683](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_iostream.c&lang=ru#line-1683)

  Источник: [SDL_iostream.h:1121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_iostream.h&lang=ru#line-1121) · [Адаптер LMX: io.lm2:4698](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-4698) · [SDL_iostream.h:1133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_iostream.h&lang=ru#line-1133) · [Адаптер LMX: io.lm2:4698](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-4698)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_76f33f7d79d038c0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_WriteU8](https://wiki.libsdl.org/SDL3/SDL_WriteU8) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

<a id="purpose-devices"></a>
## Открытие, устройства и параметры

Открытие выбирает источник или назначение и создаёт состояние последующих операций.

| Аргументы | Назначение и применение |
| --- | --- |
| `asyncio`, `context` | Открытый поток для закрытия, запроса размера или позиции. Size и Tell возвращают байты. |
| `userdata`, `iface` | OpenIO получает таблицу операций SDL_IOStreamInterface и данные, передаваемые её обработчикам. В CloseAsyncIO userdata возвращается вместе с результатом. |
| `offset`, `whence` | SeekIO перемещает позицию на offset байтов относительно начала, текущей позиции или конца, выбранных whence. |
| `flush`, `queue` | CloseAsyncIO отправляет результат закрытия в queue; flush включает сброс данных на постоянное хранение перед закрытием. |

- [`io\CloseAsyncIO`](../../docs/core_catalog/bindings/io.lm2#L4496)

  Закройте и освободите все выделенные ресурсы для object асинхронного ввода-вывода.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_CloseAsyncIO`](../../docs/core_catalog/bindings/io.lm2#L4496):**

  ```lm2
  io\sdl\CloseAsyncIO(input_asyncio input_flush input_queue input_userdata)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Закрытие файла — это _also_ асинхронная задача! Если, например, во время процесса закрытия произошел сбой записи, результаты задачи сообщат об этом как обычно.

  Закрытие файла, в который была произведена запись, не гарантирует, что данные попадут на физический носитель; он может оставаться в файловом cache операционной системы для последующей записи на диск. Это означает, что успешно закрытый файл может быть утерян в случае сбоя системы или отключения питания в этом маленьком окне. Чтобы предотвратить это, вызовите эту function, установив для parameter `flush` значение true.

  Это увеличит время выполнения операции и, возможно, увеличит нагрузку на систему в целом, но успешный результат гарантирует, что данные попадут в физическое storage. Не используйте это для временных файлов, cache и неважных данных и обязательно используйте его для важных незаменимых файлов, таких как сохранения игр.

  Эта function гарантирует, что закрытие произойдет после любых других ожидающих задач для `asyncio`, поэтому можно безопасно открыть файл, запустить несколько операций, немедленно закрыть файл, а затем проверить все результаты позже. Эта function не будет блокироваться до тех пор, пока задачи не будут выполнены.

  Как только эта function вернет true, `asyncio` перестанет быть действительным, независимо от будущих результатов. Любые завершенные задачи могут по-прежнему содержать этот pointer в своих данных SDL_AsyncIOOutcome, если приложение использовало это значение для отслеживания информации, но его не следует использовать повторно.

  Если эта function возвращает false, закрытие вообще не было начато, и можно безопасно попытаться закрыть его позже.

  Необходимо указать SDL_AsyncIOQueue. Вновь созданная задача будет добавлена ​​в нее после завершения своей работы.

  безопасность thread: эту function можно безопасно вызывать из любого thread, но два thread не должны пытаться закрыть один и тот же object.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_asyncio.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_asyncio.c&lang=ru#line-153)

  Источник: [SDL_asyncio.h:318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_asyncio.h&lang=ru#line-318) · [Адаптер LMX: io.lm2:4483](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-4483) · [SDL_asyncio.h:365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_asyncio.h&lang=ru#line-365) · [Адаптер LMX: io.lm2:4483](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-4483)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ad3e9ba91043c221).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_CloseAsyncIO](https://wiki.libsdl.org/SDL3/SDL_CloseAsyncIO) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\CloseIO`](../../docs/core_catalog/bindings/io.lm2#L5084)

  Закройте и освободите выделенную structure SDL_IOStream.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_CloseIO`](../../docs/core_catalog/bindings/io.lm2#L5084):**

  ```lm2
  io\sdl\CloseIO(input_context)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  SDL_CloseIO() закрывает и очищает stream SDL_IOStream. Он освобождает все ресурсы, используемые stream, и освобождает сам SDL_IOStream. Это возвращает true в случае успеха или false, если stream не удалось записать на выход (например, на диск).

  Обратите внимание: если по какой-либо причине не удается очистить stream, эта function сообщает об ошибке, но SDL_IOStream по-прежнему недействителен после возврата этой function.

  Этот вызов сбрасывает все буферизованные записи в операционную систему, но нет никакой гарантии, что эти записи перешли на физический носитель; они могут находиться в файловом cache OS, ожидая возможности записи на диск позже. Если абсолютно необходимо, чтобы записи поступали на диск немедленно, чтобы они обязательно сохранялись, даже если отключится питание до того, как файловый cache сработает, следует вызвать SDL_FlushIO() перед закрытием. Обратите внимание, что очистка требует времени и снижает эффективность работы системы и вашего приложения, поэтому делайте это экономно.

  Один и тот же SDL_IOStream нельзя использовать одновременно из двух потоков.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_OpenIO

  </details>

  **Реализация C:** [SDL_iostream.c:1235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_iostream.c&lang=ru#line-1235)

  Источник: [SDL_iostream.h:448](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_iostream.h&lang=ru#line-448) · [Адаптер LMX: io.lm2:5077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-5077) · [SDL_iostream.h:478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_iostream.h&lang=ru#line-478) · [Адаптер LMX: io.lm2:5077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-5077)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2891f35ac4ebef56).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_CloseIO](https://wiki.libsdl.org/SDL3/SDL_CloseIO) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\GetAsyncIOSize`](../../docs/core_catalog/bindings/io.lm2#L5015)

  Используйте эту function, чтобы получить размер stream данных в SDL_AsyncIO.

  **Результат:** размер stream данных в SDL_IOStream в случае успеха или отрицательный error code в случае неудачи; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_GetAsyncIOSize`](../../docs/core_catalog/bindings/io.lm2#L5015):**

  ```lm2
  io\sdl\GetAsyncIOSize(input_asyncio)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Этот вызов _not_ асинхронный; предполагается, что получение этой информации в большинстве разумных случаев является неблокирующей операцией.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_asyncio.c:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_asyncio.c&lang=ru#line-86)

  Источник: [SDL_asyncio.h:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_asyncio.h&lang=ru#line-226) · [Адаптер LMX: io.lm2:5007](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-5007) · [SDL_asyncio.h:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_asyncio.h&lang=ru#line-241) · [Адаптер LMX: io.lm2:5007](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-5007)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_36eb2ae2a864f6af).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetAsyncIOSize](https://wiki.libsdl.org/SDL3/SDL_GetAsyncIOSize) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\GetIOSize`](../../docs/core_catalog/bindings/io.lm2#L5066)

  Используйте эту function, чтобы получить размер stream данных в SDL_IOStream.

  **Результат:** размер stream данных в SDL_IOStream в случае успеха или отрицательный error code в случае неудачи; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_GetIOSize`](../../docs/core_catalog/bindings/io.lm2#L5066):**

  ```lm2
  io\sdl\GetIOSize(input_context)
  ```

  <a id="worked-capi_f9582f3383d9db7d"></a>
  **Пример на LMX · `SDL_GetIOSize`**

  Формат начинается с заголовка длиной 12 байтов. Для потока известного размера проверим, может ли он содержать заголовок.

  ```lm2
  HasHeader:
      @io\sdl\SDL_IOStream: stream
      return: int
      run:
          io\sdl\Sint64: bytes := io\sdl\GetIOSize(stream)
          return: bytes >= 12
  ```

  Поток в 8 байтов слишком короток. Если размер узнать не удалось, отрицательный код тоже не пройдёт проверку.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Один и тот же SDL_IOStream нельзя использовать одновременно из двух потоков.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_iostream.c:1397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_iostream.c&lang=ru#line-1397)

  Источник: [SDL_iostream.h:513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_iostream.h&lang=ru#line-513) · [Адаптер LMX: io.lm2:5058](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-5058) · [SDL_iostream.h:525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_iostream.h&lang=ru#line-525) · [Адаптер LMX: io.lm2:5058](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-5058)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f9582f3383d9db7d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetIOSize](https://wiki.libsdl.org/SDL3/SDL_GetIOSize) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\OpenIO`](../../docs/core_catalog/bindings/io.lm2#L4981)

  Создайте собственный SDL_IOStream.

  **Результат:** pointer на выделенную memory в случае успеха или NULL в случае неудачи; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_OpenIO`](../../docs/core_catalog/bindings/io.lm2#L4981):**

  ```lm2
  io\sdl\OpenIO(input_iface input_userdata)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Приложениям не нужно использовать эту function, если они не предоставляют собственную реализацию SDL_IOStream. Если вам просто нужен SDL_IOStream для чтения/записи общего источника данных, вам следует использовать встроенные реализации в SDL, например SDL_IOFromFile() или SDL_IOFromMem() и т. д.

  Эта function создает копию `iface`, и вызывающему объекту не нужно сохранять ее после этого вызова.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_CloseIO
  са: SDL_INIT_INTERFACE
  са: SDL_IOFromConstMem
  са: SDL_IOFromFile
  са: SDL_IOFromMem

  </details>

  **Реализация C:** [SDL_iostream.c:1215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_iostream.c&lang=ru#line-1215)

  Источник: [SDL_iostream.h:419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_iostream.h&lang=ru#line-419) · [Адаптер LMX: io.lm2:4970](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-4970) · [SDL_iostream.h:446](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_iostream.h&lang=ru#line-446) · [Адаптер LMX: io.lm2:4970](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-4970)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8d90f2b80ca07355).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_OpenIO](https://wiki.libsdl.org/SDL3/SDL_OpenIO) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\SeekIO`](../../docs/core_catalog/bindings/io.lm2#L4613)

  Поиск в stream данных SDL_IOStream.

  **Результат:** окончательное offset в stream данных после поиска или -1 в случае неудачи; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_SeekIO`](../../docs/core_catalog/bindings/io.lm2#L4613):**

  ```lm2
  io\sdl\SeekIO(input_context input_offset input_whence)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function ищет byte `offset`, относительно которого `whence`.

  `whence`  может принимать любое из следующих значений:

  - `SDL_IO_SEEK_SET`: поиск с начала данных.
  - `SDL_IO_SEEK_CUR`: поиск относительно текущей точки чтения.
  - `SDL_IO_SEEK_END`: поиск относительно конца данных.

  Если этот stream не может искать, он вернет -1.

  Один и тот же SDL_IOStream нельзя использовать одновременно из двух потоков.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_TellIO

  </details>

  **Реализация C:** [SDL_iostream.c:1419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_iostream.c&lang=ru#line-1419)

  Источник: [SDL_iostream.h:527](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_iostream.h&lang=ru#line-527) · [Адаптер LMX: io.lm2:4601](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-4601) · [SDL_iostream.h:554](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_iostream.h&lang=ru#line-554) · [Адаптер LMX: io.lm2:4601](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-4601)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_fee001105d4a0842).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_SeekIO](https://wiki.libsdl.org/SDL3/SDL_SeekIO) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\TellIO`](../../docs/core_catalog/bindings/io.lm2#L5073)

  Определите текущее offset чтения/записи в stream данных SDL_IOStream.

  **Результат:** текущее offset в stream или -1, если информацию определить невозможно.

  **Форма вызова [`SDL_TellIO`](../../docs/core_catalog/bindings/io.lm2#L5073):**

  ```lm2
  io\sdl\TellIO(input_context)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  SDL_TellIO на самом деле является function-оболочкой, которая вызывает method `seek` SDL_IOStream со offset byte 0 от `SDL_IO_SEEK_CUR`, чтобы упростить разработку приложений.

  Один и тот же SDL_IOStream нельзя использовать одновременно из двух потоков.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_SeekIO

  </details>

  **Реализация C:** [SDL_iostream.c:1433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_iostream.c&lang=ru#line-1433)

  Источник: [SDL_iostream.h:556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_iostream.h&lang=ru#line-556) · [Адаптер LMX: io.lm2:5058](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-5058) · [SDL_iostream.h:574](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_iostream.h&lang=ru#line-574) · [Адаптер LMX: io.lm2:5058](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-5058)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a2ff8a689e6ec3a1).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_TellIO](https://wiki.libsdl.org/SDL3/SDL_TellIO) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

<a id="purpose-async"></a>
## Асинхронные операции и результаты

Отправленная операция завершается позже; её результат получают через очередь или предусмотренное уведомление.

### Операции над рабочим состоянием

Следующие методы выполняют действия над состоянием и данными выбранного семейства.

| Аргументы | Назначение и применение |
| --- | --- |
| `file`, `mode` | File — путь; mode выбирает чтение/запись при открытии. LoadFile возвращает новый буфер, SaveFile записывает предоставленные данные. |
| `mem`, `size` | IOFromMem использует переданный буфер на size байтов для чтения и записи; IOFromConstMem открывает его для чтения. Внешняя память остаётся доступной до закрытия потока. |
| `context`, `fmt`, `varargs`, `ap` | IOprintf/IOvprintf записывают форматированный текст в context. Fmt — формат, varargs или ap — соответствующие значения. |
| `src`, `closeio` | Поток для LoadFile_IO/SaveFile_IO; closeio выбирает его закрытие после операции. |
| `datasize`, `data` | В SaveFile data и datasize задают входные байты и их число. В LoadFile datasize — выходной указатель, получающий длину нового буфера. |
| `queue`, `userdata`, `outcome`, `timeoutMS` | Очередь получает асинхронные операции; outcome принимает результат ожидания, включая userdata. TimeoutMS задаёт миллисекунды; -1 — ожидание без предела. SignalAsyncIOQueue прерывает ожидание. |

- [`io\AsyncIOFromFile`](../../docs/core_catalog/bindings/io.lm2#L4374)

  Используйте эту function для создания нового object SDL_AsyncIO для чтения и/или записи в указанный файл.

  **Результат:** pointer на созданную structure SDL_AsyncIO или NULL в случае сбоя; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_AsyncIOFromFile`](../../docs/core_catalog/bindings/io.lm2#L4374):**

  ```lm2
  io\sdl\AsyncIOFromFile(input_file input_mode)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  string `mode` понимает следующие значения:

  - "r": открыть файл только для чтения. Оно должно существовать.
  - "w": открыть файл только для записи. Он создаст недостающие файлы или обрежет существующие.
  - "r+": открыть файл обновления для чтения и записи. Файл должен существовать.
  - "w+": создать пустой файл для чтения и записи. Если файл с таким именем уже существует, его содержимое удаляется, и файл рассматривается как новый пустой файл.

  Режима "b" нет, так как есть только ввод-вывод в стиле "binary", и нет режима "a" для добавления, поскольку вы указываете позицию при запуске задачи.

  Эта function поддерживает имена файлов в Юникоде, но они должны быть закодированы в format UTF-8
  , независимо от базовой операционной системы.

  Этот вызов _not_ асинхронный; он откроет файл перед возвратом, предполагая, что это обычно быстрая операция. Однако последующие операции чтения и записи в открытый файл будут асинхронными.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_CloseAsyncIO
  са: SDL_ReadAsyncIO
  са: SDL_WriteAsyncIO

  </details>

  **Реализация C:** [SDL_asyncio.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_asyncio.c&lang=ru#line-46)

  Источник: [SDL_asyncio.h:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_asyncio.h&lang=ru#line-185) · [Адаптер LMX: io.lm2:4364](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-4364) · [SDL_asyncio.h:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_asyncio.h&lang=ru#line-224) · [Адаптер LMX: io.lm2:4364](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-4364)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_57c4c4a7748c39e1).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_AsyncIOFromFile](https://wiki.libsdl.org/SDL3/SDL_AsyncIOFromFile) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\IOFromConstMem`](../../docs/core_catalog/bindings/io.lm2#L4448)

  Используйте эту function, чтобы подготовить buffer постоянной memory для использования с SDL_IOStream.

  **Результат:** pointer на новую structure SDL_IOStream или NULL в случае сбоя; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_IOFromConstMem`](../../docs/core_catalog/bindings/io.lm2#L4448):**

  ```lm2
  io\sdl\IOFromConstMem(input_mem input_size)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function устанавливает структуру SDL_IOStream на основе области memory определенного размера. Предполагается, что область memory недоступна для записи.

  Попытка записи в этот stream SDL_IOStream сообщит об ошибке без записи в buffer memory.

  Этот buffer memory не копируется SDL_IOStream; предоставленный вами pointer должен оставаться действительным до тех пор, пока вы не закроете stream.

  Если вам нужно выполнить запись в buffer memory, вместо этого вам следует использовать SDL_IOFromMem() с записываемым buffer memory.

  Следующие свойства будут установлены во время создания с помощью SDL:

  - `SDL_PROP_IOSTREAM_MEMORY_POINTER`: . Это будет parameter `mem`, который был передан в эту function.
  - `SDL_PROP_IOSTREAM_MEMORY_SIZE_NUMBER`: это будет parameter `size`, который был передан в эту function.

  Кроме того, признаются следующие свойства:

  - `SDL_PROP_IOSTREAM_MEMORY_FREE_FUNC_POINTER`: если для этого свойства установлено значение, отличное от NULL, оно будет интерпретироваться как function type SDL_free_func и вызываться с переданным pointer `mem` при закрытии stream. По умолчанию он не установлен, т. е. memory не будет освобождена.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_IOFromMem
  са: SDL_CloseIO
  са: SDL_ReadIO
  са: SDL_SeekIO
  са: SDL_TellIO

  </details>

  **Реализация C:** [SDL_iostream.c:1065](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_iostream.c&lang=ru#line-1065)

  Источник: [SDL_iostream.h:336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_iostream.h&lang=ru#line-336) · [Адаптер LMX: io.lm2:4439](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-4439) · [SDL_iostream.h:381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_iostream.h&lang=ru#line-381) · [Адаптер LMX: io.lm2:4439](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-4439)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_17c9c5cb28f93785).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_IOFromConstMem](https://wiki.libsdl.org/SDL3/SDL_IOFromConstMem) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\IOFromDynamicMem`](../../docs/core_catalog/bindings/io.lm2#L5002)

  Используйте эту function для создания SDL_IOStream, поддерживаемого динамически выделяемой memory.

  **Результат:** pointer на новую structure SDL_IOStream или NULL в случае сбоя; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_IOFromDynamicMem`](../../docs/core_catalog/bindings/io.lm2#L5002):**

  ```lm2
  io\sdl\IOFromDynamicMem()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это поддерживает следующие свойства для обеспечения доступа к memory и контроля над ее выделением:

  - `SDL_PROP_IOSTREAM_DYNAMIC_MEMORY_POINTER`: pointer на внутреннюю memory stream. Для этого параметра можно установить NULL, чтобы передать право владения memory приложению, которое должно освободить memory с помощью SDL_free(). Если это будет сделано, следующая операция в stream должна быть SDL_CloseIO().
  - `SDL_PROP_IOSTREAM_DYNAMIC_CHUNKSIZE_NUMBER`: . memory будет выделена кратно этому размеру, по умолчанию — 1024.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_CloseIO
  са: SDL_ReadIO
  са: SDL_SeekIO
  са: SDL_TellIO
  са: SDL_WriteIO

  </details>

  **Реализация C:** [SDL_iostream.c:1182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_iostream.c&lang=ru#line-1182)

  Источник: [SDL_iostream.h:383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_iostream.h&lang=ru#line-383) · [Адаптер LMX: io.lm2:4995](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-4995) · [SDL_iostream.h:411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_iostream.h&lang=ru#line-411) · [Адаптер LMX: io.lm2:4995](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-4995)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9318dfcf68c9ca56).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_IOFromDynamicMem](https://wiki.libsdl.org/SDL3/SDL_IOFromDynamicMem) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\IOFromFile`](../../docs/core_catalog/bindings/io.lm2#L4388)

  Используйте эту function для создания новой structure SDL_IOStream для чтения и/или записи в указанный файл.

  **Результат:** pointer на созданную structure SDL_IOStream или NULL в случае сбоя; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_IOFromFile`](../../docs/core_catalog/bindings/io.lm2#L4388):**

  ```lm2
  io\sdl\IOFromFile(input_file input_mode)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  string `mode` обрабатывается примерно так же, как при вызове function fopen() библиотеки C, даже если SDL не использует fopen() скрыто.

  Доступные string `mode`:

  - "r": открыть файл для чтения. Файл должен существовать.
  - "w": создать пустой файл для записи. Если файл с таким именем уже существует, его содержимое удаляется, и файл рассматривается как новый пустой файл.
  - "wx": создать пустой файл для записи. Если файл с таким же именем
  уже существует, вызов завершается неудачей.
  - "a": добавить в файл. Операции записи добавляют данные в конец файла. Файл создается, если он не существует.
  - "r+": открыть файл обновления для чтения и записи. Файл должен существовать.
  - "w+": создать пустой файл для чтения и записи. Если файл с таким именем уже существует, его содержимое удаляется, и файл рассматривается как новый пустой файл.
  - "w+x": создать пустой файл для чтения и записи. Если файл с таким именем уже существует, вызов завершается неудачно.
  - "a+": открыть файл для чтения и добавления. Все операции записи выполняются в конце файла, защищая предыдущее содержимое от перезаписи. Вы можете переместить (fseek, перемотать) внутренний pointer в любое место файла для чтения, но операции записи вернут его обратно в конец файла. Файл создается, если он не существует.

  **примечание**: чтобы открыть файл как двоичный файл, в string `mode` должен быть включен символ "b". Этот дополнительный символ "b" можно добавить в конец string (таким образом создав следующее составное выражение:
  режимы: "rb", "wb", "ab", "r+b", "w+b", "a+b") или вставляется между буквой и знаком "+" для смешанных режимов ("rb+", "wb+", "ab+").
  Дополнительные символы могут следовать за последовательностью, хотя они не должны иметь никакого эффекта. Например, "t" иногда добавляется, чтобы указать, что файл является текстовым.

  Эта function поддерживает имена файлов в Юникоде, но они должны быть закодированы в format UTF-8
  , независимо от базовой операционной системы.

  В Android SDL_IOFromFile() можно использовать для открытия URI content://. В качестве запасного варианта SDL_IOFromFile() прозрачно откроет файл с соответствующим именем в `assets` приложения.

  Закрытие SDL_IOStream приведет к закрытию внутреннего file descriptor SDL.

  Следующие свойства могут быть установлены во время создания pointer SDL:

  - `SDL_PROP_IOSTREAM_WINDOWS_HANDLE_POINTER`: pointer, который можно привести к win32 `HANDLE`, который этот SDL_IOStream использует для доступа к файловой системе. Если программа не работает в Windows или SDL использовал другой method доступа к файловой системе, это свойство не будет установлено.
  - `SDL_PROP_IOSTREAM_STDIO_FILE_POINTER`: pointer, который можно привести к stdio `FILE *`, которое этот SDL_IOStream использует для доступа к файловой системе.
  Если SDL использовал какой-либо другой method доступа к файловой системе, это свойство не будет установлено. Обратите внимание: если SDL использует среду выполнения C, отличную от среды вашего приложения, попытка использовать этот pointer почти наверняка приведет к сбою! В основном это проблема Windows; во избежание этого убедитесь, что вы собираете SDL и свое приложение с одним и тем же compiler и настройками.
  - `SDL_PROP_IOSTREAM_FILE_DESCRIPTOR_NUMBER`: file descriptor, который SDL_IOStream использует для доступа к файловой системе.
  - `SDL_PROP_IOSTREAM_ANDROID_AASSET_POINTER`: pointer, который можно привести к Android NDK `AAsset *`, , который этот SDL_IOStream использует для доступа к файловой системе. Если SDL использовал какой-либо другой method доступа к файловой системе, это свойство не будет установлено.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_CloseIO
  са: SDL_FlushIO
  са: SDL_ReadIO
  са: SDL_SeekIO
  са: SDL_TellIO
  са: SDL_WriteIO

  </details>

  **Реализация C:** [SDL_iostream.c:873](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_iostream.c&lang=ru#line-873)

  Источник: [SDL_iostream.h:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_iostream.h&lang=ru#line-192) · [Адаптер LMX: io.lm2:4378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-4378) · [SDL_iostream.h:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_iostream.h&lang=ru#line-278) · [Адаптер LMX: io.lm2:4378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-4378)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_32e1add7349b3f3d).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_IOFromFile](https://wiki.libsdl.org/SDL3/SDL_IOFromFile) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\IOFromMem`](../../docs/core_catalog/bindings/io.lm2#L4965)

  Используйте эту function, чтобы подготовить buffer memory read-write для использования с SDL_IOStream.

  **Результат:** pointer на новую structure SDL_IOStream или NULL в случае сбоя; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_IOFromMem`](../../docs/core_catalog/bindings/io.lm2#L4965):**

  ```lm2
  io\sdl\IOFromMem(input_mem input_size)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function устанавливает структуру SDL_IOStream на основе области memory определенного размера для доступа как для чтения, так и для записи.

  Этот buffer memory не копируется SDL_IOStream; предоставленный вами pointer должен оставаться действительным до тех пор, пока вы не закроете stream.

  Если вам нужно убедиться, что SDL_IOStream никогда не записывает данные в buffer memory, вместо этого вам следует использовать SDL_IOFromConstMem() с buffer memory, доступным read-only.

  Следующие свойства будут установлены во время создания с помощью SDL:

  - `SDL_PROP_IOSTREAM_MEMORY_POINTER`: . Это будет parameter `mem`, который был передан в эту function.
  - `SDL_PROP_IOSTREAM_MEMORY_SIZE_NUMBER`: это будет parameter `size`, который был передан в эту function.

  Кроме того, признаются следующие свойства:

  - `SDL_PROP_IOSTREAM_MEMORY_FREE_FUNC_POINTER`: если для этого свойства установлено значение, отличное от NULL, оно будет интерпретироваться как function type SDL_free_func и вызываться с переданным pointer `mem` при закрытии stream. По умолчанию он не установлен, т. е. memory не будет освобождена.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_IOFromConstMem
  са: SDL_CloseIO
  са: SDL_FlushIO
  са: SDL_ReadIO
  са: SDL_SeekIO
  са: SDL_TellIO
  са: SDL_WriteIO

  </details>

  **Реализация C:** [SDL_iostream.c:1027](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_iostream.c&lang=ru#line-1027)

  Источник: [SDL_iostream.h:285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_iostream.h&lang=ru#line-285) · [Адаптер LMX: io.lm2:4956](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-4956) · [SDL_iostream.h:330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_iostream.h&lang=ru#line-330) · [Адаптер LMX: io.lm2:4956](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-4956)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_42dcd98a93f814d5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_IOFromMem](https://wiki.libsdl.org/SDL3/SDL_IOFromMem) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\IOprintf`](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5abb5d2c85545e9f)

  Печать в stream данных SDL_IOStream.

  **Результат:** количество записанных byte или 0 в случае сбоя; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова `SDL_IOprintf`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function выполняет форматированную печать в stream.

  ... дополнительные parameter, соответствующие token % в string `fmt`, если таковые имеются.

  Один и тот же SDL_IOStream нельзя использовать одновременно из двух потоков.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_IOvprintf
  са: SDL_WriteIO

  </details>

  **Реализация C:** [SDL_iostream.c:1484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_iostream.c&lang=ru#line-1484)

  Источник: [SDL_iostream.h:642](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_iostream.h&lang=ru#line-642) · [Описание LMX: platform_extra_sdl3.lmx:5476](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_sdl3.lmx&lang=ru#line-5476) · [SDL_iostream.h:661](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_iostream.h&lang=ru#line-661) · [Описание LMX: platform_extra_sdl3.lmx:5476](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_sdl3.lmx&lang=ru#line-5476)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5abb5d2c85545e9f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_IOprintf](https://wiki.libsdl.org/SDL3/SDL_IOprintf) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\IOvprintf`](../../docs/core_catalog/bindings/io.lm2#L4758)

  Печать в stream данных SDL_IOStream.

  **Результат:** количество записанных byte или 0 в случае сбоя; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_IOvprintf`](../../docs/core_catalog/bindings/io.lm2#L4758):**

  ```lm2
  io\sdl\IOvprintf(input_context input_fmt input_ap)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function выполняет форматированную печать в stream.

  Один и тот же SDL_IOStream нельзя использовать одновременно из двух потоков.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_IOprintf
  са: SDL_WriteIO

  </details>

  **Реализация C:** [SDL_iostream.c:1503](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_iostream.c&lang=ru#line-1503)

  Источник: [SDL_iostream.h:663](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_iostream.h&lang=ru#line-663) · [Адаптер LMX: io.lm2:4747](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-4747) · [SDL_iostream.h:681](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_iostream.h&lang=ru#line-681) · [Адаптер LMX: io.lm2:4747](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-4747)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4e52326aac0c4136).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_IOvprintf](https://wiki.libsdl.org/SDL3/SDL_IOvprintf) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\LoadFile`](../../docs/core_catalog/bindings/io.lm2#L4434)

  Загрузите все данные из пути к файлу.

  **Результат:** данные или NULL в случае сбоя; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_LoadFile`](../../docs/core_catalog/bindings/io.lm2#L4434):**

  ```lm2
  io\sdl\LoadFile(input_file input_datasize)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Для удобства данные выделяются нулевым byte в конце (оканчивающимся нулем). Этот дополнительный byte не включен в значение, сообщаемое через `datasize`.

  Данные должны быть освобождены с помощью SDL_free().

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_LoadFile_IO
  са: SDL_SaveFile

  </details>

  **Реализация C:** [SDL_iostream.c:1320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_iostream.c&lang=ru#line-1320)

  Источник: [SDL_iostream.h:729](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_iostream.h&lang=ru#line-729) · [Адаптер LMX: io.lm2:4425](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-4425) · [SDL_iostream.h:750](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_iostream.h&lang=ru#line-750) · [Адаптер LMX: io.lm2:4425](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-4425)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d06c86e278006736).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_LoadFile](https://wiki.libsdl.org/SDL3/SDL_LoadFile) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\LoadFileAsync`](../../docs/core_catalog/bindings/io.lm2#L4420)

  Загрузите все данные из пути к файлу асинхронно.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_LoadFileAsync`](../../docs/core_catalog/bindings/io.lm2#L4420):**

  ```lm2
  io\sdl\LoadFileAsync(input_file input_queue input_userdata)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function возвращает значение как можно быстрее; он не ждет завершения чтения. В случае успешного возвращения эта работа продолжится в фоновом режиме. Если работа начинается, даже сбой является асинхронным: неудачное return value этой function означает, что работа вообще не может начаться.

  Для удобства данные выделяются нулевым byte в конце (оканчивающимся нулем). Этот дополнительный byte не включен в значение SDL_AsyncIOOutcome bytes_transferred.

  Эта function выделит buffer для хранения файла. После завершения его необходимо освободить, вызвав SDL_free() для field buffer SDL_AsyncIOOutcome.

  Необходимо указать SDL_AsyncIOQueue. Вновь созданная задача будет добавлена ​​в нее после завершения своей работы.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_LoadFile_IO

  </details>

  **Реализация C:** [SDL_asyncio.c:310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_asyncio.c&lang=ru#line-310)

  Источник: [SDL_asyncio.h:510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_asyncio.h&lang=ru#line-510) · [Адаптер LMX: io.lm2:4409](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-4409) · [SDL_asyncio.h:542](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_asyncio.h&lang=ru#line-542) · [Адаптер LMX: io.lm2:4409](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-4409)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_427e13d6d7ec9b70).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_LoadFileAsync](https://wiki.libsdl.org/SDL3/SDL_LoadFileAsync) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\LoadFile_IO`](../../docs/core_catalog/bindings/io.lm2#L4951)

  Загрузите все данные из stream данных SDL.

  **Результат:** данные или NULL в случае сбоя; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_LoadFile_IO`](../../docs/core_catalog/bindings/io.lm2#L4951):**

  ```lm2
  io\sdl\LoadFile_IO(input_src input_datasize input_closeio)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Для удобства данные выделяются нулевым byte в конце (оканчивающимся нулем). Этот дополнительный byte не включен в значение, сообщаемое через `datasize`.

  Данные должны быть освобождены с помощью SDL_free().

  Загрузите все данные из stream данных SDL.

  Один и тот же SDL_IOStream нельзя использовать одновременно из двух потоков.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_LoadFile
  са: SDL_SaveFile_IO

  </details>

  **Реализация C:** [SDL_iostream.c:1249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_iostream.c&lang=ru#line-1249)

  Источник: [SDL_iostream.c:1248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_iostream.c&lang=ru#line-1248) · [SDL_iostream.h:703](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_iostream.h&lang=ru#line-703) · [Адаптер LMX: io.lm2:4940](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-4940)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9f5f4773057cae72).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_LoadFile_IO](https://wiki.libsdl.org/SDL3/SDL_LoadFile_IO) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\SaveFile`](../../docs/core_catalog/bindings/io.lm2#L4404)

  Сохраните все данные в путь к файлу.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_SaveFile`](../../docs/core_catalog/bindings/io.lm2#L4404):**

  ```lm2
  io\sdl\SaveFile(input_file input_data input_datasize)
  ```

  <a id="worked-capi_e68a64e18b96cb39"></a>
  **Пример на LMX · `SDL_SaveFile`**

  Сохраним ответ `SaveFile` и отметим его в счётчике истинных ответов.

  ```lm2
  int: matches := 0
  native_bool: flag := io\sdl\SaveFile(file data datasize)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_SaveFile_IO
  са: SDL_LoadFile

  </details>

  **Реализация C:** [SDL_iostream.c:1375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_iostream.c&lang=ru#line-1375)

  Источник: [SDL_iostream.h:773](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_iostream.h&lang=ru#line-773) · [Адаптер LMX: io.lm2:4393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-4393) · [SDL_iostream.h:790](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_iostream.h&lang=ru#line-790) · [Адаптер LMX: io.lm2:4393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-4393)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e68a64e18b96cb39).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_SaveFile](https://wiki.libsdl.org/SDL3/SDL_SaveFile) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\SaveFile_IO`](../../docs/core_catalog/bindings/io.lm2#L4742)

  Сохраните все данные в stream данных SDL.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_SaveFile_IO`](../../docs/core_catalog/bindings/io.lm2#L4742):**

  ```lm2
  io\sdl\SaveFile_IO(input_src input_data input_datasize input_closeio)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Один и тот же SDL_IOStream нельзя использовать одновременно из двух потоков.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_SaveFile
  са: SDL_LoadFile_IO

  </details>

  **Реализация C:** [SDL_iostream.c:1332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_iostream.c&lang=ru#line-1332)

  Источник: [SDL_iostream.h:752](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_iostream.h&lang=ru#line-752) · [Адаптер LMX: io.lm2:4729](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-4729) · [SDL_iostream.h:771](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_iostream.h&lang=ru#line-771) · [Адаптер LMX: io.lm2:4729](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-4729)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f3bde34c37628f5b).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_SaveFile_IO](https://wiki.libsdl.org/SDL3/SDL_SaveFile_IO) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\SignalAsyncIOQueue`](../../docs/core_catalog/bindings/io.lm2#L5031)

  Разбудите все thread, которые блокируются в SDL_WaitAsyncIOResult().

  **Форма вызова [`SDL_SignalAsyncIOQueue`](../../docs/core_catalog/bindings/io.lm2#L5031):**

  ```lm2
  io\sdl\SignalAsyncIOQueue(input_queue)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это разблокирует все thread, спящие при вызове SDL_WaitAsyncIOResult для указанной queue, и заставит их вернуться из этой function.

  Это может быть полезно при уничтожении queue, чтобы убедиться, что ничто не трогает ее бесконечно. В этом случае после завершения этого вызова вызывающая сторона должна принять меры, чтобы убедиться, что все ранее заблокированные thread вернулись из ожидания и больше не касаются queue (возможно, установив flag, сообщающий thread о завершении, а затем используя SDL_WaitThread(), чтобы убедиться, что они это сделали).

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_WaitAsyncIOResult

  </details>

  **Реализация C:** [SDL_asyncio.c:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_asyncio.c&lang=ru#line-277)

  Источник: [SDL_asyncio.h:486](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_asyncio.h&lang=ru#line-486) · [Адаптер LMX: io.lm2:5020](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-5020) · [SDL_asyncio.h:508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_asyncio.h&lang=ru#line-508) · [Адаптер LMX: io.lm2:5020](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-5020)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_340ba8b975637818).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_SignalAsyncIOQueue](https://wiki.libsdl.org/SDL3/SDL_SignalAsyncIOQueue) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\WaitAsyncIOResult`](../../docs/core_catalog/bindings/io.lm2#L4478)

  Блокировать до тех пор, пока в queue задач асинхронного ввода-вывода не появится завершенная задача.

  **Результат:** true, если задача завершена, в противном случае — false.

  **Форма вызова [`SDL_WaitAsyncIOResult`](../../docs/core_catalog/bindings/io.lm2#L4478):**

  ```lm2
  io\sdl\WaitAsyncIOResult(input_queue input_outcome input_timeoutMS)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function переводит вызывающий thread в спящий режим до тех пор, пока в queue не завершится задача.

  Если задача, назначенная в queue, завершена, это вернет true и заполнит `outcome` сведениями о задаче. Если ни одна задача в queue не завершена, эта function вернет false.

  Если задача завершена, эта function освободит свои ресурсы, и pointer задачи перестанет быть действительным. Задача будет удалена из queue.

  Несколько thread могут одновременно вызывать эту function в одной queue; завершенная задача перейдет только в один из thread.

  Обратите внимание, что в силу особенностей различных платформ более одного ожидающего thread может проснуться для обработки одной задачи, но только один получит ее, поэтому `timeoutMS` — это timeout _maximum_, и эта function может вернуть false раньше.

  Эта function может вернуть значение false, если произошла системная ошибка, OS случайно разбудил несколько thread или если была вызвана SDL_SignalAsyncIOQueue() для пробуждения всех ожидающих thread без завершения задачи.

  timeout можно использовать для указания максимального timeout, но вместо опроса можно установить timeout -1, чтобы ждать вечно, и использовать SDL_SignalAsyncIOQueue(), чтобы позже разбудить ожидающие thread.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_SignalAsyncIOQueue

  </details>

  **Реализация C:** [SDL_asyncio.c:269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_asyncio.c&lang=ru#line-269)

  Источник: [SDL_asyncio.h:442](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_asyncio.h&lang=ru#line-442) · [Адаптер LMX: io.lm2:4467](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-4467) · [SDL_asyncio.h:484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_asyncio.h&lang=ru#line-484) · [Адаптер LMX: io.lm2:4467](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-4467)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_cdfb6343e805a832).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_WaitAsyncIOResult](https://wiki.libsdl.org/SDL3/SDL_WaitAsyncIOResult) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

### Подготовка и сброс состояния

Создание и инициализация подготавливают рабочее состояние; reset возвращает его к исходной точке выбранного протокола.

Без аргументов. Создаёт очередь AsyncIO для отправки операций и получения их результатов.

- [`io\CreateAsyncIOQueue`](../../docs/core_catalog/bindings/io.lm2#L4992)

  Создайте queue задач для отслеживания нескольких операций ввода-вывода.

  **Результат:** новый object queue задач или NULL, если произошла ошибка; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_CreateAsyncIOQueue`](../../docs/core_catalog/bindings/io.lm2#L4992):**

  ```lm2
  io\sdl\CreateAsyncIOQueue()
  ```

  <a id="worked-capi_dbc4643890281145"></a>
  **Пример на LMX · `SDL_CreateAsyncIOQueue`**

  Сохраним адрес, возвращённый `CreateAsyncIOQueue`, и проверим его перед обращением к данным.

  ```lm2
  @io\sdl\SDL_AsyncIOQueue: address := io\sdl\CreateAsyncIOQueue()
  int: hasAddress := address != 0
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Асинхронные операции ввода-вывода при запуске назначаются в queue. После этого queue можно проверить на наличие выполненных задач.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_DestroyAsyncIOQueue
  са: SDL_GetAsyncIOResult
  са: SDL_WaitAsyncIOResult

  </details>

  **Реализация C:** [SDL_asyncio.c:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_asyncio.c&lang=ru#line-196)

  Источник: [SDL_asyncio.h:367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_asyncio.h&lang=ru#line-367) · [Адаптер LMX: io.lm2:4985](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-4985) · [SDL_asyncio.h:384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_asyncio.h&lang=ru#line-384) · [Адаптер LMX: io.lm2:4985](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-4985)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_dbc4643890281145).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_CreateAsyncIOQueue](https://wiki.libsdl.org/SDL3/SDL_CreateAsyncIOQueue) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

### Завершение и освобождение

Завершающие операции закрывают обмен или освобождают принадлежащие объекту ресурсы.

Queue — очередь, созданная SDL_CreateAsyncIOQueue; DestroyAsyncIOQueue освобождает её.

- [`io\DestroyAsyncIOQueue`](../../docs/core_catalog/bindings/io.lm2#L5025)

  Уничтожьте ранее созданную queue задач асинхронного ввода-вывода.

  **Форма вызова [`SDL_DestroyAsyncIOQueue`](../../docs/core_catalog/bindings/io.lm2#L5025):**

  ```lm2
  io\sdl\DestroyAsyncIOQueue(input_queue)
  ```

  <a id="worked-capi_48f81222c30eb0b6"></a>
  **Пример на LMX · `SDL_DestroyAsyncIOQueue`**

  Завершим работу с ресурсом один раз, даже если до этого места можно дойти повторно.

  ```lm2
  if: releasePending
      io\sdl\DestroyAsyncIOQueue(queue)
      releasePending := 0
  ```

  Владелец устанавливает `releasePending` после получения ресурса. Повторный проход с нулевым флагом пропустит вызов `DestroyAsyncIOQueue`.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если в этой queue еще есть задачи, ожидающие выполнения, этот вызов будет заблокирован до тех пор, пока эти задачи не будут завершены. Все эти задачи будут освобождены. Их результаты будут потеряны в приложении.

  buffer любых ожидающих операций чтения из SDL_LoadFileAsync(), которые все еще находятся в этой queue, будут освобождены этой function, чтобы предотвратить утечку memory.

  После вызова этой function queue становится недействительной и не должна использоваться, в том числе другими thread, которые могут получить к ней доступ, пока уничтожение блокируется для ожидающих задач.

  Не уничтожайте queue, в которой все еще есть thread, ожидающие ее с помощью SDL_WaitAsyncIOResult(). Вы можете сначала вызвать SDL_SignalAsyncIOQueue(), чтобы разблокировать эти thread, и принять меры (например, SDL_WaitThread()), чтобы убедиться, что они завершили свое ожидание и больше не будут ждать в queue.

  безопасность thread: эту function можно безопасно вызывать из любого thread, если ни один другой thread не ожидает в queue с SDL_WaitAsyncIOResult.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_asyncio.c:284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_asyncio.c&lang=ru#line-284)

  Источник: [SDL_asyncio.h:386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_asyncio.h&lang=ru#line-386) · [Адаптер LMX: io.lm2:5020](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-5020) · [SDL_asyncio.h:414](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_asyncio.h&lang=ru#line-414) · [Адаптер LMX: io.lm2:5020](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-5020)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_48f81222c30eb0b6).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_DestroyAsyncIOQueue](https://wiki.libsdl.org/SDL3/SDL_DestroyAsyncIOQueue) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

### Чтение состояния и параметров

Запросы возвращают свойства существующего объекта, размеры и результаты предыдущей работы.

| Аргументы | Назначение и применение |
| --- | --- |
| `context` | IOStream, у которого запрашиваются свойства или состояние последней операции. |
| `queue`, `outcome` | GetAsyncIOResult без ожидания извлекает готовый результат из queue и записывает его в outcome; результат bool сообщает, получен ли он. |

- [`io\GetAsyncIOResult`](../../docs/core_catalog/bindings/io.lm2#L4462)

  Запросите queue задач асинхронного ввода-вывода на наличие завершенных задач.

  **Результат:** true, если задача завершена, в противном случае — false.

  **Форма вызова [`SDL_GetAsyncIOResult`](../../docs/core_catalog/bindings/io.lm2#L4462):**

  ```lm2
  io\sdl\GetAsyncIOResult(input_queue input_outcome)
  ```

  <a id="worked-capi_518a57dd33e01ea1"></a>
  **Пример на LMX · `SDL_GetAsyncIOResult`**

  Сохраним ответ `GetAsyncIOResult` и отметим его в счётчике истинных ответов.

  ```lm2
  int: matches := 0
  native_bool: flag := io\sdl\GetAsyncIOResult(queue outcome)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если задача, назначенная в эту queue, завершена, она вернет true и заполнит `outcome` сведениями о задаче. Если ни одна задача в queue не завершена, эта function вернет false. Эта function не блокируется.

  Если задача завершена, эта function освободит свои ресурсы, и pointer задачи перестанет быть действительным. Задача будет удалена из queue.

  Несколько thread могут одновременно вызывать эту function в одной queue; завершенная задача перейдет только в один из thread.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_WaitAsyncIOResult

  </details>

  **Реализация C:** [SDL_asyncio.c:261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_asyncio.c&lang=ru#line-261)

  Источник: [SDL_asyncio.h:416](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_asyncio.h&lang=ru#line-416) · [Адаптер LMX: io.lm2:4453](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-4453) · [SDL_asyncio.h:440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_asyncio.h&lang=ru#line-440) · [Адаптер LMX: io.lm2:4453](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-4453)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_518a57dd33e01ea1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetAsyncIOResult](https://wiki.libsdl.org/SDL3/SDL_GetAsyncIOResult) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\GetIOProperties`](../../docs/core_catalog/bindings/io.lm2#L5054)

  Получите свойства, связанные с SDL_IOStream.

  **Результат:** допустимое свойство ID в случае успеха или 0 в случае неудачи; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_GetIOProperties`](../../docs/core_catalog/bindings/io.lm2#L5054):**

  ```lm2
  io\sdl\GetIOProperties(input_context)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Один и тот же SDL_IOStream нельзя использовать одновременно из двух потоков.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_iostream.c:1384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_iostream.c&lang=ru#line-1384)

  Источник: [SDL_iostream.h:480](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_iostream.h&lang=ru#line-480) · [Адаптер LMX: io.lm2:5047](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-5047) · [SDL_iostream.h:491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_iostream.h&lang=ru#line-491) · [Адаптер LMX: io.lm2:5047](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-5047)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1bc748c494dd7282).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetIOProperties](https://wiki.libsdl.org/SDL3/SDL_GetIOProperties) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\GetIOStatus`](../../docs/core_catalog/bindings/io.lm2#L5043)

  Запросите статус stream SDL_IOStream.

  **Результат:** перечисление SDL_IOStatus с текущим состоянием.

  **Форма вызова [`SDL_GetIOStatus`](../../docs/core_catalog/bindings/io.lm2#L5043):**

  ```lm2
  io\sdl\GetIOStatus(input_context)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта информация может быть полезна для определения того, произошло ли короткое чтение или запись из-за ошибки, EOF или неблокирующей операции, которая еще не готова к завершению.

  Ожидается, что статус SDL_IOStream изменится только после вызова SDL_ReadIO или SDL_WriteIO; не ожидайте, что это изменится, если вы просто вызовете эту function запроса в узком цикле.

  Один и тот же SDL_IOStream нельзя использовать одновременно из двух потоков.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_iostream.c:1206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_iostream.c&lang=ru#line-1206)

  Источник: [SDL_iostream.h:493](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_iostream.h&lang=ru#line-493) · [Адаптер LMX: io.lm2:5036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-5036) · [SDL_iostream.h:511](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_iostream.h&lang=ru#line-511) · [Адаптер LMX: io.lm2:5036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-5036)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_da3536255ef7cc1f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetIOStatus](https://wiki.libsdl.org/SDL3/SDL_GetIOStatus) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

<a id="base-output"></a>
## Вывод и диагностика

| Метод | Действие |
| --- | --- |
| `print` | Вывести переданные значения по контракту вывода. |
| `log`, `error` | Записать наблюдение или диагностику по выбранному контракту. |

[Все группы операторов](../operators.ru.md)
