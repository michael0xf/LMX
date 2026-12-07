# Ввод и вывод

Ввод и вывод — библиотека SDL 3.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `io`.

Ввод-вывод связывает программу с потоком данных или устройством. Сначала открывают источник или назначение, затем читают и записывают блоки, учитывая фактически переданное число байтов; после работы ресурс закрывают.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/io.lm2#L3681) | Платформенные службы, ввод, звук, графика и переносимые операции стандартной библиотеки. |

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

- [`io\ReadAsyncIO`](../../docs/core_catalog/bindings/io.lm2#L3868)

  Запустите асинхронное чтение.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_ReadAsyncIO`](../../docs/core_catalog/bindings/io.lm2#L3868):**

  ```lm2
  io\sdl\ReadAsyncIO(input_asyncio input_ptr input_offset input_size input_queue input_userdata)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_asyncio.h:243](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_asyncio.h#L243) · [SDL_asyncio.h:279](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_asyncio.h#L279)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_11cc620499327d45).

- [`io\ReadIO`](../../docs/core_catalog/bindings/io.lm2#L4125)

  Чтение из источника данных.

  **Результат:** количество прочитанных byte или 0 при конце файла или другом сбое; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_ReadIO`](../../docs/core_catalog/bindings/io.lm2#L4125):**

  ```lm2
  io\sdl\ReadIO(input_context input_ptr input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_iostream.h:576](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L576) · [SDL_iostream.h:604](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L604)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_dedba7e0bab4929f).

- [`io\ReadS16BE`](../../docs/core_catalog/bindings/io.lm2#L4139)

  Используйте эту function для чтения 16 bit данных с прямым порядком байтов из SDL_IOStream и возврата в собственном format.

  **Результат:** true в случае успешного чтения или false в случае неудачи; вызовите SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_ReadS16BE`](../../docs/core_catalog/bindings/io.lm2#L4139):**

  ```lm2
  io\sdl\ReadS16BE(input_src input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_iostream.h:906](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L906) · [SDL_iostream.h:927](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L927)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_fd037440135c9859).

- [`io\ReadS16LE`](../../docs/core_catalog/bindings/io.lm2#L4147)

  Используйте эту function для чтения 16 bit данных с прямым порядком байтов из SDL_IOStream и возврата в собственном format.

  **Результат:** true в случае успешного чтения или false в случае неудачи; вызовите SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_ReadS16LE`](../../docs/core_catalog/bindings/io.lm2#L4147):**

  ```lm2
  io\sdl\ReadS16LE(input_src input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_iostream.h:860](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L860) · [SDL_iostream.h:881](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L881)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d68c60bf8f91db9c).

- [`io\ReadS32BE`](../../docs/core_catalog/bindings/io.lm2#L4161)

  Используйте эту function для чтения 32 bit данных с прямым порядком байтов из SDL_IOStream и возврата в собственном format.

  **Результат:** true в случае успешного чтения или false в случае неудачи; вызовите SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_ReadS32BE`](../../docs/core_catalog/bindings/io.lm2#L4161):**

  ```lm2
  io\sdl\ReadS32BE(input_src input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_iostream.h:998](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L998) · [SDL_iostream.h:1019](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L1019)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5c720c815ef896f8).

- [`io\ReadS32LE`](../../docs/core_catalog/bindings/io.lm2#L4169)

  Используйте эту function для чтения 32 bit данных с прямым порядком байтов из SDL_IOStream и возврата в собственном format.

  **Результат:** true в случае успешного чтения или false в случае неудачи; вызовите SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_ReadS32LE`](../../docs/core_catalog/bindings/io.lm2#L4169):**

  ```lm2
  io\sdl\ReadS32LE(input_src input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_iostream.h:952](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L952) · [SDL_iostream.h:973](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L973)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_86b992e9f88aa2de).

- [`io\ReadS64BE`](../../docs/core_catalog/bindings/io.lm2#L4183)

  Используйте эту function для чтения 64 bit данных с прямым порядком байтов из SDL_IOStream и возврата в собственном format.

  **Результат:** true в случае успешного чтения или false в случае неудачи; вызовите SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_ReadS64BE`](../../docs/core_catalog/bindings/io.lm2#L4183):**

  ```lm2
  io\sdl\ReadS64BE(input_src input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_iostream.h:1090](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L1090) · [SDL_iostream.h:1111](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L1111)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c1f3ddc584bb9621).

- [`io\ReadS64LE`](../../docs/core_catalog/bindings/io.lm2#L4191)

  Используйте эту function для чтения 64 bit данных с прямым порядком байтов из SDL_IOStream и возврата в собственном format.

  **Результат:** true в случае успешного чтения или false в случае неудачи; вызовите SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_ReadS64LE`](../../docs/core_catalog/bindings/io.lm2#L4191):**

  ```lm2
  io\sdl\ReadS64LE(input_src input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_iostream.h:1044](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L1044) · [SDL_iostream.h:1065](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L1065)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_649f94bfa68e4eac).

- [`io\ReadS8`](../../docs/core_catalog/bindings/io.lm2#L4205)

  Используйте эту function для чтения подписанного byte из SDL_IOStream.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_ReadS8`](../../docs/core_catalog/bindings/io.lm2#L4205):**

  ```lm2
  io\sdl\ReadS8(input_src input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_iostream.h:818](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L818) · [SDL_iostream.h:835](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L835)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_88633d986700ea3c).

- [`io\ReadU16BE`](../../docs/core_catalog/bindings/io.lm2#L4219)

  Используйте эту function для чтения 16 bit данных с прямым порядком байтов из SDL_IOStream и возврата в собственном format.

  **Результат:** true в случае успешного чтения или false в случае неудачи; вызовите SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_ReadU16BE`](../../docs/core_catalog/bindings/io.lm2#L4219):**

  ```lm2
  io\sdl\ReadU16BE(input_src input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_iostream.h:883](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L883) · [SDL_iostream.h:904](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L904)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_94624282ec7bc239).

- [`io\ReadU16LE`](../../docs/core_catalog/bindings/io.lm2#L4227)

  Используйте эту function для чтения 16 bit данных с прямым порядком байтов из SDL_IOStream и возврата в собственном format.

  **Результат:** true в случае успешного чтения или false в случае неудачи; вызовите SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_ReadU16LE`](../../docs/core_catalog/bindings/io.lm2#L4227):**

  ```lm2
  io\sdl\ReadU16LE(input_src input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_iostream.h:837](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L837) · [SDL_iostream.h:858](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L858)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4bbed713f68a7d61).

- [`io\ReadU32BE`](../../docs/core_catalog/bindings/io.lm2#L4241)

  Используйте эту function для чтения 32 bit данных с прямым порядком байтов из SDL_IOStream и возврата в собственном format.

  **Результат:** true в случае успешного чтения или false в случае неудачи; вызовите SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_ReadU32BE`](../../docs/core_catalog/bindings/io.lm2#L4241):**

  ```lm2
  io\sdl\ReadU32BE(input_src input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_iostream.h:975](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L975) · [SDL_iostream.h:996](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L996)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8c0d467cfcd67a76).

- [`io\ReadU32LE`](../../docs/core_catalog/bindings/io.lm2#L4249)

  Используйте эту function для чтения 32 bit данных с прямым порядком байтов из SDL_IOStream и возврата в собственном format.

  **Результат:** true в случае успешного чтения или false в случае неудачи; вызовите SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_ReadU32LE`](../../docs/core_catalog/bindings/io.lm2#L4249):**

  ```lm2
  io\sdl\ReadU32LE(input_src input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_iostream.h:929](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L929) · [SDL_iostream.h:950](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L950)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_37193cbd9f7fc12c).

- [`io\ReadU64BE`](../../docs/core_catalog/bindings/io.lm2#L4263)

  Используйте эту function для чтения 64 bit данных с прямым порядком байтов из SDL_IOStream и возврата в собственном format.

  **Результат:** true в случае успешного чтения или false в случае неудачи; вызовите SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_ReadU64BE`](../../docs/core_catalog/bindings/io.lm2#L4263):**

  ```lm2
  io\sdl\ReadU64BE(input_src input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_iostream.h:1067](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L1067) · [SDL_iostream.h:1088](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L1088)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_43b21d739d06e989).

- [`io\ReadU64LE`](../../docs/core_catalog/bindings/io.lm2#L4271)

  Используйте эту function для чтения 64 bit данных с прямым порядком байтов из SDL_IOStream и возврата в собственном format.

  **Результат:** true в случае успешного чтения или false в случае неудачи; вызовите SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_ReadU64LE`](../../docs/core_catalog/bindings/io.lm2#L4271):**

  ```lm2
  io\sdl\ReadU64LE(input_src input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_iostream.h:1021](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L1021) · [SDL_iostream.h:1042](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L1042)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2caa22f9a1394211).

- [`io\ReadU8`](../../docs/core_catalog/bindings/io.lm2#L4285)

  Используйте эту function для чтения byte из SDL_IOStream.

  **Результат:** true в случае успеха или false в случае неудачи или EOF; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_ReadU8`](../../docs/core_catalog/bindings/io.lm2#L4285):**

  ```lm2
  io\sdl\ReadU8(input_src input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_iostream.c:1539](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/io/SDL_iostream.c#L1539) · [SDL_iostream.h:799](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L799)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6ecd003aa03a96df).

<a id="purpose-writing"></a>
## Запись

Запись передаёт подготовленные данные и сообщает о выполненной части операции.

| Аргументы | Назначение и применение |
| --- | --- |
| `context`, `asyncio`, `dst` | Открытый поток назначения; FlushIO передаёт накопленные данные нижележащему потоку. |
| `ptr`, `offset`, `size` | Ptr содержит size входных байтов. AsyncIO записывает их по смещению offset в байтах; WriteIO — с текущей позиции, возвращая число записанных байтов. |
| `value` | Записываемое число передаётся значением; U/S, разрядность и BE/LE в имени выбирают его двоичное представление. |
| `queue`, `userdata` | Queue получает результат и userdata. Буфер ptr сохраняют до завершения асинхронной записи. |

- [`io\FlushIO`](../../docs/core_catalog/bindings/io.lm2#L4411)

  Очистите все буферизованные данные в stream.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_FlushIO`](../../docs/core_catalog/bindings/io.lm2#L4411):**

  ```lm2
  io\sdl\FlushIO(input_context)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_iostream.h:683](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L683) · [SDL_iostream.h:701](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L701)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4ab739bef53a8ca6).

- [`io\WriteAsyncIO`](../../docs/core_catalog/bindings/io.lm2#L3880)

  Запустите асинхронную запись.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_WriteAsyncIO`](../../docs/core_catalog/bindings/io.lm2#L3880):**

  ```lm2
  io\sdl\WriteAsyncIO(input_asyncio input_ptr input_offset input_size input_queue input_userdata)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_asyncio.h:281](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_asyncio.h#L281) · [SDL_asyncio.h:316](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_asyncio.h#L316)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_52b4af241f4bee64).

- [`io\WriteIO`](../../docs/core_catalog/bindings/io.lm2#L4090)

  Запись в stream данных SDL_IOStream.

  **Результат:** количество записанных byte, которое в случае сбоя будет меньше `size`; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_WriteIO`](../../docs/core_catalog/bindings/io.lm2#L4090):**

  ```lm2
  io\sdl\WriteIO(input_context input_ptr input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_iostream.h:606](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L606) · [SDL_iostream.h:640](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L640)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a7a2c024a8dd7a77).

- [`io\WriteS16BE`](../../docs/core_catalog/bindings/io.lm2#L3894)

  Используйте эту function для записи bit 16 в собственном format в SDL_IOStream как данные с прямым порядком байтов.

  **Результат:** true в случае успешной записи или false в случае неудачи; вызовите SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_WriteS16BE`](../../docs/core_catalog/bindings/io.lm2#L3894):**

  ```lm2
  io\sdl\WriteS16BE(input_dst input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_iostream.h:1205](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L1205) · [SDL_iostream.h:1221](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L1221)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8518e7b86c48efd8).

- [`io\WriteS16LE`](../../docs/core_catalog/bindings/io.lm2#L3902)

  Используйте эту function для записи bit 16 в собственном format в SDL_IOStream как данные с прямым порядком байтов.

  **Результат:** true в случае успешной записи или false в случае неудачи; вызовите SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_WriteS16LE`](../../docs/core_catalog/bindings/io.lm2#L3902):**

  ```lm2
  io\sdl\WriteS16LE(input_dst input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_iostream.h:1168](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L1168) · [SDL_iostream.h:1185](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L1185)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_87fa3289010eeea2).

- [`io\WriteS32BE`](../../docs/core_catalog/bindings/io.lm2#L3916)

  Используйте эту function для записи bit 32 в собственном format в SDL_IOStream как данные с прямым порядком байтов.

  **Результат:** true в случае успешной записи или false в случае неудачи; вызовите SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_WriteS32BE`](../../docs/core_catalog/bindings/io.lm2#L3916):**

  ```lm2
  io\sdl\WriteS32BE(input_dst input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_iostream.h:1279](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L1279) · [SDL_iostream.h:1295](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L1295)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_46c12011a1ad195d).

- [`io\WriteS32LE`](../../docs/core_catalog/bindings/io.lm2#L3924)

  Используйте эту function для записи bit 32 в собственном format в SDL_IOStream как данные с прямым порядком байтов.

  **Результат:** true в случае успешной записи или false в случае неудачи; вызовите SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_WriteS32LE`](../../docs/core_catalog/bindings/io.lm2#L3924):**

  ```lm2
  io\sdl\WriteS32LE(input_dst input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_iostream.h:1242](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L1242) · [SDL_iostream.h:1259](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L1259)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0b53546b00ac1af6).

- [`io\WriteS64BE`](../../docs/core_catalog/bindings/io.lm2#L3938)

  Используйте эту function для записи bit 64 в собственном format в SDL_IOStream как данные с прямым порядком байтов.

  **Результат:** true в случае успешной записи или false в случае неудачи; вызовите SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_WriteS64BE`](../../docs/core_catalog/bindings/io.lm2#L3938):**

  ```lm2
  io\sdl\WriteS64BE(input_dst input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_iostream.h:1353](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L1353) · [SDL_iostream.h:1369](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L1369)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7afe0cb5cb3b31f8).

- [`io\WriteS64LE`](../../docs/core_catalog/bindings/io.lm2#L3946)

  Используйте эту function для записи bit 64 в собственном format в SDL_IOStream как данные с прямым порядком байтов.

  **Результат:** true в случае успешной записи или false в случае неудачи; вызовите SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_WriteS64LE`](../../docs/core_catalog/bindings/io.lm2#L3946):**

  ```lm2
  io\sdl\WriteS64LE(input_dst input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_iostream.h:1316](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L1316) · [SDL_iostream.h:1333](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L1333)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_80c80556ccff45f8).

- [`io\WriteS8`](../../docs/core_catalog/bindings/io.lm2#L3977)

  Используйте эту function для записи подписанного byte в SDL_IOStream.

  **Результат:** true в случае успешной записи или false в случае неудачи; вызовите SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_WriteS8`](../../docs/core_catalog/bindings/io.lm2#L3977):**

  ```lm2
  io\sdl\WriteS8(input_dst input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_iostream.h:1135](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L1135) · [SDL_iostream.h:1147](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L1147)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c919777218a34b19).

- [`io\WriteU16BE`](../../docs/core_catalog/bindings/io.lm2#L3991)

  Используйте эту function для записи bit 16 в собственном format в SDL_IOStream как данные с прямым порядком байтов.

  **Результат:** true в случае успешной записи или false в случае неудачи; вызовите SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_WriteU16BE`](../../docs/core_catalog/bindings/io.lm2#L3991):**

  ```lm2
  io\sdl\WriteU16BE(input_dst input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_iostream.h:1187](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L1187) · [SDL_iostream.h:1203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L1203)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_454dd80b3b660f6c).

- [`io\WriteU16LE`](../../docs/core_catalog/bindings/io.lm2#L3999)

  Используйте эту function для записи bit 16 в собственном format в SDL_IOStream как данные с прямым порядком байтов.

  **Результат:** true в случае успешной записи или false в случае неудачи; вызовите SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_WriteU16LE`](../../docs/core_catalog/bindings/io.lm2#L3999):**

  ```lm2
  io\sdl\WriteU16LE(input_dst input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_iostream.h:1149](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L1149) · [SDL_iostream.h:1166](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L1166)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3099b9412f0c01f5).

- [`io\WriteU32BE`](../../docs/core_catalog/bindings/io.lm2#L4013)

  Используйте эту function для записи bit 32 в собственном format в SDL_IOStream как данные с прямым порядком байтов.

  **Результат:** true в случае успешной записи или false в случае неудачи; вызовите SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_WriteU32BE`](../../docs/core_catalog/bindings/io.lm2#L4013):**

  ```lm2
  io\sdl\WriteU32BE(input_dst input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_iostream.h:1261](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L1261) · [SDL_iostream.h:1277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L1277)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f65ea4d2c6d3d241).

- [`io\WriteU32LE`](../../docs/core_catalog/bindings/io.lm2#L4021)

  Используйте эту function для записи bit 32 в собственном format в SDL_IOStream как данные с прямым порядком байтов.

  **Результат:** true в случае успешной записи или false в случае неудачи; вызовите SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_WriteU32LE`](../../docs/core_catalog/bindings/io.lm2#L4021):**

  ```lm2
  io\sdl\WriteU32LE(input_dst input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_iostream.h:1223](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L1223) · [SDL_iostream.h:1240](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L1240)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_57eb469431f940ad).

- [`io\WriteU64BE`](../../docs/core_catalog/bindings/io.lm2#L4035)

  Используйте эту function для записи bit 64 в собственном format в SDL_IOStream как данные с прямым порядком байтов.

  **Результат:** true в случае успешной записи или false в случае неудачи; вызовите SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_WriteU64BE`](../../docs/core_catalog/bindings/io.lm2#L4035):**

  ```lm2
  io\sdl\WriteU64BE(input_dst input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_iostream.h:1335](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L1335) · [SDL_iostream.h:1351](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L1351)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e6010b3f05944bf7).

- [`io\WriteU64LE`](../../docs/core_catalog/bindings/io.lm2#L4043)

  Используйте эту function для записи bit 64 в собственном format в SDL_IOStream как данные с прямым порядком байтов.

  **Результат:** true в случае успешной записи или false в случае неудачи; вызовите SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_WriteU64LE`](../../docs/core_catalog/bindings/io.lm2#L4043):**

  ```lm2
  io\sdl\WriteU64LE(input_dst input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_iostream.h:1297](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L1297) · [SDL_iostream.h:1314](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L1314)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_90d504700062861e).

- [`io\WriteU8`](../../docs/core_catalog/bindings/io.lm2#L4057)

  Используйте эту function для записи byte в SDL_IOStream.

  **Результат:** true в случае успешной записи или false в случае неудачи; вызовите SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_WriteU8`](../../docs/core_catalog/bindings/io.lm2#L4057):**

  ```lm2
  io\sdl\WriteU8(input_dst input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_iostream.h:1121](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L1121) · [SDL_iostream.h:1133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L1133)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_76f33f7d79d038c0).

<a id="purpose-devices"></a>
## Открытие, устройства и параметры

Открытие выбирает источник или назначение и создаёт состояние последующих операций.

| Аргументы | Назначение и применение |
| --- | --- |
| `asyncio`, `context` | Открытый поток для закрытия, запроса размера или позиции. Size и Tell возвращают байты. |
| `userdata`, `iface` | OpenIO получает таблицу операций SDL_IOStreamInterface и данные, передаваемые её обработчикам. В CloseAsyncIO userdata возвращается вместе с результатом. |
| `offset`, `whence` | SeekIO перемещает позицию на offset байтов относительно начала, текущей позиции или конца, выбранных whence. |
| `flush`, `queue` | CloseAsyncIO отправляет результат закрытия в queue; flush включает сброс данных на постоянное хранение перед закрытием. |

- [`io\CloseAsyncIO`](../../docs/core_catalog/bindings/io.lm2#L3846)

  Закройте и освободите все выделенные ресурсы для object асинхронного ввода-вывода.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_CloseAsyncIO`](../../docs/core_catalog/bindings/io.lm2#L3846):**

  ```lm2
  io\sdl\CloseAsyncIO(input_asyncio input_flush input_queue input_userdata)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_asyncio.h:318](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_asyncio.h#L318) · [SDL_asyncio.h:365](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_asyncio.h#L365)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ad3e9ba91043c221).

- [`io\CloseIO`](../../docs/core_catalog/bindings/io.lm2#L4404)

  Закройте и освободите выделенную structure SDL_IOStream.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_CloseIO`](../../docs/core_catalog/bindings/io.lm2#L4404):**

  ```lm2
  io\sdl\CloseIO(input_context)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_iostream.h:448](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L448) · [SDL_iostream.h:478](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L478)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2891f35ac4ebef56).

- [`io\GetAsyncIOSize`](../../docs/core_catalog/bindings/io.lm2#L4335)

  Используйте эту function, чтобы получить размер stream данных в SDL_AsyncIO.

  **Результат:** размер stream данных в SDL_IOStream в случае успеха или отрицательный error code в случае неудачи; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_GetAsyncIOSize`](../../docs/core_catalog/bindings/io.lm2#L4335):**

  ```lm2
  io\sdl\GetAsyncIOSize(input_asyncio)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_asyncio.h:226](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_asyncio.h#L226) · [SDL_asyncio.h:241](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_asyncio.h#L241)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_36eb2ae2a864f6af).

- [`io\GetIOSize`](../../docs/core_catalog/bindings/io.lm2#L4386)

  Используйте эту function, чтобы получить размер stream данных в SDL_IOStream.

  **Результат:** размер stream данных в SDL_IOStream в случае успеха или отрицательный error code в случае неудачи; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_GetIOSize`](../../docs/core_catalog/bindings/io.lm2#L4386):**

  ```lm2
  io\sdl\GetIOSize(input_context)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_iostream.h:513](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L513) · [SDL_iostream.h:525](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L525)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f9582f3383d9db7d).

- [`io\OpenIO`](../../docs/core_catalog/bindings/io.lm2#L3724)

  Создайте собственный SDL_IOStream.

  **Результат:** pointer на выделенную memory в случае успеха или NULL в случае неудачи; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_OpenIO`](../../docs/core_catalog/bindings/io.lm2#L3724):**

  ```lm2
  io\sdl\OpenIO(input_iface input_userdata)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_iostream.h:419](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L419) · [SDL_iostream.h:446](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L446)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8d90f2b80ca07355).

- [`io\SeekIO`](../../docs/core_catalog/bindings/io.lm2#L3963)

  Поиск в stream данных SDL_IOStream.

  **Результат:** окончательное offset в stream данных после поиска или -1 в случае неудачи; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_SeekIO`](../../docs/core_catalog/bindings/io.lm2#L3963):**

  ```lm2
  io\sdl\SeekIO(input_context input_offset input_whence)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_iostream.h:527](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L527) · [SDL_iostream.h:554](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L554)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_fee001105d4a0842).

- [`io\TellIO`](../../docs/core_catalog/bindings/io.lm2#L4393)

  Определите текущее offset чтения/записи в stream данных SDL_IOStream.

  **Результат:** текущее offset в stream или -1, если информацию определить невозможно.

  **Форма вызова [`SDL_TellIO`](../../docs/core_catalog/bindings/io.lm2#L4393):**

  ```lm2
  io\sdl\TellIO(input_context)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_iostream.h:556](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L556) · [SDL_iostream.h:574](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L574)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a2ff8a689e6ec3a1).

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

- [`io\AsyncIOFromFile`](../../docs/core_catalog/bindings/io.lm2#L3694)

  Используйте эту function для создания нового object SDL_AsyncIO для чтения и/или записи в указанный файл.

  **Результат:** pointer на созданную structure SDL_AsyncIO или NULL в случае сбоя; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_AsyncIOFromFile`](../../docs/core_catalog/bindings/io.lm2#L3694):**

  ```lm2
  io\sdl\AsyncIOFromFile(input_file input_mode)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_asyncio.h:185](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_asyncio.h#L185) · [SDL_asyncio.h:224](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_asyncio.h#L224)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_57c4c4a7748c39e1).

- [`io\IOFromConstMem`](../../docs/core_catalog/bindings/io.lm2#L3784)

  Используйте эту function, чтобы подготовить buffer постоянной memory для использования с SDL_IOStream.

  **Результат:** pointer на новую structure SDL_IOStream или NULL в случае сбоя; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_IOFromConstMem`](../../docs/core_catalog/bindings/io.lm2#L3784):**

  ```lm2
  io\sdl\IOFromConstMem(input_mem input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_iostream.h:336](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L336) · [SDL_iostream.h:381](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L381)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_17c9c5cb28f93785).

- [`io\IOFromDynamicMem`](../../docs/core_catalog/bindings/io.lm2#L4322)

  Используйте эту function для создания SDL_IOStream, поддерживаемого динамически выделяемой memory.

  **Результат:** pointer на новую structure SDL_IOStream или NULL в случае сбоя; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_IOFromDynamicMem`](../../docs/core_catalog/bindings/io.lm2#L4322):**

  ```lm2
  io\sdl\IOFromDynamicMem()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [SDL_iostream.h:383](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L383) · [SDL_iostream.h:411](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L411)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9318dfcf68c9ca56).

- [`io\IOFromFile`](../../docs/core_catalog/bindings/io.lm2#L3708)

  Используйте эту function для создания новой structure SDL_IOStream для чтения и/или записи в указанный файл.

  **Результат:** pointer на созданную structure SDL_IOStream или NULL в случае сбоя; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_IOFromFile`](../../docs/core_catalog/bindings/io.lm2#L3708):**

  ```lm2
  io\sdl\IOFromFile(input_file input_mode)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_iostream.h:192](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L192) · [SDL_iostream.h:278](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L278)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_32e1add7349b3f3d).

- [`io\IOFromMem`](../../docs/core_catalog/bindings/io.lm2#L3798)

  Используйте эту function, чтобы подготовить buffer memory read-write для использования с SDL_IOStream.

  **Результат:** pointer на новую structure SDL_IOStream или NULL в случае сбоя; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_IOFromMem`](../../docs/core_catalog/bindings/io.lm2#L3798):**

  ```lm2
  io\sdl\IOFromMem(input_mem input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_iostream.h:285](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L285) · [SDL_iostream.h:330](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L330)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_42dcd98a93f814d5).

- [`io\IOprintf`](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5abb5d2c85545e9f)

  Печать в stream данных SDL_IOStream.

  **Результат:** количество записанных byte или 0 в случае сбоя; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова `SDL_IOprintf`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  Источник: [SDL_iostream.h:642](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L642) · [SDL_iostream.h:661](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L661)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5abb5d2c85545e9f).

- [`io\IOvprintf`](../../docs/core_catalog/bindings/io.lm2#L4073)

  Печать в stream данных SDL_IOStream.

  **Результат:** количество записанных byte или 0 в случае сбоя; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_IOvprintf`](../../docs/core_catalog/bindings/io.lm2#L4073):**

  ```lm2
  io\sdl\IOvprintf(input_context input_fmt input_ap)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_iostream.h:663](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L663) · [SDL_iostream.h:681](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L681)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4e52326aac0c4136).

- [`io\LoadFile`](../../docs/core_catalog/bindings/io.lm2#L3770)

  Загрузите все данные из пути к файлу.

  **Результат:** данные или NULL в случае сбоя; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_LoadFile`](../../docs/core_catalog/bindings/io.lm2#L3770):**

  ```lm2
  io\sdl\LoadFile(input_file input_datasize)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_iostream.h:729](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L729) · [SDL_iostream.h:750](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L750)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d06c86e278006736).

- [`io\LoadFileAsync`](../../docs/core_catalog/bindings/io.lm2#L3756)

  Загрузите все данные из пути к файлу асинхронно.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_LoadFileAsync`](../../docs/core_catalog/bindings/io.lm2#L3756):**

  ```lm2
  io\sdl\LoadFileAsync(input_file input_queue input_userdata)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_asyncio.h:510](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_asyncio.h#L510) · [SDL_asyncio.h:542](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_asyncio.h#L542)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_427e13d6d7ec9b70).

- [`io\LoadFile_IO`](../../docs/core_catalog/bindings/io.lm2#L4301)

  Загрузите все данные из stream данных SDL.

  **Результат:** данные или NULL в случае сбоя; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_LoadFile_IO`](../../docs/core_catalog/bindings/io.lm2#L4301):**

  ```lm2
  io\sdl\LoadFile_IO(input_src input_datasize input_closeio)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_iostream.c:1248](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/io/SDL_iostream.c#L1248) · [SDL_iostream.h:703](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L703)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9f5f4773057cae72).

- [`io\SaveFile`](../../docs/core_catalog/bindings/io.lm2#L3740)

  Сохраните все данные в путь к файлу.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_SaveFile`](../../docs/core_catalog/bindings/io.lm2#L3740):**

  ```lm2
  io\sdl\SaveFile(input_file input_data input_datasize)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_iostream.h:773](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L773) · [SDL_iostream.h:790](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L790)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e68a64e18b96cb39).

- [`io\SaveFile_IO`](../../docs/core_catalog/bindings/io.lm2#L4108)

  Сохраните все данные в stream данных SDL.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_SaveFile_IO`](../../docs/core_catalog/bindings/io.lm2#L4108):**

  ```lm2
  io\sdl\SaveFile_IO(input_src input_data input_datasize input_closeio)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_iostream.h:752](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L752) · [SDL_iostream.h:771](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L771)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f3bde34c37628f5b).

- [`io\SignalAsyncIOQueue`](../../docs/core_catalog/bindings/io.lm2#L4351)

  Разбудите все thread, которые блокируются в SDL_WaitAsyncIOResult().

  **Форма вызова [`SDL_SignalAsyncIOQueue`](../../docs/core_catalog/bindings/io.lm2#L4351):**

  ```lm2
  io\sdl\SignalAsyncIOQueue(input_queue)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_asyncio.h:486](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_asyncio.h#L486) · [SDL_asyncio.h:508](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_asyncio.h#L508)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_340ba8b975637818).

- [`io\WaitAsyncIOResult`](../../docs/core_catalog/bindings/io.lm2#L3828)

  Блокировать до тех пор, пока в queue задач асинхронного ввода-вывода не появится завершенная задача.

  **Результат:** true, если задача завершена, в противном случае — false.

  **Форма вызова [`SDL_WaitAsyncIOResult`](../../docs/core_catalog/bindings/io.lm2#L3828):**

  ```lm2
  io\sdl\WaitAsyncIOResult(input_queue input_outcome input_timeoutMS)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_asyncio.h:442](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_asyncio.h#L442) · [SDL_asyncio.h:484](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_asyncio.h#L484)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_cdfb6343e805a832).

### Подготовка и сброс состояния

Создание и инициализация подготавливают рабочее состояние; reset возвращает его к исходной точке выбранного протокола.

Без аргументов. Создаёт очередь AsyncIO для отправки операций и получения их результатов.

- [`io\CreateAsyncIOQueue`](../../docs/core_catalog/bindings/io.lm2#L4312)

  Создайте queue задач для отслеживания нескольких операций ввода-вывода.

  **Результат:** новый object queue задач или NULL, если произошла ошибка; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_CreateAsyncIOQueue`](../../docs/core_catalog/bindings/io.lm2#L4312):**

  ```lm2
  io\sdl\CreateAsyncIOQueue()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [SDL_asyncio.h:367](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_asyncio.h#L367) · [SDL_asyncio.h:384](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_asyncio.h#L384)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_dbc4643890281145).

### Завершение и освобождение

Завершающие операции закрывают обмен или освобождают принадлежащие объекту ресурсы.

Queue — очередь, созданная SDL_CreateAsyncIOQueue; DestroyAsyncIOQueue освобождает её.

- [`io\DestroyAsyncIOQueue`](../../docs/core_catalog/bindings/io.lm2#L4345)

  Уничтожьте ранее созданную queue задач асинхронного ввода-вывода.

  **Форма вызова [`SDL_DestroyAsyncIOQueue`](../../docs/core_catalog/bindings/io.lm2#L4345):**

  ```lm2
  io\sdl\DestroyAsyncIOQueue(input_queue)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_asyncio.h:386](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_asyncio.h#L386) · [SDL_asyncio.h:414](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_asyncio.h#L414)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_48f81222c30eb0b6).

### Чтение состояния и параметров

Запросы возвращают свойства существующего объекта, размеры и результаты предыдущей работы.

| Аргументы | Назначение и применение |
| --- | --- |
| `context` | IOStream, у которого запрашиваются свойства или состояние последней операции. |
| `queue`, `outcome` | GetAsyncIOResult без ожидания извлекает готовый результат из queue и записывает его в outcome; результат bool сообщает, получен ли он. |

- [`io\GetAsyncIOResult`](../../docs/core_catalog/bindings/io.lm2#L3812)

  Запросите queue задач асинхронного ввода-вывода на наличие завершенных задач.

  **Результат:** true, если задача завершена, в противном случае — false.

  **Форма вызова [`SDL_GetAsyncIOResult`](../../docs/core_catalog/bindings/io.lm2#L3812):**

  ```lm2
  io\sdl\GetAsyncIOResult(input_queue input_outcome)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_asyncio.h:416](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_asyncio.h#L416) · [SDL_asyncio.h:440](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_asyncio.h#L440)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_518a57dd33e01ea1).

- [`io\GetIOProperties`](../../docs/core_catalog/bindings/io.lm2#L4374)

  Получите свойства, связанные с SDL_IOStream.

  **Результат:** допустимое свойство ID в случае успеха или 0 в случае неудачи; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_GetIOProperties`](../../docs/core_catalog/bindings/io.lm2#L4374):**

  ```lm2
  io\sdl\GetIOProperties(input_context)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_iostream.h:480](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L480) · [SDL_iostream.h:491](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L491)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1bc748c494dd7282).

- [`io\GetIOStatus`](../../docs/core_catalog/bindings/io.lm2#L4363)

  Запросите статус stream SDL_IOStream.

  **Результат:** перечисление SDL_IOStatus с текущим состоянием.

  **Форма вызова [`SDL_GetIOStatus`](../../docs/core_catalog/bindings/io.lm2#L4363):**

  ```lm2
  io\sdl\GetIOStatus(input_context)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_iostream.h:493](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L493) · [SDL_iostream.h:511](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L511)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_da3536255ef7cc1f).

<a id="base-output"></a>
## Вывод и диагностика

| Метод | Действие |
| --- | --- |
| `print` | Вывести переданные значения по контракту вывода. |
| `log`, `error` | Записать наблюдение или диагностику по выбранному контракту. |

[Все группы операторов](../operators.ru.md)
