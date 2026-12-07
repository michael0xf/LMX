# Потоки и синхронизация

Потоки и синхронизация — библиотеки Apache APR, Apache APR-util, cute_sync, gb, SDL 3 и TinyCThread.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `os\thread`.

Поток выполняет работу параллельно; mutex защищает общие данные, условная переменная помогает ждать изменения, semaphore учитывает доступные разрешения. Атомарные операции меняют отдельные значения с выбранными гарантиями; завершение потока согласуют с временем жизни его данных.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| cute_sync | [Справка](../../docs/core_catalog/bindings/bundles_extra_cute_sync.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/os.lm2#L8619) | Нативные атомарные операции, мьютексы, семафоры и пулы потоков для низкоуровневой интеграции. |
| gb | [Справка](../../docs/core_catalog/bindings/bundles_extra_gb.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/os.lm2#L9022) | Память, строки, контейнеры, файлы и системные службы. |
| Apache APR | [Справка](../../docs/core_catalog/bindings/platform_extra_apr.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/os.lm2#L6696) | Apache Portable Runtime предоставляет пулы, коллекции и абстракции операционной системы. |
| Apache APR-util | [Справка](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/os.lm2#L8334) | Дополнительные службы APR: кодирование, контейнеры, XML и доступ к данным. |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/os.lm2#L9600) | Платформенные службы, ввод, звук, графика и переносимые операции стандартной библиотеки. |
| TinyCThread | [Справка](../../docs/core_catalog/bindings/systems_tinycthread.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/os.lm2#L10480) | Системные потоки, мьютексы, переменные условия и локальные данные потоков. |

## Содержание

- [Потоки](#purpose-threads)
- [Mutex и критические секции](#purpose-mutex)
- [Условия, события и semaphore](#purpose-conditions)
- [Атомарные операции](#purpose-atomics)
- [Рабочие очереди и пулы](#purpose-workers)
- [Процессы и время ожидания](#purpose-utilities)

<a id="purpose-threads"></a>
## Потоки

Создайте поток с его входными данными и согласуйте завершение через join или detach.

### Локальные данные потока

Значение привязано к текущему потоку и ключу локального хранилища.

| Аргументы | Назначение и применение |
| --- | --- |
| `id`, `key`, `threadkey` | Идентификатор ячейки локального хранилища потока; get/set обращается к значению именно текущего потока. |
| `value`, `val`, `data`, `priv`, `new_mem` | Операция записи сохраняет переданный пользовательский указатель; операция чтения возвращает его либо записывает через выходной указатель. |
| `destructor`, `dtor`, `cleanup`, `dest`, `cont` | `destructor`/`cleanup` освобождает данные ячейки; APR `cont` выбирает pool, владеющий ключом. |

- [`os\thread\CleanupTLS`](../../docs/core_catalog/bindings/os.lm2#L10016)

  Очистите все данные TLS для этой темы.

  **Форма вызова:**

  ```lm2
  os\thread\sdl\CleanupTLS()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [SDL_thread.h:583](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_thread.h#L583) · [SDL_thread.h:594](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_thread.h#L594)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f533ee7e0d057c80).

- [`os\thread\GetTLS`](../../docs/core_catalog/bindings/os.lm2#L10301)

  Получите значение текущего thread, связанное с thread-local storage ID.

  **Результат:** значение, связанное с ID для текущего thread или NULL, если значение не было установлено; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова:**

  ```lm2
  os\thread\sdl\GetTLS(id := input_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_thread.h:527](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_thread.h#L527) · [SDL_thread.h:540](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_thread.h#L540)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0ca4ec998132bc55).

- [`os\thread\SetTLS`](../../docs/core_catalog/bindings/os.lm2#L9917)

  Установите значение текущего thread, связанное с thread-local storage ID.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова:**

  ```lm2
  os\thread\sdl\SetTLS(id := input_id; value := input_value; destructor := input_destructor)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_thread.h:555](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_thread.h#L555) · [SDL_thread.h:581](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_thread.h#L581)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1d510bf263fdd4f1).

- [`os\thread\threadkey_data_get`](../../docs/core_catalog/bindings/os.lm2#L7590)

  Верните пул, связанный с текущим ключом потока.

  **Форма вызова:**

  ```lm2
  os\thread\apr\threadkey_data_get(data := input_data; key := input_key; threadkey := input_threadkey)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_thread_proc.h:372](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L372) · [apr_thread_proc.h:378](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L378)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_59f79af9b9425f6b).

- [`os\thread\threadkey_data_set`](../../docs/core_catalog/bindings/os.lm2#L7041)

  Верните пул, связанный с текущим ключом потока.

  **Форма вызова:**

  ```lm2
  os\thread\apr\threadkey_data_set(data := input_data; key := input_key; cleanup := input_cleanup; threadkey := input_threadkey)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_thread_proc.h:381](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L381) · [apr_thread_proc.h:388](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L388)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_f85de2d81b2fafaf).

- [`os\thread\threadkey_private_create`](../../docs/core_catalog/bindings/os.lm2#L7797)

  Создайте и инициализируйте частное address space нового thread.

  **Форма вызова:**

  ```lm2
  os\thread\apr\threadkey_private_create(key := input_key; dest := input_dest; cont := input_cont)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_thread_proc.h:340](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L340) · [apr_thread_proc.h:346](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L346)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_7b179646dba6cb5d).

- [`os\thread\threadkey_private_delete`](../../docs/core_catalog/bindings/os.lm2#L8128)

  Освободите личную memory thread

  **Форма вызова:**

  ```lm2
  os\thread\apr\threadkey_private_delete(key := input_key)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_thread_proc.h:366](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L366) · [apr_thread_proc.h:370](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L370)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_7d1f8af118e375d1).

- [`os\thread\threadkey_private_get`](../../docs/core_catalog/bindings/os.lm2#L7603)

  Получить pointer на частную memory thread

  **Форма вызова:**

  ```lm2
  os\thread\apr\threadkey_private_get(new_mem := input_new_mem; key := input_key)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_thread_proc.h:350](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L350) · [apr_thread_proc.h:355](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L355)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_970c41216e7f1c24).

- [`os\thread\threadkey_private_set`](../../docs/core_catalog/bindings/os.lm2#L7071)

  Установите данные, которые будут храниться в частной memory thread

  **Форма вызова:**

  ```lm2
  os\thread\apr\threadkey_private_set(priv := input_priv; key := input_key)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_thread_proc.h:358](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L358) · [apr_thread_proc.h:363](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L363)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_1c58d2c71405ed84).

- [`os\thread\tss_create`](../../docs/core_catalog/bindings/os.lm2#L10674)

  Создайте storage для конкретного thread.

  **Результат:** `thrd_success` в случае успеха или `thrd_error`, если запрос не может быть выполнен.

  **Форма вызова:**

  ```lm2
  os\thread\tinycthread\tss_create(key := input_key; dtor := input_dtor)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tinycthread.h:400](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L400) · [tinycthread.h:410](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L410)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_tinycthread.ru.md#method-capi_f5f067a9a75ec3c2).

- [`os\thread\tss_delete`](../../docs/core_catalog/bindings/os.lm2#L10523)

  Удалить storage, специфичное для thread. function освобождает любые ресурсы, используемые данным storage для конкретного thread.

  **Форма вызова:**

  ```lm2
  os\thread\tinycthread\tss_delete(key := input_key)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tinycthread.h:412](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L412) · [tinycthread.h:417](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L417)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_tinycthread.ru.md#method-capi_3dc0631076aa5509).

- [`os\thread\tss_get`](../../docs/core_catalog/bindings/os.lm2#L10514)

  Получите значение для storage, специфичного для thread.

  **Результат:** Значение текущего thread, хранящееся в заданном storage thread.

  **Форма вызова:**

  ```lm2
  os\thread\tinycthread\tss_get(key := input_key)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tinycthread.h:419](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L419) · [tinycthread.h:424](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L424)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_tinycthread.ru.md#method-capi_93e89d85a219885b).

- [`os\thread\tss_set`](../../docs/core_catalog/bindings/os.lm2#L10579)

  Установите значение для storage, специфичного для thread.

  **Результат:** `thrd_success` в случае успеха или `thrd_error`, если запрос не может быть выполнен.

  **Форма вызова:**

  ```lm2
  os\thread\tinycthread\tss_set(key := input_key; val := input_val)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tinycthread.h:426](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L426) · [tinycthread.h:433](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L433)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_tinycthread.ru.md#method-capi_1647d13164c4813b).

### Создание и состояние потоков

Поток запускает переданную работу; join ожидает завершения, а detach задаёт самостоятельное освобождение.

| Аргументы | Назначение и применение |
| --- | --- |
| `fn`, `func`, `proc`, `data`, `arg`, `udata` | Функция потока и передаваемые ей данные. В APR `thread_data_set/get` эти данные сохраняются/читаются отдельно по `key`. |
| `thread`, `thd`, `t`, `thr`, `new_thread` | Дескриптор или состояние потока. APR create записывает `new_thread`, `thrd_create` — `thr`; последующие методы получают созданный поток. |
| `name`, `props`, `priority`, `stack_size` | Имя, набор свойств SDL, приоритет текущего потока и размер стека gb в байтах. |
| `attr`, `new_attr`, `on`, `cont` | APR-атрибуты и выход их создания; `on` включает detached-режим. `cont` — pool для ресурсов потока/атрибутов. |
| `status`, `retval`, `res` | Exit получает код завершения; wait/join записывает завершившийся код через выходной указатель. |
| `key`, `cleanup` | Имя сохранённых данных APR и callback их освобождения. `thread_data_get` записывает найденный адрес через `data`. |
| `pfnBeginThread`, `pfnEndThread` | Функции запуска/завершения потока из выбранной runtime Windows для SDL вариантов Runtime. |
| `thr0`, `thr1` | Два входных дескриптора для проверки, обозначают ли они один поток. |

- [`os\thread\CreateThread`](../../docs/core_catalog/bindings/os.lm2#L9680)

  Создайте новый thread с размером stack по умолчанию.

  **Результат:** непрозрачный pointer на новый object thread в случае успеха, NULL, если новый thread не может быть создан; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова:**

  ```lm2
  os\thread\sdl\CreateThread(fn := input_fn; name := input_name; data := input_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_thread.h:185](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_thread.h#L185) · [SDL_thread.h:218](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_thread.h#L218)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d0d9a6c826722703).

- [`os\thread\CreateThreadRuntime`](../../docs/core_catalog/bindings/os.lm2#L9701)

  Фактическая точка входа для SDL_CreateThread.

  **Результат:** непрозрачный pointer на новый object thread в случае успеха, NULL, если новый thread не может быть создан; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова:**

  ```lm2
  os\thread\sdl\CreateThreadRuntime(fn := input_fn; name := input_name; data := input_data; pfnBeginThread := input_pfnBeginThread; pfnEndThread := input_pfnEndThread)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_thread.h:324](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_thread.h#L324) · [SDL_thread.h:340](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_thread.h#L340)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5674eb5b53a84fb7).

- [`os\thread\CreateThreadWithProperties`](../../docs/core_catalog/bindings/os.lm2#L9622)

  Создайте новый thread с указанными свойствами.

  **Результат:** непрозрачный pointer на новый object thread в случае успеха, NULL, если новый thread не может быть создан; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова:**

  ```lm2
  os\thread\sdl\CreateThreadWithProperties(props := input_props)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_thread.h:220](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_thread.h#L220) · [SDL_thread.h:286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_thread.h#L286)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_584b9a7e923f5630).

- [`os\thread\CreateThreadWithPropertiesRuntime`](../../docs/core_catalog/bindings/os.lm2#L9663)

  Фактическая точка входа для SDL_CreateThreadWithProperties.

  **Результат:** непрозрачный pointer на новый object thread в случае успеха, NULL, если новый thread не может быть создан; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова:**

  ```lm2
  os\thread\sdl\CreateThreadWithPropertiesRuntime(props := input_props; pfnBeginThread := input_pfnBeginThread; pfnEndThread := input_pfnEndThread)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_thread.h:342](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_thread.h#L342) · [SDL_thread.h:356](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_thread.h#L356)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_dc9386a2505a8c52).

- [`os\thread\DetachThread`](../../docs/core_catalog/bindings/os.lm2#L10345)

  Позвольте thread очиститься при выходе без вмешательства.

  **Форма вызова:**

  ```lm2
  os\thread\sdl\DetachThread(thread := input_thread)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_thread.h:489](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_thread.h#L489) · [SDL_thread.h:525](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_thread.h#L525)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3a5651f0de1b898d).

- [`os\thread\GetCurrentThreadID`](../../docs/core_catalog/bindings/os.lm2#L9972)

  Получите идентификатор thread для текущего thread.

  **Результат:** ID текущего thread.

  **Форма вызова:**

  ```lm2
  os\thread\sdl\GetCurrentThreadID()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [SDL_thread.h:380](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_thread.h#L380) · [SDL_thread.h:398](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_thread.h#L398)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5610a5532ff0f9a7).

- [`os\thread\GetThreadID`](../../docs/core_catalog/bindings/os.lm2#L10313)

  Получите идентификатор thread для указанного thread.

  **Результат:** ID указанного thread или ID текущего thread, если `thread` равен NULL.

  **Форма вызова:**

  ```lm2
  os\thread\sdl\GetThreadID(thread := input_thread)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_thread.h:400](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_thread.h#L400) · [SDL_thread.h:417](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_thread.h#L417)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7da802f46de56536).

- [`os\thread\GetThreadName`](../../docs/core_catalog/bindings/os.lm2#L10335)

  Получите имя thread, указанное в SDL_CreateThread().

  **Результат:** pointer на string UTF-8 , которая называет указанный thread, или NULL, если у него нет имени.

  **Форма вызова:**

  ```lm2
  os\thread\sdl\GetThreadName(thread := input_thread)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_thread.h:367](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_thread.h#L367) · [SDL_thread.h:378](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_thread.h#L378)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4a39918e85130b1a).

- [`os\thread\GetThreadState`](../../docs/core_catalog/bindings/os.lm2#L10324)

  Получить текущее состояние thread.

  **Результат:** текущее состояние thread или SDL_THREAD_UNKNOWN, если thread недействителен.

  **Форма вызова:**

  ```lm2
  os\thread\sdl\GetThreadState(thread := input_thread)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_thread.h:474](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_thread.h#L474) · [SDL_thread.h:487](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_thread.h#L487)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9c87920c246930bb).

- [`os\thread\SetCurrentThreadPriority`](../../docs/core_catalog/bindings/os.lm2#L9634)

  Установите приоритет для текущего thread.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова:**

  ```lm2
  os\thread\sdl\SetCurrentThreadPriority(priority := input_priority)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_thread.h:419](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_thread.h#L419) · [SDL_thread.h:434](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_thread.h#L434)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c2d2b66f39be5f7a).

- [`os\thread\WaitThread`](../../docs/core_catalog/bindings/os.lm2#L9931)

  Подождите, пока thread завершится.

  **Форма вызова:**

  ```lm2
  os\thread\sdl\WaitThread(thread := input_thread; status := input_status)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_thread.h:436](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_thread.h#L436) · [SDL_thread.h:472](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_thread.h#L472)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e59bc1e1d5f7f384).

- [`os\thread\thread_create`](../../docs/core_catalog/bindings/os.lm2#L7769)

  Создать новый thread выполнения

  **Форма вызова:**

  ```lm2
  os\thread\apr\thread_create(new_thread := input_new_thread; attr := input_attr; func := input_func; data := input_data; cont := input_cont)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_thread_proc.h:259](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L259) · [apr_thread_proc.h:267](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L267)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_6b17f758e8e883ed).

- [`os\thread\thread_data_get`](../../docs/core_catalog/bindings/os.lm2#L7575)

  Возвращает пользовательские данные, связанные с текущим thread.

  **Форма вызова:**

  ```lm2
  os\thread\apr\thread_data_get(data := input_data; key := input_key; thread := input_thread)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_thread_proc.h:320](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L320) · [apr_thread_proc.h:326](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L326)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_5a67951d8b140ad3).

- [`os\thread\thread_data_set`](../../docs/core_catalog/bindings/os.lm2#L7058)

  Установите пользовательские данные, связанные с текущим thread.

  **Форма вызова:**

  ```lm2
  os\thread\apr\thread_data_set(data := input_data; key := input_key; cleanup := input_cleanup; thread := input_thread)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_thread_proc.h:329](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L329) · [apr_thread_proc.h:336](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L336)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_5c70efbbafb566f7).

- [`os\thread\thread_detach`](../../docs/core_catalog/bindings/os.lm2#L8105)

  отсоединить нить

  **Форма вызова:**

  ```lm2
  os\thread\apr\thread_detach(thd := input_thd)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_thread_proc.h:314](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L314) · [apr_thread_proc.h:318](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L318)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_203b7ce3ab50e361).

- [`os\thread\thread_exit`](../../docs/core_catalog/bindings/os.lm2#L7522)

  остановить текущий thread

  **Форма вызова:**

  ```lm2
  os\thread\apr\thread_exit(thd := input_thd; retval := input_retval)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_thread_proc.h:272](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L272) · [apr_thread_proc.h:277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L277)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_24d080d7da64b67d).

- [`os\thread\thread_join`](../../docs/core_catalog/bindings/os.lm2#L7443)

  блокировать до тех пор, пока нужный thread не перестанет выполняться.

  **Форма вызова:**

  ```lm2
  os\thread\apr\thread_join(retval := input_retval; thd := input_thd)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_thread_proc.h:280](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L280) · [apr_thread_proc.h:285](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L285)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_d7b205692d049219).

- [`os\thread\thread_yield`](../../docs/core_catalog/bindings/os.lm2#L7824)

  заставить текущий thread передать процессор

  **Форма вызова:**

  ```lm2
  os\thread\apr\thread_yield()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [apr_thread_proc.h:288](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L288) · [apr_thread_proc.h:291](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L291)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_762411f74a110ec3).

- [`os\thread\threadattr_create`](../../docs/core_catalog/bindings/os.lm2#L7782)

  Создайте и инициализируйте новую переменную threadattr.

  **Форма вызова:**

  ```lm2
  os\thread\apr\threadattr_create(new_attr := input_new_attr; cont := input_cont)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_thread_proc.h:214](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L214) · [apr_thread_proc.h:219](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L219)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_0360965bfc86e0de).

- [`os\thread\threadattr_detach_get`](../../docs/core_catalog/bindings/os.lm2#L8117)

  Получите состояние отсоединения для этого threadattr.

  **Результат:** APR_DETACH, если thread должны быть отсоединены, или APR_NOTDETACH, если thread должны быть объединены.

  **Форма вызова:**

  ```lm2
  os\thread\apr\threadattr_detach_get(attr := input_attr)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_thread_proc.h:230](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L230) · [apr_thread_proc.h:236](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L236)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_4f581a6bcc874e5f).

- [`os\thread\threadattr_detach_set`](../../docs/core_catalog/bindings/os.lm2#L7535)

  Установите, если вновь созданные thread должны создаваться в отключенном состоянии.

  **Форма вызова:**

  ```lm2
  os\thread\apr\threadattr_detach_set(attr := input_attr; on := input_on)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_thread_proc.h:222](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L222) · [apr_thread_proc.h:227](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L227)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_920e659408179403).

- [`os\thread\cute_thread_create`](../../docs/core_catalog/bindings/os.lm2#L8642)

  **Форма вызова:**

  ```lm2
  os\thread\cute_sync\cute_thread_create(func := input_func; name := input_name; udata := input_udata)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cute_sync.h:150](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L150)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_sync.ru.md#method-capi_b69fbdd447c214db).

- [`os\thread\cute_thread_detach`](../../docs/core_catalog/bindings/os.lm2#L8927)

  Оптимизация, означающая, что thread никогда не будет вызывать `cute_thread_wait`. Полезно для некоторых долгоживущих thread. Недопустимо вызывать `cute_thread_wait` в отдельном thread. Недопустимо вызывать `cute_thread_wait` в thread более одного раза. Более подробное описание смотрите по этой ссылке: https://wiki.libsdl.org/SDL3/SDL_DetachThread.

  **Форма вызова:**

  ```lm2
  os\thread\cute_sync\cute_thread_detach(thread := input_thread)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cute_sync.h:152](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L152) · [cute_sync.h:159](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L159)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_sync.ru.md#method-capi_d6b36eff8e33b8ad).

- [`os\thread\cute_thread_get_id`](../../docs/core_catalog/bindings/os.lm2#L8904)

  **Форма вызова:**

  ```lm2
  os\thread\cute_sync\cute_thread_get_id(thread := input_thread)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cute_sync.h:160](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L160)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_sync.ru.md#method-capi_600144cc7da8077f).

- [`os\thread\cute_thread_id`](../../docs/core_catalog/bindings/help/bundles_extra_cute_sync.md#method-capi_9c76f3f12ee1686d)

  **Форма вызова:** Объявление f() в C99 не задаёт требования к argument

  Источник: [cute_sync.h:161](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L161)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_sync.ru.md#method-capi_9c76f3f12ee1686d).

- [`os\thread\cute_thread_wait`](../../docs/core_catalog/bindings/os.lm2#L8916)

  Ожидает завершения thread (если он еще не завершился) и возвращает код возврата thread. Если thread не был отсоединен, эту function необходимо использовать, в противном случае утечкой считается оставление thread висеть (даже если он завершил выполнение и вернулся).

  **Форма вызова:**

  ```lm2
  os\thread\cute_sync\cute_thread_wait(thread := input_thread)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cute_sync.h:163](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L163) · [cute_sync.h:169](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L169)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_sync.ru.md#method-capi_def9e8b0c15c1ce1).

- [`os\thread\thread_current_id`](../../docs/core_catalog/bindings/os.lm2#L9397)

  **Форма вызова:**

  ```lm2
  os\thread\gb\thread_current_id()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [gb.h:994](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L994)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_c4106ad4f180cac5).

- [`os\thread\thread_destroy`](../../docs/core_catalog/bindings/os.lm2#L9496)

  **Форма вызова:**

  ```lm2
  os\thread\gb\thread_destroy(t := input_t)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gb.h:989](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L989)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_c451c028a1dffd84).

- [`os\thread\thread_init`](../../docs/core_catalog/bindings/os.lm2#L9501)

  **Форма вызова:**

  ```lm2
  os\thread\gb\thread_init(t := input_t)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gb.h:988](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L988)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_e129f5d1501a8684).

- [`os\thread\thread_is_running`](../../docs/core_catalog/bindings/os.lm2#L9114)

  **Форма вызова:**

  ```lm2
  os\thread\gb\thread_is_running(t := input_t)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gb.h:993](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L993)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_56245a4511cc5950).

- [`os\thread\gb\thread_join`](../../docs/core_catalog/bindings/os.lm2#L9506)

  **Форма вызова:**

  ```lm2
  os\thread\gb\thread_join(t := input_t)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gb.h:992](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L992)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_9d3e630736e28ebd).

- [`os\thread\thread_set_name`](../../docs/core_catalog/bindings/os.lm2#L9360)

  **Форма вызова:**

  ```lm2
  os\thread\gb\thread_set_name(t := input_t; name := input_name)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gb.h:995](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L995)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_3382350793807fd4).

- [`os\thread\thread_start`](../../docs/core_catalog/bindings/os.lm2#L9373)

  **Форма вызова:**

  ```lm2
  os\thread\gb\thread_start(t := input_t; proc := input_proc; data := input_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gb.h:990](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L990)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_00f653f7179684a1).

- [`os\thread\thread_start_with_stack`](../../docs/core_catalog/bindings/os.lm2#L9388)

  **Форма вызова:**

  ```lm2
  os\thread\gb\thread_start_with_stack(t := input_t; proc := input_proc; data := input_data; stack_size := input_stack_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gb.h:991](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L991)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_f0d66d3c25dc4cd0).

- [`os\thread\thrd_create`](../../docs/core_catalog/bindings/os.lm2#L10660)

  Создайте новую тему.

  **Результат:** `thrd_success` в случае успеха или `thrd_nomem`, если для запрошенного thread не удалось выделить memory, или `thrd_error`, если запрос не удалось выполнить.

  **Фрагмент исходного примера:**

  ```c
  /* This is the main program (i.e. the main thread) */
  int main()
  {
    /* Start the child thread */
    thrd_t t;
    if (thrd_create(&t, HelloThread, (void*)0) == thrd_success)
    {
      /* Wait for the thread to finish */
      thrd_join(t, NULL);
    }

    return 0;
  }
  ```

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: Zlib. Пример не запускался (NOT_RUN).

  Источник: [tinycthread.h:324](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L324) · [tinycthread.h:336](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L336)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_tinycthread.ru.md#method-capi_2c3107e411f68857).

- [`os\thread\thrd_current`](../../docs/core_catalog/bindings/os.lm2#L10685)

  Определите вызывающий thread.

  **Результат:** Идентификатор вызывающего thread.

  **Форма вызова:**

  ```lm2
  os\thread\tinycthread\thrd_current()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [tinycthread.h:338](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L338) · [tinycthread.h:341](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L341)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_tinycthread.ru.md#method-capi_0fb1f069aa7ff255).

- [`os\thread\thrd_detach`](../../docs/core_catalog/bindings/os.lm2#L10502)

  не YET IMPLEMENTED.

  **Форма вызова:**

  ```lm2
  os\thread\tinycthread\thrd_detach(thr := input_thr)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tinycthread.h:343](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L343) · [tinycthread.h:345](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L345)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_tinycthread.ru.md#method-capi_55d276627c6d821b).

- [`os\thread\thrd_equal`](../../docs/core_catalog/bindings/os.lm2#L10492)

  Сравните два идентификатора thread. function определяет, относятся ли два идентификатора thread к одному и тому же thread.

  **Результат:** Ноль, если два идентификатора thread относятся к разным thread.
  В противном случае возвращается ненулевое значение.

  **Форма вызова:**

  ```lm2
  os\thread\tinycthread\thrd_equal(thr0 := input_thr0; thr1 := input_thr1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tinycthread.h:347](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L347) · [tinycthread.h:352](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L352)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_tinycthread.ru.md#method-capi_dd46ba538bf8ad27).

- [`os\thread\thrd_exit`](../../docs/core_catalog/bindings/os.lm2#L10533)

  Завершить выполнение вызывающего thread.

  **Форма вызова:**

  ```lm2
  os\thread\tinycthread\thrd_exit(res := input_res)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tinycthread.h:354](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L354) · [tinycthread.h:357](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L357)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_tinycthread.ru.md#method-capi_04aa9365a56af247).

- [`os\thread\thrd_join`](../../docs/core_catalog/bindings/os.lm2#L10565)

  Подождите, пока thread завершится. function объединяет данный thread с текущим thread, блокируя его до тех пор, пока другой thread не завершится.

  **Результат:** `thrd_success` в случае успеха или `thrd_error`, если запрос не может быть выполнен.

  **Фрагмент исходного примера:**

  ```c
    /* Start the child thread */
    thrd_t t;
    if (thrd_create(&t, HelloThread, (void*)0) == thrd_success)
    {
      /* Wait for the thread to finish */
      thrd_join(t, NULL);
    }

    return 0;
  }
  ```

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: Zlib. Пример не запускался (NOT_RUN).

  Источник: [tinycthread.h:359](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L359) · [tinycthread.h:368](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L368)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_tinycthread.ru.md#method-capi_2f84f25e3140cbce).

<a id="example-capi_dd46ba538bf8ad27"></a>
#### Шаблон вызова: `os\thread\thrd_equal`

Сравнение идентификаторов двух разных нативных потоков, которые ещё выполняются или допускают join.

Для этого вызова вызывающий код подготавливает значения DATA, описанные ниже. Шаблон использует уже созданные нативные ресурсы и буферы; их время жизни охватывает вызов.

```lm2
Examples:
    usage:
        c.thrd_t: thr0
        c.thrd_t: thr1
        return: int
        run:
            return: os\thread\thrd_equal(thr0 := thr0; thr1 := thr1)
```

Нативные входы этого примера:

| Аргумент | Значение и смысл |
| --- | --- |
| `thr0` | The native thrd_t of a fixture owner thread that remains alive. |
| `thr1` | The thrd_t of a successfully created different worker that has not yet been joined or detached. |

Условия этого примера:

- The native worker can immediately return a fixed integer; its identifier remains valid until the fixture joins it.
- The fixture checks creation, keeps the identifiers valid, and joins the worker after the comparison. No LMX handler waits for a Message reply inside a C callback.
- The fixture owns and joins the worker; thrd_equal merely compares identifiers.

Проверка ожидает нативный результат: `0`.

[Пример LMX](../../docs/core_catalog/bindings/systems_tinycthread.help.lm2#L52) · [Проверка LMX](../../docs/core_catalog/bindings/systems_tinycthread.help.lm2#L66)

Статус исполнения проверок: `NOT_RUN`.

### Сигналы и их обработчики

Сигнал можно направить обработчику или изменить его блокировку в текущем контексте.

`signal_handler` — callback, которому APR передаёт номер полученного сигнала для обработки в выделенном потоке.

- [`os\thread\setup_signal_thread`](../../docs/core_catalog/bindings/os.lm2#L7807)

  Настройте процесс для одного thread, который будет использоваться для всей обработки сигналов.

  **Форма вызова:**

  ```lm2
  os\thread\apr\setup_signal_thread()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [apr_thread_proc.h:807](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L807) · [apr_thread_proc.h:811](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L811)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_b3b9b225b1d9f692).

- [`os\thread\signal_thread`](../../docs/core_catalog/bindings/os.lm2#L6708)

  Заставьте текущий thread прослушивать сигналы. Этот thread будет работать вечно, вызывая предоставленную function всякий раз, когда получает сигнал. Эти function должны возвращать 1, если сигнал был обработан, и 0 в противном случае. В версии APR 1.6 и более ранних версиях SIGUSR2 был частью этих игнорируемых сигналов и поэтому никогда не передавался в signal_handler. Начиная с APR 1.7 , это уже не так, поэтому SIGUSR2 можно обрабатывать в signal_handler и действовать так же, как и другие асинхронные сигналы.

  **Форма вызова:**

  ```lm2
  os\thread\apr\signal_thread(signal_handler := input_signal_handler)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_thread_proc.h:813](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L813) · [apr_thread_proc.h:827](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L827)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_1d4abd801065e6ef).

### Однократная подготовка

Эти операции согласуют выполнение общей подготовки между участниками.

`control` — состояние однократной инициализации, разделяемый вызывающими потоками; `func` выполняется один раз. `apr_thread_once_init` создаёт `control` в pool `p`.

- [`os\thread\thread_once`](../../docs/core_catalog/bindings/os.lm2#L7509)

  Запустите указанную function один раз, независимо от того, сколько thread ее вызывают.

  **Форма вызова:**

  ```lm2
  os\thread\apr\thread_once(control := input_control; func := input_func)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_thread_proc.h:302](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L302) · [apr_thread_proc.h:311](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L311)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_553093cfd65cd4d7).

- [`os\thread\thread_once_init`](../../docs/core_catalog/bindings/os.lm2#L7737)

  Инициализируйте переменную управления для apr_thread_once. Если это не вызывается, apr_initialize не будет работать.

  **Форма вызова:**

  ```lm2
  os\thread\apr\thread_once_init(control := input_control; p := input_p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_thread_proc.h:293](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L293) · [apr_thread_proc.h:299](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L299)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_3c7cbb51d4bdf87a).

### Чтение состояния и параметров

Запросы возвращают свойства существующего объекта, размеры и результаты предыдущей работы.

`attr` — атрибуты потока; `guardsize` задаёт защитную область, `stacksize` — размер стека. Оба размера задаются в байтах.

- [`os\thread\threadattr_guardsize_set`](../../docs/core_catalog/bindings/os.lm2#L7548)

  Установите размер области защиты stack для вновь создаваемых thread.

  **Форма вызова:**

  ```lm2
  os\thread\apr\threadattr_guardsize_set(attr := input_attr; guardsize := input_guardsize)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_thread_proc.h:246](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L246) · [apr_thread_proc.h:256](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L256)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_7abd52b8140a5e6c).

- [`os\thread\threadattr_stacksize_set`](../../docs/core_catalog/bindings/os.lm2#L7560)

  Установите размер stack вновь создаваемых thread.

  **Форма вызова:**

  ```lm2
  os\thread\apr\threadattr_stacksize_set(attr := input_attr; stacksize := input_stacksize)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_thread_proc.h:238](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L238) · [apr_thread_proc.h:243](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L243)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_6a03d3c14887632a).

### Таймеры и время

Таймер планирует обработку после заданного интервала; запросы времени помогают определить следующий шаг.

`time_point` задаёт длительность ожидания как `timespec`: секунды и наносекунды; `remaining` принимает неиспользованный остаток при прерывании. `thrd_yield` вызывается без аргументов.

- [`os\thread\thrd_sleep`](../../docs/core_catalog/bindings/os.lm2#L10549)

  Усыпите вызывающий thread. Приостановить выполнение вызывающего thread.

  **Результат:** 0 (ноль) при успешном переходе в режим сна или -1, если произошло прерывание.

  **Форма вызова:**

  ```lm2
  os\thread\tinycthread\thrd_sleep(time_point := input_time_point; remaining := input_remaining)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tinycthread.h:370](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L370) · [tinycthread.h:380](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L380)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_tinycthread.ru.md#method-capi_eda223a0470adaa0).

- [`os\thread\thrd_yield`](../../docs/core_catalog/bindings/os.lm2#L10694)

  Передать выполнение другому thread. Разрешить запуск других thread, даже если текущий thread обычно продолжает работать.

  **Форма вызова:**

  ```lm2
  os\thread\tinycthread\thrd_yield()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [tinycthread.h:382](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L382) · [tinycthread.h:386](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L386)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_tinycthread.ru.md#method-capi_79b424762d76bcdc).

<a id="purpose-mutex"></a>
## Mutex и критические секции

Блокировка удерживается на время обращения к общим данным и освобождается на всех выходах из защищённой области.

### Блокировки

Блокировка ограничивает одновременный доступ к общим данным; освободите её после защищённого участка.

#### Подготовка и сброс состояния

| Аргументы | Назначение и применение |
| --- | --- |
| `mutex`, `m`, `mtx`, `rwlock` | Выходной дескриптор или выделенное место для объекта `mutex`/`rwlock` — по сигнатуре выбранного create/init. |
| `flags`, `type`, `mech`, `fname`, `pool` | Флаги выбирают тип `mutex`; APR `mech`/`fname` задают межпроцессный механизм и необязательный файл блокировки, `pool` владеет объектом. |

- [`os\thread\CreateMutex`](../../docs/core_catalog/bindings/os.lm2#L9992)

  Создайте новый mutex.

  **Результат:** инициализированный и разблокированный mutex или NULL в случае сбоя; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова:**

  ```lm2
  os\thread\sdl\CreateMutex()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [SDL_mutex.h:298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mutex.h#L298) · [SDL_mutex.h:320](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mutex.h#L320)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_55d357ceb1608b70).

- [`os\thread\CreateRWLock`](../../docs/core_catalog/bindings/os.lm2#L10003)

  Создайте новую lock чтения/записи.

  **Результат:** инициализированная и разблокированная lock чтения/записи или NULL в случае сбоя; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова:**

  ```lm2
  os\thread\sdl\CreateRWLock()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [SDL_mutex.h:440](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mutex.h#L440) · [SDL_mutex.h:482](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mutex.h#L482)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6363dd894102b85d).

- [`os\thread\global_mutex_child_init`](../../docs/core_catalog/bindings/os.lm2#L7621)

  Повторно откройте mutex в дочернем процессе. Эту function необходимо вызывать для обеспечения переносимости, даже если базовый механизм lock этого не требует.

  **Форма вызова:**

  ```lm2
  os\thread\apr\global_mutex_child_init(mutex := input_mutex; fname := input_fname; pool := input_pool)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_global_mutex.h:81](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_global_mutex.h#L81) · [apr_global_mutex.h:92](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_global_mutex.h#L92)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_f694402fb04517e4).

- [`os\thread\global_mutex_create`](../../docs/core_catalog/bindings/os.lm2#L7643)

  Создайте и инициализируйте mutex, который можно использовать для синхронизации процессов и thread. Примечание. Использование этого API требует значительных накладных расходов, если требуется только взаимное исключение между процессами или thread. См. apr_proc_mutex.h и apr_thread_mutex.h для более специализированных процедур lock.

  **Форма вызова:**

  ```lm2
  os\thread\apr\global_mutex_create(mutex := input_mutex; fname := input_fname; mech := input_mech; pool := input_pool)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_global_mutex.h:51](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_global_mutex.h#L51) · [apr_global_mutex.h:76](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_global_mutex.h#L76)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_24327330ee56849b).

- [`os\thread\cute_mutex_create`](../../docs/core_catalog/bindings/help/bundles_extra_cute_sync.md#method-capi_976e1f48c0ed3e12)

  Создает разблокированный mutex.

  **Форма вызова:** Объявление f() в C99 не задаёт требования к argument

  Источник: [cute_sync.h:77](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L77) · [cute_sync.h:80](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L80)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_sync.ru.md#method-capi_976e1f48c0ed3e12).

- [`os\thread\mutex_init`](../../docs/core_catalog/bindings/os.lm2#L9420)

  **Форма вызова:**

  ```lm2
  os\thread\gb\mutex_init(m := input_m)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gb.h:947](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L947)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_5991e23377880324).

- [`os\thread\thread_mutex_create`](../../docs/core_catalog/bindings/os.lm2#L7724)

  Создайте и инициализируйте mutex, который можно использовать для синхронизации thread.

  **Форма вызова:**

  ```lm2
  os\thread\apr\thread_mutex_create(mutex := input_mutex; flags := input_flags; pool := input_pool)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_thread_mutex.h:52](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_mutex.h#L52) · [apr_thread_mutex.h:67](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_mutex.h#L67)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_dfc91ed87e6c0e90).

- [`os\thread\thread_rwlock_create`](../../docs/core_catalog/bindings/os.lm2#L7750)

  Создайте и инициализируйте lock чтения и записи, которую можно использовать для синхронизации thread.

  **Форма вызова:**

  ```lm2
  os\thread\apr\thread_rwlock_create(rwlock := input_rwlock; pool := input_pool)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_thread_rwlock.h:53](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_rwlock.h#L53) · [apr_thread_rwlock.h:60](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_rwlock.h#L60)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_437ba53d5061ce11).

- [`os\thread\mtx_init`](../../docs/core_catalog/bindings/os.lm2#L10643)

  Создайте object-mutex. `mtx_plain` для простого нерекурсивного mutex `mtx_timed` для нерекурсивного mutex, поддерживающего timeout `mtx_try` для нерекурсивного mutex, поддерживающего проверку и возврат `mtx_plain` | `mtx_recursive` ( (то же, что `mtx_plain`, но рекурсивно) `mtx_timed` | `mtx_recursive` (то же, что `mtx_timed`, но рекурсивно) `mtx_try` | `mtx_recursive` ( то же, что `mtx_try`, но рекурсивно)

  **Результат:** `thrd_success` в случае успеха или `thrd_error`, если запрос не может быть выполнен.

  **Форма вызова:**

  ```lm2
  os\thread\tinycthread\mtx_init(mtx := input_mtx; type := input_type)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tinycthread.c:39](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.c#L39) · [tinycthread.h:188](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L188)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_tinycthread.ru.md#method-capi_c9ec46b33ddf0e4d).

- [`os\thread\cute_rw_lock_create`](../../docs/core_catalog/bindings/help/bundles_extra_cute_sync.md#method-capi_5c534ed27f6792c0)

  Создает разблокированную lock чтения/записи взаимного исключения. Замок `rw` может безопасно храниться в stack.

  **Форма вызова:** Объявление f() в C99 не задаёт требования к argument

  Источник: [cute_sync.h:233](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L233) · [cute_sync.h:237](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L237)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_sync.ru.md#method-capi_5c534ed27f6792c0).

#### Завершение и освобождение

`mutex`, `rwlock`, `m`, `mtx` или `rw` выбирает созданный объект синхронизации для destroy. Используйте destroy из того же API, что и create/init.

- [`os\thread\DestroyMutex`](../../docs/core_catalog/bindings/os.lm2#L10120)

  Уничтожить mutex, созданный с помощью SDL_CreateMutex().

  **Форма вызова:**

  ```lm2
  os\thread\sdl\DestroyMutex(mutex := input_mutex)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_mutex.h:393](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mutex.h#L393) · [SDL_mutex.h:410](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mutex.h#L410)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9a22f05bb899edc9).

- [`os\thread\DestroyRWLock`](../../docs/core_catalog/bindings/os.lm2#L10199)

  Уничтожьте lock чтения/записи, созданную с помощью SDL_CreateRWLock().

  **Форма вызова:**

  ```lm2
  os\thread\sdl\DestroyRWLock(rwlock := input_rwlock)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_mutex.h:643](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mutex.h#L643) · [SDL_mutex.h:660](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mutex.h#L660)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e57fed687223c70f).

- [`os\thread\global_mutex_destroy`](../../docs/core_catalog/bindings/os.lm2#L7865)

  Уничтожьте mutex и освободите memory, связанную с lock.

  **Форма вызова:**

  ```lm2
  os\thread\apr\global_mutex_destroy(mutex := input_mutex)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_global_mutex.h:130](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_global_mutex.h#L130) · [apr_global_mutex.h:134](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_global_mutex.h#L134)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_adc78b75b2e28bfe).

- [`os\thread\cute_mutex_destroy`](../../docs/core_catalog/bindings/os.lm2#L8822)

  **Форма вызова:**

  ```lm2
  os\thread\cute_sync\cute_mutex_destroy(mutex := input_mutex)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cute_sync.h:97](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L97)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_sync.ru.md#method-capi_8d9fbf7bab4062b0).

- [`os\thread\mutex_destroy`](../../docs/core_catalog/bindings/os.lm2#L9415)

  **Форма вызова:**

  ```lm2
  os\thread\gb\mutex_destroy(m := input_m)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gb.h:948](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L948)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_3ebfe1d1ef728b9c).

- [`os\thread\thread_mutex_destroy`](../../docs/core_catalog/bindings/os.lm2#L8022)

  Уничтожьте mutex и освободите memory, связанную с lock.

  **Форма вызова:**

  ```lm2
  os\thread\apr\thread_mutex_destroy(mutex := input_mutex)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_thread_mutex.h:103](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_mutex.h#L103) · [apr_thread_mutex.h:107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_mutex.h#L107)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_b1f44a2b523467e6).

- [`os\thread\thread_rwlock_destroy`](../../docs/core_catalog/bindings/os.lm2#L8054)

  Уничтожьте lock чтения и записи и освободите связанную memory.

  **Форма вызова:**

  ```lm2
  os\thread\apr\thread_rwlock_destroy(rwlock := input_rwlock)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_thread_rwlock.h:109](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_rwlock.h#L109) · [apr_thread_rwlock.h:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_rwlock.h#L113)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_3169cadf575645d8).

- [`os\thread\mtx_destroy`](../../docs/core_catalog/bindings/os.lm2#L10771)

  Освободите все ресурсы, используемые данным mutex.

  **Форма вызова:**

  ```lm2
  os\thread\tinycthread\mtx_destroy(mtx := input_mtx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tinycthread.h:202](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L202) · [tinycthread.h:205](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L205)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_tinycthread.ru.md#method-capi_119d50abe17cb7d6).

- [`os\thread\cute_rw_lock_destroy`](../../docs/core_catalog/bindings/os.lm2#L8844)

  Уничтожает внутренние semaphore и mutex.

  **Форма вызова:**

  ```lm2
  os\thread\cute_sync\cute_rw_lock_destroy(rw := input_rw)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cute_sync.h:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L262) · [cute_sync.h:265](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L265)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_sync.ru.md#method-capi_47bd4ab7f5be3f30).

#### Операции над рабочим состоянием

| Аргументы | Назначение и применение |
| --- | --- |
| `mutex`, `rwlock`, `lock`, `m`, `mtx`, `rw` | Объект `mutex`/`rwlock`/spinlock задаёт синхронизируемое место; `lock`/trylock/unlock выбирает действие, read/write — вид `rwlock`. |
| `timeout`, `ts` | APR timedlock принимает относительный `timeout` в микросекундах; `mtx_timedlock` — абсолютный UTC срок в timespec. |
| `a`, `time_out` | GB atomic spin `lock` использует atomic `a`; `time_out` ограничивает число попыток, отрицательное значение оставляет ожидание без такого предела. |

- [`os\thread\LockMutex`](../../docs/core_catalog/bindings/os.lm2#L10126)

  Заблокируйте mutex.

  **Форма вызова:**

  ```lm2
  os\thread\sdl\LockMutex(mutex := input_mutex)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_mutex.h:322](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mutex.h#L322) · [SDL_mutex.h:346](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mutex.h#L346)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6232e39dd8ae4d1b).

- [`os\thread\LockRWLockForReading`](../../docs/core_catalog/bindings/os.lm2#L10205)

  Заблокируйте lock чтения/записи для операций _read only_.

  **Форма вызова:**

  ```lm2
  os\thread\sdl\LockRWLockForReading(rwlock := input_rwlock)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_mutex.h:484](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mutex.h#L484) · [SDL_mutex.h:521](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mutex.h#L521)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5805e9c5933e5516).

- [`os\thread\LockRWLockForWriting`](../../docs/core_catalog/bindings/os.lm2#L10211)

  Заблокируйте lock чтения/записи для операций _write_.

  **Форма вызова:**

  ```lm2
  os\thread\sdl\LockRWLockForWriting(rwlock := input_rwlock)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_mutex.h:523](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mutex.h#L523) · [SDL_mutex.h:554](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mutex.h#L554)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_999320833591e84c).

- [`os\thread\LockSpinlock`](../../docs/core_catalog/bindings/os.lm2#L10282)

  Заблокируйте спин-lock, установив для нее ненулевое значение.

  **Форма вызова:**

  ```lm2
  os\thread\sdl\LockSpinlock(lock := input_lock)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_atomic.h:102](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_atomic.h#L102) · [SDL_atomic.h:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_atomic.h#L117)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ef0c05bfe9ef424e).

- [`os\thread\TryLockMutex`](../../docs/core_catalog/bindings/os.lm2#L10111)

  Попробуйте заблокировать mutex без lock.

  **Результат:** true в случае успеха и false, если mutex заблокируется.

  **Форма вызова:**

  ```lm2
  os\thread\sdl\TryLockMutex(mutex := input_mutex)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_mutex.h:348](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mutex.h#L348) · [SDL_mutex.h:369](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mutex.h#L369)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b06f069ae97ad589).

- [`os\thread\TryLockRWLockForReading`](../../docs/core_catalog/bindings/os.lm2#L10183)

  Попробуйте заблокировать lock чтения/записи _для reading_ без lock.

  **Результат:** true в случае успеха и false, если lock заблокируется.

  **Форма вызова:**

  ```lm2
  os\thread\sdl\TryLockRWLockForReading(rwlock := input_rwlock)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_mutex.h:556](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mutex.h#L556) · [SDL_mutex.h:581](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mutex.h#L581)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_755ebdd0604da3b6).

- [`os\thread\TryLockRWLockForWriting`](../../docs/core_catalog/bindings/os.lm2#L10190)

  Попробуйте заблокировать lock чтения/записи _для writing_ без lock.

  **Результат:** true в случае успеха и false, если lock заблокируется.

  **Форма вызова:**

  ```lm2
  os\thread\sdl\TryLockRWLockForWriting(rwlock := input_rwlock)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_mutex.h:583](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mutex.h#L583) · [SDL_mutex.h:613](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mutex.h#L613)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_298b0dc658ac8c3b).

- [`os\thread\TryLockSpinlock`](../../docs/core_catalog/bindings/os.lm2#L10273)

  Попробуйте заблокировать спин-lock, установив для нее ненулевое значение.

  **Результат:** true, если lock прошла успешно, false, если lock уже удержана.

  **Форма вызова:**

  ```lm2
  os\thread\sdl\TryLockSpinlock(lock := input_lock)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_spinlock.c:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/atomic/SDL_spinlock.c#L47) · [SDL_atomic.h:84](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_atomic.h#L84)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a2230e125c37bf03).

- [`os\thread\UnlockMutex`](../../docs/core_catalog/bindings/os.lm2#L10132)

  Разблокируйте mutex.

  **Форма вызова:**

  ```lm2
  os\thread\sdl\UnlockMutex(mutex := input_mutex)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_mutex.h:371](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mutex.h#L371) · [SDL_mutex.h:391](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mutex.h#L391)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ae980e51980d06b1).

- [`os\thread\UnlockRWLock`](../../docs/core_catalog/bindings/os.lm2#L10217)

  Разблокируйте lock чтения/записи.

  **Форма вызова:**

  ```lm2
  os\thread\sdl\UnlockRWLock(rwlock := input_rwlock)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_mutex.h:615](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mutex.h#L615) · [SDL_mutex.h:641](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mutex.h#L641)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_327379b54fa91454).

- [`os\thread\UnlockSpinlock`](../../docs/core_catalog/bindings/os.lm2#L10288)

  Разблокируйте спин-lock, установив для нее значение 0.

  **Форма вызова:**

  ```lm2
  os\thread\sdl\UnlockSpinlock(lock := input_lock)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_atomic.h:119](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_atomic.h#L119) · [SDL_atomic.h:136](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_atomic.h#L136)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_485456a6c077d97b).

- [`os\thread\global_mutex_lock`](../../docs/core_catalog/bindings/os.lm2#L7872)

  Получите lock для данного mutex. Если mutex уже заблокирован, текущий thread будет переведен в режим сна до тех пор, пока lock не станет доступной.

  **Форма вызова:**

  ```lm2
  os\thread\apr\global_mutex_lock(mutex := input_mutex)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_global_mutex.h:97](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_global_mutex.h#L97) · [apr_global_mutex.h:102](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_global_mutex.h#L102)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_effb615d036cda06).

- [`os\thread\global_mutex_lockfile`](../../docs/core_catalog/bindings/os.lm2#L7896)

  Возвращает имя файла lock для mutex или NULL, если mutex не использует файл lock.

  **Форма вызова:**

  ```lm2
  os\thread\apr\global_mutex_lockfile(mutex := input_mutex)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_global_mutex.h:136](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_global_mutex.h#L136) · [apr_global_mutex.h:140](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_global_mutex.h#L140)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_0dca1ba254f0e266).

- [`os\thread\global_mutex_mech`](../../docs/core_catalog/bindings/os.lm2#L7855)

  Получите механизм mutex, связанный с фактическим method, используемым для базового apr_proc_mutex_t.

  **Форма вызова:**

  ```lm2
  os\thread\apr\global_mutex_mech(mutex := input_mutex)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_global_mutex.h:142](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_global_mutex.h#L142) · [apr_global_mutex.h:147](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_global_mutex.h#L147)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_67d5333986d167b6).

- [`os\thread\global_mutex_timedlock`](../../docs/core_catalog/bindings/os.lm2#L7085)

  Попытка получить lock для данного mutex до истечения timeout. Если время сбора данных истекло, вызов возвращается с APR_TIMEUP.

  **Форма вызова:**

  ```lm2
  os\thread\apr\global_mutex_timedlock(mutex := input_mutex; timeout := input_timeout)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_global_mutex.h:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_global_mutex.h#L113) · [apr_global_mutex.h:121](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_global_mutex.h#L121)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_11510d4af85e2399).

- [`os\thread\global_mutex_trylock`](../../docs/core_catalog/bindings/os.lm2#L7880)

  Попытка получить lock для данного mutex. Если mutex уже получен, вызов немедленно возвращается с APR_EBUSY. Примечание. Важно, чтобы макрос APR_STATUS_IS_EBUSY(s) использовался для определения того, было ли return value APR_EBUSY, из соображений переносимости.

  **Форма вызова:**

  ```lm2
  os\thread\apr\global_mutex_trylock(mutex := input_mutex)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_global_mutex.h:104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_global_mutex.h#L104) · [apr_global_mutex.h:111](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_global_mutex.h#L111)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_71e3667a6b2b301f).

- [`os\thread\global_mutex_unlock`](../../docs/core_catalog/bindings/os.lm2#L7886)

  Снимите lock данного mutex.

  **Форма вызова:**

  ```lm2
  os\thread\apr\global_mutex_unlock(mutex := input_mutex)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_global_mutex.h:124](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_global_mutex.h#L124) · [apr_global_mutex.h:128](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_global_mutex.h#L128)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_e94506c0fe66291d).

- [`os\thread\mutex_lock`](../../docs/core_catalog/bindings/os.lm2#L9425)

  **Форма вызова:**

  ```lm2
  os\thread\gb\mutex_lock(m := input_m)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gb.h:949](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L949)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_b1214a9dcd114a1c).

- [`os\thread\mutex_try_lock`](../../docs/core_catalog/bindings/os.lm2#L9407)

  **Форма вызова:**

  ```lm2
  os\thread\gb\mutex_try_lock(m := input_m)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gb.h:950](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L950)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_14f7219be35e9d60).

- [`os\thread\mutex_unlock`](../../docs/core_catalog/bindings/os.lm2#L9430)

  **Форма вызова:**

  ```lm2
  os\thread\gb\mutex_unlock(m := input_m)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gb.h:951](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L951)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_9bcd799f65461f24).

- [`os\thread\thread_mutex_lock`](../../docs/core_catalog/bindings/os.lm2#L8029)

  Получите lock для данного mutex. Если mutex уже заблокирован, текущий thread будет переведен в режим сна до тех пор, пока lock не станет доступной.

  **Форма вызова:**

  ```lm2
  os\thread\apr\thread_mutex_lock(mutex := input_mutex)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_thread_mutex.h:70](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_mutex.h#L70) · [apr_thread_mutex.h:75](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_mutex.h#L75)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_00d9f6a1d3377d42).

- [`os\thread\thread_mutex_timedlock`](../../docs/core_catalog/bindings/os.lm2#L7494)

  Попытка получить lock для данного mutex до истечения timeout. Если время сбора данных истекло, вызов возвращается с APR_TIMEUP.

  **Форма вызова:**

  ```lm2
  os\thread\apr\thread_mutex_timedlock(mutex := input_mutex; timeout := input_timeout)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_thread_mutex.h:86](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_mutex.h#L86) · [apr_thread_mutex.h:94](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_mutex.h#L94)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_c26720ecf799ffc5).

- [`os\thread\thread_mutex_trylock`](../../docs/core_catalog/bindings/os.lm2#L8037)

  Попытка получить lock для данного mutex. Если mutex уже получен, вызов немедленно возвращается с APR_EBUSY. Примечание. Важно, чтобы макрос APR_STATUS_IS_EBUSY(s) использовался для определения того, было ли return value APR_EBUSY, из соображений переносимости.

  **Форма вызова:**

  ```lm2
  os\thread\apr\thread_mutex_trylock(mutex := input_mutex)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_thread_mutex.h:77](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_mutex.h#L77) · [apr_thread_mutex.h:84](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_mutex.h#L84)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_0afb38cf3b106506).

- [`os\thread\thread_mutex_unlock`](../../docs/core_catalog/bindings/os.lm2#L8043)

  Снимите lock данного mutex.

  **Форма вызова:**

  ```lm2
  os\thread\apr\thread_mutex_unlock(mutex := input_mutex)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_thread_mutex.h:97](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_mutex.h#L97) · [apr_thread_mutex.h:101](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_mutex.h#L101)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_0116a22d236ed4c5).

- [`os\thread\thread_rwlock_rdlock`](../../docs/core_catalog/bindings/os.lm2#L8061)

  Получите общую lock чтения для данной lock чтения-записи. Это позволит нескольким thread войти в одну и ту же критическую секцию, пока они получили lock чтения.

  **Форма вызова:**

  ```lm2
  os\thread\apr\thread_rwlock_rdlock(rwlock := input_rwlock)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_thread_rwlock.h:62](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_rwlock.h#L62) · [apr_thread_rwlock.h:68](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_rwlock.h#L68)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_ee94d01ba0b043c7).

- [`os\thread\thread_rwlock_tryrdlock`](../../docs/core_catalog/bindings/os.lm2#L8070)

  Попытайтесь получить lock совместного чтения для данной lock чтения и записи. Это то же самое, что и apr_thread_rwlock_rdlock(), только function завершается сбоем, если есть другой thread, удерживающий lock записи, или если есть какие-либо thread записи, блокирующие lock. Если в этом случае function не сработает, будет возвращен APR_EBUSY. Примечание. Важно, чтобы макрос APR_STATUS_IS_EBUSY(s) использовался для определения того, было ли return value APR_EBUSY, из соображений переносимости.

  **Форма вызова:**

  ```lm2
  os\thread\apr\thread_rwlock_tryrdlock(rwlock := input_rwlock)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_thread_rwlock.h:70](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_rwlock.h#L70) · [apr_thread_rwlock.h:80](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_rwlock.h#L80)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_2f8f2e4250b44774).

- [`os\thread\thread_rwlock_trywrlock`](../../docs/core_catalog/bindings/os.lm2#L8079)

  Попытаться получить lock исключительной записи для данной lock чтения-записи. Это то же самое, что и apr_thread_rwlock_wrlock(), только function завершается с ошибкой, если есть какой-либо другой thread, удерживающий lock (для чтения или записи), и в этом случае function вернет APR_EBUSY. Примечание. Важно, чтобы макрос APR_STATUS_IS_EBUSY(s) использовался для определения того, было ли return value APR_EBUSY, из соображений переносимости.

  **Форма вызова:**

  ```lm2
  os\thread\apr\thread_rwlock_trywrlock(rwlock := input_rwlock)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_thread_rwlock.h:91](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_rwlock.h#L91) · [apr_thread_rwlock.h:100](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_rwlock.h#L100)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_9215c67bb1aa4bc7).

- [`os\thread\thread_rwlock_unlock`](../../docs/core_catalog/bindings/os.lm2#L8086)

  Снимите lock чтения или записи, удерживаемую в данный момент вызывающим thread, связанным с данной lock чтения-записи.

  **Форма вызова:**

  ```lm2
  os\thread\apr\thread_rwlock_unlock(rwlock := input_rwlock)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_thread_rwlock.h:102](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_rwlock.h#L102) · [apr_thread_rwlock.h:107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_rwlock.h#L107)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_1f3200c267743e08).

- [`os\thread\thread_rwlock_wrlock`](../../docs/core_catalog/bindings/os.lm2#L8094)

  Получите lock исключительной записи для данной lock чтения и записи. Это позволит только одному thread войти в критические секции. Если в данный момент есть какие-либо thread, удерживающие lock чтения, этот thread приостанавливается до тех пор, пока он не получит монопольный доступ к lock.

  **Форма вызова:**

  ```lm2
  os\thread\apr\thread_rwlock_wrlock(rwlock := input_rwlock)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_thread_rwlock.h:82](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_rwlock.h#L82) · [apr_thread_rwlock.h:89](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_rwlock.h#L89)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_c92499534570acd4).

- [`os\thread\mtx_lock`](../../docs/core_catalog/bindings/os.lm2#L10746)

  Заблокируйте данный mutex. Блокируется до тех пор, пока данный mutex не будет заблокирован. Если mutex нерекурсивный и вызывающий thread уже заблокировал mutex, этот вызов будет заблокирован навсегда.

  **Результат:** `thrd_success` в случае успеха или `thrd_error`, если запрос не может быть выполнен.

  **Форма вызова:**

  ```lm2
  os\thread\tinycthread\mtx_lock(mtx := input_mtx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tinycthread.h:207](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L207) · [tinycthread.h:215](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L215)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_tinycthread.ru.md#method-capi_f53e11efe3b3d51e).

- [`os\thread\mtx_timedlock`](../../docs/core_catalog/bindings/os.lm2#L10627)

  не YET IMPLEMENTED.

  **Форма вызова:**

  ```lm2
  os\thread\tinycthread\mtx_timedlock(mtx := input_mtx; ts := input_ts)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tinycthread.h:217](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L217) · [tinycthread.h:219](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L219)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_tinycthread.ru.md#method-capi_f2a12ebae9124e1f).

- [`os\thread\mtx_trylock`](../../docs/core_catalog/bindings/os.lm2#L10755)

  Попробуйте заблокировать данный mutex. Указанный mutex должен поддерживать проверку и возврат или timeout. Если mutex уже заблокирован, function возвращается без lock.

  **Результат:** `thrd_success` в случае успеха или `thrd_busy`, если запрошенный ресурс уже используется, или `thrd_error`, если запрос не может быть обработан.

  **Форма вызова:**

  ```lm2
  os\thread\tinycthread\mtx_trylock(mtx := input_mtx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tinycthread.h:221](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L221) · [tinycthread.h:229](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L229)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_tinycthread.ru.md#method-capi_da17b18e1ba435d7).

- [`os\thread\mtx_unlock`](../../docs/core_catalog/bindings/os.lm2#L10762)

  Разблокируйте данный mutex.

  **Результат:** `thrd_success` в случае успеха или `thrd_error`, если запрос не может быть выполнен.

  **Форма вызова:**

  ```lm2
  os\thread\tinycthread\mtx_unlock(mtx := input_mtx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tinycthread.h:231](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L231) · [tinycthread.h:236](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L236)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_tinycthread.ru.md#method-capi_c4e904628b6bb302).

- [`os\thread\atomic32_spin_lock`](../../docs/core_catalog/bindings/os.lm2#L9185)

  **Форма вызова:**

  ```lm2
  os\thread\gb\atomic32_spin_lock(a := input_a; time_out := input_time_out)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gb.h:884](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L884)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_9c1ce246a009413f).

- [`os\thread\atomic32_spin_unlock`](../../docs/core_catalog/bindings/os.lm2#L9048)

  **Форма вызова:**

  ```lm2
  os\thread\gb\atomic32_spin_unlock(a := input_a)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gb.h:885](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L885)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_cca08a858992820d).

- [`os\thread\atomic64_spin_lock`](../../docs/core_catalog/bindings/os.lm2#L9256)

  **Форма вызова:**

  ```lm2
  os\thread\gb\atomic64_spin_lock(a := input_a; time_out := input_time_out)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gb.h:896](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L896)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_8beaceeb143944d7).

- [`os\thread\atomic64_spin_unlock`](../../docs/core_catalog/bindings/os.lm2#L9076)

  **Форма вызова:**

  ```lm2
  os\thread\gb\atomic64_spin_unlock(a := input_a)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gb.h:897](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L897)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_d4137e44e85e2ae6).

- [`os\thread\atomic_ptr_spin_lock`](../../docs/core_catalog/bindings/os.lm2#L9268)

  **Форма вызова:**

  ```lm2
  os\thread\gb\atomic_ptr_spin_lock(a := input_a; time_out := input_time_out)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gb.h:908](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L908)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_96894ad2f3b9357d).

- [`os\thread\atomic_ptr_spin_unlock`](../../docs/core_catalog/bindings/os.lm2#L9104)

  **Форма вызова:**

  ```lm2
  os\thread\gb\atomic_ptr_spin_unlock(a := input_a)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gb.h:909](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L909)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_3f97887e05c08afc).

- [`os\thread\cute_lock`](../../docs/core_catalog/bindings/os.lm2#L8802)

  Возвращает 1 в случае успеха, в противном случае — ноль.

  **Форма вызова:**

  ```lm2
  os\thread\cute_sync\cute_lock(mutex := input_mutex)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cute_sync.h:82](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L82) · [cute_sync.h:85](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L85)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_sync.ru.md#method-capi_5f88c2dd009e6783).

- [`os\thread\cute_read_lock`](../../docs/core_catalog/bindings/os.lm2#L8832)

  lock для чтения. Допускается одновременное использование нескольких читателей.

  **Форма вызова:**

  ```lm2
  os\thread\cute_sync\cute_read_lock(rw := input_rw)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cute_sync.h:239](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L239) · [cute_sync.h:242](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L242)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_sync.ru.md#method-capi_2f396e4c4b5f2d11).

- [`os\thread\cute_read_unlock`](../../docs/core_catalog/bindings/os.lm2#L8838)

  Отменяет одиночный вызов `cute_read_lock`.

  **Форма вызова:**

  ```lm2
  os\thread\cute_sync\cute_read_unlock(rw := input_rw)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cute_sync.h:244](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L244) · [cute_sync.h:247](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L247)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_sync.ru.md#method-capi_3e88166780ee8498).

- [`os\thread\cute_trylock`](../../docs/core_catalog/bindings/os.lm2#L8808)

  Пытается заблокировать mutex без lock. Возвращает единицу, если была получена lock, в противном случае возвращает ноль.

  **Форма вызова:**

  ```lm2
  os\thread\cute_sync\cute_trylock(mutex := input_mutex)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cute_sync.h:92](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L92) · [cute_sync.h:96](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L96)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_sync.ru.md#method-capi_54d4465b6ed2b8a7).

- [`os\thread\cute_unlock`](../../docs/core_catalog/bindings/os.lm2#L8814)

  Возвращает 1 в случае успеха, в противном случае — ноль.

  **Форма вызова:**

  ```lm2
  os\thread\cute_sync\cute_unlock(mutex := input_mutex)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cute_sync.h:87](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L87) · [cute_sync.h:90](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L90)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_sync.ru.md#method-capi_8a6f831c599e07f8).

- [`os\thread\cute_write_lock`](../../docs/core_catalog/bindings/os.lm2#L8850)

  Замки для записи. При lock записи может присутствовать только один писатель и ни один читатель.

  **Форма вызова:**

  ```lm2
  os\thread\cute_sync\cute_write_lock(rw := input_rw)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cute_sync.h:249](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L249) · [cute_sync.h:255](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L255)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_sync.ru.md#method-capi_daaa4b874469aac3).

- [`os\thread\cute_write_unlock`](../../docs/core_catalog/bindings/os.lm2#L8856)

  Отменяет одиночный вызов `cute_write_lock`.

  **Форма вызова:**

  ```lm2
  os\thread\cute_sync\cute_write_unlock(rw := input_rw)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cute_sync.h:257](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L257) · [cute_sync.h:260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L260)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_sync.ru.md#method-capi_99ea10d80d5e2f0a).

#### Чтение состояния и параметров

`mutex` — APR global `mutex`; результат сообщает имя используемого механизма.

- [`os\thread\global_mutex_name`](../../docs/core_catalog/bindings/os.lm2#L7903)

  Получите имя механизма mutex, поскольку оно относится к фактическому method, используемому для базового apr_proc_mutex_t.

  **Форма вызова:**

  ```lm2
  os\thread\apr\global_mutex_name(mutex := input_mutex)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_global_mutex.h:149](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_global_mutex.h#L149) · [apr_global_mutex.h:154](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_global_mutex.h#L154)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_e700231df22454ca).

### Однократная подготовка

Эти операции согласуют выполнение общей подготовки между участниками.

`state` — SDL_InitState, разделяемый между потоками. ShouldInit/ShouldQuit выбирает поток для перехода; SetInitialized записывает итог в соответствии с `initialized`.

- [`os\thread\SetInitialized`](../../docs/core_catalog/bindings/os.lm2#L9838)

  Завершите переход состояния инициализации.

  **Форма вызова:**

  ```lm2
  os\thread\sdl\SetInitialized(state := input_state; initialized := input_initialized)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_mutex.h:1090](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mutex.h#L1090) · [SDL_mutex.h:1107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mutex.h#L1107)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b0852243c4c3a0a5).

- [`os\thread\ShouldInit`](../../docs/core_catalog/bindings/os.lm2#L10092)

  Возвращает значение, нужно ли выполнять инициализацию.

  **Результат:** true, если необходимо выполнить инициализацию, в противном случае — false.

  **Форма вызова:**

  ```lm2
  os\thread\sdl\ShouldInit(state := input_state)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_mutex.h:1046](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mutex.h#L1046) · [SDL_mutex.h:1067](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mutex.h#L1067)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0afe37d6128027de).

- [`os\thread\ShouldQuit`](../../docs/core_catalog/bindings/os.lm2#L10099)

  Укажите, следует ли выполнять очистку.

  **Результат:** true, если необходимо выполнить очистку, в противном случае — false.

  **Форма вызова:**

  ```lm2
  os\thread\sdl\ShouldQuit(state := input_state)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_mutex.h:1069](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mutex.h#L1069) · [SDL_mutex.h:1088](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mutex.h#L1088)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2466b8d0bd34e555).

<a id="purpose-conditions"></a>
## Условия, события и semaphore

Условная переменная ждёт изменения состояния, событие сообщает о готовности, а semaphore учитывает разрешения.

### Semaphore и разрешения

Ожидание получает разрешение, а post возвращает разрешение ожидающему участнику.

| Аргументы | Назначение и применение |
| --- | --- |
| `semaphore`, `sem`, `s` | Объект `semaphore` хранит число доступных разрешений; wait забирает одно, post/signal добавляет. |
| `initial_count`, `initial_value`, `count` | Начальное число разрешений и количество, добавляемое multi-post. |
| `timeoutMS` | Предел ожидания SDL в миллисекундах; -1 означает ожидание без предела. |

- [`os\thread\cute_semaphore_create`](../../docs/core_catalog/bindings/os.lm2#L8628)

  Создает semaphore с начальным внутренним значением `initial_count`. Возвращает NULL в случае сбоя.

  **Форма вызова:**

  ```lm2
  os\thread\cute_sync\cute_semaphore_create(initial_count := input_initial_count)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cute_sync.h:123](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L123) · [cute_sync.h:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L127)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_sync.ru.md#method-capi_152910621df72896).

- [`os\thread\cute_semaphore_destroy`](../../docs/core_catalog/bindings/os.lm2#L8894)

  **Форма вызова:**

  ```lm2
  os\thread\cute_sync\cute_semaphore_destroy(semaphore := input_semaphore)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cute_sync.h:148](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L148)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_sync.ru.md#method-capi_68cf45f9d492a2f7).

- [`os\thread\cute_semaphore_post`](../../docs/core_catalog/bindings/os.lm2#L8868)

  Автоматически увеличивает значение semaphore, а затем пробуждает спящий thread. Возвращает 1 в случае успеха, в противном случае — ноль.

  **Форма вызова:**

  ```lm2
  os\thread\cute_sync\cute_semaphore_post(semaphore := input_semaphore)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cute_sync.h:129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L129) · [cute_sync.h:133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L133)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_sync.ru.md#method-capi_2cbf2cb43b92c277).

- [`os\thread\cute_semaphore_try`](../../docs/core_catalog/bindings/os.lm2#L8874)

  Неблокирующая версия `cute_semaphore_wait`. Возвращает 1 в случае успеха, в противном случае — ноль.

  **Форма вызова:**

  ```lm2
  os\thread\cute_sync\cute_semaphore_try(semaphore := input_semaphore)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cute_sync.h:135](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L135) · [cute_sync.h:139](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L139)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_sync.ru.md#method-capi_324231e1dc372afe).

- [`os\thread\cute_semaphore_value`](../../docs/core_catalog/bindings/os.lm2#L8879)

  **Форма вызова:**

  ```lm2
  os\thread\cute_sync\cute_semaphore_value(semaphore := input_semaphore)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cute_sync.h:147](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L147)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_sync.ru.md#method-capi_03970cc22bab7d03).

- [`os\thread\cute_semaphore_wait`](../../docs/core_catalog/bindings/os.lm2#L8886)

  Приостанавливает выполнение вызывающего thread, если значение semaphore не является положительным. После этого значение будет уменьшаться атомарно. Возвращает 1 в случае успеха, в противном случае — ноль.

  **Форма вызова:**

  ```lm2
  os\thread\cute_sync\cute_semaphore_wait(semaphore := input_semaphore)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cute_sync.h:141](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L141) · [cute_sync.h:146](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L146)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_sync.ru.md#method-capi_f3cbf45c69d469f5).

- [`os\thread\semaphore_destroy`](../../docs/core_catalog/bindings/os.lm2#L9439)

  **Форма вызова:**

  ```lm2
  os\thread\gb\semaphore_destroy(s := input_s)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gb.h:931](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L931)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_6e4bce6607e93e86).

- [`os\thread\semaphore_init`](../../docs/core_catalog/bindings/os.lm2#L9444)

  **Форма вызова:**

  ```lm2
  os\thread\gb\semaphore_init(s := input_s)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gb.h:930](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L930)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_37afd6d717e2731f).

- [`os\thread\semaphore_post`](../../docs/core_catalog/bindings/os.lm2#L9338)

  **Форма вызова:**

  ```lm2
  os\thread\gb\semaphore_post(s := input_s; count := input_count)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gb.h:932](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L932)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_dfc83f70788bb116).

- [`os\thread\semaphore_release`](../../docs/core_catalog/bindings/os.lm2#L9449)

  **Форма вызова:**

  ```lm2
  os\thread\gb\semaphore_release(s := input_s)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gb.h:933](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L933)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_8dd71df9615edfa2).

- [`os\thread\semaphore_wait`](../../docs/core_catalog/bindings/os.lm2#L9454)

  **Форма вызова:**

  ```lm2
  os\thread\gb\semaphore_wait(s := input_s)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gb.h:934](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L934)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_06de2943195fe284).

- [`os\thread\CreateSemaphore`](../../docs/core_catalog/bindings/os.lm2#L9646)

  Создайте semaphore.

  **Результат:** новый semaphore или NULL при сбое; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова:**

  ```lm2
  os\thread\sdl\CreateSemaphore(initial_value := input_initial_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_mutex.h:686](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mutex.h#L686) · [SDL_mutex.h:710](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mutex.h#L710)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_70673d9b11c5de0b).

- [`os\thread\DestroySemaphore`](../../docs/core_catalog/bindings/os.lm2#L10249)

  Уничтожить semaphore.

  **Форма вызова:**

  ```lm2
  os\thread\sdl\DestroySemaphore(sem := input_sem)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_mutex.h:712](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mutex.h#L712) · [SDL_mutex.h:726](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mutex.h#L726)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_907a6d8ed3685f7d).

- [`os\thread\GetSemaphoreValue`](../../docs/core_catalog/bindings/os.lm2#L10229)

  Получить текущее значение semaphore.

  **Результат:** текущее значение semaphore.

  **Форма вызова:**

  ```lm2
  os\thread\sdl\GetSemaphoreValue(sem := input_sem)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_syssem.c:98](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/thread/ps2/SDL_syssem.c#L98) · [SDL_mutex.h:808](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mutex.h#L808)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e5b02904cbe3ee3f).

- [`os\thread\SignalSemaphore`](../../docs/core_catalog/bindings/os.lm2#L10255)

  Атомарно увеличивайте значение semaphore и пробуждайте ожидающие thread.

  **Форма вызова:**

  ```lm2
  os\thread\sdl\SignalSemaphore(sem := input_sem)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_mutex.h:793](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mutex.h#L793) · [SDL_mutex.h:806](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mutex.h#L806)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c5a48287c1db4b1e).

- [`os\thread\TryWaitSemaphore`](../../docs/core_catalog/bindings/os.lm2#L10240)

  Посмотрите, имеет ли semaphore положительное значение, и уменьшите его, если оно есть.

  **Результат:** true, если ожидание успешно, и false, если ожидание будет заблокировано.

  **Форма вызова:**

  ```lm2
  os\thread\sdl\TryWaitSemaphore(sem := input_sem)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_mutex.h:750](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mutex.h#L750) · [SDL_mutex.h:769](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mutex.h#L769)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8cfdb17f4d01142f).

- [`os\thread\WaitSemaphore`](../../docs/core_catalog/bindings/os.lm2#L10261)

  Подождите, пока semaphore не примет положительное значение, а затем уменьшите его.

  **Форма вызова:**

  ```lm2
  os\thread\sdl\WaitSemaphore(sem := input_sem)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_mutex.h:728](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mutex.h#L728) · [SDL_mutex.h:748](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mutex.h#L748)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_22468c98da2017cd).

- [`os\thread\WaitSemaphoreTimeout`](../../docs/core_catalog/bindings/os.lm2#L9900)

  Подождите, пока semaphore не примет положительное значение, а затем уменьшите его.

  **Результат:** true, если ожидание прошло успешно, или false, если время ожидания истекло.

  **Форма вызова:**

  ```lm2
  os\thread\sdl\WaitSemaphoreTimeout(sem := input_sem; timeoutMS := input_timeoutMS)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_mutex.h:771](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mutex.h#L771) · [SDL_mutex.h:791](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mutex.h#L791)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_769c7b1d50571927).

### Условные переменные

Ожидание связано с mutex и проверяемым условием; сигнал будит ожидающие потоки.

| Аргументы | Назначение и применение |
| --- | --- |
| `cond`, `cv`, `mutex`, `mtx` | Условная переменная связана с проверяемым состоянием под `mutex`. Wait вызывается с захваченным `mutex`, освобождает его на время ожидания и захватывает снова перед возвратом. |
| `timeout`, `timeoutMS`, `ts`, `pool` | APR `timeout` — относительные микросекунды; SDL `timeoutMS` — миллисекунды (-1 без предела); `cnd_timedwait` `ts` — абсолютный UTC срок. `pool` владеет условной переменной APR. |

- [`os\thread\thread_cond_broadcast`](../../docs/core_catalog/bindings/os.lm2#L7997)

  Сигнализирует о блокировке всех thread по данной условной переменной. Затем каждый thread, о котором поступил сигнал, должен проснуться и получить соответствующий mutex. Это будет происходить серийно. Если ни один thread не ожидает условной переменной, ничего не происходит.

  **Форма вызова:**

  ```lm2
  os\thread\apr\thread_cond_broadcast(cond := input_cond)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_thread_cond.h:110](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_cond.h#L110) · [apr_thread_cond.h:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_cond.h#L117)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_4a4f0d687a25bb69).

- [`os\thread\thread_cond_create`](../../docs/core_catalog/bindings/os.lm2#L7707)

  Создайте и инициализируйте переменную условия, которую можно использовать для сигнализации и планирования thread в одном процессе.

  **Форма вызова:**

  ```lm2
  os\thread\apr\thread_cond_create(cond := input_cond; pool := input_pool)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_thread_cond.h:52](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_cond.h#L52) · [apr_thread_cond.h:59](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_cond.h#L59)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_658f656c34840ce4).

- [`os\thread\thread_cond_destroy`](../../docs/core_catalog/bindings/os.lm2#L8003)

  Уничтожьте переменную условия и освободите связанную с ней memory.

  **Форма вызова:**

  ```lm2
  os\thread\apr\thread_cond_destroy(cond := input_cond)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_thread_cond.h:119](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_cond.h#L119) · [apr_thread_cond.h:123](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_cond.h#L123)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_9ad0c362b679e0a7).

- [`os\thread\thread_cond_signal`](../../docs/core_catalog/bindings/os.lm2#L8011)

  Сигнализирует об одном thread, если он существует, который блокируется по данной условной переменной. Затем этот thread должен проснуться и получить соответствующий mutex. Хотя это и не обязательно, но если требуется предсказуемое планирование, этот mutex должен быть заблокирован при вызове этой function. Если ни один thread не ожидает условной переменной, ничего не происходит.

  **Форма вызова:**

  ```lm2
  os\thread\apr\thread_cond_signal(cond := input_cond)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_thread_cond.h:100](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_cond.h#L100) · [apr_thread_cond.h:108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_cond.h#L108)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_5a0176a86e5dc358).

- [`os\thread\thread_cond_timedwait`](../../docs/core_catalog/bindings/os.lm2#L7480)

  Переведите активный вызывающий thread в спящий режим до тех пор, пока не будет получен сигнал о пробуждении или не истечет timeout. Каждая переменная условия должна быть связана с mutex, и этот mutex должен быть заблокирован перед вызовом этой function, иначе поведение будет неопределенным. Когда вызывающий thread переводится в режим сна, данный mutex одновременно освобождается; и когда этот thread просыпается, одновременно снова захватывается lock.

  **Форма вызова:**

  ```lm2
  os\thread\apr\thread_cond_timedwait(cond := input_cond; mutex := input_mutex; timeout := input_timeout)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_thread_cond.h:80](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_cond.h#L80) · [apr_thread_cond.h:96](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_cond.h#L96)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_8dee70d327cfd42e).

- [`os\thread\thread_cond_wait`](../../docs/core_catalog/bindings/os.lm2#L7460)

  Поместите активный вызывающий thread в спящий режим до тех пор, пока не будет получен сигнал о пробуждении. Каждая переменная условия должна быть связана с mutex, и этот mutex должен быть заблокирован перед вызовом этой function, иначе поведение будет неопределенным. Когда вызывающий thread переводится в режим сна, данный mutex одновременно освобождается; и когда этот thread просыпается, одновременно снова захватывается lock. Могут возникнуть ложные пробуждения. До и после каждого вызова ожидания условной переменной вызывающая сторона должна проверить, выполнено ли уже условие.

  **Форма вызова:**

  ```lm2
  os\thread\apr\thread_cond_wait(cond := input_cond; mutex := input_mutex)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_thread_cond.h:62](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_cond.h#L62) · [apr_thread_cond.h:77](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_cond.h#L77)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_bf894035f4d34ff3).

- [`os\thread\cnd_broadcast`](../../docs/core_catalog/bindings/os.lm2#L10708)

  Передача условной переменной. Разблокирует все thread, заблокированные для данной условной переменной во время вызова. Если во время вызова ни один thread не заблокирован для условной переменной, function ничего не делает и возвращает успех.

  **Результат:** `thrd_success` в случае успеха или `thrd_error`, если запрос не может быть выполнен.

  **Форма вызова:**

  ```lm2
  os\thread\tinycthread\cnd_broadcast(cond := input_cond)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tinycthread.h:271](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L271) · [tinycthread.h:279](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L279)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_tinycthread.ru.md#method-capi_29328a620c741055).

- [`os\thread\cnd_destroy`](../../docs/core_catalog/bindings/os.lm2#L10733)

  Освободите все ресурсы, используемые данной условной переменной.

  **Форма вызова:**

  ```lm2
  os\thread\tinycthread\cnd_destroy(cond := input_cond)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tinycthread.h:256](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L256) · [tinycthread.h:259](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L259)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_tinycthread.ru.md#method-capi_d840eefd9d5ec224).

- [`os\thread\cnd_init`](../../docs/core_catalog/bindings/os.lm2#L10715)

  Создайте object переменной условия.

  **Результат:** `thrd_success` в случае успеха или `thrd_error`, если запрос не может быть выполнен.

  **Форма вызова:**

  ```lm2
  os\thread\tinycthread\cnd_init(cond := input_cond)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tinycthread.h:249](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L249) · [tinycthread.h:254](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L254)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_tinycthread.ru.md#method-capi_2276719ae21a476a).

- [`os\thread\cnd_signal`](../../docs/core_catalog/bindings/os.lm2#L10724)

  Подайте сигнал об условной переменной. Разблокирует один из thread, заблокированных для данной условной переменной во время вызова. Если во время вызова ни один thread не заблокирован для условной переменной, function ничего не делает и возвращает успех.

  **Результат:** `thrd_success` в случае успеха или `thrd_error`, если запрос не может быть выполнен.

  **Форма вызова:**

  ```lm2
  os\thread\tinycthread\cnd_signal(cond := input_cond)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tinycthread.h:261](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L261) · [tinycthread.h:269](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L269)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_tinycthread.ru.md#method-capi_f98b5b27791c87b1).

- [`os\thread\cnd_timedwait`](../../docs/core_catalog/bindings/os.lm2#L10614)

  Подождите, пока условная переменная не станет сигнализированной. function атомарно разблокирует данный mutex и пытается заблокировать его до тех пор, пока данная условная переменная не будет сигнализирована вызовом cnd_signal или cnd_broadcast, или до истечения указанного времени. Когда вызывающий thread разблокируется, он блокирует mutex перед возвратом. thrd_error, если запрос не может быть удовлетворен.

  **Результат:** `thrd_success` в случае успеха или `thrd_timeout`, если время, указанное в вызове, было достигнуто без получения запрошенного ресурса, или

  **Форма вызова:**

  ```lm2
  os\thread\tinycthread\cnd_timedwait(cond := input_cond; mtx := input_mtx; ts := input_ts)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tinycthread.h:293](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L293) · [tinycthread.h:305](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L305)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_tinycthread.ru.md#method-capi_6cd86149e05ecfa6).

- [`os\thread\cnd_wait`](../../docs/core_catalog/bindings/os.lm2#L10595)

  Подождите, пока условная переменная не станет сигнализированной. function атомарно разблокирует данный mutex и пытается заблокировать его до тех пор, пока данная условная переменная не будет сигнализирована вызовом cnd_signal или cnd_broadcast. Когда вызывающий thread разблокируется, он блокирует mutex перед возвратом.

  **Результат:** `thrd_success` в случае успеха или `thrd_error`, если запрос не может быть выполнен.

  **Форма вызова:**

  ```lm2
  os\thread\tinycthread\cnd_wait(cond := input_cond; mtx := input_mtx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tinycthread.h:281](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L281) · [tinycthread.h:291](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L291)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_tinycthread.ru.md#method-capi_7940997da910fc59).

- [`os\thread\BroadcastCondition`](../../docs/core_catalog/bindings/os.lm2#L10068)

  Перезапустите все thread, ожидающие условной переменной.

  **Форма вызова:**

  ```lm2
  os\thread\sdl\BroadcastCondition(cond := input_cond)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_syscond.c:87](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/thread/pthread/SDL_syscond.c#L87) · [SDL_mutex.h:889](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mutex.h#L889)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_51d43ee2819bc7ea).

- [`os\thread\CreateCondition`](../../docs/core_catalog/bindings/os.lm2#L9982)

  Создайте переменную условия.

  **Результат:** новая переменная условия или NULL в случае сбоя; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова:**

  ```lm2
  os\thread\sdl\CreateCondition()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [SDL_syscond.c:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/thread/pthread/SDL_syscond.c#L42) · [SDL_mutex.h:843](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mutex.h#L843)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_90b9fa30a63ee1ff).

- [`os\thread\DestroyCondition`](../../docs/core_catalog/bindings/os.lm2#L10074)

  Уничтожьте переменную условия.

  **Форма вызова:**

  ```lm2
  os\thread\sdl\DestroyCondition(cond := input_cond)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_syscond.c:68](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/thread/pthread/SDL_syscond.c#L68) · [SDL_mutex.h:861](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mutex.h#L861)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2c9d9f8443a7194c).

- [`os\thread\SignalCondition`](../../docs/core_catalog/bindings/os.lm2#L10080)

  Перезапустите один из thread, ожидающих условной переменной.

  **Форма вызова:**

  ```lm2
  os\thread\sdl\SignalCondition(cond := input_cond)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_syscond.c:77](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/thread/pthread/SDL_syscond.c#L77) · [SDL_mutex.h:874](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mutex.h#L874)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_290864872afa3197).

- [`os\thread\WaitCondition`](../../docs/core_catalog/bindings/os.lm2#L9810)

  Подождите, пока не будет сигнализирована условная переменная.

  **Форма вызова:**

  ```lm2
  os\thread\sdl\WaitCondition(cond := input_cond; mutex := input_mutex)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_mutex.h:904](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mutex.h#L904) · [SDL_mutex.h:930](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mutex.h#L930)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2445621af938320e).

- [`os\thread\WaitConditionTimeout`](../../docs/core_catalog/bindings/os.lm2#L9826)

  Подождите, пока не будет сигнализирована условная переменная или не пройдет определенное время.

  **Результат:** true, если переменная условия сигнализируется, false, если условие не сигнализируется в течение отведенного времени.

  **Форма вызова:**

  ```lm2
  os\thread\sdl\WaitConditionTimeout(cond := input_cond; mutex := input_mutex; timeoutMS := input_timeoutMS)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_mutex.h:932](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mutex.h#L932) · [SDL_mutex.h:960](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mutex.h#L960)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6f804628e2256a20).

- [`os\thread\cute_cv_wait`](../../docs/core_catalog/bindings/os.lm2#L8710)

  Размещает thread для ожидания условной переменной. Возвращает 1 в случае успеха, в противном случае — ноль.

  **Форма вызова:**

  ```lm2
  os\thread\cute_sync\cute_cv_wait(cv := input_cv; mutex := input_mutex)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cute_sync.h:116](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L116) · [cute_sync.h:120](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L120)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_sync.ru.md#method-capi_56735de19e06366b).

- [`os\thread\cute_cv_create`](../../docs/core_catalog/bindings/help/bundles_extra_cute_sync.md#method-capi_4db5a852c15c5a59)

  Создает условную переменную, используемую для перевода thread в режим сна или пробуждения.

  **Форма вызова:** Объявление f() в C99 не задаёт требования к argument

  Источник: [cute_sync.h:99](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L99) · [cute_sync.h:102](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L102)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_sync.ru.md#method-capi_4db5a852c15c5a59).

- [`os\thread\cute_cv_destroy`](../../docs/core_catalog/bindings/os.lm2#L8791)

  **Форма вызова:**

  ```lm2
  os\thread\cute_sync\cute_cv_destroy(cv := input_cv)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cute_sync.h:121](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L121)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_sync.ru.md#method-capi_463fce82a5ff5123).

- [`os\thread\cute_cv_wake_all`](../../docs/core_catalog/bindings/os.lm2#L8776)

  Сигнализирует о пробуждении всем спящим thread, ожидающим условной переменной. Возвращает 1 в случае успеха, в противном случае — ноль.

  **Форма вызова:**

  ```lm2
  os\thread\cute_sync\cute_cv_wake_all(cv := input_cv)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cute_sync.h:104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L104) · [cute_sync.h:108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L108)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_sync.ru.md#method-capi_bb4c907529177bf3).

- [`os\thread\cute_cv_wake_one`](../../docs/core_catalog/bindings/os.lm2#L8783)

  Сигнализирует о пробуждении одному thread, ожидающему условной переменной. Возвращает 1 в случае успеха, в противном случае — ноль.

  **Форма вызова:**

  ```lm2
  os\thread\cute_sync\cute_cv_wake_one(cv := input_cv)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cute_sync.h:110](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L110) · [cute_sync.h:114](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L114)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_sync.ru.md#method-capi_8e73aebd5dcff0d1).

<a id="purpose-atomics"></a>
## Атомарные операции

Чтение, запись и compare-and-swap задают неделимые действия над одной выбранной переменной.

### Атомарное чтение и изменение

Каждая операция определяет одно неделимое действие над выбранной переменной.

| Аргументы | Назначение и применение |
| --- | --- |
| `a`, `mem`, `p`, `atomic` | Адрес атомарного значения: целого соответствующей ширины либо указателя. |
| `v`, `val`, `value`, `addend`, `operand` | Новое значение для store/exchange либо операнд add/bitwise операции. |
| `oldval`, `newval`, `with`, `cmp`, `expected`, `desired` | Compare-exchange сравнивает старое значение с `expected`/`cmp`/`oldval` и при совпадении записывает `desired`/`with`/`newval`; форму результата определяет конкретная функция. |

- [`os\thread\AddAtomicInt`](../../docs/core_catalog/bindings/os.lm2#L9730)

  Добавьте к atomic переменной.

  **Результат:** предыдущее значение atomic переменной.

  **Форма вызова:**

  ```lm2
  os\thread\sdl\AddAtomicInt(a := input_a; v := input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_atomic.h:464](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_atomic.h#L464) · [SDL_atomic.h:483](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_atomic.h#L483)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_cb97dedcb980c32f).

- [`os\thread\AddAtomicU32`](../../docs/core_catalog/bindings/os.lm2#L9798)

  Добавьте к atomic переменной.

  **Результат:** предыдущее значение atomic переменной.

  **Форма вызова:**

  ```lm2
  os\thread\sdl\AddAtomicU32(a := input_a; v := input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_atomic.h:609](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_atomic.h#L609) · [SDL_atomic.h:625](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_atomic.h#L625)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_56490eb1c5919abd).

- [`os\thread\CompareAndSwapAtomicInt`](../../docs/core_catalog/bindings/os.lm2#L9754)

  Установите для atomic переменной новое значение, если в данный момент это старое значение.

  **Результат:** true, если была установлена atomic переменная, в противном случае — false.

  **Форма вызова:**

  ```lm2
  os\thread\sdl\CompareAndSwapAtomicInt(a := input_a; oldval := input_oldval; newval := input_newval)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_atomic.h:407](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_atomic.h#L407) · [SDL_atomic.h:425](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_atomic.h#L425)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_38e33d8ac808dfd2).

- [`os\thread\CompareAndSwapAtomicPointer`](../../docs/core_catalog/bindings/os.lm2#L9961)

  Установите pointer на новое значение, если в данный момент это старое значение.

  **Результат:** true, если pointer был установлен, в противном случае — false.

  **Форма вызова:**

  ```lm2
  os\thread\sdl\CompareAndSwapAtomicPointer(a := input_a; oldval := input_oldval; newval := input_newval)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_atomic.h:627](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_atomic.h#L627) · [SDL_atomic.h:646](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_atomic.h#L646)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_92aa93bb85b8e233).

- [`os\thread\CompareAndSwapAtomicU32`](../../docs/core_catalog/bindings/os.lm2#L9784)

  Установите для atomic переменной новое значение, если в данный момент это старое значение.

  **Результат:** true, если была установлена atomic переменная, в противном случае — false.

  **Форма вызова:**

  ```lm2
  os\thread\sdl\CompareAndSwapAtomicU32(a := input_a; oldval := input_oldval; newval := input_newval)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_atomic.h:552](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_atomic.h#L552) · [SDL_atomic.h:570](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_atomic.h#L570)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_42542b04429833fc).

- [`os\thread\GetAtomicInt`](../../docs/core_catalog/bindings/os.lm2#L10046)

  Получить значение atomic переменной.

  **Результат:** текущее значение atomic переменной.

  **Форма вызова:**

  ```lm2
  os\thread\sdl\GetAtomicInt(a := input_a)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_atomic.h:447](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_atomic.h#L447) · [SDL_atomic.h:462](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_atomic.h#L462)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b5ec763bd89dae5b).

- [`os\thread\GetAtomicPointer`](../../docs/core_catalog/bindings/os.lm2#L10357)

  Получите значение pointer атомарно.

  **Результат:** текущее значение pointer.

  **Форма вызова:**

  ```lm2
  os\thread\sdl\GetAtomicPointer(a := input_a)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_atomic.h:667](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_atomic.h#L667) · [SDL_atomic.h:683](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_atomic.h#L683)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_bdff7beb77e687bf).

- [`os\thread\GetAtomicU32`](../../docs/core_catalog/bindings/os.lm2#L10058)

  Получить значение atomic переменной.

  **Результат:** текущее значение atomic переменной.

  **Форма вызова:**

  ```lm2
  os\thread\sdl\GetAtomicU32(a := input_a)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_atomic.h:592](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_atomic.h#L592) · [SDL_atomic.h:607](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_atomic.h#L607)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c33266f88aa19205).

- [`os\thread\SetAtomicInt`](../../docs/core_catalog/bindings/os.lm2#L9738)

  Присвойте atomic переменной значение.

  **Результат:** предыдущее значение atomic переменной.

  **Форма вызова:**

  ```lm2
  os\thread\sdl\SetAtomicInt(a := input_a; v := input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_atomic.h:427](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_atomic.h#L427) · [SDL_atomic.h:445](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_atomic.h#L445)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_561dae3913b891a4).

- [`os\thread\SetAtomicPointer`](../../docs/core_catalog/bindings/os.lm2#L9945)

  Установите pointer на значение атомарно.

  **Результат:** предыдущее значение pointer.

  **Форма вызова:**

  ```lm2
  os\thread\sdl\SetAtomicPointer(a := input_a; v := input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_atomic.h:648](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_atomic.h#L648) · [SDL_atomic.h:665](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_atomic.h#L665)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8a28119b5d0cc3af).

- [`os\thread\SetAtomicU32`](../../docs/core_catalog/bindings/os.lm2#L9768)

  Присвойте atomic переменной значение.

  **Результат:** предыдущее значение atomic переменной.

  **Форма вызова:**

  ```lm2
  os\thread\sdl\SetAtomicU32(a := input_a; v := input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_atomic.h:572](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_atomic.h#L572) · [SDL_atomic.h:590](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_atomic.h#L590)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e5a52a5bf9d4c404).

- [`os\thread\atomic_add32`](../../docs/core_catalog/bindings/os.lm2#L6899)

  атомарно добавить 'val' к apr_uint32_t

  **Результат:** старое значение, указанное в памяти

  **Форма вызова:**

  ```lm2
  os\thread\apr\atomic_add32(mem := input_mem; val := input_val)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_atomic.h:68](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_atomic.h#L68) · [apr_atomic.h:74](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_atomic.h#L74)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_77f1eca4c5ef643e).

- [`os\thread\atomic_add64`](../../docs/core_catalog/bindings/os.lm2#L6955)

  атомарно добавить 'val' к apr_uint64_t

  **Результат:** старое значение, указанное в памяти

  **Форма вызова:**

  ```lm2
  os\thread\apr\atomic_add64(mem := input_mem; val := input_val)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_atomic.h:135](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_atomic.h#L135) · [apr_atomic.h:141](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_atomic.h#L141)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_3b69c55fe7ebdd1a).

- [`os\thread\atomic_cas32`](../../docs/core_catalog/bindings/os.lm2#L6885)

  сравните значение apr_uint32_t со значением 'cmp'. Если они одинаковые, замените значение на 'with'.

  **Результат:** старое значение *mem

  **Форма вызова:**

  ```lm2
  os\thread\apr\atomic_cas32(mem := input_mem; with := input_with; cmp := input_cmp)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_atomic.h:97](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_atomic.h#L97) · [apr_atomic.h:105](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_atomic.h#L105)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_12665e4fc12cd068).

- [`os\thread\atomic_cas64`](../../docs/core_catalog/bindings/os.lm2#L6941)

  сравните значение apr_uint64_t со значением 'cmp'. Если они одинаковые, замените значение на 'with'.

  **Результат:** старое значение *mem

  **Форма вызова:**

  ```lm2
  os\thread\apr\atomic_cas64(mem := input_mem; with := input_with; cmp := input_cmp)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_atomic.h:164](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_atomic.h#L164) · [apr_atomic.h:172](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_atomic.h#L172)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_c1c7ee2bd6f657a8).

- [`os\thread\atomic_casptr`](../../docs/core_catalog/bindings/os.lm2#L7011)

  сравните значение pointer с cmp. Если они одинаковые, замените значение на 'with'.

  **Результат:** старое значение pointer

  **Форма вызова:**

  ```lm2
  os\thread\apr\atomic_casptr(mem := input_mem; with := input_with; cmp := input_cmp)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_atomic.h:183](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_atomic.h#L183) · [apr_atomic.h:191](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_atomic.h#L191)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_87f87f4135af563a).

- [`os\thread\atomic_dec32`](../../docs/core_catalog/bindings/os.lm2#L6737)

  атомарно уменьшить apr_uint32_t на 1

  **Результат:** ноль, если значение становится нулевым при уменьшении, в противном случае ненулевое значение

  **Форма вызова:**

  ```lm2
  os\thread\apr\atomic_dec32(mem := input_mem)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_atomic.h:90](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_atomic.h#L90) · [apr_atomic.h:95](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_atomic.h#L95)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_20ae26dad1f950e0).

- [`os\thread\atomic_dec64`](../../docs/core_catalog/bindings/os.lm2#L6766)

  атомарно уменьшить apr_uint64_t на 1

  **Результат:** ноль, если значение становится нулевым при уменьшении, в противном случае ненулевое значение

  **Форма вызова:**

  ```lm2
  os\thread\apr\atomic_dec64(mem := input_mem)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_atomic.h:157](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_atomic.h#L157) · [apr_atomic.h:162](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_atomic.h#L162)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_cb0cbd1745c47af9).

- [`os\thread\atomic_inc32`](../../docs/core_catalog/bindings/os.lm2#L6720)

  атомарно увеличить apr_uint32_t на 1

  **Результат:** старое значение, указанное в памяти

  **Форма вызова:**

  ```lm2
  os\thread\apr\atomic_inc32(mem := input_mem)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_atomic.h:83](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_atomic.h#L83) · [apr_atomic.h:88](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_atomic.h#L88)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_87c940f161b9501b).

- [`os\thread\atomic_inc64`](../../docs/core_catalog/bindings/os.lm2#L6749)

  атомарно увеличить apr_uint64_t на 1

  **Результат:** старое значение, указанное в памяти

  **Форма вызова:**

  ```lm2
  os\thread\apr\atomic_inc64(mem := input_mem)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_atomic.h:150](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_atomic.h#L150) · [apr_atomic.h:155](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_atomic.h#L155)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_62b5b2b442cea557).

- [`os\thread\atomic_init`](../../docs/core_catalog/bindings/os.lm2#L7916)

  эта function требуется на некоторых платформах для инициализации внутренних structure atomic операции. Программам не нужно вызывать ее напрямую. APR автоматически вызовет это из apr_initialize().

  **Результат:** APR_SUCCESS при успешном завершении

  **Форма вызова:**

  ```lm2
  os\thread\apr\atomic_init(p := input_p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_atomic.h:38](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_atomic.h#L38) · [apr_atomic.h:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_atomic.h#L47)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_2404a740fc7b054d).

- [`os\thread\atomic_read32`](../../docs/core_catalog/bindings/os.lm2#L6726)

  атомарно прочитать apr_uint32_t из memory

  **Форма вызова:**

  ```lm2
  os\thread\apr\atomic_read32(mem := input_mem)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_atomic.h:55](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_atomic.h#L55) · [apr_atomic.h:59](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_atomic.h#L59)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_373b08403921b3b5).

- [`os\thread\atomic_read64`](../../docs/core_catalog/bindings/os.lm2#L6755)

  атомарно прочитать apr_uint64_t из memory

  **Форма вызова:**

  ```lm2
  os\thread\apr\atomic_read64(mem := input_mem)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_atomic.h:122](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_atomic.h#L122) · [apr_atomic.h:126](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_atomic.h#L126)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_862ad80b30756355).

- [`os\thread\atomic_set32`](../../docs/core_catalog/bindings/os.lm2#L6918)

  атомарно установить apr_uint32_t в memory

  **Форма вызова:**

  ```lm2
  os\thread\apr\atomic_set32(mem := input_mem; val := input_val)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_atomic.h:61](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_atomic.h#L61) · [apr_atomic.h:66](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_atomic.h#L66)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_39316844b3acdee7).

- [`os\thread\atomic_set64`](../../docs/core_catalog/bindings/os.lm2#L6974)

  атомарно установить apr_uint64_t в memory

  **Форма вызова:**

  ```lm2
  os\thread\apr\atomic_set64(mem := input_mem; val := input_val)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_atomic.h:128](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_atomic.h#L128) · [apr_atomic.h:133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_atomic.h#L133)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_0d093b8e71723400).

- [`os\thread\atomic_sub32`](../../docs/core_catalog/bindings/os.lm2#L6925)

  атомарно вычесть 'val' из apr_uint32_t

  **Форма вызова:**

  ```lm2
  os\thread\apr\atomic_sub32(mem := input_mem; val := input_val)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_atomic.h:76](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_atomic.h#L76) · [apr_atomic.h:81](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_atomic.h#L81)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_00b136861fbc657a).

- [`os\thread\atomic_sub64`](../../docs/core_catalog/bindings/os.lm2#L6981)

  атомарно вычесть 'val' из apr_uint64_t

  **Форма вызова:**

  ```lm2
  os\thread\apr\atomic_sub64(mem := input_mem; val := input_val)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_atomic.h:143](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_atomic.h#L143) · [apr_atomic.h:148](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_atomic.h#L148)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_953ee642f88ce588).

- [`os\thread\atomic_xchg32`](../../docs/core_catalog/bindings/os.lm2#L6907)

  обменять значение apr_uint32_t на 'val'.

  **Результат:** старое значение *mem

  **Форма вызова:**

  ```lm2
  os\thread\apr\atomic_xchg32(mem := input_mem; val := input_val)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_atomic.h:108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_atomic.h#L108) · [apr_atomic.h:114](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_atomic.h#L114)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_4b2ccf03812ad8db).

- [`os\thread\atomic_xchg64`](../../docs/core_catalog/bindings/os.lm2#L6963)

  обменять значение apr_uint64_t на 'val'.

  **Результат:** старое значение *mem

  **Форма вызова:**

  ```lm2
  os\thread\apr\atomic_xchg64(mem := input_mem; val := input_val)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_atomic.h:175](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_atomic.h#L175) · [apr_atomic.h:181](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_atomic.h#L181)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_f12c4351973db402).

- [`os\thread\atomic_xchgptr`](../../docs/core_catalog/bindings/os.lm2#L6995)

  обменяться парой значений pointer

  **Результат:** старое значение pointer

  **Форма вызова:**

  ```lm2
  os\thread\apr\atomic_xchgptr(mem := input_mem; with := input_with)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_atomic.h:193](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_atomic.h#L193) · [apr_atomic.h:199](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_atomic.h#L199)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_0cbd9ff42723f5c9).

- [`os\thread\cute_atomic_add`](../../docs/core_catalog/bindings/os.lm2#L8670)

  Реализация атомики. Используйте реализацию SDL3, если она доступна, в противном случае compiler, подобные WIN32 и GCC, поддерживаются «из коробки».

  **Форма вызова:**

  ```lm2
  os\thread\cute_sync\cute_atomic_add(atomic := input_atomic; addend := input_addend)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cute_sync.h:395](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L395) · [cute_sync.h:190](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L190)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_sync.ru.md#method-capi_3b197b4c8378747a).

- [`os\thread\cute_atomic_cas`](../../docs/core_catalog/bindings/os.lm2#L8697)

  atomic устанавливает `atomic` в `value`, если `expected` равен `atomic`. Возвращает 1 установленного значения, в противном случае — 0.

  **Форма вызова:**

  ```lm2
  os\thread\cute_sync\cute_atomic_cas(atomic := input_atomic; expected := input_expected; value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cute_sync.h:202](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L202) · [cute_sync.h:206](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L206)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_sync.ru.md#method-capi_9b0f17d04a998de7).

- [`os\thread\cute_atomic_get`](../../docs/core_catalog/bindings/os.lm2#L8764)

  atomic извлекает значение по адресу `atomic`.

  **Форма вызова:**

  ```lm2
  os\thread\cute_sync\cute_atomic_get(atomic := input_atomic)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cute_sync.h:197](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L197) · [cute_sync.h:200](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L200)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_sync.ru.md#method-capi_1485a27592554898).

- [`os\thread\cute_atomic_ptr_cas`](../../docs/core_catalog/bindings/os.lm2#L8753)

  atomic устанавливает `atomic` в `value`, если `expected` равен `atomic`. Возвращает 1 установленного значения, в противном случае — 0.

  **Форма вызова:**

  ```lm2
  os\thread\cute_sync\cute_atomic_ptr_cas(atomic := input_atomic; expected := input_expected; value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cute_sync.h:218](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L218) · [cute_sync.h:222](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L222)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_sync.ru.md#method-capi_9a15bfa1eda3f4fa).

- [`os\thread\cute_atomic_ptr_get`](../../docs/core_catalog/bindings/os.lm2#L8961)

  atomic извлекает значение по адресу `atomic`.

  **Форма вызова:**

  ```lm2
  os\thread\cute_sync\cute_atomic_ptr_get(atomic := input_atomic)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cute_sync.h:213](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L213) · [cute_sync.h:216](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L216)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_sync.ru.md#method-capi_0e1dd35e3e87f689).

- [`os\thread\cute_atomic_ptr_set`](../../docs/core_catalog/bindings/os.lm2#L8738)

  atomic устанавливает `value` в `atomic` и возвращает старое значение в `atomic`.

  **Форма вызова:**

  ```lm2
  os\thread\cute_sync\cute_atomic_ptr_set(atomic := input_atomic; value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cute_sync.h:208](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L208) · [cute_sync.h:211](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L211)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_sync.ru.md#method-capi_0110f724f313e669).

- [`os\thread\cute_atomic_set`](../../docs/core_catalog/bindings/os.lm2#L8682)

  atomic устанавливает `value` в `atomic` и возвращает старое значение в `atomic`.

  **Форма вызова:**

  ```lm2
  os\thread\cute_sync\cute_atomic_set(atomic := input_atomic; value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cute_sync.h:192](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L192) · [cute_sync.h:195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L195)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_sync.ru.md#method-capi_fb5c01c55b8ba325).

- [`os\thread\atomic32_compare_exchange`](../../docs/core_catalog/bindings/os.lm2#L9173)

  **Форма вызова:**

  ```lm2
  os\thread\gb\atomic32_compare_exchange(a := input_a; expected := input_expected; desired := input_desired)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gb.h:879](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L879)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_f54f4e32384c5fad).

- [`os\thread\atomic32_exchanged`](../../docs/core_catalog/bindings/os.lm2#L9126)

  **Форма вызова:**

  ```lm2
  os\thread\gb\atomic32_exchanged(a := input_a; desired := input_desired)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gb.h:880](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L880)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_e5d351c0454c9e63).

- [`os\thread\atomic32_fetch_add`](../../docs/core_catalog/bindings/os.lm2#L9137)

  **Форма вызова:**

  ```lm2
  os\thread\gb\atomic32_fetch_add(a := input_a; operand := input_operand)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gb.h:881](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L881)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_7f67492a8d992893).

- [`os\thread\atomic32_fetch_and`](../../docs/core_catalog/bindings/os.lm2#L9143)

  **Форма вызова:**

  ```lm2
  os\thread\gb\atomic32_fetch_and(a := input_a; operand := input_operand)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gb.h:882](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L882)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_273997d76ed17613).

- [`os\thread\atomic32_fetch_or`](../../docs/core_catalog/bindings/os.lm2#L9149)

  **Форма вызова:**

  ```lm2
  os\thread\gb\atomic32_fetch_or(a := input_a; operand := input_operand)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gb.h:883](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L883)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_b567a624e913d51d).

- [`os\thread\atomic32_load`](../../docs/core_catalog/bindings/os.lm2#L9030)

  **Форма вызова:**

  ```lm2
  os\thread\gb\atomic32_load(a := input_a)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gb.h:877](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L877)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_25b286ffc58179e9).

- [`os\thread\atomic32_store`](../../docs/core_catalog/bindings/os.lm2#L9159)

  **Форма вызова:**

  ```lm2
  os\thread\gb\atomic32_store(a := input_a; value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gb.h:878](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L878)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_d4c1c8a57d9282ec).

- [`os\thread\atomic32_try_acquire_lock`](../../docs/core_catalog/bindings/os.lm2#L9040)

  **Форма вызова:**

  ```lm2
  os\thread\gb\atomic32_try_acquire_lock(a := input_a)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gb.h:886](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L886)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_8314e52a83f37d04).

- [`os\thread\atomic64_compare_exchange`](../../docs/core_catalog/bindings/os.lm2#L9244)

  **Форма вызова:**

  ```lm2
  os\thread\gb\atomic64_compare_exchange(a := input_a; expected := input_expected; desired := input_desired)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gb.h:891](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L891)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_9c6312391a5cbaac).

- [`os\thread\atomic64_exchanged`](../../docs/core_catalog/bindings/os.lm2#L9197)

  **Форма вызова:**

  ```lm2
  os\thread\gb\atomic64_exchanged(a := input_a; desired := input_desired)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gb.h:892](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L892)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_9bdbbb1686a1271b).

- [`os\thread\atomic64_fetch_add`](../../docs/core_catalog/bindings/os.lm2#L9208)

  **Форма вызова:**

  ```lm2
  os\thread\gb\atomic64_fetch_add(a := input_a; operand := input_operand)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gb.h:893](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L893)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_15bb78830ccc624b).

- [`os\thread\atomic64_fetch_and`](../../docs/core_catalog/bindings/os.lm2#L9214)

  **Форма вызова:**

  ```lm2
  os\thread\gb\atomic64_fetch_and(a := input_a; operand := input_operand)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gb.h:894](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L894)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_d21104d9bec842c5).

- [`os\thread\atomic64_fetch_or`](../../docs/core_catalog/bindings/os.lm2#L9220)

  **Форма вызова:**

  ```lm2
  os\thread\gb\atomic64_fetch_or(a := input_a; operand := input_operand)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gb.h:895](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L895)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_cd623e8bffdeb63b).

- [`os\thread\atomic64_load`](../../docs/core_catalog/bindings/os.lm2#L9058)

  **Форма вызова:**

  ```lm2
  os\thread\gb\atomic64_load(a := input_a)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gb.h:889](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L889)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_9056b3ea06998072).

- [`os\thread\atomic64_store`](../../docs/core_catalog/bindings/os.lm2#L9230)

  **Форма вызова:**

  ```lm2
  os\thread\gb\atomic64_store(a := input_a; value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gb.h:890](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L890)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_5aee15c9092c7c95).

- [`os\thread\atomic64_try_acquire_lock`](../../docs/core_catalog/bindings/os.lm2#L9068)

  **Форма вызова:**

  ```lm2
  os\thread\gb\atomic64_try_acquire_lock(a := input_a)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gb.h:898](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L898)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_2898191b2cc70826).

- [`os\thread\atomic_ptr_compare_exchange`](../../docs/core_catalog/bindings/os.lm2#L9327)

  **Форма вызова:**

  ```lm2
  os\thread\gb\atomic_ptr_compare_exchange(a := input_a; expected := input_expected; desired := input_desired)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gb.h:903](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L903)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_d78092521ca9d8c8).

- [`os\thread\atomic_ptr_exchanged`](../../docs/core_catalog/bindings/os.lm2#L9280)

  **Форма вызова:**

  ```lm2
  os\thread\gb\atomic_ptr_exchanged(a := input_a; desired := input_desired)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gb.h:904](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L904)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_48d13eb9b1d236d8).

- [`os\thread\atomic_ptr_fetch_add`](../../docs/core_catalog/bindings/os.lm2#L9291)

  **Форма вызова:**

  ```lm2
  os\thread\gb\atomic_ptr_fetch_add(a := input_a; operand := input_operand)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gb.h:905](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L905)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_5df121df5b3b34af).

- [`os\thread\atomic_ptr_fetch_and`](../../docs/core_catalog/bindings/os.lm2#L9297)

  **Форма вызова:**

  ```lm2
  os\thread\gb\atomic_ptr_fetch_and(a := input_a; operand := input_operand)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gb.h:906](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L906)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_49f377f870e73f01).

- [`os\thread\atomic_ptr_fetch_or`](../../docs/core_catalog/bindings/os.lm2#L9303)

  **Форма вызова:**

  ```lm2
  os\thread\gb\atomic_ptr_fetch_or(a := input_a; operand := input_operand)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gb.h:907](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L907)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_954be83385c5ec5e).

- [`os\thread\atomic_ptr_load`](../../docs/core_catalog/bindings/os.lm2#L9086)

  **Форма вызова:**

  ```lm2
  os\thread\gb\atomic_ptr_load(a := input_a)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gb.h:901](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L901)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_d5a0368b58d59949).

- [`os\thread\atomic_ptr_store`](../../docs/core_catalog/bindings/os.lm2#L9313)

  **Форма вызова:**

  ```lm2
  os\thread\gb\atomic_ptr_store(a := input_a; value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gb.h:902](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L902)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_317b9eb67565626b).

- [`os\thread\atomic_ptr_try_acquire_lock`](../../docs/core_catalog/bindings/os.lm2#L9096)

  **Форма вызова:**

  ```lm2
  os\thread\gb\atomic_ptr_try_acquire_lock(a := input_a)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gb.h:910](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L910)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_2855f56f3e3b4fa7).

<a id="example-capi_1485a27592554898"></a>
#### Шаблон вызова: `os\thread\cute_atomic_get`

Чтение изолированного атомарного целого, инициализированного значением 42.

Для этого вызова вызывающий код подготавливает значения DATA, описанные ниже. Шаблон использует уже созданные нативные ресурсы и буферы; их время жизни охватывает вызов.

```lm2
Examples:
    usage:
        @c.cute_atomic_int_t: atomic
        return: int
        run:
            return: os\thread\cute_atomic_get(atomic := atomic)
```

Нативные входы этого примера:

| Аргумент | Значение и смысл |
| --- | --- |
| `atomic` | A correctly aligned cute_atomic_int_t initialized by cute_atomic_set to 42; no other thread changes it during this test. |

Условия этого примера:

- Use the selected platform atomic implementation; this value test intentionally starts no threads and acquires no locks.

Проверка ожидает нативный результат: `42`.

[Пример LMX](../../docs/core_catalog/bindings/bundles_extra_cute_sync.help.lm2#L46) · [Проверка LMX](../../docs/core_catalog/bindings/bundles_extra_cute_sync.help.lm2#L59)

Статус исполнения проверок: `NOT_RUN`.

### Барьеры памяти и синхронизации

Барьеры задают порядок наблюдения операций или согласуют продвижение участников по своему контракту.

Явных аргументов нет. Барьеры компилятора и барьеры acquire/release задают соответствующее упорядочивание доступа к памяти; CPU pause служит инструкцией ожидания в цикле активного ожидания.

- [`os\thread\CPUPauseInstruction`](../../docs/core_catalog/bindings/os.lm2#L10010)

  **Форма вызова:**

  ```lm2
  os\thread\sdl\CPUPauseInstruction()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [SDL_atomic.h:371](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_atomic.h#L371)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a21640f0170a488d).

- [`os\thread\CompilerBarrier`](../../docs/core_catalog/bindings/os.lm2#L10022)

  Это верно для всех CPU при использовании GCC или Solaris Studio 12.1+.

  **Форма вызова:**

  ```lm2
  os\thread\sdl\CompilerBarrier()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [SDL_atomic.h:166](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_atomic.h#L166) · [SDL_atomic.h:169](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_atomic.h#L169)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d7513c337714ce3d).

- [`os\thread\MemoryBarrierAcquireFunction`](../../docs/core_catalog/bindings/os.lm2#L10028)

  Вставьте барьер захвата memory (версия function).

  **Форма вызова:**

  ```lm2
  os\thread\sdl\MemoryBarrierAcquireFunction()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [SDL_atomic.h:197](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_atomic.h#L197) · [SDL_atomic.h:215](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_atomic.h#L215)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9adfa9dc19610e4a).

- [`os\thread\MemoryBarrierReleaseFunction`](../../docs/core_catalog/bindings/os.lm2#L10034)

  Вставьте барьер освобождения memory (функциональная версия).

  **Форма вызова:**

  ```lm2
  os\thread\sdl\MemoryBarrierReleaseFunction()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [SDL_atomic.h:177](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_atomic.h#L177) · [SDL_atomic.h:195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_atomic.h#L195)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_fd7683a52daafdda).

<a id="purpose-workers"></a>
## Рабочие очереди и пулы

Очередь сохраняет задания, а рабочие потоки извлекают и выполняют их.

### Согласование этапов работы

Объект синхронизации учитывает участников и завершение текущего этапа.

`s` — gbSync, координирующий достижение этапа потоками; `count` задаёт число участников, после которого этап считается достигнутым.

- [`os\thread\sync_reach_and_wait`](../../docs/core_catalog/bindings/os.lm2#L9482)

  **Форма вызова:**

  ```lm2
  os\thread\gb\sync_reach_and_wait(s := input_s)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gb.h:1015](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1015)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_10442620d7714b1f).

- [`os\thread\sync_destroy`](../../docs/core_catalog/bindings/os.lm2#L9472)

  **Форма вызова:**

  ```lm2
  os\thread\gb\sync_destroy(s := input_s)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gb.h:1011](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1011)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_8068f30f748b3db7).

- [`os\thread\sync_init`](../../docs/core_catalog/bindings/os.lm2#L9477)

  **Форма вызова:**

  ```lm2
  os\thread\gb\sync_init(s := input_s)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gb.h:1010](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1010)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_68cfc9028daf6365).

- [`os\thread\sync_reach`](../../docs/core_catalog/bindings/os.lm2#L9464)

  **Форма вызова:**

  ```lm2
  os\thread\gb\sync_reach(s := input_s)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gb.h:1014](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1014)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_d2e04f9d115524eb).

- [`os\thread\sync_release`](../../docs/core_catalog/bindings/os.lm2#L9487)

  **Форма вызова:**

  ```lm2
  os\thread\gb\sync_release(s := input_s)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gb.h:1013](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1013)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_e4758038f1c0727a).

- [`os\thread\sync_set_target`](../../docs/core_catalog/bindings/os.lm2#L9349)

  **Форма вызова:**

  ```lm2
  os\thread\gb\sync_set_target(s := input_s; count := input_count)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gb.h:1012](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1012)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_ce319e7fecf193c8).

### Очереди работ

Работа помещается в очередь и выполняется рабочими потоками; завершение согласуется с оставшимися заданиями.

| Аргументы | Назначение и применение |
| --- | --- |
| `me`, `pool`, `init_threads`, `max_threads`, `thread_count`, `cnt`, `mem_ctx` | `pool` выбирает очередь работ; init/max/`thread_count` задают число рабочих потоков, APR `pool` или `mem_ctx` — хранение объекта. |
| `func`, `param`, `priority`, `owner`, `time` | Задание — callback `func` с `param`; `priority` задаёт порядок, `owner` помечает задания для групповой отмены. APR schedule `time` — задержка в микросекундах. |
| `timeout`, `thd`, `val` | APR `timeout` — время ожидания свободного потока в микросекундах. `thd` выбирает поток для запроса владельца задания, который записывается через `owner`. `val` — порог числа заданий, после которого создаётся дополнительный рабочий поток. |

- [`os\thread\thread_pool_busy_count`](../../docs/core_catalog/bindings/os.lm2#L8501)

  Получить текущее количество занятых thread

  **Результат:** Количество занятых thread

  **Форма вызова:**

  ```lm2
  os\thread\apr_util\thread_pool_busy_count(me := input_me)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_thread_pool.h:165](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L165) · [apr_thread_pool.h:170](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L170)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_204596c318ad5316).

- [`os\thread\thread_pool_create`](../../docs/core_catalog/bindings/os.lm2#L8480)

  Создать thread pool

  **Результат:** APR_SUCCESS, если thread pool был создан успешно. В противном случае error code.

  **Форма вызова:**

  ```lm2
  os\thread\apr_util\thread_pool_create(me := input_me; init_threads := input_init_threads; max_threads := input_max_threads; pool := input_pool)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_thread_pool.h:66](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L66) · [apr_thread_pool.h:77](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L77)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_bfd9d89b0197d32c).

- [`os\thread\thread_pool_destroy`](../../docs/core_catalog/bindings/os.lm2#L8581)

  Уничтожить thread pool и остановить все thread

  **Результат:** APR_SUCCESS, если все thread остановлены.

  **Форма вызова:**

  ```lm2
  os\thread\apr_util\thread_pool_destroy(me := input_me)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_thread_pool.h:82](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L82) · [apr_thread_pool.h:86](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L86)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_88df12da0f7d12c4).

- [`os\thread\thread_pool_idle_count`](../../docs/core_catalog/bindings/os.lm2#L8508)

  Получить текущее количество простаивающих thread

  **Результат:** Количество простаивающих thread

  **Форма вызова:**

  ```lm2
  os\thread\apr_util\thread_pool_idle_count(me := input_me)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_thread_pool.h:172](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L172) · [apr_thread_pool.h:177](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L177)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_7fdc8f58edf28c2f).

- [`os\thread\thread_pool_idle_max_get`](../../docs/core_catalog/bindings/os.lm2#L8515)

  function доступа для максимального количества простаивающих thread

  **Результат:** Текущее максимальное количество

  **Форма вызова:**

  ```lm2
  os\thread\apr_util\thread_pool_idle_max_get(me := input_me)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_thread_pool.h:221](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L221) · [apr_thread_pool.h:226](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L226)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_c0124367dbcfa6ba).

- [`os\thread\thread_pool_idle_max_set`](../../docs/core_catalog/bindings/os.lm2#L8359)

  function доступа для максимального количества простаивающих thread. Количество текущих простаивающих thread будет уменьшено до нового предела.

  **Результат:** Количество остановленных thread.

  **Форма вызова:**

  ```lm2
  os\thread\apr_util\thread_pool_idle_max_set(me := input_me; cnt := input_cnt)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_thread_pool.h:179](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L179) · [apr_thread_pool.h:186](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L186)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_7dbe38e14bd04a33).

- [`os\thread\thread_pool_idle_wait_get`](../../docs/core_catalog/bindings/os.lm2#L8490)

  **Форма вызова:**

  ```lm2
  os\thread\apr_util\thread_pool_idle_wait_get(me := input_me)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_thread_pool.h:258](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L258)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_711e0dafd1334b8d).

- [`os\thread\thread_pool_idle_wait_set`](../../docs/core_catalog/bindings/os.lm2#L8344)

  **Форма вызова:**

  ```lm2
  os\thread\apr_util\thread_pool_idle_wait_set(me := input_me; timeout := input_timeout)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_thread_pool.h:248](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L248)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_63de5dbbfd2ba162).

- [`os\thread\thread_pool_push`](../../docs/core_catalog/bindings/os.lm2#L8400)

  Запланируйте задачу ниже задач с тем же приоритетом.

  **Результат:** APR_SUCCESS, если задача была запланирована успешно

  **Форма вызова:**

  ```lm2
  os\thread\apr_util\thread_pool_push(me := input_me; func := input_func; param := input_param; priority := input_priority; owner := input_owner)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_thread_pool.h:88](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L88) · [apr_thread_pool.h:97](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L97)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_d53e43e5987cda07).

- [`os\thread\thread_pool_schedule`](../../docs/core_catalog/bindings/os.lm2#L8431)

  Запланируйте запуск задачи после задержки

  **Результат:** APR_SUCCESS, если задача была запланирована успешно

  **Форма вызова:**

  ```lm2
  os\thread\apr_util\thread_pool_schedule(me := input_me; func := input_func; param := input_param; time := input_time; owner := input_owner)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_thread_pool.h:102](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L102) · [apr_thread_pool.h:111](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L111)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_b8f8bbae54ccd615).

- [`os\thread\thread_pool_scheduled_tasks_count`](../../docs/core_catalog/bindings/os.lm2#L8522)

  Получить текущее количество запланированных задач, ожидающих в queue.

  **Результат:** Количество запланированных задач в queue

  **Форма вызова:**

  ```lm2
  os\thread\apr_util\thread_pool_scheduled_tasks_count(me := input_me)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_thread_pool.h:151](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L151) · [apr_thread_pool.h:156](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L156)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_509f92dc1b8e975e).

- [`os\thread\thread_pool_task_owner_get`](../../docs/core_catalog/bindings/os.lm2#L8460)

  Получить владельца задачи, которая в данный момент выполняется thread.

  **Результат:** APR_SUCCESS, если владелец найден успешно

  **Форма вызова:**

  ```lm2
  os\thread\apr_util\thread_pool_task_owner_get(thd := input_thd; owner := input_owner)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_thread_pool.h:283](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L283) · [apr_thread_pool.h:289](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L289)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_5cefbb7a8cf8eed5).

- [`os\thread\thread_pool_tasks_cancel`](../../docs/core_catalog/bindings/os.lm2#L8446)

  Отменить задачи, отправленные владельцем. Если в данный момент выполняется какая-либо задача от владельца, function будет вращаться до тех пор, пока задача не завершится.

  **Результат:** APR_SUCCESS, если задача была успешно отменена

  **Форма вызова:**

  ```lm2
  os\thread\apr_util\thread_pool_tasks_cancel(me := input_me; owner := input_owner)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_thread_pool.h:132](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L132) · [apr_thread_pool.h:141](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L141)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_35a5859698f17857).

- [`os\thread\thread_pool_tasks_count`](../../docs/core_catalog/bindings/os.lm2#L8529)

  Получить текущее количество задач, ожидающих в queue

  **Результат:** Количество задач в queue

  **Форма вызова:**

  ```lm2
  os\thread\apr_util\thread_pool_tasks_count(me := input_me)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_thread_pool.h:144](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L144) · [apr_thread_pool.h:149](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L149)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_f2c3ffecdf6cda05).

- [`os\thread\thread_pool_tasks_high_count`](../../docs/core_catalog/bindings/os.lm2#L8534)

  **Форма вызова:**

  ```lm2
  os\thread\apr_util\thread_pool_tasks_high_count(me := input_me)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_thread_pool.h:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L203)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_b97b7bdca6125821).

- [`os\thread\thread_pool_tasks_run_count`](../../docs/core_catalog/bindings/os.lm2#L8539)

  **Форма вызова:**

  ```lm2
  os\thread\apr_util\thread_pool_tasks_run_count(me := input_me)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_thread_pool.h:195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L195)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_3c84192d1f572ae8).

- [`os\thread\thread_pool_thread_max_get`](../../docs/core_catalog/bindings/os.lm2#L8546)

  function доступа для максимального количества thread

  **Результат:** Текущее максимальное количество

  **Форма вызова:**

  ```lm2
  os\thread\apr_util\thread_pool_thread_max_get(me := input_me)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_thread_pool.h:260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L260) · [apr_thread_pool.h:265](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L265)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_e23172f7a633e45b).

- [`os\thread\thread_pool_thread_max_set`](../../docs/core_catalog/bindings/os.lm2#L8367)

  function доступа для максимального количества thread.

  **Результат:** Исходное максимальное количество thread

  **Форма вызова:**

  ```lm2
  os\thread\apr_util\thread_pool_thread_max_set(me := input_me; cnt := input_cnt)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_thread_pool.h:228](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L228) · [apr_thread_pool.h:234](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L234)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_2d3832a4be273cb2).

- [`os\thread\thread_pool_threads_count`](../../docs/core_catalog/bindings/os.lm2#L8553)

  Получить текущее количество thread

  **Результат:** Общее количество thread

  **Форма вызова:**

  ```lm2
  os\thread\apr_util\thread_pool_threads_count(me := input_me)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_thread_pool.h:158](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L158) · [apr_thread_pool.h:163](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L163)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_d8f0aadb4c652ec3).

- [`os\thread\thread_pool_threads_high_count`](../../docs/core_catalog/bindings/os.lm2#L8558)

  **Форма вызова:**

  ```lm2
  os\thread\apr_util\thread_pool_threads_high_count(me := input_me)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_thread_pool.h:211](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L211)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_419298c4e0b7c3a6).

- [`os\thread\thread_pool_threads_idle_timeout_count`](../../docs/core_catalog/bindings/os.lm2#L8563)

  **Форма вызова:**

  ```lm2
  os\thread\apr_util\thread_pool_threads_idle_timeout_count(me := input_me)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_thread_pool.h:219](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L219)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_5265a2d5e74dc28a).

- [`os\thread\thread_pool_threshold_get`](../../docs/core_catalog/bindings/os.lm2#L8570)

  function доступа к порогу задач в queue для запуска нового thread.

  **Результат:** Текущий порог

  **Форма вызова:**

  ```lm2
  os\thread\apr_util\thread_pool_threshold_get(me := input_me)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_thread_pool.h:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L276) · [apr_thread_pool.h:281](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L281)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_63c46f447c13c4e3).

- [`os\thread\thread_pool_threshold_set`](../../docs/core_catalog/bindings/os.lm2#L8380)

  function доступа к порогу задач в queue для запуска нового thread.

  **Результат:** Исходный порог

  **Форма вызова:**

  ```lm2
  os\thread\apr_util\thread_pool_threshold_set(me := input_me; val := input_val)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_thread_pool.h:267](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L267) · [apr_thread_pool.h:273](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L273)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_0b4b73150f470152).

- [`os\thread\thread_pool_top`](../../docs/core_catalog/bindings/os.lm2#L8411)

  Поставьте задачу выше задач с одинаковым приоритетом.

  **Результат:** APR_SUCCESS, если задача была запланирована успешно

  **Форма вызова:**

  ```lm2
  os\thread\apr_util\thread_pool_top(me := input_me; func := input_func; param := input_param; priority := input_priority; owner := input_owner)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_thread_pool.h:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L117) · [apr_thread_pool.h:126](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L126)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_9af599ef291c5f7b).

- [`os\thread\cute_threadpool_add_task`](../../docs/core_catalog/bindings/os.lm2#L8725)

  Атомарно добавляет одну задачу во внутренний stack задач (порядок FIFO). Задача представлена ​​в виде function pointer `func`, которая работает. `param` передается `func` при запуске задачи.

  **Форма вызова:**

  ```lm2
  os\thread\cute_sync\cute_threadpool_add_task(pool := input_pool; func := input_func; param := input_param)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cute_sync.h:281](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L281) · [cute_sync.h:286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L286)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_sync.ru.md#method-capi_5309bdba957c9aad).

- [`os\thread\cute_threadpool_create`](../../docs/core_catalog/bindings/os.lm2#L8656)

  Создает пул потоков, содержащий `thread_count`, полезный для реализации систем заданий/задач. `mem_ctx` может быть NULL и используется для целей пользовательского распределения.

  **Форма вызова:**

  ```lm2
  os\thread\cute_sync\cute_threadpool_create(thread_count := input_thread_count; mem_ctx := input_mem_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cute_sync.h:269](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L269) · [cute_sync.h:279](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L279)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_sync.ru.md#method-capi_0f6eb245efb585b9).

- [`os\thread\cute_threadpool_destroy`](../../docs/core_catalog/bindings/os.lm2#L8937)

  Очищает все ресурсы, созданные из `cute_threadpool_create`.

  **Форма вызова:**

  ```lm2
  os\thread\cute_sync\cute_threadpool_destroy(pool := input_pool)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cute_sync.h:299](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L299) · [cute_sync.h:302](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L302)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_sync.ru.md#method-capi_c826adbcc3ff62e6).

- [`os\thread\cute_threadpool_kick`](../../docs/core_catalog/bindings/os.lm2#L8943)

  Пробуждает внутренние thread для выполнения задач и немедленно возвращается.

  **Форма вызова:**

  ```lm2
  os\thread\cute_sync\cute_threadpool_kick(pool := input_pool)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cute_sync.h:294](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L294) · [cute_sync.h:297](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L297)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_sync.ru.md#method-capi_7ca1d6785cfa4b14).

- [`os\thread\cute_threadpool_kick_and_wait`](../../docs/core_catalog/bindings/os.lm2#L8950)

  Пробуждает внутренние thread для выполнения задач и ожидает завершения всех задач перед возвратом. Вызывающий thread поможет выполнить доступные задачи во время ожидания.

  **Форма вызова:**

  ```lm2
  os\thread\cute_sync\cute_threadpool_kick_and_wait(pool := input_pool)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cute_sync.h:288](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L288) · [cute_sync.h:292](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L292)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_sync.ru.md#method-capi_892a8321564b6f4c).

<a id="purpose-utilities"></a>
## Процессы и время ожидания

Общие операции запускают процессы, настраивают состояние и управляют ожиданием.

### Создание и завершение процессов

Процесс запускают с аргументами и окружением; отдельные методы читают его потоки и ожидают завершения.

| Аргументы | Назначение и применение |
| --- | --- |
| `args`, `progname`, `env`, `props`, `attr`, `pipe_stdio` | Программа и аргументы командной строки и переменные окружения задают запускаемый процесс; свойства и атрибуты настраивают создание и стандартные потоки. |
| `process`, `proc`, `new_proc`, `pool`, `cont` | Дескриптор выбирает процесс; create/fork заполняет новый дескриптор, APR `pool` владеет им. |
| `in`, `out`, `err`, `child_in`, `parent_in`, `child_out`, `parent_out`, `child_err`, `parent_err`, `write_fd` | Обе стороны pipe передаются отдельно: дескрипторы дочернего процесса становятся стандартными потоками ребёнка, дескрипторы родительского процесса остаются у вызывающего процесса. |
| `exitcode`, `status`, `exitwhy`, `reason`, `waithow`, `how`, `force`, `sig` | Wait получает код завершения и причину завершения; режим выбирает ожидание с блокировкой/без блокировки. Kill получает `force` в SDL либо номер `sig` в APR. |
| `dir`, `username`, `groupname`, `limit`, `what`, `detach`, `daemonize`, `cmd` | Атрибуты задают рабочий каталог, учётную запись, лимиты ресурсов, `detach` и способ запуска команды. |
| `maintenance`, `data`, `ocr`, `errfn`, `perms_set_fn` | Callbacks получают события жизненного цикла/ошибки дочернего процесса или настраивают права доступа; `data` связывает callback с приложением. |
| `new_attr`, `a`, `p`, `addrspace`, `chk`, `password`, `perms` | `new_attr` получает созданные атрибуты процесса; `a`/`p` — APR pools. `addrspace` выбирает отдельное адресное пространство, `chk` включает дополнительные проверки запуска. `password` нужен для входа под заданным пользователем на поддерживающих это платформах; `perms` задаёт права для callback настройки доступа. |
| `datasize`, `block` | `SDL_ReadProcess` записывает в `datasize` длину полученного вывода в байтах. `block` выбирает блокирующее ожидание в `SDL_WaitProcess`. |
| `mutex`, `fname`, `mech`, `timeout` | Отдельное семейство APR process-mutex получает объект `mutex`, необязательный файл блокировки `fname` и механизм `mech`. `timeout` — относительное ожидание в микросекундах; ноль и отрицательное значение означают немедленную попытку. |

- [`os\thread\CreateProcess`](../../docs/core_catalog/bindings/os.lm2#L9716)

  Создайте новый процесс.

  **Результат:** вновь созданный и запущенный процесс или NULL, если процесс не удалось создать.

  **Форма вызова:**

  ```lm2
  os\thread\sdl\CreateProcess(args := input_args; pipe_stdio := input_pipe_stdio)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_process.h:66](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_process.h#L66) · [SDL_process.h:106](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_process.h#L106)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_fd0bfabb5834d5df).

- [`os\thread\CreateProcessWithProperties`](../../docs/core_catalog/bindings/os.lm2#L9610)

  Создайте новый процесс с указанными свойствами.

  **Результат:** вновь созданный и запущенный процесс или NULL, если процесс не удалось создать.

  **Форма вызова:**

  ```lm2
  os\thread\sdl\CreateProcessWithProperties(props := input_props)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_process.h:158](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_process.h#L158) · [SDL_process.h:227](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_process.h#L227)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_385ed41e633741d3).

- [`os\thread\DestroyProcess`](../../docs/core_catalog/bindings/os.lm2#L10171)

  Уничтожить ранее созданный object процесса.

  **Форма вызова:**

  ```lm2
  os\thread\sdl\DestroyProcess(process := input_process)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_process.h:416](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_process.h#L416) · [SDL_process.h:433](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_process.h#L433)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d9d41927ec4d19a4).

- [`os\thread\GetProcessInput`](../../docs/core_catalog/bindings/os.lm2#L10155)

  Получите SDL_IOStream, связанный со стандартным вводом процесса.

  **Результат:** input stream или NULL в случае сбоя; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова:**

  ```lm2
  os\thread\sdl\GetProcessInput(process := input_process)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_process.h:310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_process.h#L310) · [SDL_process.h:334](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_process.h#L334)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_fb04d02478c31de2).

- [`os\thread\GetProcessOutput`](../../docs/core_catalog/bindings/os.lm2#L10162)

  Получите SDL_IOStream, связанный со стандартным выводом процесса.

  **Результат:** output stream или NULL в случае сбоя; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова:**

  ```lm2
  os\thread\sdl\GetProcessOutput(process := input_process)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_process.h:336](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_process.h#L336) · [SDL_process.h:358](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_process.h#L358)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2c62d9bd4545cea2).

- [`os\thread\GetProcessProperties`](../../docs/core_catalog/bindings/os.lm2#L10144)

  Получите свойства, связанные с процессом.

  **Результат:** допустимое свойство ID в случае успеха или 0 в случае неудачи; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова:**

  ```lm2
  os\thread\sdl\GetProcessProperties(process := input_process)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_process.h:242](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_process.h#L242) · [SDL_process.h:271](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_process.h#L271)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_cd088d382b32750b).

- [`os\thread\KillProcess`](../../docs/core_catalog/bindings/os.lm2#L9854)

  Остановить процесс.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова:**

  ```lm2
  os\thread\sdl\KillProcess(process := input_process; force := input_force)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_process.h:360](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_process.h#L360) · [SDL_process.h:381](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_process.h#L381)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3e3ff47f2a17bf3c).

- [`os\thread\ReadProcess`](../../docs/core_catalog/bindings/os.lm2#L9886)

  Прочитайте весь вывод процесса.

  **Результат:** данные или NULL в случае сбоя; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова:**

  ```lm2
  os\thread\sdl\ReadProcess(process := input_process; datasize := input_datasize; exitcode := input_exitcode)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_process.h:279](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_process.h#L279) · [SDL_process.h:308](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_process.h#L308)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d762e8cbef3fd974).

- [`os\thread\pool_note_subprocess`](../../docs/core_catalog/bindings/os.lm2#L7115)

  Зарегистрируйте процесс, который будет завершен при выходе из строя пула.

  **Форма вызова:**

  ```lm2
  os\thread\apr\pool_note_subprocess(a := input_a; proc := input_proc; how := input_how)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_thread_proc.h:787](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L787) · [apr_thread_proc.h:800](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L800)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_64768c8245805e25).

- [`os\thread\proc_create`](../../docs/core_catalog/bindings/os.lm2#L7153)

  Создайте новый процесс и выполните новую программу внутри этого процесса.

  **Форма вызова:**

  ```lm2
  os\thread\apr\proc_create(new_proc := input_new_proc; progname := input_progname; args := input_args; env := input_env; attr := input_attr; pool := input_pool)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_thread_proc.h:607](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L607) · [apr_thread_proc.h:623](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L623)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_8082b29d759e385d).

- [`os\thread\proc_detach`](../../docs/core_catalog/bindings/os.lm2#L6778)

  Отсоедините процесс от управляющего терминала.

  **Форма вызова:**

  ```lm2
  os\thread\apr\proc_detach(daemonize := input_daemonize)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_thread_proc.h:695](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L695) · [apr_thread_proc.h:701](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L701)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_6393b7e1c6aa72b4).

- [`os\thread\proc_fork`](../../docs/core_catalog/bindings/os.lm2#L7219)

  На данный момент это единственный непереносимый вызов в APR. Это выполняет стандартную вилку Unix. возвращает APR_INCHILD для дочернего элемента и APR_INPARENT для родительского элемента или ошибку.

  **Форма вызова:**

  ```lm2
  os\thread\apr\proc_fork(proc := input_proc; cont := input_cont)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_thread_proc.h:596](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L596) · [apr_thread_proc.h:604](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L604)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_abfc3e230f98aaba).

- [`os\thread\proc_kill`](../../docs/core_catalog/bindings/os.lm2#L7189)

  Завершить процесс.

  **Форма вызова:**

  ```lm2
  os\thread\apr\proc_kill(proc := input_proc; sig := input_sig)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_thread_proc.h:780](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L780) · [apr_thread_proc.h:785](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L785)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_2bdce5611f79d8a4).

- [`os\thread\proc_other_child_alert`](../../docs/core_catalog/bindings/os.lm2#L7205)

  Сообщите callback обслуживания зарегистрированного другого дочернего процесса о том, что приложение обнаружило событие, например смерть. Пример кода, использующего такое поведение;

  **Форма вызова:**

  ```lm2
  os\thread\apr\proc_other_child_alert(proc := input_proc; reason := input_reason; status := input_status)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_thread_proc.h:738](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L738) · [apr_thread_proc.h:758](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L758)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_a0f99c20c20ebb3f).

- [`os\thread\proc_other_child_refresh`](../../docs/core_catalog/bindings/os.lm2#L7098)

  Протестируйте один конкретный другой дочерний процесс и вызовите callback обслуживания с соответствующим кодом причины, если он все еще работает, или с соответствующим кодом причины, если процесс больше не работоспособен.

  **Форма вызова:**

  ```lm2
  os\thread\apr\proc_other_child_refresh(ocr := input_ocr; reason := input_reason)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_thread_proc.h:762](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L762) · [apr_thread_proc.h:769](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L769)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_b8a86d42524ca2eb).

- [`os\thread\proc_other_child_refresh_all`](../../docs/core_catalog/bindings/os.lm2#L6788)

  Протестируйте все зарегистрированные другие дочерние процессы и вызовите callback обслуживания с соответствующим кодом причины, если он все еще работает, или соответствующим кодом причины, если процесс больше не работоспособен.

  **Форма вызова:**

  ```lm2
  os\thread\apr\proc_other_child_refresh_all(reason := input_reason)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_thread_proc.h:772](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L772) · [apr_thread_proc.h:778](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L778)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_2bdb404b47081028).

- [`os\thread\proc_other_child_register`](../../docs/core_catalog/bindings/os.lm2#L7176)

  Зарегистрируйте other_child — дочерний элемент, связанный с зарегистрированным callback обслуживания. Этот callback вызывается, когда процесс умирает, отключается или исчезает. write_fd дублирует stream proc->out, он действительно избыточен и должен быть заменен в APR 1.0 API  битовым флагом того, какие handle proc->in/out/err должны быть проверены на работоспособность. ни одна платформа в настоящее время не проверяет работоспособность каналов.

  **Форма вызова:**

  ```lm2
  os\thread\apr\proc_other_child_register(proc := input_proc; maintenance := input_maintenance; data := input_data; write_fd := input_write_fd; p := input_p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_thread_proc.h:703](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L703) · [apr_thread_proc.h:720](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L720)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_9e25d0cf0feb594e).

- [`os\thread\proc_other_child_unregister`](../../docs/core_catalog/bindings/os.lm2#L7834)

  Прекратите наблюдать за указанным другим ребенком.

  **Форма вызова:**

  ```lm2
  os\thread\apr\proc_other_child_unregister(data := input_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_thread_proc.h:727](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L727) · [apr_thread_proc.h:736](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L736)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_6e5a622c84fbf213).

- [`os\thread\proc_wait`](../../docs/core_catalog/bindings/os.lm2#L7241)

  Подождите, пока дочерний процесс завершится. Статус дочернего процесса указан в коде возврата этого процесса. Это один из:

  **Форма вызова:**

  ```lm2
  os\thread\apr\proc_wait(proc := input_proc; exitcode := input_exitcode; exitwhy := input_exitwhy; waithow := input_waithow)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_thread_proc.h:630](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L630) · [apr_thread_proc.h:656](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L656)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_d68365ba7ac6d9cc).

- [`os\thread\proc_wait_all_procs`](../../docs/core_catalog/bindings/os.lm2#L7266)

  Подождите, пока любой текущий дочерний процесс завершится, и верните информацию об этом дочернем процессе. Передача proc как *proc, а не **proc была странным выбором для некоторых платформ... к этому следует вернуться в 1.0.

  **Форма вызова:**

  ```lm2
  os\thread\apr\proc_wait_all_procs(proc := input_proc; exitcode := input_exitcode; exitwhy := input_exitwhy; waithow := input_waithow; p := input_p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_thread_proc.h:660](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L660) · [apr_thread_proc.h:686](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L686)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_98595f99f92a2c81).

- [`os\thread\procattr_addrspace_set`](../../docs/core_catalog/bindings/os.lm2#L7295)

  Определите, должен ли дочерний элемент начинать работу в собственном address space или использовать текущее address space своего родителя.

  **Форма вызова:**

  ```lm2
  os\thread\apr\procattr_addrspace_set(attr := input_attr; addrspace := input_addrspace)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_thread_proc.h:552](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L552) · [apr_thread_proc.h:559](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L559)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_c5a55bd9366b6a6a).

- [`os\thread\procattr_child_err_set`](../../docs/core_catalog/bindings/os.lm2#L6835)

  Установите для значений child_err и parent_err существующие значения apr_file_t. Это не обязательная function инициализатора. Это полезно, если вы уже открыли канал (или несколько файлов), который хотите использовать, возможно, постоянно при нескольких вызовах процесса, например файл журнала. Обратите внимание, что вызов этой function с двумя файлами NULL на некоторых платформах создает канал APR_FULL_BLOCK, но такое поведение не является переносимым и не поддерживается. Вместо этого для простых труб см. apr_procattr_io_set.

  **Форма вызова:**

  ```lm2
  os\thread\apr\procattr_child_err_set(attr := input_attr; child_err := input_child_err; parent_err := input_parent_err)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_thread_proc.h:456](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L456) · [apr_thread_proc.h:469](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L469)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_74302cb3fcc9cad2).

- [`os\thread\procattr_child_errfn_set`](../../docs/core_catalog/bindings/os.lm2#L7413)

  Укажите function ошибки, которая будет вызываться в дочернем процессе, если APR обнаружит ошибку в дочернем процессе перед запуском указанной программы. В настоящее время он будет вызываться только из apr_proc_create() на платформах, где используется fork(). Он никогда не будет вызываться на других платформах, на этих платформах apr_proc_create() вернет ошибку в родительском процессе, а не вызовет callback в теперь разветвленном дочернем процессе.

  **Форма вызова:**

  ```lm2
  os\thread\apr\procattr_child_errfn_set(attr := input_attr; errfn := input_errfn)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_thread_proc.h:523](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L523) · [apr_thread_proc.h:534](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L534)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_49dc93b444814606).

- [`os\thread\procattr_child_in_set`](../../docs/core_catalog/bindings/os.lm2#L6852)

  Установите для значений child_in и/или parent_in существующие значения apr_file_t. Это не обязательная function инициализатора. Это полезно, если вы уже открыли канал (или несколько файлов), который хотите использовать, возможно, постоянно при нескольких вызовах процесса, например файл журнала. Вы можете сэкономить некоторые дополнительные вызовы function, не создавая собственный канал, поскольку при этом он создается для вас в пространстве процесса. Обратите внимание, что вызов этой function с двумя файлами NULL на некоторых платформах создает канал APR_FULL_BLOCK, но такое поведение не является переносимым и не поддерживается. Вместо этого для простых труб см. apr_procattr_io_set.

  **Форма вызова:**

  ```lm2
  os\thread\apr\procattr_child_in_set(attr := input_attr; child_in := input_child_in; parent_in := input_parent_in)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_thread_proc.h:420](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L420) · [apr_thread_proc.h:435](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L435)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_aaa739b070aad5d0).

- [`os\thread\procattr_child_out_set`](../../docs/core_catalog/bindings/os.lm2#L6869)

  Установите для значений child_out и parent_out существующие значения apr_file_t. Это не обязательная function инициализатора. Это полезно, если вы уже открыли канал (или несколько файлов), который хотите использовать, возможно, постоянно при нескольких вызовах процесса, например файл журнала. Обратите внимание, что вызов этой function с двумя файлами NULL на некоторых платформах создает канал APR_FULL_BLOCK, но такое поведение не является переносимым и не поддерживается. Вместо этого для простых труб см. apr_procattr_io_set.

  **Форма вызова:**

  ```lm2
  os\thread\apr\procattr_child_out_set(attr := input_attr; child_out := input_child_out; parent_out := input_parent_out)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_thread_proc.h:439](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L439) · [apr_thread_proc.h:452](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L452)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_0a5385c48d26640d).

- [`os\thread\procattr_cmdtype_set`](../../docs/core_catalog/bindings/os.lm2#L7281)

  Установите type команды, которую будет вызывать дочерний процесс.

  **Форма вызова:**

  ```lm2
  os\thread\apr\procattr_cmdtype_set(attr := input_attr; cmd := input_cmd)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_thread_proc.h:483](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L483) · [apr_thread_proc.h:494](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L494)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_269e91fef18b4dbb).

- [`os\thread\procattr_create`](../../docs/core_catalog/bindings/os.lm2#L7694)

  Создайте и инициализируйте новую переменную procattr.

  **Форма вызова:**

  ```lm2
  os\thread\apr\procattr_create(new_attr := input_new_attr; cont := input_cont)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_thread_proc.h:394](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L394) · [apr_thread_proc.h:399](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L399)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_73c23d7931ea7f08).

- [`os\thread\procattr_detach_set`](../../docs/core_catalog/bindings/os.lm2#L7323)

  Определите, следует ли ребенку начинать в отсоединенном состоянии.

  **Форма вызова:**

  ```lm2
  os\thread\apr\procattr_detach_set(attr := input_attr; detach := input_detach)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_thread_proc.h:497](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L497) · [apr_thread_proc.h:502](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L502)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_04d669c849cce5ce).

- [`os\thread\procattr_dir_set`](../../docs/core_catalog/bindings/os.lm2#L7369)

  Установите, в каком каталоге должен начать выполнение дочерний процесс.

  **Форма вызова:**

  ```lm2
  os\thread\apr\procattr_dir_set(attr := input_attr; dir := input_dir)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_thread_proc.h:473](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L473) · [apr_thread_proc.h:480](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L480)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_a599a995339db2c0).

- [`os\thread\procattr_error_check_set`](../../docs/core_catalog/bindings/os.lm2#L7311)

  Укажите, что apr_proc_create() должен делать все возможное, чтобы сообщать об ошибках вызывающей стороне apr_proc_create(), а не выяснять это у дочернего процесса. Этот flag влияет только на apr_proc_create() на платформах, где используется fork(). Это приводит к дополнительным издержкам в вызывающем процессе, но может помочь приложению более корректно обрабатывать такие ошибки.

  **Форма вызова:**

  ```lm2
  os\thread\apr\procattr_error_check_set(attr := input_attr; chk := input_chk)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_thread_proc.h:537](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L537) · [apr_thread_proc.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L549)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_5f97ecd763560aac).

- [`os\thread\procattr_group_set`](../../docs/core_catalog/bindings/os.lm2#L7381)

  Установите группу, используемую для запуска процесса

  **Форма вызова:**

  ```lm2
  os\thread\apr\procattr_group_set(attr := input_attr; groupname := input_groupname)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_thread_proc.h:574](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L574) · [apr_thread_proc.h:579](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L579)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_929599908ab0d436).

- [`os\thread\procattr_io_set`](../../docs/core_catalog/bindings/os.lm2#L7340)

  Определите, должны ли какие-либо из stdin, stdout или stderr быть связаны с каналами при запуске дочернего процесса.

  **Форма вызова:**

  ```lm2
  os\thread\apr\procattr_io_set(attr := input_attr; in := input_in; out := input_out; err := input_err)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_thread_proc.h:402](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L402) · [apr_thread_proc.h:416](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L416)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_2aca5ad89811b014).

- [`os\thread\procattr_limit_set`](../../docs/core_catalog/bindings/os.lm2#L7355)

  Установите ограничения использования ресурсов при запуске нового процесса.

  **Форма вызова:**

  ```lm2
  os\thread\apr\procattr_limit_set(attr := input_attr; what := input_what; limit := input_limit)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_thread_proc.h:506](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L506) · [apr_thread_proc.h:518](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L518)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_7dfe5d7c867548fd).

- [`os\thread\procattr_perms_set_register`](../../docs/core_catalog/bindings/os.lm2#L7430)

  Регистрация function установки разрешений

  **Форма вызова:**

  ```lm2
  os\thread\apr\procattr_perms_set_register(attr := input_attr; perms_set_fn := input_perms_set_fn; data := input_data; perms := input_perms)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_thread_proc.h:583](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L583) · [apr_thread_proc.h:590](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L590)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_fdfc8af80a29aed3).

- [`os\thread\procattr_user_set`](../../docs/core_catalog/bindings/os.lm2#L7397)

  Установите имя пользователя, используемое для запуска процесса

  **Форма вызова:**

  ```lm2
  os\thread\apr\procattr_user_set(attr := input_attr; username := input_username; password := input_password)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_thread_proc.h:562](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L562) · [apr_thread_proc.h:570](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L570)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_6b2dc9fc33ec48df).

- [`os\thread\proc_mutex_child_init`](../../docs/core_catalog/bindings/os.lm2#L7661)

  Повторно откройте mutex в дочернем процессе. Эту function необходимо вызывать для обеспечения переносимости, даже если базовый механизм lock этого не требует.

  **Форма вызова:**

  ```lm2
  os\thread\apr\proc_mutex_child_init(mutex := input_mutex; fname := input_fname; pool := input_pool)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_proc_mutex.h:87](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_proc_mutex.h#L87) · [apr_proc_mutex.h:98](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_proc_mutex.h#L98)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_a228df205062c310).

- [`os\thread\proc_mutex_cleanup`](../../docs/core_catalog/bindings/os.lm2#L7844)

  Уничтожьте mutex и освободите memory, связанную с lock.

  **Форма вызова:**

  ```lm2
  os\thread\apr\proc_mutex_cleanup(mutex := input_mutex)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_proc_mutex.h:141](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_proc_mutex.h#L141) · [apr_proc_mutex.h:147](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_proc_mutex.h#L147)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_4dac23351169cce9).

- [`os\thread\proc_mutex_create`](../../docs/core_catalog/bindings/os.lm2#L7681)

  Создайте и инициализируйте mutex, который можно использовать для синхронизации процессов.

  **Форма вызова:**

  ```lm2
  os\thread\apr\proc_mutex_create(mutex := input_mutex; fname := input_fname; mech := input_mech; pool := input_pool)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_proc_mutex.h:61](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_proc_mutex.h#L61) · [apr_proc_mutex.h:82](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_proc_mutex.h#L82)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_c08bfc73b1d4dd26).

- [`os\thread\proc_mutex_defname`](../../docs/core_catalog/bindings/os.lm2#L7816)

  Отображение имени mutex по умолчанию: APR_LOCK_DEFAULT.

  **Форма вызова:**

  ```lm2
  os\thread\apr\proc_mutex_defname()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [apr_proc_mutex.h:170](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_proc_mutex.h#L170) · [apr_proc_mutex.h:173](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_proc_mutex.h#L173)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_0d736cb8fc874bcc).

- [`os\thread\proc_mutex_destroy`](../../docs/core_catalog/bindings/os.lm2#L7946)

  Уничтожьте mutex и освободите memory, связанную с lock.

  **Форма вызова:**

  ```lm2
  os\thread\apr\proc_mutex_destroy(mutex := input_mutex)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_proc_mutex.h:135](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_proc_mutex.h#L135) · [apr_proc_mutex.h:139](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_proc_mutex.h#L139)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_5183c36b875fc808).

- [`os\thread\proc_mutex_lock`](../../docs/core_catalog/bindings/os.lm2#L7953)

  Получите lock для данного mutex. Если mutex уже заблокирован, текущий thread будет переведен в режим сна до тех пор, пока lock не станет доступной.

  **Форма вызова:**

  ```lm2
  os\thread\apr\proc_mutex_lock(mutex := input_mutex)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_proc_mutex.h:102](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_proc_mutex.h#L102) · [apr_proc_mutex.h:107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_proc_mutex.h#L107)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_f3b484c45f5f183c).

- [`os\thread\proc_mutex_lockfile`](../../docs/core_catalog/bindings/os.lm2#L7977)

  Возвращает имя файла lock для mutex или NULL, если mutex не использует файл lock.

  **Форма вызова:**

  ```lm2
  os\thread\apr\proc_mutex_lockfile(mutex := input_mutex)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_proc_mutex.h:149](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_proc_mutex.h#L149) · [apr_proc_mutex.h:154](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_proc_mutex.h#L154)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_e0bacd822e283019).

- [`os\thread\proc_mutex_mech`](../../docs/core_catalog/bindings/os.lm2#L7936)

  Получите механизм mutex, связанный с фактическим method, используемым для базового apr_proc_mutex_t.

  **Форма вызова:**

  ```lm2
  os\thread\apr\proc_mutex_mech(mutex := input_mutex)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_proc_mutex.h:156](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_proc_mutex.h#L156) · [apr_proc_mutex.h:161](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_proc_mutex.h#L161)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_c87de296cd827bea).

- [`os\thread\proc_mutex_name`](../../docs/core_catalog/bindings/os.lm2#L7984)

  Получите имя механизма mutex, поскольку оно относится к фактическому method, используемому для базового apr_proc_mutex_t.

  **Форма вызова:**

  ```lm2
  os\thread\apr\proc_mutex_name(mutex := input_mutex)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_proc_mutex.h:163](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_proc_mutex.h#L163) · [apr_proc_mutex.h:168](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_proc_mutex.h#L168)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_7def6ba9a5a09d98).

- [`os\thread\proc_mutex_timedlock`](../../docs/core_catalog/bindings/os.lm2#L7129)

  Попытка получить lock для данного mutex до истечения timeout. Если время сбора данных истекло, вызов возвращается с APR_TIMEUP.

  **Форма вызова:**

  ```lm2
  os\thread\apr\proc_mutex_timedlock(mutex := input_mutex; timeout := input_timeout)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_proc_mutex.h:118](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_proc_mutex.h#L118) · [apr_proc_mutex.h:126](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_proc_mutex.h#L126)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_5fc86599d92fc5ca).

- [`os\thread\proc_mutex_trylock`](../../docs/core_catalog/bindings/os.lm2#L7961)

  Попытка получить lock для данного mutex. Если mutex уже получен, вызов немедленно возвращается с APR_EBUSY. Примечание. Важно, чтобы макрос APR_STATUS_IS_EBUSY(s) использовался для определения того, было ли return value APR_EBUSY, из соображений переносимости.

  **Форма вызова:**

  ```lm2
  os\thread\apr\proc_mutex_trylock(mutex := input_mutex)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_proc_mutex.h:109](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_proc_mutex.h#L109) · [apr_proc_mutex.h:116](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_proc_mutex.h#L116)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_a1299c8ead96ee28).

- [`os\thread\proc_mutex_unlock`](../../docs/core_catalog/bindings/os.lm2#L7967)

  Снимите lock данного mutex.

  **Форма вызова:**

  ```lm2
  os\thread\apr\proc_mutex_unlock(mutex := input_mutex)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_proc_mutex.h:129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_proc_mutex.h#L129) · [apr_proc_mutex.h:133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_proc_mutex.h#L133)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_96be46d91cb2f282).

- [`os\thread\WaitProcess`](../../docs/core_catalog/bindings/os.lm2#L9870)

  Подождите завершения процесса.

  **Результат:** true, если процесс завершился, в противном случае — false.

  **Форма вызова:**

  ```lm2
  os\thread\sdl\WaitProcess(process := input_process; block := input_block; exitcode := input_exitcode)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_process.h:383](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_process.h#L383) · [SDL_process.h:414](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_process.h#L414)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ed478c7ff5a671ff).

### Сигналы и их обработчики

Сигнал можно направить обработчику или изменить его блокировку в текущем контексте.

`signo`/`signum` выбирает сигнал; `func` — его handler. Block/unblock меняет маску сигнала, description_get возвращает описание; init получает pool `pglobal`.

- [`os\thread\signal`](../../docs/core_catalog/bindings/os.lm2#L7024)

  Установите function обработчика сигнала для данного сигнала

  **Форма вызова:**

  ```lm2
  os\thread\apr\signal(signo := input_signo; func := input_func)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_signal.h:59](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_signal.h#L59) · [apr_signal.h:64](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_signal.h#L64)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_4f0e92b8d9167b02).

- [`os\thread\signal_block`](../../docs/core_catalog/bindings/os.lm2#L6799)

  Блокировать доставку определенного сигнала

  **Результат:** статус

  **Форма вызова:**

  ```lm2
  os\thread\apr\signal_block(signum := input_signum)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_signal.h:89](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_signal.h#L89) · [apr_signal.h:94](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_signal.h#L94)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_7c2f7cddeb7efffa).

- [`os\thread\signal_description_get`](../../docs/core_catalog/bindings/os.lm2#L6817)

  Получить описание для конкретного номера сигнала

  **Результат:** Описание сигнала

  **Форма вызова:**

  ```lm2
  os\thread\apr\signal_description_get(signum := input_signum)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_signal.h:75](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_signal.h#L75) · [apr_signal.h:80](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_signal.h#L80)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_d40215d10b5e8da7).

- [`os\thread\signal_init`](../../docs/core_catalog/bindings/os.lm2#L7925)

  APR-приватная function для инициализации пакета сигналов

  **Форма вызова:**

  ```lm2
  os\thread\apr\signal_init(pglobal := input_pglobal)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [signals.c:110](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/threadproc/unix/signals.c#L110) · [apr_signal.h:82](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_signal.h#L82)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_3353b4a9098d206f).

- [`os\thread\signal_unblock`](../../docs/core_catalog/bindings/os.lm2#L6806)

  Включить доставку определенного сигнала

  **Результат:** статус

  **Форма вызова:**

  ```lm2
  os\thread\apr\signal_unblock(signum := input_signum)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_signal.h:96](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_signal.h#L96) · [apr_signal.h:101](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_signal.h#L101)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_78d2cfce5229a4ab).

### Чтение состояния и параметров

Запросы возвращают свойства существующего объекта, размеры и результаты предыдущей работы.

Аргументов нет: результаты сообщают размер строки кеша в байтах, число ядер CPU и объём RAM в мегабайтах.

- [`os\thread\cute_cacheline_size`](../../docs/core_catalog/bindings/help/bundles_extra_cute_sync.md#method-capi_093da2395376c214)

  Возвращает размер строки cache CPU L1 в byte.

  **Форма вызова:** Объявление f() в C99 не задаёт требования к argument

  Источник: [cute_sync.h:177](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L177) · [cute_sync.h:180](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L180)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_sync.ru.md#method-capi_093da2395376c214).

- [`os\thread\cute_core_count`](../../docs/core_catalog/bindings/help/bundles_extra_cute_sync.md#method-capi_1e5cf3e629de3a08)

  Возвращает количество ядер CPU на машине. Может быть затронута моя машинно-зависимая технология, такая как гиперпоточность Intel.

  **Форма вызова:** Объявление f() в C99 не задаёт требования к argument

  Источник: [cute_sync.h:171](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L171) · [cute_sync.h:175](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L175)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_sync.ru.md#method-capi_1e5cf3e629de3a08).

- [`os\thread\cute_ram_size`](../../docs/core_catalog/bindings/help/bundles_extra_cute_sync.md#method-capi_60b26145a6d4b5f6)

  Возвращает размер RAM машины в мегабайтах.

  **Форма вызова:** Объявление f() в C99 не задаёт требования к argument

  Источник: [cute_sync.h:182](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L182) · [cute_sync.h:185](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L185)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_sync.ru.md#method-capi_60b26145a6d4b5f6).

<a id="base-synchronized"></a>
## Структурная синхронизация L2

| Форма | Действие |
| --- | --- |
| `synchronized: lock code` | Выполнить структурную область взаимного исключения; освободить monitor при выходе. |

[Synchronized](../../docs/spec/L2_spec_ru.md#lowlevel-sync)

[Все группы операторов](../operators.ru.md)
