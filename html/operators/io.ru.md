# Ввод и вывод

Ввод и вывод — библиотека SDL 3.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `io`.

Ввод-вывод связывает программу с потоком данных или устройством. Сначала открывают источник или назначение, затем читают и записывают блоки, учитывая фактически переданное число байтов; после работы ресурс закрывают.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/io.lm2#L4221) | Платформенные службы, ввод, звук, графика и переносимые операции стандартной библиотеки. |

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

- [`io\ReadAsyncIO`](../../docs/core_catalog/bindings/io.lm2#L4548)

  Запустите асинхронное чтение.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_ReadAsyncIO`](../../docs/core_catalog/bindings/io.lm2#L4548):**

  ```lm2
  io\sdl\ReadAsyncIO(input_asyncio input_ptr input_offset input_size input_queue input_userdata)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_asyncio.c:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_asyncio.c&lang=ru#line-143)

  Источник: [SDL_asyncio.h:243](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_asyncio.h#L243) · [SDL_asyncio.h:279](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_asyncio.h#L279)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_11cc620499327d45).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_ReadAsyncIO](https://wiki.libsdl.org/SDL3/SDL_ReadAsyncIO) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\ReadIO`](../../docs/core_catalog/bindings/io.lm2#L4965)

  Чтение из источника данных.

  **Результат:** количество прочитанных byte или 0 при конце файла или другом сбое; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_ReadIO`](../../docs/core_catalog/bindings/io.lm2#L4965):**

  ```lm2
  io\sdl\ReadIO(input_context input_ptr input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_iostream.c:1438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_iostream.c&lang=ru#line-1438)

  Источник: [SDL_iostream.h:576](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L576) · [SDL_iostream.h:604](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L604)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_dedba7e0bab4929f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_ReadIO](https://wiki.libsdl.org/SDL3/SDL_ReadIO) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\ReadS16BE`](../../docs/core_catalog/bindings/io.lm2#L4802)

  Используйте эту function для чтения 16 bit данных с прямым порядком байтов из SDL_IOStream и возврата в собственном format.

  **Результат:** true в случае успешного чтения или false в случае неудачи; вызовите SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_ReadS16BE`](../../docs/core_catalog/bindings/io.lm2#L4802):**

  ```lm2
  io\sdl\ReadS16BE(input_src input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_iostream.c:1602](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_iostream.c&lang=ru#line-1602)

  Источник: [SDL_iostream.h:906](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L906) · [SDL_iostream.h:927](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L927)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_fd037440135c9859).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_ReadS16BE](https://wiki.libsdl.org/SDL3/SDL_ReadS16BE) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\ReadS16LE`](../../docs/core_catalog/bindings/io.lm2#L4810)

  Используйте эту function для чтения 16 bit данных с прямым порядком байтов из SDL_IOStream и возврата в собственном format.

  **Результат:** true в случае успешного чтения или false в случае неудачи; вызовите SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_ReadS16LE`](../../docs/core_catalog/bindings/io.lm2#L4810):**

  ```lm2
  io\sdl\ReadS16LE(input_src input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_iostream.c:1583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_iostream.c&lang=ru#line-1583)

  Источник: [SDL_iostream.h:860](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L860) · [SDL_iostream.h:881](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L881)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d68c60bf8f91db9c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_ReadS16LE](https://wiki.libsdl.org/SDL3/SDL_ReadS16LE) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\ReadS32BE`](../../docs/core_catalog/bindings/io.lm2#L4824)

  Используйте эту function для чтения 32 bit данных с прямым порядком байтов из SDL_IOStream и возврата в собственном format.

  **Результат:** true в случае успешного чтения или false в случае неудачи; вызовите SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_ReadS32BE`](../../docs/core_catalog/bindings/io.lm2#L4824):**

  ```lm2
  io\sdl\ReadS32BE(input_src input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_iostream.c:1640](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_iostream.c&lang=ru#line-1640)

  Источник: [SDL_iostream.h:998](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L998) · [SDL_iostream.h:1019](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L1019)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5c720c815ef896f8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_ReadS32BE](https://wiki.libsdl.org/SDL3/SDL_ReadS32BE) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\ReadS32LE`](../../docs/core_catalog/bindings/io.lm2#L4832)

  Используйте эту function для чтения 32 bit данных с прямым порядком байтов из SDL_IOStream и возврата в собственном format.

  **Результат:** true в случае успешного чтения или false в случае неудачи; вызовите SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_ReadS32LE`](../../docs/core_catalog/bindings/io.lm2#L4832):**

  ```lm2
  io\sdl\ReadS32LE(input_src input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_iostream.c:1621](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_iostream.c&lang=ru#line-1621)

  Источник: [SDL_iostream.h:952](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L952) · [SDL_iostream.h:973](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L973)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_86b992e9f88aa2de).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_ReadS32LE](https://wiki.libsdl.org/SDL3/SDL_ReadS32LE) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\ReadS64BE`](../../docs/core_catalog/bindings/io.lm2#L4846)

  Используйте эту function для чтения 64 bit данных с прямым порядком байтов из SDL_IOStream и возврата в собственном format.

  **Результат:** true в случае успешного чтения или false в случае неудачи; вызовите SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_ReadS64BE`](../../docs/core_catalog/bindings/io.lm2#L4846):**

  ```lm2
  io\sdl\ReadS64BE(input_src input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_iostream.c:1678](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_iostream.c&lang=ru#line-1678)

  Источник: [SDL_iostream.h:1090](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L1090) · [SDL_iostream.h:1111](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L1111)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c1f3ddc584bb9621).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_ReadS64BE](https://wiki.libsdl.org/SDL3/SDL_ReadS64BE) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\ReadS64LE`](../../docs/core_catalog/bindings/io.lm2#L4854)

  Используйте эту function для чтения 64 bit данных с прямым порядком байтов из SDL_IOStream и возврата в собственном format.

  **Результат:** true в случае успешного чтения или false в случае неудачи; вызовите SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_ReadS64LE`](../../docs/core_catalog/bindings/io.lm2#L4854):**

  ```lm2
  io\sdl\ReadS64LE(input_src input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_iostream.c:1659](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_iostream.c&lang=ru#line-1659)

  Источник: [SDL_iostream.h:1044](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L1044) · [SDL_iostream.h:1065](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L1065)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_649f94bfa68e4eac).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_ReadS64LE](https://wiki.libsdl.org/SDL3/SDL_ReadS64LE) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\ReadS8`](../../docs/core_catalog/bindings/io.lm2#L4868)

  Используйте эту function для чтения подписанного byte из SDL_IOStream.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_ReadS8`](../../docs/core_catalog/bindings/io.lm2#L4868):**

  ```lm2
  io\sdl\ReadS8(input_src input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_iostream.c:1555](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_iostream.c&lang=ru#line-1555)

  Источник: [SDL_iostream.h:818](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L818) · [SDL_iostream.h:835](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L835)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_88633d986700ea3c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_ReadS8](https://wiki.libsdl.org/SDL3/SDL_ReadS8) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\ReadU16BE`](../../docs/core_catalog/bindings/io.lm2#L4882)

  Используйте эту function для чтения 16 bit данных с прямым порядком байтов из SDL_IOStream и возврата в собственном format.

  **Результат:** true в случае успешного чтения или false в случае неудачи; вызовите SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_ReadU16BE`](../../docs/core_catalog/bindings/io.lm2#L4882):**

  ```lm2
  io\sdl\ReadU16BE(input_src input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_iostream.c:1588](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_iostream.c&lang=ru#line-1588)

  Источник: [SDL_iostream.h:883](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L883) · [SDL_iostream.h:904](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L904)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_94624282ec7bc239).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_ReadU16BE](https://wiki.libsdl.org/SDL3/SDL_ReadU16BE) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\ReadU16LE`](../../docs/core_catalog/bindings/io.lm2#L4890)

  Используйте эту function для чтения 16 bit данных с прямым порядком байтов из SDL_IOStream и возврата в собственном format.

  **Результат:** true в случае успешного чтения или false в случае неудачи; вызовите SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_ReadU16LE`](../../docs/core_catalog/bindings/io.lm2#L4890):**

  ```lm2
  io\sdl\ReadU16LE(input_src input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_iostream.c:1569](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_iostream.c&lang=ru#line-1569)

  Источник: [SDL_iostream.h:837](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L837) · [SDL_iostream.h:858](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L858)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4bbed713f68a7d61).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_ReadU16LE](https://wiki.libsdl.org/SDL3/SDL_ReadU16LE) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\ReadU32BE`](../../docs/core_catalog/bindings/io.lm2#L4904)

  Используйте эту function для чтения 32 bit данных с прямым порядком байтов из SDL_IOStream и возврата в собственном format.

  **Результат:** true в случае успешного чтения или false в случае неудачи; вызовите SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_ReadU32BE`](../../docs/core_catalog/bindings/io.lm2#L4904):**

  ```lm2
  io\sdl\ReadU32BE(input_src input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_iostream.c:1626](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_iostream.c&lang=ru#line-1626)

  Источник: [SDL_iostream.h:975](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L975) · [SDL_iostream.h:996](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L996)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8c0d467cfcd67a76).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_ReadU32BE](https://wiki.libsdl.org/SDL3/SDL_ReadU32BE) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\ReadU32LE`](../../docs/core_catalog/bindings/io.lm2#L4912)

  Используйте эту function для чтения 32 bit данных с прямым порядком байтов из SDL_IOStream и возврата в собственном format.

  **Результат:** true в случае успешного чтения или false в случае неудачи; вызовите SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_ReadU32LE`](../../docs/core_catalog/bindings/io.lm2#L4912):**

  ```lm2
  io\sdl\ReadU32LE(input_src input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_iostream.c:1607](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_iostream.c&lang=ru#line-1607)

  Источник: [SDL_iostream.h:929](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L929) · [SDL_iostream.h:950](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L950)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_37193cbd9f7fc12c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_ReadU32LE](https://wiki.libsdl.org/SDL3/SDL_ReadU32LE) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\ReadU64BE`](../../docs/core_catalog/bindings/io.lm2#L4926)

  Используйте эту function для чтения 64 bit данных с прямым порядком байтов из SDL_IOStream и возврата в собственном format.

  **Результат:** true в случае успешного чтения или false в случае неудачи; вызовите SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_ReadU64BE`](../../docs/core_catalog/bindings/io.lm2#L4926):**

  ```lm2
  io\sdl\ReadU64BE(input_src input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_iostream.c:1664](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_iostream.c&lang=ru#line-1664)

  Источник: [SDL_iostream.h:1067](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L1067) · [SDL_iostream.h:1088](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L1088)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_43b21d739d06e989).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_ReadU64BE](https://wiki.libsdl.org/SDL3/SDL_ReadU64BE) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\ReadU64LE`](../../docs/core_catalog/bindings/io.lm2#L4934)

  Используйте эту function для чтения 64 bit данных с прямым порядком байтов из SDL_IOStream и возврата в собственном format.

  **Результат:** true в случае успешного чтения или false в случае неудачи; вызовите SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_ReadU64LE`](../../docs/core_catalog/bindings/io.lm2#L4934):**

  ```lm2
  io\sdl\ReadU64LE(input_src input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_iostream.c:1645](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_iostream.c&lang=ru#line-1645)

  Источник: [SDL_iostream.h:1021](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L1021) · [SDL_iostream.h:1042](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L1042)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2caa22f9a1394211).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_ReadU64LE](https://wiki.libsdl.org/SDL3/SDL_ReadU64LE) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\ReadU8`](../../docs/core_catalog/bindings/io.lm2#L4948)

  Используйте эту function для чтения byte из SDL_IOStream.

  **Результат:** true в случае успеха или false в случае неудачи или EOF; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_ReadU8`](../../docs/core_catalog/bindings/io.lm2#L4948):**

  ```lm2
  io\sdl\ReadU8(input_src input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_iostream.c:1541](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_iostream.c&lang=ru#line-1541)

  Источник: [SDL_iostream.c:1539](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/io/SDL_iostream.c#L1539) · [SDL_iostream.h:799](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L799)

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

- [`io\FlushIO`](../../docs/core_catalog/bindings/io.lm2#L5121)

  Очистите все буферизованные данные в stream.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_FlushIO`](../../docs/core_catalog/bindings/io.lm2#L5121):**

  ```lm2
  io\sdl\FlushIO(input_context)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_iostream.c:1519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_iostream.c&lang=ru#line-1519)

  Источник: [SDL_iostream.h:683](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L683) · [SDL_iostream.h:701](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L701)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4ab739bef53a8ca6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_FlushIO](https://wiki.libsdl.org/SDL3/SDL_FlushIO) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\WriteAsyncIO`](../../docs/core_catalog/bindings/io.lm2#L4560)

  Запустите асинхронную запись.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_WriteAsyncIO`](../../docs/core_catalog/bindings/io.lm2#L4560):**

  ```lm2
  io\sdl\WriteAsyncIO(input_asyncio input_ptr input_offset input_size input_queue input_userdata)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_asyncio.c:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_asyncio.c&lang=ru#line-148)

  Источник: [SDL_asyncio.h:281](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_asyncio.h#L281) · [SDL_asyncio.h:316](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_asyncio.h#L316)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_52b4af241f4bee64).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_WriteAsyncIO](https://wiki.libsdl.org/SDL3/SDL_WriteAsyncIO) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\WriteIO`](../../docs/core_catalog/bindings/io.lm2#L4754)

  Запись в stream данных SDL_IOStream.

  **Результат:** количество записанных byte, которое в случае сбоя будет меньше `size`; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_WriteIO`](../../docs/core_catalog/bindings/io.lm2#L4754):**

  ```lm2
  io\sdl\WriteIO(input_context input_ptr input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_iostream.c:1461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_iostream.c&lang=ru#line-1461)

  Источник: [SDL_iostream.h:606](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L606) · [SDL_iostream.h:640](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L640)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a7a2c024a8dd7a77).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_WriteIO](https://wiki.libsdl.org/SDL3/SDL_WriteIO) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\WriteS16BE`](../../docs/core_catalog/bindings/io.lm2#L4574)

  Используйте эту function для записи bit 16 в собственном format в SDL_IOStream как данные с прямым порядком байтов.

  **Результат:** true в случае успешной записи или false в случае неудачи; вызовите SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_WriteS16BE`](../../docs/core_catalog/bindings/io.lm2#L4574):**

  ```lm2
  io\sdl\WriteS16BE(input_dst input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_iostream.c:1710](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_iostream.c&lang=ru#line-1710)

  Источник: [SDL_iostream.h:1205](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L1205) · [SDL_iostream.h:1221](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L1221)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8518e7b86c48efd8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_WriteS16BE](https://wiki.libsdl.org/SDL3/SDL_WriteS16BE) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\WriteS16LE`](../../docs/core_catalog/bindings/io.lm2#L4582)

  Используйте эту function для записи bit 16 в собственном format в SDL_IOStream как данные с прямым порядком байтов.

  **Результат:** true в случае успешной записи или false в случае неудачи; вызовите SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_WriteS16LE`](../../docs/core_catalog/bindings/io.lm2#L4582):**

  ```lm2
  io\sdl\WriteS16LE(input_dst input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_iostream.c:1699](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_iostream.c&lang=ru#line-1699)

  Источник: [SDL_iostream.h:1168](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L1168) · [SDL_iostream.h:1185](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L1185)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_87fa3289010eeea2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_WriteS16LE](https://wiki.libsdl.org/SDL3/SDL_WriteS16LE) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\WriteS32BE`](../../docs/core_catalog/bindings/io.lm2#L4596)

  Используйте эту function для записи bit 32 в собственном format в SDL_IOStream как данные с прямым порядком байтов.

  **Результат:** true в случае успешной записи или false в случае неудачи; вызовите SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_WriteS32BE`](../../docs/core_catalog/bindings/io.lm2#L4596):**

  ```lm2
  io\sdl\WriteS32BE(input_dst input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_iostream.c:1732](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_iostream.c&lang=ru#line-1732)

  Источник: [SDL_iostream.h:1279](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L1279) · [SDL_iostream.h:1295](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L1295)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_46c12011a1ad195d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_WriteS32BE](https://wiki.libsdl.org/SDL3/SDL_WriteS32BE) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\WriteS32LE`](../../docs/core_catalog/bindings/io.lm2#L4604)

  Используйте эту function для записи bit 32 в собственном format в SDL_IOStream как данные с прямым порядком байтов.

  **Результат:** true в случае успешной записи или false в случае неудачи; вызовите SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_WriteS32LE`](../../docs/core_catalog/bindings/io.lm2#L4604):**

  ```lm2
  io\sdl\WriteS32LE(input_dst input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_iostream.c:1721](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_iostream.c&lang=ru#line-1721)

  Источник: [SDL_iostream.h:1242](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L1242) · [SDL_iostream.h:1259](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L1259)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0b53546b00ac1af6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_WriteS32LE](https://wiki.libsdl.org/SDL3/SDL_WriteS32LE) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\WriteS64BE`](../../docs/core_catalog/bindings/io.lm2#L4618)

  Используйте эту function для записи bit 64 в собственном format в SDL_IOStream как данные с прямым порядком байтов.

  **Результат:** true в случае успешной записи или false в случае неудачи; вызовите SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_WriteS64BE`](../../docs/core_catalog/bindings/io.lm2#L4618):**

  ```lm2
  io\sdl\WriteS64BE(input_dst input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_iostream.c:1754](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_iostream.c&lang=ru#line-1754)

  Источник: [SDL_iostream.h:1353](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L1353) · [SDL_iostream.h:1369](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L1369)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7afe0cb5cb3b31f8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_WriteS64BE](https://wiki.libsdl.org/SDL3/SDL_WriteS64BE) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\WriteS64LE`](../../docs/core_catalog/bindings/io.lm2#L4626)

  Используйте эту function для записи bit 64 в собственном format в SDL_IOStream как данные с прямым порядком байтов.

  **Результат:** true в случае успешной записи или false в случае неудачи; вызовите SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_WriteS64LE`](../../docs/core_catalog/bindings/io.lm2#L4626):**

  ```lm2
  io\sdl\WriteS64LE(input_dst input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_iostream.c:1743](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_iostream.c&lang=ru#line-1743)

  Источник: [SDL_iostream.h:1316](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L1316) · [SDL_iostream.h:1333](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L1333)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_80c80556ccff45f8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_WriteS64LE](https://wiki.libsdl.org/SDL3/SDL_WriteS64LE) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\WriteS8`](../../docs/core_catalog/bindings/io.lm2#L4657)

  Используйте эту function для записи подписанного byte в SDL_IOStream.

  **Результат:** true в случае успешной записи или false в случае неудачи; вызовите SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_WriteS8`](../../docs/core_catalog/bindings/io.lm2#L4657):**

  ```lm2
  io\sdl\WriteS8(input_dst input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_iostream.c:1688](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_iostream.c&lang=ru#line-1688)

  Источник: [SDL_iostream.h:1135](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L1135) · [SDL_iostream.h:1147](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L1147)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c919777218a34b19).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_WriteS8](https://wiki.libsdl.org/SDL3/SDL_WriteS8) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\WriteU16BE`](../../docs/core_catalog/bindings/io.lm2#L4671)

  Используйте эту function для записи bit 16 в собственном format в SDL_IOStream как данные с прямым порядком байтов.

  **Результат:** true в случае успешной записи или false в случае неудачи; вызовите SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_WriteU16BE`](../../docs/core_catalog/bindings/io.lm2#L4671):**

  ```lm2
  io\sdl\WriteU16BE(input_dst input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_iostream.c:1704](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_iostream.c&lang=ru#line-1704)

  Источник: [SDL_iostream.h:1187](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L1187) · [SDL_iostream.h:1203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L1203)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_454dd80b3b660f6c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_WriteU16BE](https://wiki.libsdl.org/SDL3/SDL_WriteU16BE) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\WriteU16LE`](../../docs/core_catalog/bindings/io.lm2#L4679)

  Используйте эту function для записи bit 16 в собственном format в SDL_IOStream как данные с прямым порядком байтов.

  **Результат:** true в случае успешной записи или false в случае неудачи; вызовите SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_WriteU16LE`](../../docs/core_catalog/bindings/io.lm2#L4679):**

  ```lm2
  io\sdl\WriteU16LE(input_dst input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_iostream.c:1693](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_iostream.c&lang=ru#line-1693)

  Источник: [SDL_iostream.h:1149](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L1149) · [SDL_iostream.h:1166](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L1166)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3099b9412f0c01f5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_WriteU16LE](https://wiki.libsdl.org/SDL3/SDL_WriteU16LE) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\WriteU32BE`](../../docs/core_catalog/bindings/io.lm2#L4693)

  Используйте эту function для записи bit 32 в собственном format в SDL_IOStream как данные с прямым порядком байтов.

  **Результат:** true в случае успешной записи или false в случае неудачи; вызовите SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_WriteU32BE`](../../docs/core_catalog/bindings/io.lm2#L4693):**

  ```lm2
  io\sdl\WriteU32BE(input_dst input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_iostream.c:1726](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_iostream.c&lang=ru#line-1726)

  Источник: [SDL_iostream.h:1261](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L1261) · [SDL_iostream.h:1277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L1277)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f65ea4d2c6d3d241).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_WriteU32BE](https://wiki.libsdl.org/SDL3/SDL_WriteU32BE) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\WriteU32LE`](../../docs/core_catalog/bindings/io.lm2#L4701)

  Используйте эту function для записи bit 32 в собственном format в SDL_IOStream как данные с прямым порядком байтов.

  **Результат:** true в случае успешной записи или false в случае неудачи; вызовите SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_WriteU32LE`](../../docs/core_catalog/bindings/io.lm2#L4701):**

  ```lm2
  io\sdl\WriteU32LE(input_dst input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_iostream.c:1715](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_iostream.c&lang=ru#line-1715)

  Источник: [SDL_iostream.h:1223](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L1223) · [SDL_iostream.h:1240](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L1240)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_57eb469431f940ad).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_WriteU32LE](https://wiki.libsdl.org/SDL3/SDL_WriteU32LE) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\WriteU64BE`](../../docs/core_catalog/bindings/io.lm2#L4715)

  Используйте эту function для записи bit 64 в собственном format в SDL_IOStream как данные с прямым порядком байтов.

  **Результат:** true в случае успешной записи или false в случае неудачи; вызовите SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_WriteU64BE`](../../docs/core_catalog/bindings/io.lm2#L4715):**

  ```lm2
  io\sdl\WriteU64BE(input_dst input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_iostream.c:1748](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_iostream.c&lang=ru#line-1748)

  Источник: [SDL_iostream.h:1335](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L1335) · [SDL_iostream.h:1351](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L1351)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e6010b3f05944bf7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_WriteU64BE](https://wiki.libsdl.org/SDL3/SDL_WriteU64BE) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\WriteU64LE`](../../docs/core_catalog/bindings/io.lm2#L4723)

  Используйте эту function для записи bit 64 в собственном format в SDL_IOStream как данные с прямым порядком байтов.

  **Результат:** true в случае успешной записи или false в случае неудачи; вызовите SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_WriteU64LE`](../../docs/core_catalog/bindings/io.lm2#L4723):**

  ```lm2
  io\sdl\WriteU64LE(input_dst input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_iostream.c:1737](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_iostream.c&lang=ru#line-1737)

  Источник: [SDL_iostream.h:1297](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L1297) · [SDL_iostream.h:1314](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L1314)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_90d504700062861e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_WriteU64LE](https://wiki.libsdl.org/SDL3/SDL_WriteU64LE) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\WriteU8`](../../docs/core_catalog/bindings/io.lm2#L4737)

  Используйте эту function для записи byte в SDL_IOStream.

  **Результат:** true в случае успешной записи или false в случае неудачи; вызовите SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_WriteU8`](../../docs/core_catalog/bindings/io.lm2#L4737):**

  ```lm2
  io\sdl\WriteU8(input_dst input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_iostream.c:1683](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_iostream.c&lang=ru#line-1683)

  Источник: [SDL_iostream.h:1121](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L1121) · [SDL_iostream.h:1133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L1133)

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

- [`io\CloseAsyncIO`](../../docs/core_catalog/bindings/io.lm2#L4526)

  Закройте и освободите все выделенные ресурсы для object асинхронного ввода-вывода.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_CloseAsyncIO`](../../docs/core_catalog/bindings/io.lm2#L4526):**

  ```lm2
  io\sdl\CloseAsyncIO(input_asyncio input_flush input_queue input_userdata)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_asyncio.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_asyncio.c&lang=ru#line-153)

  Источник: [SDL_asyncio.h:318](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_asyncio.h#L318) · [SDL_asyncio.h:365](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_asyncio.h#L365)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ad3e9ba91043c221).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_CloseAsyncIO](https://wiki.libsdl.org/SDL3/SDL_CloseAsyncIO) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\CloseIO`](../../docs/core_catalog/bindings/io.lm2#L5114)

  Закройте и освободите выделенную structure SDL_IOStream.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_CloseIO`](../../docs/core_catalog/bindings/io.lm2#L5114):**

  ```lm2
  io\sdl\CloseIO(input_context)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_iostream.c:1235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_iostream.c&lang=ru#line-1235)

  Источник: [SDL_iostream.h:448](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L448) · [SDL_iostream.h:478](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L478)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2891f35ac4ebef56).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_CloseIO](https://wiki.libsdl.org/SDL3/SDL_CloseIO) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\GetAsyncIOSize`](../../docs/core_catalog/bindings/io.lm2#L5045)

  Используйте эту function, чтобы получить размер stream данных в SDL_AsyncIO.

  **Результат:** размер stream данных в SDL_IOStream в случае успеха или отрицательный error code в случае неудачи; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_GetAsyncIOSize`](../../docs/core_catalog/bindings/io.lm2#L5045):**

  ```lm2
  io\sdl\GetAsyncIOSize(input_asyncio)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_asyncio.c:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_asyncio.c&lang=ru#line-86)

  Источник: [SDL_asyncio.h:226](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_asyncio.h#L226) · [SDL_asyncio.h:241](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_asyncio.h#L241)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_36eb2ae2a864f6af).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetAsyncIOSize](https://wiki.libsdl.org/SDL3/SDL_GetAsyncIOSize) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\GetIOSize`](../../docs/core_catalog/bindings/io.lm2#L5096)

  Используйте эту function, чтобы получить размер stream данных в SDL_IOStream.

  **Результат:** размер stream данных в SDL_IOStream в случае успеха или отрицательный error code в случае неудачи; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_GetIOSize`](../../docs/core_catalog/bindings/io.lm2#L5096):**

  ```lm2
  io\sdl\GetIOSize(input_context)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_iostream.c:1397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_iostream.c&lang=ru#line-1397)

  Источник: [SDL_iostream.h:513](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L513) · [SDL_iostream.h:525](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L525)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f9582f3383d9db7d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetIOSize](https://wiki.libsdl.org/SDL3/SDL_GetIOSize) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\OpenIO`](../../docs/core_catalog/bindings/io.lm2#L5011)

  Создайте собственный SDL_IOStream.

  **Результат:** pointer на выделенную memory в случае успеха или NULL в случае неудачи; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_OpenIO`](../../docs/core_catalog/bindings/io.lm2#L5011):**

  ```lm2
  io\sdl\OpenIO(input_iface input_userdata)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_iostream.c:1215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_iostream.c&lang=ru#line-1215)

  Источник: [SDL_iostream.h:419](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L419) · [SDL_iostream.h:446](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L446)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8d90f2b80ca07355).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_OpenIO](https://wiki.libsdl.org/SDL3/SDL_OpenIO) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\SeekIO`](../../docs/core_catalog/bindings/io.lm2#L4643)

  Поиск в stream данных SDL_IOStream.

  **Результат:** окончательное offset в stream данных после поиска или -1 в случае неудачи; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_SeekIO`](../../docs/core_catalog/bindings/io.lm2#L4643):**

  ```lm2
  io\sdl\SeekIO(input_context input_offset input_whence)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_iostream.c:1419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_iostream.c&lang=ru#line-1419)

  Источник: [SDL_iostream.h:527](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L527) · [SDL_iostream.h:554](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L554)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_fee001105d4a0842).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_SeekIO](https://wiki.libsdl.org/SDL3/SDL_SeekIO) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\TellIO`](../../docs/core_catalog/bindings/io.lm2#L5103)

  Определите текущее offset чтения/записи в stream данных SDL_IOStream.

  **Результат:** текущее offset в stream или -1, если информацию определить невозможно.

  **Форма вызова [`SDL_TellIO`](../../docs/core_catalog/bindings/io.lm2#L5103):**

  ```lm2
  io\sdl\TellIO(input_context)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_iostream.c:1433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_iostream.c&lang=ru#line-1433)

  Источник: [SDL_iostream.h:556](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L556) · [SDL_iostream.h:574](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L574)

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

- [`io\AsyncIOFromFile`](../../docs/core_catalog/bindings/io.lm2#L4404)

  Используйте эту function для создания нового object SDL_AsyncIO для чтения и/или записи в указанный файл.

  **Результат:** pointer на созданную structure SDL_AsyncIO или NULL в случае сбоя; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_AsyncIOFromFile`](../../docs/core_catalog/bindings/io.lm2#L4404):**

  ```lm2
  io\sdl\AsyncIOFromFile(input_file input_mode)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_asyncio.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_asyncio.c&lang=ru#line-46)

  Источник: [SDL_asyncio.h:185](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_asyncio.h#L185) · [SDL_asyncio.h:224](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_asyncio.h#L224)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_57c4c4a7748c39e1).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_AsyncIOFromFile](https://wiki.libsdl.org/SDL3/SDL_AsyncIOFromFile) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\IOFromConstMem`](../../docs/core_catalog/bindings/io.lm2#L4478)

  Используйте эту function, чтобы подготовить buffer постоянной memory для использования с SDL_IOStream.

  **Результат:** pointer на новую structure SDL_IOStream или NULL в случае сбоя; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_IOFromConstMem`](../../docs/core_catalog/bindings/io.lm2#L4478):**

  ```lm2
  io\sdl\IOFromConstMem(input_mem input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_iostream.c:1065](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_iostream.c&lang=ru#line-1065)

  Источник: [SDL_iostream.h:336](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L336) · [SDL_iostream.h:381](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L381)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_17c9c5cb28f93785).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_IOFromConstMem](https://wiki.libsdl.org/SDL3/SDL_IOFromConstMem) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\IOFromDynamicMem`](../../docs/core_catalog/bindings/io.lm2#L5032)

  Используйте эту function для создания SDL_IOStream, поддерживаемого динамически выделяемой memory.

  **Результат:** pointer на новую structure SDL_IOStream или NULL в случае сбоя; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_IOFromDynamicMem`](../../docs/core_catalog/bindings/io.lm2#L5032):**

  ```lm2
  io\sdl\IOFromDynamicMem()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [SDL_iostream.c:1182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_iostream.c&lang=ru#line-1182)

  Источник: [SDL_iostream.h:383](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L383) · [SDL_iostream.h:411](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L411)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9318dfcf68c9ca56).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_IOFromDynamicMem](https://wiki.libsdl.org/SDL3/SDL_IOFromDynamicMem) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\IOFromFile`](../../docs/core_catalog/bindings/io.lm2#L4418)

  Используйте эту function для создания новой structure SDL_IOStream для чтения и/или записи в указанный файл.

  **Результат:** pointer на созданную structure SDL_IOStream или NULL в случае сбоя; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_IOFromFile`](../../docs/core_catalog/bindings/io.lm2#L4418):**

  ```lm2
  io\sdl\IOFromFile(input_file input_mode)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_iostream.c:873](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_iostream.c&lang=ru#line-873)

  Источник: [SDL_iostream.h:192](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L192) · [SDL_iostream.h:278](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L278)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_32e1add7349b3f3d).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_IOFromFile](https://wiki.libsdl.org/SDL3/SDL_IOFromFile) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\IOFromMem`](../../docs/core_catalog/bindings/io.lm2#L4995)

  Используйте эту function, чтобы подготовить buffer memory read-write для использования с SDL_IOStream.

  **Результат:** pointer на новую structure SDL_IOStream или NULL в случае сбоя; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_IOFromMem`](../../docs/core_catalog/bindings/io.lm2#L4995):**

  ```lm2
  io\sdl\IOFromMem(input_mem input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_iostream.c:1027](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_iostream.c&lang=ru#line-1027)

  Источник: [SDL_iostream.h:285](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L285) · [SDL_iostream.h:330](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L330)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_42dcd98a93f814d5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_IOFromMem](https://wiki.libsdl.org/SDL3/SDL_IOFromMem) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\IOprintf`](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5abb5d2c85545e9f)

  Печать в stream данных SDL_IOStream.

  **Результат:** количество записанных byte или 0 в случае сбоя; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова `SDL_IOprintf`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация C:** [SDL_iostream.c:1484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_iostream.c&lang=ru#line-1484)

  Источник: [SDL_iostream.h:642](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L642) · [SDL_iostream.h:661](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L661)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5abb5d2c85545e9f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_IOprintf](https://wiki.libsdl.org/SDL3/SDL_IOprintf) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\IOvprintf`](../../docs/core_catalog/bindings/io.lm2#L4788)

  Печать в stream данных SDL_IOStream.

  **Результат:** количество записанных byte или 0 в случае сбоя; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_IOvprintf`](../../docs/core_catalog/bindings/io.lm2#L4788):**

  ```lm2
  io\sdl\IOvprintf(input_context input_fmt input_ap)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_iostream.c:1503](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_iostream.c&lang=ru#line-1503)

  Источник: [SDL_iostream.h:663](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L663) · [SDL_iostream.h:681](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L681)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4e52326aac0c4136).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_IOvprintf](https://wiki.libsdl.org/SDL3/SDL_IOvprintf) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\LoadFile`](../../docs/core_catalog/bindings/io.lm2#L4464)

  Загрузите все данные из пути к файлу.

  **Результат:** данные или NULL в случае сбоя; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_LoadFile`](../../docs/core_catalog/bindings/io.lm2#L4464):**

  ```lm2
  io\sdl\LoadFile(input_file input_datasize)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_iostream.c:1320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_iostream.c&lang=ru#line-1320)

  Источник: [SDL_iostream.h:729](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L729) · [SDL_iostream.h:750](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L750)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d06c86e278006736).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_LoadFile](https://wiki.libsdl.org/SDL3/SDL_LoadFile) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\LoadFileAsync`](../../docs/core_catalog/bindings/io.lm2#L4450)

  Загрузите все данные из пути к файлу асинхронно.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_LoadFileAsync`](../../docs/core_catalog/bindings/io.lm2#L4450):**

  ```lm2
  io\sdl\LoadFileAsync(input_file input_queue input_userdata)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_asyncio.c:310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_asyncio.c&lang=ru#line-310)

  Источник: [SDL_asyncio.h:510](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_asyncio.h#L510) · [SDL_asyncio.h:542](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_asyncio.h#L542)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_427e13d6d7ec9b70).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_LoadFileAsync](https://wiki.libsdl.org/SDL3/SDL_LoadFileAsync) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\LoadFile_IO`](../../docs/core_catalog/bindings/io.lm2#L4981)

  Загрузите все данные из stream данных SDL.

  **Результат:** данные или NULL в случае сбоя; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_LoadFile_IO`](../../docs/core_catalog/bindings/io.lm2#L4981):**

  ```lm2
  io\sdl\LoadFile_IO(input_src input_datasize input_closeio)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_iostream.c:1249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_iostream.c&lang=ru#line-1249)

  Источник: [SDL_iostream.c:1248](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/io/SDL_iostream.c#L1248) · [SDL_iostream.h:703](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L703)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9f5f4773057cae72).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_LoadFile_IO](https://wiki.libsdl.org/SDL3/SDL_LoadFile_IO) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\SaveFile`](../../docs/core_catalog/bindings/io.lm2#L4434)

  Сохраните все данные в путь к файлу.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_SaveFile`](../../docs/core_catalog/bindings/io.lm2#L4434):**

  ```lm2
  io\sdl\SaveFile(input_file input_data input_datasize)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_iostream.c:1375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_iostream.c&lang=ru#line-1375)

  Источник: [SDL_iostream.h:773](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L773) · [SDL_iostream.h:790](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L790)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e68a64e18b96cb39).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_SaveFile](https://wiki.libsdl.org/SDL3/SDL_SaveFile) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\SaveFile_IO`](../../docs/core_catalog/bindings/io.lm2#L4772)

  Сохраните все данные в stream данных SDL.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_SaveFile_IO`](../../docs/core_catalog/bindings/io.lm2#L4772):**

  ```lm2
  io\sdl\SaveFile_IO(input_src input_data input_datasize input_closeio)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_iostream.c:1332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_iostream.c&lang=ru#line-1332)

  Источник: [SDL_iostream.h:752](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L752) · [SDL_iostream.h:771](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L771)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f3bde34c37628f5b).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_SaveFile_IO](https://wiki.libsdl.org/SDL3/SDL_SaveFile_IO) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\SignalAsyncIOQueue`](../../docs/core_catalog/bindings/io.lm2#L5061)

  Разбудите все thread, которые блокируются в SDL_WaitAsyncIOResult().

  **Форма вызова [`SDL_SignalAsyncIOQueue`](../../docs/core_catalog/bindings/io.lm2#L5061):**

  ```lm2
  io\sdl\SignalAsyncIOQueue(input_queue)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_asyncio.c:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_asyncio.c&lang=ru#line-277)

  Источник: [SDL_asyncio.h:486](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_asyncio.h#L486) · [SDL_asyncio.h:508](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_asyncio.h#L508)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_340ba8b975637818).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_SignalAsyncIOQueue](https://wiki.libsdl.org/SDL3/SDL_SignalAsyncIOQueue) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\WaitAsyncIOResult`](../../docs/core_catalog/bindings/io.lm2#L4508)

  Блокировать до тех пор, пока в queue задач асинхронного ввода-вывода не появится завершенная задача.

  **Результат:** true, если задача завершена, в противном случае — false.

  **Форма вызова [`SDL_WaitAsyncIOResult`](../../docs/core_catalog/bindings/io.lm2#L4508):**

  ```lm2
  io\sdl\WaitAsyncIOResult(input_queue input_outcome input_timeoutMS)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_asyncio.c:269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_asyncio.c&lang=ru#line-269)

  Источник: [SDL_asyncio.h:442](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_asyncio.h#L442) · [SDL_asyncio.h:484](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_asyncio.h#L484)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_cdfb6343e805a832).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_WaitAsyncIOResult](https://wiki.libsdl.org/SDL3/SDL_WaitAsyncIOResult) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

### Подготовка и сброс состояния

Создание и инициализация подготавливают рабочее состояние; reset возвращает его к исходной точке выбранного протокола.

Без аргументов. Создаёт очередь AsyncIO для отправки операций и получения их результатов.

- [`io\CreateAsyncIOQueue`](../../docs/core_catalog/bindings/io.lm2#L5022)

  Создайте queue задач для отслеживания нескольких операций ввода-вывода.

  **Результат:** новый object queue задач или NULL, если произошла ошибка; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_CreateAsyncIOQueue`](../../docs/core_catalog/bindings/io.lm2#L5022):**

  ```lm2
  io\sdl\CreateAsyncIOQueue()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [SDL_asyncio.c:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_asyncio.c&lang=ru#line-196)

  Источник: [SDL_asyncio.h:367](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_asyncio.h#L367) · [SDL_asyncio.h:384](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_asyncio.h#L384)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_dbc4643890281145).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_CreateAsyncIOQueue](https://wiki.libsdl.org/SDL3/SDL_CreateAsyncIOQueue) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

### Завершение и освобождение

Завершающие операции закрывают обмен или освобождают принадлежащие объекту ресурсы.

Queue — очередь, созданная SDL_CreateAsyncIOQueue; DestroyAsyncIOQueue освобождает её.

- [`io\DestroyAsyncIOQueue`](../../docs/core_catalog/bindings/io.lm2#L5055)

  Уничтожьте ранее созданную queue задач асинхронного ввода-вывода.

  **Форма вызова [`SDL_DestroyAsyncIOQueue`](../../docs/core_catalog/bindings/io.lm2#L5055):**

  ```lm2
  io\sdl\DestroyAsyncIOQueue(input_queue)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_asyncio.c:284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_asyncio.c&lang=ru#line-284)

  Источник: [SDL_asyncio.h:386](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_asyncio.h#L386) · [SDL_asyncio.h:414](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_asyncio.h#L414)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_48f81222c30eb0b6).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_DestroyAsyncIOQueue](https://wiki.libsdl.org/SDL3/SDL_DestroyAsyncIOQueue) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

### Чтение состояния и параметров

Запросы возвращают свойства существующего объекта, размеры и результаты предыдущей работы.

| Аргументы | Назначение и применение |
| --- | --- |
| `context` | IOStream, у которого запрашиваются свойства или состояние последней операции. |
| `queue`, `outcome` | GetAsyncIOResult без ожидания извлекает готовый результат из queue и записывает его в outcome; результат bool сообщает, получен ли он. |

- [`io\GetAsyncIOResult`](../../docs/core_catalog/bindings/io.lm2#L4492)

  Запросите queue задач асинхронного ввода-вывода на наличие завершенных задач.

  **Результат:** true, если задача завершена, в противном случае — false.

  **Форма вызова [`SDL_GetAsyncIOResult`](../../docs/core_catalog/bindings/io.lm2#L4492):**

  ```lm2
  io\sdl\GetAsyncIOResult(input_queue input_outcome)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_asyncio.c:261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_asyncio.c&lang=ru#line-261)

  Источник: [SDL_asyncio.h:416](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_asyncio.h#L416) · [SDL_asyncio.h:440](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_asyncio.h#L440)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_518a57dd33e01ea1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetAsyncIOResult](https://wiki.libsdl.org/SDL3/SDL_GetAsyncIOResult) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\GetIOProperties`](../../docs/core_catalog/bindings/io.lm2#L5084)

  Получите свойства, связанные с SDL_IOStream.

  **Результат:** допустимое свойство ID в случае успеха или 0 в случае неудачи; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_GetIOProperties`](../../docs/core_catalog/bindings/io.lm2#L5084):**

  ```lm2
  io\sdl\GetIOProperties(input_context)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_iostream.c:1384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_iostream.c&lang=ru#line-1384)

  Источник: [SDL_iostream.h:480](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L480) · [SDL_iostream.h:491](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L491)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1bc748c494dd7282).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetIOProperties](https://wiki.libsdl.org/SDL3/SDL_GetIOProperties) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\GetIOStatus`](../../docs/core_catalog/bindings/io.lm2#L5073)

  Запросите статус stream SDL_IOStream.

  **Результат:** перечисление SDL_IOStatus с текущим состоянием.

  **Форма вызова [`SDL_GetIOStatus`](../../docs/core_catalog/bindings/io.lm2#L5073):**

  ```lm2
  io\sdl\GetIOStatus(input_context)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_iostream.c:1206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_iostream.c&lang=ru#line-1206)

  Источник: [SDL_iostream.h:493](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L493) · [SDL_iostream.h:511](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L511)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_da3536255ef7cc1f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetIOStatus](https://wiki.libsdl.org/SDL3/SDL_GetIOStatus) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

<a id="base-output"></a>
## Вывод и диагностика

| Метод | Действие |
| --- | --- |
| `print` | Вывести переданные значения по контракту вывода. |
| `log`, `error` | Записать наблюдение или диагностику по выбранному контракту. |

[Все группы операторов](../operators.ru.md)
