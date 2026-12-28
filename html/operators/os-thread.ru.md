# Потоки и синхронизация

Потоки и синхронизация — библиотеки Apache APR, Apache APR-util, cute_sync, gb, SDL 3 и TinyCThread.

[Все группы операторов](../operators.ru.md)

**Adapter** — метод LMX, который передаёт аргументы функции внешней библиотеки. Таблицы используют имена её параметров. [Имена полей LMX, вызов и результат adapter](../operators.ru.md#adapter-use).

Группа: `os.thread`.

Поток выполняет работу параллельно; mutex защищает общие данные, условная переменная помогает ждать изменения, semaphore учитывает доступные разрешения. Атомарные операции меняют отдельные значения с выбранными гарантиями; завершение потока согласуют с временем жизни его данных.

| Библиотека | Справка | Adapters | Что делает |
| --- | --- | --- | --- |
| cute_sync | [Справка](../../docs/core_catalog/bindings/bundles_extra_cute_sync.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/bundles_extra_cute_sync.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/os.lm2#L10559) | Нативные атомарные операции, мьютексы, семафоры и пулы потоков для низкоуровневой интеграции. |
| gb | [Справка](../../docs/core_catalog/bindings/bundles_extra_gb.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/os.lm2#L11065) | Память, строки, контейнеры, файлы и системные службы. |
| Apache APR | [Справка](../../docs/core_catalog/bindings/platform_extra_apr.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/os.lm2#L8163) | Apache Portable Runtime предоставляет пулы, коллекции и абстракции операционной системы. |
| Apache APR-util | [Справка](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/os.lm2#L10194) | Дополнительные службы APR: кодирование, контейнеры, XML и доступ к данным. |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/os.lm2#L11804) | Платформенные службы, ввод, звук, графика и переносимые операции стандартной библиотеки. |
| TinyCThread | [Справка](../../docs/core_catalog/bindings/systems_tinycthread.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/systems_tinycthread.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/os.lm2#L12890) | Системные потоки, мьютексы, переменные условия и локальные данные потоков. |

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

- [`os.thread\CleanupTLS`](../../docs/core_catalog/bindings/os.lm2#L12426)

  Очистите все данные TLS для этой темы.

  **Форма вызова [`SDL_CleanupTLS`](../../docs/core_catalog/bindings/os.lm2#L12426):**

  ```lm2
  os.thread\sdl\CleanupTLS()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если вы создаете thread вне SDL, а затем вызываете function SDL, вам следует вызвать эту function перед завершением thread, чтобы правильно очистить memory SDL.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_thread.c:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2FSDL_thread.c&lang=ru#line-124)

  Источник: [SDL_thread.h:583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_thread.h&lang=ru#line-583) · [LMX adapter: os.lm2:12416](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12416) · [SDL_thread.h:594](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_thread.h&lang=ru#line-594) · [LMX adapter: os.lm2:12416](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12416)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f533ee7e0d057c80).

  <a id="reading-method-capi_f533ee7e0d057c80"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`os.thread\GetTLS`](../../docs/core_catalog/bindings/os.lm2#L12711)

  Получите значение текущего thread, связанное с thread-local storage ID.

  **Результат:** значение, связанное с ID для текущего thread или NULL, если значение не было установлено; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_GetTLS`](../../docs/core_catalog/bindings/os.lm2#L12711):**

  ```lm2
  os.thread\sdl\GetTLS(input_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_SetTLS

  </details>

  **Реализация C:** [SDL_thread.c:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2FSDL_thread.c&lang=ru#line-39)

  Источник: [SDL_thread.h:527](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_thread.h&lang=ru#line-527) · [LMX adapter: os.lm2:12703](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12703) · [SDL_thread.h:540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_thread.h&lang=ru#line-540) · [LMX adapter: os.lm2:12703](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12703)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0ca4ec998132bc55).

  <a id="reading-method-capi_0ca4ec998132bc55"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`os.thread\SetTLS`](../../docs/core_catalog/bindings/os.lm2#L12328)

  Установите значение текущего thread, связанное с thread-local storage ID.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_SetTLS`](../../docs/core_catalog/bindings/os.lm2#L12328):**

  ```lm2
  os.thread\sdl\SetTLS(input_id input_value input_destructor)
  ```

  <a id="worked-capi_1d510bf263fdd4f1"></a>
  **Пример на LMX · `SDL_SetTLS`**

  Сохраним ответ `SetTLS` и отметим его в счётчике истинных ответов.

  ```lm2
  matches :int 0
  flag :native_bool os.thread\sdl\SetTLS(id givenValue destructor)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если thread-local storage ID не инициализировано (значение 0), новое ID будет создано thread-safe способом, поэтому все вызовы с использованием pointer на один и тот же ID будут ссылаться на одно и то же локальное storage.

  Обратите внимание, что замена значения из предыдущего вызова этой function в том же thread приводит к тому, что _not_ вызывает деструктор предыдущего значения!

  `destructor` может быть NULL; предполагается, что в этом случае `value` очищать не нужно.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetTLS

  </details>

  **Реализация C:** [SDL_thread.c:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2FSDL_thread.c&lang=ru#line-57)

  Источник: [SDL_thread.h:555](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_thread.h&lang=ru#line-555) · [LMX adapter: os.lm2:12316](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12316) · [SDL_thread.h:581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_thread.h&lang=ru#line-581) · [LMX adapter: os.lm2:12316](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12316)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1d510bf263fdd4f1).

  <a id="reading-method-capi_1d510bf263fdd4f1"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`os.thread\threadkey_data_get`](../../docs/core_catalog/bindings/os.lm2#L9161)

  Верните пул, связанный с текущим ключом потока.

  **Форма вызова [`apr_threadkey_data_get`](../../docs/core_catalog/bindings/os.lm2#L9161):**

  ```lm2
  os.thread\apr\threadkey_data_get(input_data input_key input_threadkey)
  ```

  <details>
  <summary>Реализация C — варианты исходников (5)</summary>

  - [beos/threadpriv.c:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fbeos%2Fthreadpriv.c&lang=ru#line-149)
  - [netware/threadpriv.c:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fnetware%2Fthreadpriv.c&lang=ru#line-70)
  - [os2/threadpriv.c:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fos2%2Fthreadpriv.c&lang=ru#line-56)
  - [unix/threadpriv.c:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Funix%2Fthreadpriv.c&lang=ru#line-80)
  - [win32/threadpriv.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fwin32%2Fthreadpriv.c&lang=ru#line-67)

  </details>

  Источник: [apr_thread_proc.h:372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_proc.h&lang=ru#line-372) · [LMX adapter: os.lm2:9151](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-9151) · [apr_thread_proc.h:378](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_proc.h&lang=ru#line-378) · [LMX adapter: os.lm2:9151](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-9151)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_59f79af9b9425f6b).

  <a id="reading-method-capi_59f79af9b9425f6b"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\threadkey_data_set`](../../docs/core_catalog/bindings/os.lm2#L8634)

  Верните пул, связанный с текущим ключом потока.

  **Форма вызова [`apr_threadkey_data_set`](../../docs/core_catalog/bindings/os.lm2#L8634):**

  ```lm2
  os.thread\apr\threadkey_data_set(input_data input_key input_cleanup input_threadkey)
  ```

  <details>
  <summary>Реализация C — варианты исходников (5)</summary>

  - [beos/threadpriv.c:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fbeos%2Fthreadpriv.c&lang=ru#line-155)
  - [netware/threadpriv.c:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fnetware%2Fthreadpriv.c&lang=ru#line-75)
  - [os2/threadpriv.c:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fos2%2Fthreadpriv.c&lang=ru#line-62)
  - [unix/threadpriv.c:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Funix%2Fthreadpriv.c&lang=ru#line-86)
  - [win32/threadpriv.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fwin32%2Fthreadpriv.c&lang=ru#line-73)

  </details>

  Источник: [apr_thread_proc.h:381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_proc.h&lang=ru#line-381) · [LMX adapter: os.lm2:8622](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-8622) · [apr_thread_proc.h:388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_proc.h&lang=ru#line-388) · [LMX adapter: os.lm2:8622](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-8622)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_f85de2d81b2fafaf).

  <a id="reading-method-capi_f85de2d81b2fafaf"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\threadkey_private_create`](../../docs/core_catalog/bindings/os.lm2#L9368)

  Создайте и инициализируйте частное address space нового thread.

  **Форма вызова [`apr_threadkey_private_create`](../../docs/core_catalog/bindings/os.lm2#L9368):**

  ```lm2
  os.thread\apr\threadkey_private_create(input_key input_dest input_cont)
  ```

  <details>
  <summary>Реализация C — варианты исходников (5)</summary>

  - [beos/threadpriv.c:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fbeos%2Fthreadpriv.c&lang=ru#line-23)
  - [netware/threadpriv.c:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fnetware%2Fthreadpriv.c&lang=ru#line-20)
  - [os2/threadpriv.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fos2%2Fthreadpriv.c&lang=ru#line-25)
  - [unix/threadpriv.c:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Funix%2Fthreadpriv.c&lang=ru#line-24)
  - [win32/threadpriv.c:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fwin32%2Fthreadpriv.c&lang=ru#line-24)

  </details>

  Источник: [apr_thread_proc.h:340](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_proc.h&lang=ru#line-340) · [LMX adapter: os.lm2:9358](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-9358) · [apr_thread_proc.h:346](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_proc.h&lang=ru#line-346) · [LMX adapter: os.lm2:9358](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-9358)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_7b179646dba6cb5d).

  <a id="reading-method-capi_7b179646dba6cb5d"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\threadkey_private_delete`](../../docs/core_catalog/bindings/os.lm2#L9890)

  Освободите личную memory thread

  **Форма вызова [`apr_threadkey_private_delete`](../../docs/core_catalog/bindings/os.lm2#L9890):**

  ```lm2
  os.thread\apr\threadkey_private_delete(input_key)
  ```

  <details>
  <summary>Реализация C — варианты исходников (5)</summary>

  - [beos/threadpriv.c:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fbeos%2Fthreadpriv.c&lang=ru#line-134)
  - [netware/threadpriv.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fnetware%2Fthreadpriv.c&lang=ru#line-61)
  - [os2/threadpriv.c:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fos2%2Fthreadpriv.c&lang=ru#line-51)
  - [unix/threadpriv.c:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Funix%2Fthreadpriv.c&lang=ru#line-65)
  - [win32/threadpriv.c:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fwin32%2Fthreadpriv.c&lang=ru#line-59)

  </details>

  Источник: [apr_thread_proc.h:366](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_proc.h&lang=ru#line-366) · [LMX adapter: os.lm2:9884](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-9884) · [apr_thread_proc.h:370](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_proc.h&lang=ru#line-370) · [LMX adapter: os.lm2:9884](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-9884)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_7d1f8af118e375d1).

  <a id="reading-method-capi_7d1f8af118e375d1"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\threadkey_private_get`](../../docs/core_catalog/bindings/os.lm2#L9174)

  Получить pointer на частную memory thread

  **Форма вызова [`apr_threadkey_private_get`](../../docs/core_catalog/bindings/os.lm2#L9174):**

  ```lm2
  os.thread\apr\threadkey_private_get(input_new_mem input_key)
  ```

  <details>
  <summary>Реализация C — варианты исходников (5)</summary>

  - [beos/threadpriv.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fbeos%2Fthreadpriv.c&lang=ru#line-47)
  - [netware/threadpriv.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fnetware%2Fthreadpriv.c&lang=ru#line-38)
  - [os2/threadpriv.c:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fos2%2Fthreadpriv.c&lang=ru#line-39)
  - [unix/threadpriv.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Funix%2Fthreadpriv.c&lang=ru#line-40)
  - [win32/threadpriv.c:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fwin32%2Fthreadpriv.c&lang=ru#line-41)

  </details>

  Источник: [apr_thread_proc.h:350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_proc.h&lang=ru#line-350) · [LMX adapter: os.lm2:9166](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-9166) · [apr_thread_proc.h:355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_proc.h&lang=ru#line-355) · [LMX adapter: os.lm2:9166](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-9166)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_970c41216e7f1c24).

  <a id="reading-method-capi_970c41216e7f1c24"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\threadkey_private_set`](../../docs/core_catalog/bindings/os.lm2#L8647)

  Установите данные, которые будут храниться в частной memory thread

  **Форма вызова [`apr_threadkey_private_set`](../../docs/core_catalog/bindings/os.lm2#L8647):**

  ```lm2
  os.thread\apr\threadkey_private_set(input_priv input_key)
  ```

  <details>
  <summary>Реализация C — варианты исходников (5)</summary>

  - [beos/threadpriv.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fbeos%2Fthreadpriv.c&lang=ru#line-79)
  - [netware/threadpriv.c:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fnetware%2Fthreadpriv.c&lang=ru#line-50)
  - [os2/threadpriv.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fos2%2Fthreadpriv.c&lang=ru#line-45)
  - [unix/threadpriv.c:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Funix%2Fthreadpriv.c&lang=ru#line-52)
  - [win32/threadpriv.c:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fwin32%2Fthreadpriv.c&lang=ru#line-50)

  </details>

  Источник: [apr_thread_proc.h:358](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_proc.h&lang=ru#line-358) · [LMX adapter: os.lm2:8639](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-8639) · [apr_thread_proc.h:363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_proc.h&lang=ru#line-363) · [LMX adapter: os.lm2:8639](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-8639)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_1c58d2c71405ed84).

  <a id="reading-method-capi_1c58d2c71405ed84"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\tss_create`](../../docs/core_catalog/bindings/os.lm2#L13010)

  Создайте storage для конкретного thread.

  **Результат:** `thrd_success` в случае успеха или `thrd_error`, если запрос не может быть выполнен.

  **Форма вызова [`tss_create`](../../docs/core_catalog/bindings/os.lm2#L13010):**

  ```lm2
  os.thread\tinycthread\tss_create(input_key input_dtor)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. function деструктора не поддерживается в Windows. Если `dtor` не является NULL при вызове этой function в Windows, function завершится ошибкой и вернет `thrd_error`.

  </details>

  **Реализация C:** [tinycthread.c:515](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.c&lang=ru#line-515)

  Источник: [tinycthread.h:400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=ru#line-400) · [LMX adapter: os.lm2:13001](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-13001) · [tinycthread.h:410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=ru#line-410) · [LMX adapter: os.lm2:13001](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-13001)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_tinycthread.ru.md#method-capi_f5f067a9a75ec3c2).

  <a id="reading-method-capi_f5f067a9a75ec3c2"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

  <a id="scenario-more_systems_thread_local_slot"></a>
  **Хранить контекст в локальном слоте потока**

  Создадим ключ локального хранилища потока и привяжем к нему адрес счётчика. Такой слот позволяет вспомогательному коду найти контекст текущего потока.

  ```lm3
  include: "../bindings/os.lm2"
  include: "../bindings/standard.lm2"
  include: "../bindings/extensions/systems_tinycthread.lm2"

  MoreSystemsThreadLocalSlot:
      return: int
      run:
          key :os.thread\tinycthread\tss_t
          counter :int 42
          standard.assert(os.thread\tinycthread\tss_create(@key 0) = systems_tinycthread.thrd_success())
          standard.assert(os.thread\tinycthread\tss_get(key) = 0)
          standard.assert(os.thread\tinycthread\tss_set(key @counter) = systems_tinycthread.thrd_success())
          saved :@int os.thread\tinycthread\tss_get(key)
          standard.assert(saved = @counter && saved[0] = 42)
          standard.assert(os.thread\tinycthread\tss_set(key 0) = systems_tinycthread.thrd_success())
          standard.assert(os.thread\tinycthread\tss_get(key) = 0)
          os.thread\tinycthread\tss_delete(key)
          standard.puts("thread-local slot: 42, then empty")
          return: 0
  ```

  Повторное чтение возвращает тот же адрес и значение 42. После очистки слот пуст; ключ освобождается отдельно от самого счётчика.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_thread_local_slot.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_thread_local_slot.lm3&lang=ru&ref=main#line-1)

- [`os.thread\tss_delete`](../../docs/core_catalog/bindings/os.lm2#L13181)

  Удалить storage, специфичное для thread. function освобождает любые ресурсы, используемые данным storage для конкретного thread.

  **Форма вызова [`tss_delete`](../../docs/core_catalog/bindings/os.lm2#L13181):**

  ```lm2
  os.thread\tinycthread\tss_delete(input_key)
  ```

  **Реализация C:** [tinycthread.c:537](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.c&lang=ru#line-537)

  Источник: [tinycthread.h:412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=ru#line-412) · [LMX adapter: os.lm2:13176](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-13176) · [tinycthread.h:417](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=ru#line-417) · [LMX adapter: os.lm2:13176](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-13176)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_tinycthread.ru.md#method-capi_3dc0631076aa5509).

  <a id="reading-method-capi_3dc0631076aa5509"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`os.thread\tss_get`](../../docs/core_catalog/bindings/os.lm2#L13172)

  Получите значение для storage, специфичного для thread.

  **Результат:** Значение текущего thread, хранящееся в заданном storage thread.

  **Форма вызова [`tss_get`](../../docs/core_catalog/bindings/os.lm2#L13172):**

  ```lm2
  os.thread\tinycthread\tss_get(input_key)
  ```

  **Реализация C:** [tinycthread.c:546](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.c&lang=ru#line-546)

  Источник: [tinycthread.h:419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=ru#line-419) · [LMX adapter: os.lm2:13165](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-13165) · [tinycthread.h:424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=ru#line-424) · [LMX adapter: os.lm2:13165](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-13165)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_tinycthread.ru.md#method-capi_93e89d85a219885b).

  <a id="reading-method-capi_93e89d85a219885b"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`os.thread\tss_set`](../../docs/core_catalog/bindings/os.lm2#L13040)

  Установите значение для storage, специфичного для thread.

  **Результат:** `thrd_success` в случае успеха или `thrd_error`, если запрос не может быть выполнен.

  **Форма вызова [`tss_set`](../../docs/core_catalog/bindings/os.lm2#L13040):**

  ```lm2
  os.thread\tinycthread\tss_set(input_key input_val)
  ```

  **Реализация C:** [tinycthread.c:555](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.c&lang=ru#line-555)

  Источник: [tinycthread.h:426](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=ru#line-426) · [LMX adapter: os.lm2:13031](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-13031) · [tinycthread.h:433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=ru#line-433) · [LMX adapter: os.lm2:13031](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-13031)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_tinycthread.ru.md#method-capi_1647d13164c4813b).

  <a id="reading-method-capi_1647d13164c4813b"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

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

- [`os.thread\CreateThread`](../../docs/core_catalog/bindings/os.lm2#L12094)

  Создайте новый thread с размером stack по умолчанию.

  **Результат:** непрозрачный pointer на новый object thread в случае успеха, NULL, если новый thread не может быть создан; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_CreateThread`](../../docs/core_catalog/bindings/os.lm2#L12094):**

  ```lm2
  os.thread\sdl\CreateThread(input_fn input_name input_data)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это удобная function, эквивалентная вызову SDL_CreateThreadWithProperties со следующими установленными свойствами:

  - `SDL_PROP_THREAD_CREATE_ENTRY_FUNCTION_POINTER`: `fn`
  - `SDL_PROP_THREAD_CREATE_NAME_STRING`: `name`
  - `SDL_PROP_THREAD_CREATE_USERDATA_POINTER`: `data`

  Обратите внимание, что этот "function" на самом деле является макросом, который вызывает внутреннюю function с двумя дополнительными parameter, не перечисленными здесь; они скрыты макросами препроцессора и необходимы для поддержки различных сред выполнения C в момент вызова function. Языковые binding, которые не используют заголовки C, должны будут справиться с этой проблемой.

  Обычно приложения должны просто вызывать эту function одинаково на каждой платформе и позволять макросам скрывать детали.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_CreateThreadWithProperties
  са: SDL_WaitThread

  </details>

  Источник: [SDL_thread.h:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_thread.h&lang=ru#line-185) · [LMX adapter: os.lm2:12082](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12082) · [SDL_thread.h:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_thread.h&lang=ru#line-218) · [LMX adapter: os.lm2:12082](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12082)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d0d9a6c826722703).

  <a id="reading-method-capi_d0d9a6c826722703"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\CreateThreadRuntime`](../../docs/core_catalog/bindings/os.lm2#L12114)

  Фактическая точка входа для SDL_CreateThread.

  **Результат:** непрозрачный pointer на новый object thread в случае успеха, NULL, если новый thread не может быть создан; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_CreateThreadRuntime`](../../docs/core_catalog/bindings/os.lm2#L12114):**

  ```lm2
  os.thread\sdl\CreateThreadRuntime(input_fn input_name input_data input_pfnBeginThread input_pfnEndThread)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_thread.c:413](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2FSDL_thread.c&lang=ru#line-413)

  Источник: [SDL_thread.h:324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_thread.h&lang=ru#line-324) · [LMX adapter: os.lm2:12099](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12099) · [SDL_thread.h:340](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_thread.h&lang=ru#line-340) · [LMX adapter: os.lm2:12099](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12099)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5674eb5b53a84fb7).

  <a id="reading-method-capi_5674eb5b53a84fb7"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\CreateThreadWithProperties`](../../docs/core_catalog/bindings/os.lm2#L12037)

  Создайте новый thread с указанными свойствами.

  **Результат:** непрозрачный pointer на новый object thread в случае успеха, NULL, если новый thread не может быть создан; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_CreateThreadWithProperties`](../../docs/core_catalog/bindings/os.lm2#L12037):**

  ```lm2
  os.thread\sdl\CreateThreadWithProperties(input_props)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вот поддерживаемые свойства:

  - `SDL_PROP_THREAD_CREATE_ENTRY_FUNCTION_POINTER`: значение SDL_ThreadFunction, которое будет вызываться в начале жизни нового thread.
  Необходимый.
  - `SDL_PROP_THREAD_CREATE_NAME_STRING`: имя нового thread, который может быть доступен отладчикам. Необязательно, по умолчанию используется произвольный pointer NULL.
  - `SDL_PROP_THREAD_CREATE_USERDATA_POINTER`: an, определенный приложением, который передается function входа в новом thread в качестве единственного parameter. Необязательно, по умолчанию NULL.
  - `SDL_PROP_THREAD_CREATE_STACKSIZE_NUMBER`:  — размер stack нового thread в byte. Необязательно, по умолчанию — 0 (по умолчанию определяется системой).

  SDL пытается сообщить системе `SDL_PROP_THREAD_CREATE_NAME_STRING`, чтобы отладчики могли его отобразить. Не все платформы поддерживают это.

  Именование thread немного сложное: большинство систем имеют очень небольшие ограничения на длину string (Haiku имеет 32 byte, Linux в настоящее время имеет 16, Visual C++ 6.0 имеет _nine_!) и, возможно, другие произвольные правила. Вам придется посмотреть, что произойдет с помощью отладчика вашей системы. Имя должно быть UTF-8 (, но лучше использовать ограничения на имена идентификаторов C). Никаких требований к соглашениям об именах thread не существует, если string заканчивается нулем UTF-8, , но следующие рекомендации помогут выбрать имя:

  https://stackoverflow.com/questions/149932/naming-conventions-for-threads

  Если система предъявляет требования, SDL попытается изменить string (обрезать и т. д.), но исходное содержимое string будет доступно из SDL_GetThreadName().

  Размер (в byte) нового stack можно указать с помощью `SDL_PROP_THREAD_CREATE_STACKSIZE_NUMBER`. Ноль означает «использовать системные настройки по умолчанию», которые могут сильно различаться на разных платформах. Linux x86 обычно по умолчанию имеет размер восемь мегабайт, вместо этого встроенное устройство может иметь размер в несколько килобайт. Обычно вам необходимо указать stack, кратный размеру системной страницы (во многих случаях это 4 килобайт, но проверьте документацию вашей системы).

  Обратите внимание, что этот "function" на самом деле является макросом, вызывающим внутреннюю
  function с двумя дополнительными parameter, не указанными здесь; они скрыты макросами препроцессора и необходимы для поддержки различных сред выполнения C в момент вызова function. Языковые binding, которые не используют заголовки C, должны будут справиться с этой проблемой.

  Фактический символ в SDL — `SDL_CreateThreadWithPropertiesRuntime`, поэтому конфликта символов нет, но попытка загрузить общую библиотеку SDL и найти "SDL_CreateThreadWithProperties" не удастся.

  Обычно приложения должны просто вызывать эту function одинаково на каждой платформе и позволять макросам скрывать детали.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_CreateThread
  са: SDL_WaitThread

  </details>

  Источник: [SDL_thread.h:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_thread.h&lang=ru#line-220) · [LMX adapter: os.lm2:12029](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12029) · [SDL_thread.h:286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_thread.h&lang=ru#line-286) · [LMX adapter: os.lm2:12029](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12029)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_584b9a7e923f5630).

  <a id="reading-method-capi_584b9a7e923f5630"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\CreateThreadWithPropertiesRuntime`](../../docs/core_catalog/bindings/os.lm2#L12077)

  Фактическая точка входа для SDL_CreateThreadWithProperties.

  **Результат:** непрозрачный pointer на новый object thread в случае успеха, NULL, если новый thread не может быть создан; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_CreateThreadWithPropertiesRuntime`](../../docs/core_catalog/bindings/os.lm2#L12077):**

  ```lm2
  os.thread\sdl\CreateThreadWithPropertiesRuntime(input_props input_pfnBeginThread input_pfnEndThread)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_thread.c:354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2FSDL_thread.c&lang=ru#line-354)

  Источник: [SDL_thread.h:342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_thread.h&lang=ru#line-342) · [LMX adapter: os.lm2:12066](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12066) · [SDL_thread.h:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_thread.h&lang=ru#line-356) · [LMX adapter: os.lm2:12066](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12066)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_dc9386a2505a8c52).

  <a id="reading-method-capi_dc9386a2505a8c52"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\DetachThread`](../../docs/core_catalog/bindings/os.lm2#L12755)

  Позвольте thread очиститься при выходе без вмешательства.

  **Форма вызова [`SDL_DetachThread`](../../docs/core_catalog/bindings/os.lm2#L12755):**

  ```lm2
  os.thread\sdl\DetachThread(input_thread)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  thread может иметь номер "detached", что означает, что он не должен оставаться до тех пор, пока другой thread не вызовет для него SDL_WaitThread(). Отсоединение thread полезно для длительных thread, с которыми не требуется синхронизация или дальнейшее управление. Когда отсоединенная нить завершена, она просто исчезает.

  Невозможно восстановить код возврата отсоединенного thread. Если вам это нужно, не отделяйте thread и вместо этого используйте SDL_WaitThread().

  После отсоединения thread обычно следует предположить, что на SDL_Thread снова небезопасно ссылаться, поскольку он станет недействительным сразу после выхода отсоединенного thread, а не останется до тех пор, пока кто-то не вызовет SDL_WaitThread(), чтобы окончательно его очистить. Поэтому не отделяйте одну и ту же нить более одного раза.

  Если thread уже завершился при передаче в SDL_DetachThread(), он перестанет ждать вызова SDL_WaitThread() и немедленно очистится. Отсоединять thread, который может использоваться с SDL_WaitThread(), небезопасно.

  Вы не можете вызывать SDL_WaitThread() в отсоединенном thread. Используйте либо эту function, либо эту, но не обе, иначе поведение будет неопределенным.

  Этой function можно безопасно передать NULL; это не операция.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_CreateThread
  са: SDL_WaitThread

  </details>

  **Реализация C:** [SDL_thread.c:495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2FSDL_thread.c&lang=ru#line-495)

  Источник: [SDL_thread.h:489](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_thread.h&lang=ru#line-489) · [LMX adapter: os.lm2:12749](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12749) · [SDL_thread.h:525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_thread.h&lang=ru#line-525) · [LMX adapter: os.lm2:12749](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12749)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3a5651f0de1b898d).

  <a id="reading-method-capi_3a5651f0de1b898d"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\GetCurrentThreadID`](../../docs/core_catalog/bindings/os.lm2#L12382)

  Получите идентификатор thread для текущего thread.

  **Результат:** ID текущего thread.

  **Форма вызова [`SDL_GetCurrentThreadID`](../../docs/core_catalog/bindings/os.lm2#L12382):**

  ```lm2
  os.thread\sdl\GetCurrentThreadID()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Этот идентификатор thread соответствует данным базовой операционной системы.
  Если SDL работает на платформе, не поддерживающей thread, return value всегда будет равно нулю.

  Эта function также возвращает действительный thread ID при вызове из main thread.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetThreadID

  </details>

  <details>
  <summary>Реализация C — варианты исходников (7)</summary>

  - [generic/SDL_systhread.c:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fgeneric%2FSDL_systhread.c&lang=ru#line-39)
  - [n3ds/SDL_systhread.c:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fn3ds%2FSDL_systhread.c&lang=ru#line-96)
  - [ps2/SDL_systhread.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fps2%2FSDL_systhread.c&lang=ru#line-109)
  - [psp/SDL_systhread.c:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fpsp%2FSDL_systhread.c&lang=ru#line-80)
  - [pthread/SDL_systhread.c:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fpthread%2FSDL_systhread.c&lang=ru#line-183)
  - [vita/SDL_systhread.c:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fvita%2FSDL_systhread.c&lang=ru#line-100)
  - [windows/SDL_systhread.c:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fwindows%2FSDL_systhread.c&lang=ru#line-165)

  </details>

  Источник: [SDL_thread.h:380](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_thread.h&lang=ru#line-380) · [LMX adapter: os.lm2:12375](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12375) · [SDL_thread.h:398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_thread.h&lang=ru#line-398) · [LMX adapter: os.lm2:12375](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12375)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5610a5532ff0f9a7).

  <a id="reading-method-capi_5610a5532ff0f9a7"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\GetThreadID`](../../docs/core_catalog/bindings/os.lm2#L12723)

  Получите идентификатор thread для указанного thread.

  **Результат:** ID указанного thread или ID текущего thread, если `thread` равен NULL.

  **Форма вызова [`SDL_GetThreadID`](../../docs/core_catalog/bindings/os.lm2#L12723):**

  ```lm2
  os.thread\sdl\GetThreadID(input_thread)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Этот идентификатор thread соответствует данным базовой операционной системы.
  Если SDL работает на платформе, не поддерживающей thread, return value всегда будет равно нулю.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetCurrentThreadID

  </details>

  **Реализация C:** [SDL_thread.c:440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2FSDL_thread.c&lang=ru#line-440)

  Источник: [SDL_thread.h:400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_thread.h&lang=ru#line-400) · [LMX adapter: os.lm2:12716](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12716) · [SDL_thread.h:417](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_thread.h&lang=ru#line-417) · [LMX adapter: os.lm2:12716](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12716)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7da802f46de56536).

  <a id="reading-method-capi_7da802f46de56536"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\GetThreadName`](../../docs/core_catalog/bindings/os.lm2#L12745)

  Получите имя thread, указанное в SDL_CreateThread().

  **Результат:** pointer на string UTF-8 , которая называет указанный thread, или NULL, если у него нет имени.

  **Форма вызова [`SDL_GetThreadName`](../../docs/core_catalog/bindings/os.lm2#L12745):**

  ```lm2
  os.thread\sdl\GetThreadName(input_thread)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_thread.c:454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2FSDL_thread.c&lang=ru#line-454)

  Источник: [SDL_thread.h:367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_thread.h&lang=ru#line-367) · [LMX adapter: os.lm2:12738](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12738) · [SDL_thread.h:378](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_thread.h&lang=ru#line-378) · [LMX adapter: os.lm2:12738](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12738)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4a39918e85130b1a).

  <a id="reading-method-capi_4a39918e85130b1a"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\GetThreadState`](../../docs/core_catalog/bindings/os.lm2#L12734)

  Получить текущее состояние thread.

  **Результат:** текущее состояние thread или SDL_THREAD_UNKNOWN, если thread недействителен.

  **Форма вызова [`SDL_GetThreadState`](../../docs/core_catalog/bindings/os.lm2#L12734):**

  ```lm2
  os.thread\sdl\GetThreadState(input_thread)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_ThreadState

  </details>

  **Реализация C:** [SDL_thread.c:486](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2FSDL_thread.c&lang=ru#line-486)

  Источник: [SDL_thread.h:474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_thread.h&lang=ru#line-474) · [LMX adapter: os.lm2:12727](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12727) · [SDL_thread.h:487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_thread.h&lang=ru#line-487) · [LMX adapter: os.lm2:12727](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12727)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9c87920c246930bb).

  <a id="reading-method-capi_9c87920c246930bb"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\SetCurrentThreadPriority`](../../docs/core_catalog/bindings/os.lm2#L12049)

  Установите приоритет для текущего thread.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_SetCurrentThreadPriority`](../../docs/core_catalog/bindings/os.lm2#L12049):**

  ```lm2
  os.thread\sdl\SetCurrentThreadPriority(input_priority)
  ```

  <a id="worked-capi_c2d2b66f39be5f7a"></a>
  **Пример на LMX · `SDL_SetCurrentThreadPriority`**

  Вернём текущему рабочему потоку обычный приоритет SDL_THREAD_PRIORITY_NORMAL.

  ```lm2
  NormalPriority:
      return: native_bool
      run:
          priority :os.thread\sdl\SDL_ThreadPriority 1
          return: os.thread\sdl\SetCurrentThreadPriority(priority)
  ```

  Истина подтверждает изменение. При отказе причину можно прочитать через SDL_GetError.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Обратите внимание, что некоторые платформы вообще не позволяют вам изменить приоритет (или, по крайней мере, повысить приоритет thread), а некоторые требуют, чтобы вы были учетной записью администратора. Будьте готовы к тому, что это потерпит неудачу.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_thread.c:463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2FSDL_thread.c&lang=ru#line-463)

  Источник: [SDL_thread.h:419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_thread.h&lang=ru#line-419) · [LMX adapter: os.lm2:12042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12042) · [SDL_thread.h:434](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_thread.h&lang=ru#line-434) · [LMX adapter: os.lm2:12042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12042)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c2d2b66f39be5f7a).

  <a id="reading-method-capi_c2d2b66f39be5f7a"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\WaitThread`](../../docs/core_catalog/bindings/os.lm2#L12342)

  Подождите, пока thread завершится.

  **Форма вызова [`SDL_WaitThread`](../../docs/core_catalog/bindings/os.lm2#L12342):**

  ```lm2
  os.thread\sdl\WaitThread(input_thread input_status)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  thread, которые не были отсоединены, останутся до тех пор, пока эта function не очистит их. Невыполнение этого требования является утечкой ресурсов.

  После очистки thread с помощью этой function ссылающийся на него SDL_Thread становится недействительным и на него больше нельзя ссылаться. Таким образом, только один thread может вызвать SDL_WaitThread() в другом.

  Код возврата из function thread помещается в область, на которую указывает `status`, если `status` не NULL.

  Вы не можете ждать в thread, который использовался при вызове SDL_DetachThread(). Используйте либо эту function, либо эту, но не обе, иначе поведение будет неопределенным.

  Этой function можно безопасно передать thread NULL; это не операция.

  Обратите внимание, что pointer thread освобождается этой function и впоследствии становится недействительным.

  безопасность thread: эту function можно безопасно вызывать из любого thread, но только один thread может ожидать завершения какого-либо конкретного thread.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_CreateThread
  са: SDL_DetachThread

  </details>

  **Реализация C:** [SDL_thread.c:468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2FSDL_thread.c&lang=ru#line-468)

  Источник: [SDL_thread.h:436](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_thread.h&lang=ru#line-436) · [LMX adapter: os.lm2:12333](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12333) · [SDL_thread.h:472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_thread.h&lang=ru#line-472) · [LMX adapter: os.lm2:12333](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12333)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e59bc1e1d5f7f384).

  <a id="reading-method-capi_e59bc1e1d5f7f384"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\thread_create`](../../docs/core_catalog/bindings/os.lm2#L9340)

  Создать новый thread выполнения

  **Форма вызова [`apr_thread_create`](../../docs/core_catalog/bindings/os.lm2#L9340):**

  ```lm2
  os.thread\apr\thread_create(input_new_thread input_attr input_func input_data input_cont)
  ```

  <details>
  <summary>Реализация C — варианты исходников (5)</summary>

  - [beos/thread.c:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fbeos%2Fthread.c&lang=ru#line-71)
  - [netware/thread.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fnetware%2Fthread.c&lang=ru#line-73)
  - [os2/thread.c:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fos2%2Fthread.c&lang=ru#line-77)
  - [unix/thread.c:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Funix%2Fthread.c&lang=ru#line-145)
  - [win32/thread.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fwin32%2Fthread.c&lang=ru#line-82)

  </details>

  Источник: [apr_thread_proc.h:259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_proc.h&lang=ru#line-259) · [LMX adapter: os.lm2:9326](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-9326) · [apr_thread_proc.h:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_proc.h&lang=ru#line-267) · [LMX adapter: os.lm2:9326](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-9326)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_6b17f758e8e883ed).

  <a id="reading-method-capi_6b17f758e8e883ed"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\thread_data_get`](../../docs/core_catalog/bindings/os.lm2#L9146)

  Возвращает пользовательские данные, связанные с текущим thread.

  **Форма вызова [`apr_thread_data_get`](../../docs/core_catalog/bindings/os.lm2#L9146):**

  ```lm2
  os.thread\apr\thread_data_get(input_data input_key input_thread)
  ```

  <details>
  <summary>Реализация C — варианты исходников (5)</summary>

  - [beos/thread.c:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fbeos%2Fthread.c&lang=ru#line-165)
  - [netware/thread.c:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fnetware%2Fthread.c&lang=ru#line-186)
  - [os2/thread.c:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fos2%2Fthread.c&lang=ru#line-203)
  - [unix/thread.c:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Funix%2Fthread.c&lang=ru#line-266)
  - [win32/thread.c:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fwin32%2Fthread.c&lang=ru#line-196)

  </details>

  Источник: [apr_thread_proc.h:320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_proc.h&lang=ru#line-320) · [LMX adapter: os.lm2:9136](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-9136) · [apr_thread_proc.h:326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_proc.h&lang=ru#line-326) · [LMX adapter: os.lm2:9136](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-9136)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_5a67951d8b140ad3).

  <a id="reading-method-capi_5a67951d8b140ad3"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\thread_data_set`](../../docs/core_catalog/bindings/os.lm2#L8617)

  Установите пользовательские данные, связанные с текущим thread.

  **Форма вызова [`apr_thread_data_set`](../../docs/core_catalog/bindings/os.lm2#L8617):**

  ```lm2
  os.thread\apr\thread_data_set(input_data input_key input_cleanup input_thread)
  ```

  <details>
  <summary>Реализация C — варианты исходников (5)</summary>

  - [beos/thread.c:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fbeos%2Fthread.c&lang=ru#line-170)
  - [netware/thread.c:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fnetware%2Fthread.c&lang=ru#line-198)
  - [os2/thread.c:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fos2%2Fthread.c&lang=ru#line-210)
  - [unix/thread.c:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Funix%2Fthread.c&lang=ru#line-272)
  - [win32/thread.c:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fwin32%2Fthread.c&lang=ru#line-202)

  </details>

  Источник: [apr_thread_proc.h:329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_proc.h&lang=ru#line-329) · [LMX adapter: os.lm2:8605](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-8605) · [apr_thread_proc.h:336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_proc.h&lang=ru#line-336) · [LMX adapter: os.lm2:8605](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-8605)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_5c70efbbafb566f7).

  <a id="reading-method-capi_5c70efbbafb566f7"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\thread_detach`](../../docs/core_catalog/bindings/os.lm2#L9867)

  отсоединить нить

  **Форма вызова [`apr_thread_detach`](../../docs/core_catalog/bindings/os.lm2#L9867):**

  ```lm2
  os.thread\apr\thread_detach(input_thd)
  ```

  <details>
  <summary>Реализация C — варианты исходников (5)</summary>

  - [beos/thread.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fbeos%2Fthread.c&lang=ru#line-151)
  - [netware/thread.c:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fnetware%2Fthread.c&lang=ru#line-181)
  - [os2/thread.c:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fos2%2Fthread.c&lang=ru#line-160)
  - [unix/thread.c:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Funix%2Fthread.c&lang=ru#line-230)
  - [win32/thread.c:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fwin32%2Fthread.c&lang=ru#line-171)

  </details>

  Источник: [apr_thread_proc.h:314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_proc.h&lang=ru#line-314) · [LMX adapter: os.lm2:9861](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-9861) · [apr_thread_proc.h:318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_proc.h&lang=ru#line-318) · [LMX adapter: os.lm2:9861](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-9861)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_203b7ce3ab50e361).

  <a id="reading-method-capi_203b7ce3ab50e361"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\thread_exit`](../../docs/core_catalog/bindings/os.lm2#L9093)

  остановить текущий thread

  **Форма вызова [`apr_thread_exit`](../../docs/core_catalog/bindings/os.lm2#L9093):**

  ```lm2
  os.thread\apr\thread_exit(input_thd input_retval)
  ```

  <details>
  <summary>Реализация C — варианты исходников (5)</summary>

  - [beos/thread.c:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fbeos%2Fthread.c&lang=ru#line-122)
  - [netware/thread.c:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fnetware%2Fthread.c&lang=ru#line-157)
  - [os2/thread.c:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fos2%2Fthread.c&lang=ru#line-132)
  - [unix/thread.c:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Funix%2Fthread.c&lang=ru#line-202)
  - [win32/thread.c:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fwin32%2Fthread.c&lang=ru#line-132)

  </details>

  Источник: [apr_thread_proc.h:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_proc.h&lang=ru#line-272) · [LMX adapter: os.lm2:9085](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-9085) · [apr_thread_proc.h:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_proc.h&lang=ru#line-277) · [LMX adapter: os.lm2:9085](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-9085)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_24d080d7da64b67d).

  <a id="reading-method-capi_24d080d7da64b67d"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\thread_join`](../../docs/core_catalog/bindings/os.lm2#L9014)

  блокировать до тех пор, пока нужный thread не перестанет выполняться.

  **Форма вызова [`apr_thread_join`](../../docs/core_catalog/bindings/os.lm2#L9014):**

  ```lm2
  os.thread\apr\thread_join(input_retval input_thd)
  ```

  <details>
  <summary>Реализация C — варианты исходников (5)</summary>

  - [beos/thread.c:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fbeos%2Fthread.c&lang=ru#line-131)
  - [netware/thread.c:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fnetware%2Fthread.c&lang=ru#line-166)
  - [os2/thread.c:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fos2%2Fthread.c&lang=ru#line-141)
  - [unix/thread.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Funix%2Fthread.c&lang=ru#line-211)
  - [win32/thread.c:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fwin32%2Fthread.c&lang=ru#line-146)

  </details>

  Источник: [apr_thread_proc.h:280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_proc.h&lang=ru#line-280) · [LMX adapter: os.lm2:9006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-9006) · [apr_thread_proc.h:285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_proc.h&lang=ru#line-285) · [LMX adapter: os.lm2:9006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-9006)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_d7b205692d049219).

  <a id="reading-method-capi_d7b205692d049219"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\thread_yield`](../../docs/core_catalog/bindings/os.lm2#L9584)

  заставить текущий thread передать процессор

  **Форма вызова [`apr_thread_yield`](../../docs/core_catalog/bindings/os.lm2#L9584):**

  ```lm2
  os.thread\apr\thread_yield()
  ```

  <details>
  <summary>Реализация C — варианты исходников (5)</summary>

  - [beos/thread.c:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fbeos%2Fthread.c&lang=ru#line-161)
  - [netware/thread.c:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fnetware%2Fthread.c&lang=ru#line-152)
  - [os2/thread.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fos2%2Fthread.c&lang=ru#line-168)
  - [unix/thread.c:251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Funix%2Fthread.c&lang=ru#line-251)
  - [win32/thread.c:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fwin32%2Fthread.c&lang=ru#line-182)

  </details>

  Источник: [apr_thread_proc.h:288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_proc.h&lang=ru#line-288) · [LMX adapter: os.lm2:9579](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-9579) · [apr_thread_proc.h:291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_proc.h&lang=ru#line-291) · [LMX adapter: os.lm2:9579](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-9579)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_762411f74a110ec3).

  <a id="reading-method-capi_762411f74a110ec3"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\threadattr_create`](../../docs/core_catalog/bindings/os.lm2#L9353)

  Создайте и инициализируйте новую переменную threadattr.

  **Форма вызова [`apr_threadattr_create`](../../docs/core_catalog/bindings/os.lm2#L9353):**

  ```lm2
  os.thread\apr\threadattr_create(input_new_attr input_cont)
  ```

  <details>
  <summary>Реализация C — варианты исходников (5)</summary>

  - [beos/thread.c:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fbeos%2Fthread.c&lang=ru#line-20)
  - [netware/thread.c:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fnetware%2Fthread.c&lang=ru#line-24)
  - [os2/thread.c:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fos2%2Fthread.c&lang=ru#line-27)
  - [unix/thread.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Funix%2Fthread.c&lang=ru#line-40)
  - [win32/thread.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fwin32%2Fthread.c&lang=ru#line-31)

  </details>

  Источник: [apr_thread_proc.h:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_proc.h&lang=ru#line-214) · [LMX adapter: os.lm2:9345](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-9345) · [apr_thread_proc.h:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_proc.h&lang=ru#line-219) · [LMX adapter: os.lm2:9345](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-9345)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_0360965bfc86e0de).

  <a id="reading-method-capi_0360965bfc86e0de"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\threadattr_detach_get`](../../docs/core_catalog/bindings/os.lm2#L9879)

  Получите состояние отсоединения для этого threadattr.

  **Результат:** APR_DETACH, если thread должны быть отсоединены, или APR_NOTDETACH, если thread должны быть объединены.

  **Форма вызова [`apr_threadattr_detach_get`](../../docs/core_catalog/bindings/os.lm2#L9879):**

  ```lm2
  os.thread\apr\threadattr_detach_get(input_attr)
  ```

  <details>
  <summary>Реализация C — варианты исходников (5)</summary>

  - [beos/thread.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fbeos%2Fthread.c&lang=ru#line-45)
  - [netware/thread.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fnetware%2Fthread.c&lang=ru#line-47)
  - [os2/thread.c:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fos2%2Fthread.c&lang=ru#line-51)
  - [unix/thread.c:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Funix%2Fthread.c&lang=ru#line-90)
  - [win32/thread.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fwin32%2Fthread.c&lang=ru#line-55)

  </details>

  Источник: [apr_thread_proc.h:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_proc.h&lang=ru#line-230) · [LMX adapter: os.lm2:9872](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-9872) · [apr_thread_proc.h:236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_proc.h&lang=ru#line-236) · [LMX adapter: os.lm2:9872](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-9872)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_4f581a6bcc874e5f).

  <a id="reading-method-capi_4f581a6bcc874e5f"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\threadattr_detach_set`](../../docs/core_catalog/bindings/os.lm2#L9106)

  Установите, если вновь созданные thread должны создаваться в отключенном состоянии.

  **Форма вызова [`apr_threadattr_detach_set`](../../docs/core_catalog/bindings/os.lm2#L9106):**

  ```lm2
  os.thread\apr\threadattr_detach_set(input_attr input_on)
  ```

  <details>
  <summary>Реализация C — варианты исходников (5)</summary>

  - [beos/thread.c:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fbeos%2Fthread.c&lang=ru#line-35)
  - [netware/thread.c:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fnetware%2Fthread.c&lang=ru#line-41)
  - [os2/thread.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fos2%2Fthread.c&lang=ru#line-43)
  - [unix/thread.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Funix%2Fthread.c&lang=ru#line-67)
  - [win32/thread.c:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fwin32%2Fthread.c&lang=ru#line-48)

  </details>

  Источник: [apr_thread_proc.h:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_proc.h&lang=ru#line-222) · [LMX adapter: os.lm2:9098](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-9098) · [apr_thread_proc.h:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_proc.h&lang=ru#line-227) · [LMX adapter: os.lm2:9098](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-9098)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_920e659408179403).

  <a id="reading-method-capi_920e659408179403"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\cute_thread_create`](../../docs/core_catalog/bindings/os.lm2#L10583)

  **Форма вызова [`cute_thread_create`](../../docs/core_catalog/bindings/os.lm2#L10583):**

  ```lm2
  os.thread\cute_sync\cute_thread_create(input_func input_name input_udata)
  ```

  **Реализация в заголовке — варианты исходников:** [cute_sync.h:638](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-638) · [LMX adapter: os.lm2:10574](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10574) · [cute_sync.h:792](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-792) · [LMX adapter: os.lm2:10574](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10574) · [cute_sync.h:1074](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-1074) · [LMX adapter: os.lm2:10574](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10574)

  Источник: [cute_sync.h:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-150) · [LMX adapter: os.lm2:10574](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10574)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_sync.ru.md#method-capi_b69fbdd447c214db).

  <a id="reading-method-capi_b69fbdd447c214db"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\cute_thread_detach`](../../docs/core_catalog/bindings/os.lm2#L10870)

  Оптимизация, означающая, что thread никогда не будет вызывать `cute_thread_wait`. Полезно для некоторых долгоживущих thread. Недопустимо вызывать `cute_thread_wait` в отдельном thread. Недопустимо вызывать `cute_thread_wait` в thread более одного раза. Более подробное описание смотрите по этой ссылке: https://wiki.libsdl.org/SDL3/SDL_DetachThread.

  **Форма вызова [`cute_thread_detach`](../../docs/core_catalog/bindings/os.lm2#L10870):**

  ```lm2
  os.thread\cute_sync\cute_thread_detach(input_thread)
  ```

  **Реализация в заголовке — варианты исходников:** [cute_sync.h:643](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-643) · [LMX adapter: os.lm2:10862](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10862) · [cute_sync.h:800](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-800) · [LMX adapter: os.lm2:10862](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10862) · [cute_sync.h:1093](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-1093) · [LMX adapter: os.lm2:10862](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10862)

  Источник: [cute_sync.h:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-152) · [LMX adapter: os.lm2:10862](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10862) · [cute_sync.h:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-159) · [LMX adapter: os.lm2:10862](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10862)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_sync.ru.md#method-capi_d6b36eff8e33b8ad).

  <a id="reading-method-capi_d6b36eff8e33b8ad"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\cute_thread_get_id`](../../docs/core_catalog/bindings/os.lm2#L10845)

  **Форма вызова [`cute_thread_get_id`](../../docs/core_catalog/bindings/os.lm2#L10845):**

  ```lm2
  os.thread\cute_sync\cute_thread_get_id(input_thread)
  ```

  **Реализация в заголовке — варианты исходников:** [cute_sync.h:648](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-648) · [LMX adapter: os.lm2:10839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10839) · [cute_sync.h:805](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-805) · [LMX adapter: os.lm2:10839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10839) · [cute_sync.h:1098](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-1098) · [LMX adapter: os.lm2:10839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10839)

  Источник: [cute_sync.h:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-160) · [LMX adapter: os.lm2:10839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10839)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_sync.ru.md#method-capi_600144cc7da8077f).

  <a id="reading-method-capi_600144cc7da8077f"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\cute_thread_id`](../../docs/core_catalog/bindings/help/bundles_extra_cute_sync.md#method-capi_9c76f3f12ee1686d)

  **Форма вызова `cute_thread_id`:** Объявление f() в C99 не задаёт требования к argument

  **Реализация в заголовке — варианты исходников:** [cute_sync.h:653](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-653) · [Описание LMX: bundles_extra_cute_sync.lmx:86](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_cute_sync.lmx&lang=ru#line-86) · [cute_sync.h:810](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-810) · [Описание LMX: bundles_extra_cute_sync.lmx:86](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_cute_sync.lmx&lang=ru#line-86) · [cute_sync.h:1103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-1103) · [Описание LMX: bundles_extra_cute_sync.lmx:86](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_cute_sync.lmx&lang=ru#line-86)

  Источник: [cute_sync.h:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-161) · [Описание LMX: bundles_extra_cute_sync.lmx:86](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_cute_sync.lmx&lang=ru#line-86)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_sync.ru.md#method-capi_9c76f3f12ee1686d).

  <a id="reading-method-capi_9c76f3f12ee1686d"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\cute_thread_wait`](../../docs/core_catalog/bindings/os.lm2#L10858)

  Ожидает завершения thread (если он еще не завершился) и возвращает код возврата thread. Если thread не был отсоединен, эту function необходимо использовать, в противном случае утечкой считается оставление thread висеть (даже если он завершил выполнение и вернулся).

  **Форма вызова [`cute_thread_wait`](../../docs/core_catalog/bindings/os.lm2#L10858):**

  ```lm2
  os.thread\cute_sync\cute_thread_wait(input_thread)
  ```

  **Реализация в заголовке — варианты исходников:** [cute_sync.h:658](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-658) · [LMX adapter: os.lm2:10849](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10849) · [cute_sync.h:815](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-815) · [LMX adapter: os.lm2:10849](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10849) · [cute_sync.h:1108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-1108) · [LMX adapter: os.lm2:10849](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10849)

  Источник: [cute_sync.h:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-163) · [LMX adapter: os.lm2:10849](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10849) · [cute_sync.h:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-169) · [LMX adapter: os.lm2:10849](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10849)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_sync.ru.md#method-capi_def9e8b0c15c1ce1).

  <a id="reading-method-capi_def9e8b0c15c1ce1"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\thread_current_id`](../../docs/core_catalog/bindings/os.lm2#L11357)

  **Форма вызова [`gb_thread_current_id`](../../docs/core_catalog/bindings/os.lm2#L11357):**

  ```lm2
  os.thread\gb\thread_current_id()
  ```

  **Реализация в заголовке:** [gb.h:4742](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4742) · [LMX adapter: os.lm2:11352](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11352)

  Источник: [gb.h:994](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-994) · [LMX adapter: os.lm2:11352](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11352)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_c4106ad4f180cac5).

  <a id="reading-method-capi_c4106ad4f180cac5"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\thread_destroy`](../../docs/core_catalog/bindings/os.lm2#L11540)

  **Форма вызова [`gb_thread_destroy`](../../docs/core_catalog/bindings/os.lm2#L11540):**

  ```lm2
  os.thread\gb\thread_destroy(input_t)
  ```

  **Реализация в заголовке:** [gb.h:4670](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4670) · [LMX adapter: os.lm2:11536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11536)

  Источник: [gb.h:989](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-989) · [LMX adapter: os.lm2:11536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11536)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_c451c028a1dffd84).

  <a id="reading-method-capi_c451c028a1dffd84"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\thread_init`](../../docs/core_catalog/bindings/os.lm2#L11545)

  **Форма вызова [`gb_thread_init`](../../docs/core_catalog/bindings/os.lm2#L11545):**

  ```lm2
  os.thread\gb\thread_init(input_t)
  ```

  **Реализация в заголовке:** [gb.h:4660](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4660) · [LMX adapter: os.lm2:11536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11536)

  Источник: [gb.h:988](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-988) · [LMX adapter: os.lm2:11536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11536)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_e129f5d1501a8684).

  <a id="reading-method-capi_e129f5d1501a8684"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\thread_is_running`](../../docs/core_catalog/bindings/os.lm2#L11560)

  **Форма вызова [`gb_thread_is_running`](../../docs/core_catalog/bindings/os.lm2#L11560):**

  ```lm2
  os.thread\gb\thread_is_running(input_t)
  ```

  **Реализация в заголовке:** [gb.h:4740](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4740) · [LMX adapter: os.lm2:11555](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11555)

  Источник: [gb.h:993](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-993) · [LMX adapter: os.lm2:11555](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11555)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_56245a4511cc5950).

  <a id="reading-method-capi_56245a4511cc5950"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\gb\thread_join`](../../docs/core_catalog/bindings/os.lm2#L11550)

  **Форма вызова [`gb_thread_join`](../../docs/core_catalog/bindings/os.lm2#L11550):**

  ```lm2
  os.thread\gb\thread_join(input_t)
  ```

  **Реализация в заголовке:** [gb.h:4726](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4726) · [LMX adapter: os.lm2:11536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11536)

  Источник: [gb.h:992](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-992) · [LMX adapter: os.lm2:11536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11536)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_9d3e630736e28ebd).

  <a id="reading-method-capi_9d3e630736e28ebd"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\thread_set_name`](../../docs/core_catalog/bindings/os.lm2#L11320)

  **Форма вызова [`gb_thread_set_name`](../../docs/core_catalog/bindings/os.lm2#L11320):**

  ```lm2
  os.thread\gb\thread_set_name(input_t input_name)
  ```

  **Реализация в заголовке:** [gb.h:4768](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4768) · [LMX adapter: os.lm2:11314](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11314)

  Источник: [gb.h:995](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-995) · [LMX adapter: os.lm2:11314](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11314)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_3382350793807fd4).

  <a id="reading-method-capi_3382350793807fd4"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\thread_start`](../../docs/core_catalog/bindings/os.lm2#L11333)

  **Форма вызова [`gb_thread_start`](../../docs/core_catalog/bindings/os.lm2#L11333):**

  ```lm2
  os.thread\gb\thread_start(input_t input_proc input_data)
  ```

  **Реализация в заголовке:** [gb.h:4697](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4697) · [LMX adapter: os.lm2:11325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11325)

  Источник: [gb.h:990](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-990) · [LMX adapter: os.lm2:11325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11325)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_00f653f7179684a1).

  <a id="reading-method-capi_00f653f7179684a1"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\thread_start_with_stack`](../../docs/core_catalog/bindings/os.lm2#L11348)

  **Форма вызова [`gb_thread_start_with_stack`](../../docs/core_catalog/bindings/os.lm2#L11348):**

  ```lm2
  os.thread\gb\thread_start_with_stack(input_t input_proc input_data input_stack_size)
  ```

  **Реализация в заголовке:** [gb.h:4699](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4699) · [LMX adapter: os.lm2:11338](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11338)

  Источник: [gb.h:991](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-991) · [LMX adapter: os.lm2:11338](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11338)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_f0d66d3c25dc4cd0).

  <a id="reading-method-capi_f0d66d3c25dc4cd0"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\thrd_create`](../../docs/core_catalog/bindings/os.lm2#L12996)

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

  Лицензия примера — Zlib.

  **Форма вызова [`thrd_create`](../../docs/core_catalog/bindings/os.lm2#L12996):**

  ```lm2
  os.thread\tinycthread\thrd_create(input_thr input_func input_arg)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. Идентификатор thread может быть повторно использован для другого thread после того, как исходный thread завершился и был отсоединен или присоединен к другому thread.

  </details>

  **Реализация C:** [tinycthread.c:355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.c&lang=ru#line-355)

  Источник: [tinycthread.h:324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=ru#line-324) · [LMX adapter: os.lm2:12984](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12984) · [tinycthread.h:336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=ru#line-336) · [LMX adapter: os.lm2:12984](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12984)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_tinycthread.ru.md#method-capi_2c3107e411f68857).

  <a id="reading-method-capi_2c3107e411f68857"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\thrd_current`](../../docs/core_catalog/bindings/os.lm2#L13051)

  Определите вызывающий thread.

  **Результат:** Идентификатор вызывающего thread.

  **Форма вызова [`thrd_current`](../../docs/core_catalog/bindings/os.lm2#L13051):**

  ```lm2
  os.thread\tinycthread\thrd_current()
  ```

  **Реализация C:** [tinycthread.c:387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.c&lang=ru#line-387)

  Источник: [tinycthread.h:338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=ru#line-338) · [LMX adapter: os.lm2:13044](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-13044) · [tinycthread.h:341](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=ru#line-341) · [LMX adapter: os.lm2:13044](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-13044)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_tinycthread.ru.md#method-capi_0fb1f069aa7ff255).

  <a id="reading-method-capi_0fb1f069aa7ff255"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\thrd_detach`](../../docs/core_catalog/bindings/os.lm2#L13160)

  не YET IMPLEMENTED.

  **Форма вызова [`thrd_detach`](../../docs/core_catalog/bindings/os.lm2#L13160):**

  ```lm2
  os.thread\tinycthread\thrd_detach(input_thr)
  ```

  **Реализация C:** [tinycthread.c:396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.c&lang=ru#line-396)

  Источник: [tinycthread.h:343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=ru#line-343) · [LMX adapter: os.lm2:13154](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-13154) · [tinycthread.h:345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=ru#line-345) · [LMX adapter: os.lm2:13154](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-13154)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_tinycthread.ru.md#method-capi_55d276627c6d821b).

  <a id="reading-method-capi_55d276627c6d821b"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\thrd_equal`](../../docs/core_catalog/bindings/os.lm2#L13150)

  Сравните два идентификатора thread. function определяет, относятся ли два идентификатора thread к одному и тому же thread.

  **Результат:** Ноль, если два идентификатора thread относятся к разным thread.
  В противном случае возвращается ненулевое значение.

  **Форма вызова [`thrd_equal`](../../docs/core_catalog/bindings/os.lm2#L13150):**

  ```lm2
  os.thread\tinycthread\thrd_equal(input_thr0 input_thr1)
  ```

  **Реализация C:** [tinycthread.c:403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.c&lang=ru#line-403)

  Источник: [tinycthread.h:347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=ru#line-347) · [LMX adapter: os.lm2:13142](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-13142) · [tinycthread.h:352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=ru#line-352) · [LMX adapter: os.lm2:13142](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-13142)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_tinycthread.ru.md#method-capi_dd46ba538bf8ad27).

  <a id="reading-method-capi_dd46ba538bf8ad27"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\thrd_exit`](../../docs/core_catalog/bindings/os.lm2#L12899)

  Завершить выполнение вызывающего thread.

  **Форма вызова [`thrd_exit`](../../docs/core_catalog/bindings/os.lm2#L12899):**

  ```lm2
  os.thread\tinycthread\thrd_exit(input_res)
  ```

  **Реализация C:** [tinycthread.c:412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.c&lang=ru#line-412)

  Источник: [tinycthread.h:354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=ru#line-354) · [LMX adapter: os.lm2:12894](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12894) · [tinycthread.h:357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=ru#line-357) · [LMX adapter: os.lm2:12894](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12894)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_tinycthread.ru.md#method-capi_04aa9365a56af247).

  <a id="reading-method-capi_04aa9365a56af247"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\thrd_join`](../../docs/core_catalog/bindings/os.lm2#L13026)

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

  Лицензия примера — Zlib.

  **Форма вызова [`thrd_join`](../../docs/core_catalog/bindings/os.lm2#L13026):**

  ```lm2
  os.thread\tinycthread\thrd_join(input_thr input_res)
  ```

  **Реализация C:** [tinycthread.c:426](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.c&lang=ru#line-426)

  Источник: [tinycthread.h:359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=ru#line-359) · [LMX adapter: os.lm2:13015](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-13015) · [tinycthread.h:368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=ru#line-368) · [LMX adapter: os.lm2:13015](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-13015)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_tinycthread.ru.md#method-capi_2f84f25e3140cbce).

  <a id="reading-method-capi_2f84f25e3140cbce"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

<a id="example-capi_dd46ba538bf8ad27"></a>
#### Пример на LMX · `thrd_equal`

Сравним обозначения двух действующих потоков, основного и созданного им рабочего. Для этого у TinyCThread есть специальная операция.

```lm2
SameThread:
    owner :os.thread\tinycthread\thrd_t
    worker :os.thread\tinycthread\thrd_t
    return: int
    run:
        return: os.thread\tinycthread\thrd_equal(owner worker)
```

Результат 0 подтверждает, что это разные потоки. Сравнение не зависит от способа хранения их идентификаторов.

[`thrd_equal`](../../docs/core_catalog/bindings/help/systems_tinycthread.ru.md#method-capi_dd46ba538bf8ad27) · [Исходные данные](../../docs/core_catalog/bindings/systems_tinycthread.help.lm2#L52) · [Проверка вызова](../../docs/core_catalog/bindings/systems_tinycthread.help.lm2#L65)

**Практические примеры**

- [Хранить контекст в локальном слоте потока](../../docs/core_catalog/bindings/help/systems_tinycthread.ru.md#scenario-more_systems_thread_local_slot)

### Сигналы и их обработчики

Сигнал можно направить обработчику или изменить его блокировку в текущем контексте.

`signal_handler` — callback, которому APR передаёт номер полученного сигнала для обработки в выделенном потоке.

- [`os.thread\setup_signal_thread`](../../docs/core_catalog/bindings/os.lm2#L9567)

  Настройте процесс для одного thread, который будет использоваться для всей обработки сигналов.

  **Форма вызова [`apr_setup_signal_thread`](../../docs/core_catalog/bindings/os.lm2#L9567):**

  ```lm2
  os.thread\apr\setup_signal_thread()
  ```

  <a id="worked-capi_b3b9b225b1d9f692"></a>
  **Пример на LMX · `apr_setup_signal_thread`**

  Вызовем `setup_signal_thread` один раз и сравним код с ожидаемым для этого случая.

  ```lm2
  observed :os.thread\apr\apr_status_t os.thread\apr\setup_signal_thread()
  matched :int (observed = expectedStatus)
  ```

  Пусть `expectedStatus` содержит ожидаемый код того же типа. Тогда 1 означает совпадение, в том числе при проверке ожидаемой ошибки.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  предупреждение: это должно быть вызвано до создания каких-либо thread

  </details>

  **Реализация C — варианты исходников:** [netware/signals.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fnetware%2Fsignals.c&lang=ru#line-67) · [unix/signals.c:393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Funix%2Fsignals.c&lang=ru#line-393)

  Источник: [apr_thread_proc.h:807](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_proc.h&lang=ru#line-807) · [LMX adapter: os.lm2:9561](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-9561) · [apr_thread_proc.h:811](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_proc.h&lang=ru#line-811) · [LMX adapter: os.lm2:9561](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-9561)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_b3b9b225b1d9f692).

  <a id="reading-method-capi_b3b9b225b1d9f692"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\signal_thread`](../../docs/core_catalog/bindings/os.lm2#L8536)

  Заставьте текущий thread прослушивать сигналы. Этот thread будет работать вечно, вызывая предоставленную function всякий раз, когда получает сигнал. Эти function должны возвращать 1, если сигнал был обработан, и 0 в противном случае. В версии APR 1.6 и более ранних версиях SIGUSR2 был частью этих игнорируемых сигналов и поэтому никогда не передавался в signal_handler. Начиная с APR 1.7 , это уже не так, поэтому SIGUSR2 можно обрабатывать в signal_handler и действовать так же, как и другие асинхронные сигналы.

  **Форма вызова [`apr_signal_thread`](../../docs/core_catalog/bindings/os.lm2#L8536):**

  ```lm2
  os.thread\apr\signal_thread(input_signal_handler)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. Синхронные сигналы, такие как SIGABRT/SIGSEGV/SIGBUS/... a, игнорируются function apr_signal_thread() и, следовательно, не могут ожидаться этой function (они продолжают обрабатываться операционной системой или ее собственным интерфейсом сигналов).

  </details>

  **Реализация C:** [signals.c:313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Funix%2Fsignals.c&lang=ru#line-313)

  Источник: [apr_thread_proc.h:813](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_proc.h&lang=ru#line-813) · [LMX adapter: os.lm2:8527](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-8527) · [apr_thread_proc.h:827](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_proc.h&lang=ru#line-827) · [LMX adapter: os.lm2:8527](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-8527)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_1d4abd801065e6ef).

  <a id="reading-method-capi_1d4abd801065e6ef"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

### Однократная подготовка

Эти операции согласуют выполнение общей подготовки между участниками.

`control` — состояние однократной инициализации, разделяемый вызывающими потоками; `func` выполняется один раз. `apr_thread_once_init` создаёт `control` в pool `p`.

- [`os.thread\thread_once`](../../docs/core_catalog/bindings/os.lm2#L9080)

  Запустите указанную function один раз, независимо от того, сколько thread ее вызывают.

  **Форма вызова [`apr_thread_once`](../../docs/core_catalog/bindings/os.lm2#L9080):**

  ```lm2
  os.thread\apr\thread_once(input_control input_func)
  ```

  <a id="worked-capi_553093cfd65cd4d7"></a>
  **Пример на LMX · `apr_thread_once`**

  Вызовем `thread_once` один раз и сравним код с ожидаемым для этого случая.

  ```lm2
  observed :os.thread\apr\apr_status_t os.thread\apr\thread_once(control func)
  matched :int (observed = expectedStatus)
  ```

  Пусть `expectedStatus` содержит ожидаемый код того же типа. Тогда 1 означает совпадение, в том числе при проверке ожидаемой ошибки.

  <details>
  <summary>Реализация C — варианты исходников (5)</summary>

  - [beos/thread.c:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fbeos%2Fthread.c&lang=ru#line-225)
  - [netware/thread.c:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fnetware%2Fthread.c&lang=ru#line-243)
  - [os2/thread.c:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fos2%2Fthread.c&lang=ru#line-246)
  - [unix/thread.c:313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Funix%2Fthread.c&lang=ru#line-313)
  - [win32/thread.c:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fwin32%2Fthread.c&lang=ru#line-262)

  </details>

  Источник: [apr_thread_proc.h:302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_proc.h&lang=ru#line-302) · [LMX adapter: os.lm2:9070](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-9070) · [apr_thread_proc.h:311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_proc.h&lang=ru#line-311) · [LMX adapter: os.lm2:9070](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-9070)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_553093cfd65cd4d7).

  <a id="reading-method-capi_553093cfd65cd4d7"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\thread_once_init`](../../docs/core_catalog/bindings/os.lm2#L9308)

  Инициализируйте переменную управления для apr_thread_once. Если это не вызывается, apr_initialize не будет работать.

  **Форма вызова [`apr_thread_once_init`](../../docs/core_catalog/bindings/os.lm2#L9308):**

  ```lm2
  os.thread\apr\thread_once_init(input_control input_p)
  ```

  <details>
  <summary>Реализация C — варианты исходников (5)</summary>

  - [beos/thread.c:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fbeos%2Fthread.c&lang=ru#line-209)
  - [netware/thread.c:236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fnetware%2Fthread.c&lang=ru#line-236)
  - [os2/thread.c:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fos2%2Fthread.c&lang=ru#line-234)
  - [unix/thread.c:303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Funix%2Fthread.c&lang=ru#line-303)
  - [win32/thread.c:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fwin32%2Fthread.c&lang=ru#line-255)

  </details>

  Источник: [apr_thread_proc.h:293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_proc.h&lang=ru#line-293) · [LMX adapter: os.lm2:9300](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-9300) · [apr_thread_proc.h:299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_proc.h&lang=ru#line-299) · [LMX adapter: os.lm2:9300](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-9300)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_3c7cbb51d4bdf87a).

  <a id="reading-method-capi_3c7cbb51d4bdf87a"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

### Чтение состояния и параметров

Запросы возвращают свойства существующего объекта, размеры и результаты предыдущей работы.

`attr` — атрибуты потока; `guardsize` задаёт защитную область, `stacksize` — размер стека. Оба размера задаются в байтах.

- [`os.thread\threadattr_guardsize_set`](../../docs/core_catalog/bindings/os.lm2#L9119)

  Установите размер области защиты stack для вновь создаваемых thread.

  **Форма вызова [`apr_threadattr_guardsize_set`](../../docs/core_catalog/bindings/os.lm2#L9119):**

  ```lm2
  os.thread\apr\threadattr_guardsize_set(input_attr input_guardsize)
  ```

  <a id="worked-capi_7abd52b8140a5e6c"></a>
  **Пример на LMX · `apr_threadattr_guardsize_set`**

  Вызовем `threadattr_guardsize_set` один раз и сравним код с ожидаемым для этого случая.

  ```lm2
  observed :os.thread\apr\apr_status_t os.thread\apr\threadattr_guardsize_set(attr guardsize)
  matched :int (observed = expectedStatus)
  ```

  Пусть `expectedStatus` содержит ожидаемый код того же типа. Тогда 1 означает совпадение, в том числе при проверке ожидаемой ошибки.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  примечание: реализации библиотеки thread обычно используют "guard area" после stack каждого thread, который не доступен для чтения или записи, так что переполнение stack вызывает ошибку сегмента; это потребляет, например. 4 КБ memory и увеличивает затраты на управление memory.  Установка размера защитной области на ноль, следовательно, снижает надежность поведения при переполнении stack в пользу производительности.

  </details>

  <details>
  <summary>Реализация C — варианты исходников (5)</summary>

  - [beos/thread.c:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fbeos%2Fthread.c&lang=ru#line-59)
  - [netware/thread.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fnetware%2Fthread.c&lang=ru#line-61)
  - [os2/thread.c:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fos2%2Fthread.c&lang=ru#line-63)
  - [unix/thread.c:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Funix%2Fthread.c&lang=ru#line-120)
  - [win32/thread.c:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fwin32%2Fthread.c&lang=ru#line-69)

  </details>

  Источник: [apr_thread_proc.h:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_proc.h&lang=ru#line-246) · [LMX adapter: os.lm2:9111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-9111) · [apr_thread_proc.h:256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_proc.h&lang=ru#line-256) · [LMX adapter: os.lm2:9111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-9111)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_7abd52b8140a5e6c).

  <a id="reading-method-capi_7abd52b8140a5e6c"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\threadattr_stacksize_set`](../../docs/core_catalog/bindings/os.lm2#L9131)

  Установите размер stack вновь создаваемых thread.

  **Форма вызова [`apr_threadattr_stacksize_set`](../../docs/core_catalog/bindings/os.lm2#L9131):**

  ```lm2
  os.thread\apr\threadattr_stacksize_set(input_attr input_stacksize)
  ```

  <details>
  <summary>Реализация C — варианты исходников (5)</summary>

  - [beos/thread.c:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fbeos%2Fthread.c&lang=ru#line-53)
  - [netware/thread.c:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fnetware%2Fthread.c&lang=ru#line-54)
  - [os2/thread.c:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fos2%2Fthread.c&lang=ru#line-56)
  - [unix/thread.c:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Funix%2Fthread.c&lang=ru#line-104)
  - [win32/thread.c:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fwin32%2Fthread.c&lang=ru#line-62)

  </details>

  Источник: [apr_thread_proc.h:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_proc.h&lang=ru#line-238) · [LMX adapter: os.lm2:9123](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-9123) · [apr_thread_proc.h:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_proc.h&lang=ru#line-243) · [LMX adapter: os.lm2:9123](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-9123)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_6a03d3c14887632a).

  <a id="reading-method-capi_6a03d3c14887632a"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

### Таймеры и время

Таймер планирует обработку после заданного интервала; запросы времени помогают определить следующий шаг.

`time_point` задаёт длительность ожидания как `timespec`: секунды и наносекунды; `remaining` принимает неиспользованный остаток при прерывании. `thrd_yield` вызывается без аргументов.

- [`os.thread\thrd_sleep`](../../docs/core_catalog/bindings/os.lm2#L12950)

  Усыпите вызывающий thread. Приостановить выполнение вызывающего thread.

  **Результат:** 0 (ноль) при успешном переходе в режим сна или -1, если произошло прерывание.

  **Форма вызова [`thrd_sleep`](../../docs/core_catalog/bindings/os.lm2#L12950):**

  ```lm2
  os.thread\tinycthread\thrd_sleep(input_time_point input_remaining)
  ```

  <a id="worked-capi_eda223a0470adaa0"></a>
  **Пример на LMX · `thrd_sleep`**

  Сверим ответ `thrd_sleep` с контрольным значением `expected` того же типа.

  ```lm2
  int:
      observed := os.thread\tinycthread\thrd_sleep(time_point remaining)
      matches := observed = expected
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  **Реализация C:** [tinycthread.c:459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.c&lang=ru#line-459)

  Источник: [tinycthread.h:370](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=ru#line-370) · [LMX adapter: os.lm2:12939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12939) · [tinycthread.h:380](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=ru#line-380) · [LMX adapter: os.lm2:12939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12939)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_tinycthread.ru.md#method-capi_eda223a0470adaa0).

  <a id="reading-method-capi_eda223a0470adaa0"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\thrd_yield`](../../docs/core_catalog/bindings/os.lm2#L13060)

  Передать выполнение другому thread. Разрешить запуск других thread, даже если текущий thread обычно продолжает работать.

  **Форма вызова [`thrd_yield`](../../docs/core_catalog/bindings/os.lm2#L13060):**

  ```lm2
  os.thread\tinycthread\thrd_yield()
  ```

  **Реализация C:** [tinycthread.c:506](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.c&lang=ru#line-506)

  Источник: [tinycthread.h:382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=ru#line-382) · [LMX adapter: os.lm2:13054](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-13054) · [tinycthread.h:386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=ru#line-386) · [LMX adapter: os.lm2:13054](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-13054)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_tinycthread.ru.md#method-capi_79b424762d76bcdc).

  <a id="reading-method-capi_79b424762d76bcdc"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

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

- [`os.thread\CreateMutex`](../../docs/core_catalog/bindings/os.lm2#L12402)

  Создайте новый mutex.

  **Результат:** инициализированный и разблокированный mutex или NULL в случае сбоя; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_CreateMutex`](../../docs/core_catalog/bindings/os.lm2#L12402):**

  ```lm2
  os.thread\sdl\CreateMutex()
  ```

  <a id="worked-capi_55d357ceb1608b70"></a>
  **Пример на LMX · `SDL_CreateMutex`**

  Два потока меняют один счётчик. Создадим для него мьютекс, который разрешает доступ по очереди.

  ```lm2
  SharedAccess:
      return: @os.thread\sdl\SDL_Mutex
      run:
          return: os.thread\sdl\CreateMutex()
  ```

  Проверьте полученный указатель. Новый мьютекс свободен. После завершения работы обоих потоков освободите его через SDL_DestroyMutex.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Все вновь создаваемые mutex начинаются с состояния _unlocked_.

  Вызовы SDL_LockMutex() не вернут результат, пока mutex заблокирован другим thread. См. SDL_TryLockMutex(), чтобы попытаться заблокировать без lock.

  mutex SDL являются реентерабельными.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_DestroyMutex
  са: SDL_LockMutex
  са: SDL_TryLockMutex
  са: SDL_UnlockMutex

  </details>

  <details>
  <summary>Реализация C — варианты исходников (6)</summary>

  - [generic/SDL_sysmutex.c:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fgeneric%2FSDL_sysmutex.c&lang=ru#line-34)
  - [n3ds/SDL_sysmutex.c:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fn3ds%2FSDL_sysmutex.c&lang=ru#line-29)
  - [psp/SDL_sysmutex.c:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fpsp%2FSDL_sysmutex.c&lang=ru#line-39)
  - [pthread/SDL_sysmutex.c:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fpthread%2FSDL_sysmutex.c&lang=ru#line-28)
  - [vita/SDL_sysmutex.c:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fvita%2FSDL_sysmutex.c&lang=ru#line-35)
  - [windows/SDL_sysmutex.c:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fwindows%2FSDL_sysmutex.c&lang=ru#line-182)

  </details>

  Источник: [SDL_mutex.h:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_mutex.h&lang=ru#line-298) · [LMX adapter: os.lm2:12395](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12395) · [SDL_mutex.h:320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_mutex.h&lang=ru#line-320) · [LMX adapter: os.lm2:12395](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12395)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_55d357ceb1608b70).

  <a id="reading-method-capi_55d357ceb1608b70"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\CreateRWLock`](../../docs/core_catalog/bindings/os.lm2#L12413)

  Создайте новую lock чтения/записи.

  **Результат:** инициализированная и разблокированная lock чтения/записи или NULL в случае сбоя; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_CreateRWLock`](../../docs/core_catalog/bindings/os.lm2#L12413):**

  ```lm2
  os.thread\sdl\CreateRWLock()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  lock чтения/записи полезна в ситуациях, когда несколько thread пытаются получить доступ к ресурсу, который редко обновляется. Всем thread, запрашивающим lock read-only, будет разрешено работать параллельно; если thread запрашивает lock записи, ему будет предоставлен монопольный доступ. Это позволяет нескольким thread безопасно использовать ресурс одновременно, если они обещают не изменять его, а когда его необходимо изменить, rwlock будет служить шлюзом, гарантирующим безопасное внесение этих изменений.

  В правильной ситуации rwlock может быть более эффективным, чем mutex, который позволяет работать только одному thread одновременно, даже если он не будет изменять данные.

  Все вновь создаваемые lock чтения/записи начинаются с состояния _unlocked_.

  Вызовы SDL_LockRWLockForReading() и SDL_LockRWLockForWriting не вернут результат, пока rwlock заблокирован _for writing_ другим thread. См. SDL_TryLockRWLockForReading() и SDL_TryLockRWLockForWriting(), чтобы попытаться заблокировать без lock.

  SDL lock чтения/записи рекурсивны только для блокировок read-only! Они не гарантируют честности и не предоставляют доступ в порядке FIFO! Они не гарантированно отдают предпочтение писателям. Вы не можете заблокировать rwlock для доступа read-only и записи одновременно из одного и того же thread (поэтому вы не можете повысить lock read-only до lock записи без предварительной разблокировки).

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_DestroyRWLock
  са: SDL_LockRWLockForReading
  са: SDL_LockRWLockForWriting
  са: SDL_TryLockRWLockForReading
  са: SDL_TryLockRWLockForWriting
  са: SDL_UnlockRWLock

  </details>

  **Реализация C — варианты исходников:** [SDL_sysrwlock.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fpthread%2FSDL_sysrwlock.c&lang=ru#line-32) · [SDL_sysrwlock_srw.c:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fwindows%2FSDL_sysrwlock_srw.c&lang=ru#line-157)

  Источник: [SDL_mutex.h:440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_mutex.h&lang=ru#line-440) · [LMX adapter: os.lm2:12405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12405) · [SDL_mutex.h:482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_mutex.h&lang=ru#line-482) · [LMX adapter: os.lm2:12405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12405)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6363dd894102b85d).

  <a id="reading-method-capi_6363dd894102b85d"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`os.thread\global_mutex_child_init`](../../docs/core_catalog/bindings/os.lm2#L9214)

  Повторно откройте mutex в дочернем процессе. Эту function необходимо вызывать для обеспечения переносимости, даже если базовый механизм lock этого не требует.

  **Форма вызова [`apr_global_mutex_child_init`](../../docs/core_catalog/bindings/os.lm2#L9214):**

  ```lm2
  os.thread\apr\global_mutex_child_init(input_mutex input_fname input_pool)
  ```

  **Реализация C:** [global_mutex.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Funix%2Fglobal_mutex.c&lang=ru#line-82)

  Источник: [apr_global_mutex.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_global_mutex.h&lang=ru#line-81) · [LMX adapter: os.lm2:9201](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-9201) · [apr_global_mutex.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_global_mutex.h&lang=ru#line-92) · [LMX adapter: os.lm2:9201](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-9201)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_f694402fb04517e4).

  <a id="reading-method-capi_f694402fb04517e4"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\global_mutex_create`](../../docs/core_catalog/bindings/os.lm2#L9196)

  Создайте и инициализируйте mutex, который можно использовать для синхронизации процессов и thread. Примечание. Использование этого API требует значительных накладных расходов, если требуется только взаимное исключение между процессами или thread. См. apr_proc_mutex.h и apr_thread_mutex.h для более специализированных процедур lock.

  **Форма вызова [`apr_global_mutex_create`](../../docs/core_catalog/bindings/os.lm2#L9196):**

  ```lm2
  os.thread\apr\global_mutex_create(input_mutex input_fname input_mech input_pool)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  предупреждение: проверьте, что APR_HAS_foo_SERIALIZE определяет, поддерживает ли платформа APR_LOCK_foo.  Портативным является только APR_LOCK_DEFAULT.

  </details>

  **Реализация C:** [global_mutex.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Funix%2Fglobal_mutex.c&lang=ru#line-46)

  Источник: [apr_global_mutex.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_global_mutex.h&lang=ru#line-51) · [LMX adapter: os.lm2:9179](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-9179) · [apr_global_mutex.h:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_global_mutex.h&lang=ru#line-76) · [LMX adapter: os.lm2:9179](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-9179)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_24327330ee56849b).

  <a id="reading-method-capi_24327330ee56849b"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\cute_mutex_create`](../../docs/core_catalog/bindings/help/bundles_extra_cute_sync.md#method-capi_976e1f48c0ed3e12)

  Создает разблокированный mutex.

  **Форма вызова `cute_mutex_create`:** Объявление f() в C99 не задаёт требования к argument

  **Реализация в заголовке — варианты исходников:** [cute_sync.h:535](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-535) · [Описание LMX: bundles_extra_cute_sync.lmx:68](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_cute_sync.lmx&lang=ru#line-68) · [cute_sync.h:682](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-682) · [Описание LMX: bundles_extra_cute_sync.lmx:68](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_cute_sync.lmx&lang=ru#line-68) · [cute_sync.h:866](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-866) · [Описание LMX: bundles_extra_cute_sync.lmx:68](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_cute_sync.lmx&lang=ru#line-68)

  Источник: [cute_sync.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-77) · [Описание LMX: bundles_extra_cute_sync.lmx:68](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_cute_sync.lmx&lang=ru#line-68) · [cute_sync.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-80) · [Описание LMX: bundles_extra_cute_sync.lmx:68](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_cute_sync.lmx&lang=ru#line-68)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_sync.ru.md#method-capi_976e1f48c0ed3e12).

  <a id="reading-method-capi_976e1f48c0ed3e12"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\mutex_init`](../../docs/core_catalog/bindings/os.lm2#L11464)

  **Форма вызова [`gb_mutex_init`](../../docs/core_catalog/bindings/os.lm2#L11464):**

  ```lm2
  os.thread\gb\mutex_init(input_m)
  ```

  **Реализация в заголовке:** [gb.h:4612](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4612) · [LMX adapter: os.lm2:11455](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11455)

  Источник: [gb.h:947](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-947) · [LMX adapter: os.lm2:11455](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11455)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_5991e23377880324).

  <a id="reading-method-capi_5991e23377880324"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\thread_mutex_create`](../../docs/core_catalog/bindings/os.lm2#L9295)

  Создайте и инициализируйте mutex, который можно использовать для синхронизации thread.

  **Форма вызова [`apr_thread_mutex_create`](../../docs/core_catalog/bindings/os.lm2#L9295):**

  ```lm2
  os.thread\apr\thread_mutex_create(input_mutex input_flags input_pool)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  предупреждение: будьте осторожны при использовании APR_THREAD_MUTEX_DEFAULT.  Хотя это наиболее оптимальный mutex с учетом характеристик производительности конкретной платформы, он будет вести себя либо как вложенная, либо как невложенная lock.

  </details>

  <details>
  <summary>Реализация C — варианты исходников (5)</summary>

  - [beos/thread_mutex.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fbeos%2Fthread_mutex.c&lang=ru#line-42)
  - [netware/thread_mutex.c:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fnetware%2Fthread_mutex.c&lang=ru#line-33)
  - [os2/thread_mutex.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fos2%2Fthread_mutex.c&lang=ru#line-37)
  - [unix/thread_mutex.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Funix%2Fthread_mutex.c&lang=ru#line-37)
  - [win32/thread_mutex.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fwin32%2Fthread_mutex.c&lang=ru#line-42)

  </details>

  Источник: [apr_thread_mutex.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_mutex.h&lang=ru#line-52) · [LMX adapter: os.lm2:9283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-9283) · [apr_thread_mutex.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_mutex.h&lang=ru#line-67) · [LMX adapter: os.lm2:9283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-9283)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_dfc91ed87e6c0e90).

  <a id="reading-method-capi_dfc91ed87e6c0e90"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\thread_rwlock_create`](../../docs/core_catalog/bindings/os.lm2#L9321)

  Создайте и инициализируйте lock чтения и записи, которую можно использовать для синхронизации thread.

  **Форма вызова [`apr_thread_rwlock_create`](../../docs/core_catalog/bindings/os.lm2#L9321):**

  ```lm2
  os.thread\apr\thread_rwlock_create(input_rwlock input_pool)
  ```

  <details>
  <summary>Реализация C — варианты исходников (6)</summary>

  - [beos/thread_rwlock.c:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fbeos%2Fthread_rwlock.c&lang=ru#line-53)
  - [netware/thread_rwlock.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fnetware%2Fthread_rwlock.c&lang=ru#line-32)
  - [os2/thread_rwlock.c:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fos2%2Fthread_rwlock.c&lang=ru#line-33)
  - [unix/thread_rwlock.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Funix%2Fthread_rwlock.c&lang=ru#line-40)
  - [unix/thread_rwlock.c:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Funix%2Fthread_rwlock.c&lang=ru#line-142)
  - [win32/thread_rwlock.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fwin32%2Fthread_rwlock.c&lang=ru#line-37)

  </details>

  Источник: [apr_thread_rwlock.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_rwlock.h&lang=ru#line-53) · [LMX adapter: os.lm2:9313](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-9313) · [apr_thread_rwlock.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_rwlock.h&lang=ru#line-60) · [LMX adapter: os.lm2:9313](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-9313)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_437ba53d5061ce11).

  <a id="reading-method-capi_437ba53d5061ce11"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\mtx_init`](../../docs/core_catalog/bindings/os.lm2#L12966)

  Создайте object-mutex. `mtx_plain` для простого нерекурсивного mutex `mtx_timed` для нерекурсивного mutex, поддерживающего timeout `mtx_try` для нерекурсивного mutex, поддерживающего проверку и возврат `mtx_plain` | `mtx_recursive` ( (то же, что `mtx_plain`, но рекурсивно) `mtx_timed` | `mtx_recursive` (то же, что `mtx_timed`, но рекурсивно) `mtx_try` | `mtx_recursive` ( то же, что `mtx_try`, но рекурсивно)

  **Результат:** `thrd_success` в случае успеха или `thrd_error`, если запрос не может быть выполнен.

  **Форма вызова [`mtx_init`](../../docs/core_catalog/bindings/os.lm2#L12966):**

  ```lm2
  os.thread\tinycthread\mtx_init(input_mtx input_type)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Стандартные, полезные определения

  </details>

  **Реализация C:** [tinycthread.c:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.c&lang=ru#line-50)

  Источник: [tinycthread.c:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.c&lang=ru#line-39) · [tinycthread.h:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=ru#line-188) · [LMX adapter: os.lm2:12955](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12955)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_tinycthread.ru.md#method-capi_c9ec46b33ddf0e4d).

  <a id="reading-method-capi_c9ec46b33ddf0e4d"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\cute_rw_lock_create`](../../docs/core_catalog/bindings/help/bundles_extra_cute_sync.md#method-capi_5c534ed27f6792c0)

  Создает разблокированную lock чтения/записи взаимного исключения. Замок `rw` может безопасно храниться в stack.

  **Форма вызова `cute_rw_lock_create`:** Объявление f() в C99 не задаёт требования к argument

  **Реализация в заголовке:** [cute_sync.h:1144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-1144) · [Описание LMX: bundles_extra_cute_sync.lmx:74](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_cute_sync.lmx&lang=ru#line-74)

  Источник: [cute_sync.h:233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-233) · [Описание LMX: bundles_extra_cute_sync.lmx:74](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_cute_sync.lmx&lang=ru#line-74) · [cute_sync.h:237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-237) · [Описание LMX: bundles_extra_cute_sync.lmx:74](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_cute_sync.lmx&lang=ru#line-74)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_sync.ru.md#method-capi_5c534ed27f6792c0).

  <a id="reading-method-capi_5c534ed27f6792c0"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

#### Завершение и освобождение

`mutex`, `rwlock`, `m`, `mtx` или `rw` выбирает созданный объект синхронизации для destroy. Используйте destroy из того же API, что и create/init.

- [`os.thread\DestroyMutex`](../../docs/core_catalog/bindings/os.lm2#L12530)

  Уничтожить mutex, созданный с помощью SDL_CreateMutex().

  **Форма вызова [`SDL_DestroyMutex`](../../docs/core_catalog/bindings/os.lm2#L12530):**

  ```lm2
  os.thread\sdl\DestroyMutex(input_mutex)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эту function необходимо вызывать для любого mutex, который больше не нужен. Неспособность уничтожить mutex приведет к утечке системной memory или ресурсов. Хотя уничтожение mutex _unlocked_ безопасно, попытка уничтожить заблокированный mutex небезопасна и может привести к неопределенному поведению в зависимости от платформы.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_CreateMutex

  </details>

  <details>
  <summary>Реализация C — варианты исходников (6)</summary>

  - [generic/SDL_sysmutex.c:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fgeneric%2FSDL_sysmutex.c&lang=ru#line-54)
  - [n3ds/SDL_sysmutex.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fn3ds%2FSDL_sysmutex.c&lang=ru#line-38)
  - [psp/SDL_sysmutex.c:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fpsp%2FSDL_sysmutex.c&lang=ru#line-59)
  - [pthread/SDL_sysmutex.c:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fpthread%2FSDL_sysmutex.c&lang=ru#line-54)
  - [vita/SDL_sysmutex.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fvita%2FSDL_sysmutex.c&lang=ru#line-55)
  - [windows/SDL_sysmutex.c:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fwindows%2FSDL_sysmutex.c&lang=ru#line-207)

  </details>

  Источник: [SDL_mutex.h:393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_mutex.h&lang=ru#line-393) · [LMX adapter: os.lm2:12525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12525) · [SDL_mutex.h:410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_mutex.h&lang=ru#line-410) · [LMX adapter: os.lm2:12525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12525)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9a22f05bb899edc9).

  <a id="reading-method-capi_9a22f05bb899edc9"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\DestroyRWLock`](../../docs/core_catalog/bindings/os.lm2#L12609)

  Уничтожьте lock чтения/записи, созданную с помощью SDL_CreateRWLock().

  **Форма вызова [`SDL_DestroyRWLock`](../../docs/core_catalog/bindings/os.lm2#L12609):**

  ```lm2
  os.thread\sdl\DestroyRWLock(input_rwlock)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эту function необходимо вызывать при любой lock чтения/записи, которая больше не нужна. Неспособность уничтожить rwlock приведет к утечке системной memory или ресурсов. Хотя уничтожить rwlock _unlocked_ безопасно, пытаться уничтожить заблокированный rwlock небезопасно, что может привести к неопределенному поведению в зависимости от платформы.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_CreateRWLock

  </details>

  **Реализация C — варианты исходников:** [SDL_sysrwlock.c:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fpthread%2FSDL_sysrwlock.c&lang=ru#line-48) · [SDL_sysrwlock_srw.c:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fwindows%2FSDL_sysrwlock_srw.c&lang=ru#line-186)

  Источник: [SDL_mutex.h:643](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_mutex.h&lang=ru#line-643) · [LMX adapter: os.lm2:12604](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12604) · [SDL_mutex.h:660](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_mutex.h&lang=ru#line-660) · [LMX adapter: os.lm2:12604](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12604)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e57fed687223c70f).

  <a id="reading-method-capi_e57fed687223c70f"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`os.thread\global_mutex_destroy`](../../docs/core_catalog/bindings/os.lm2#L9625)

  Уничтожьте mutex и освободите memory, связанную с lock.

  **Форма вызова [`apr_global_mutex_destroy`](../../docs/core_catalog/bindings/os.lm2#L9625):**

  ```lm2
  os.thread\apr\global_mutex_destroy(input_mutex)
  ```

  <a id="worked-capi_adc78b75b2e28bfe"></a>
  **Пример на LMX · `apr_global_mutex_destroy`**

  Вызовем `global_mutex_destroy` один раз и сравним код с ожидаемым для этого случая.

  ```lm2
  observed :os.thread\apr\apr_status_t os.thread\apr\global_mutex_destroy(mutex)
  matched :int (observed = expectedStatus)
  ```

  Пусть `expectedStatus` содержит ожидаемый код того же типа. Тогда 1 означает совпадение, в том числе при проверке ожидаемой ошибки.

  **Реализация C:** [global_mutex.c:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Funix%2Fglobal_mutex.c&lang=ru#line-215)

  Источник: [apr_global_mutex.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_global_mutex.h&lang=ru#line-130) · [LMX adapter: os.lm2:9619](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-9619) · [apr_global_mutex.h:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_global_mutex.h&lang=ru#line-134) · [LMX adapter: os.lm2:9619](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-9619)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_adc78b75b2e28bfe).

  <a id="reading-method-capi_adc78b75b2e28bfe"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\cute_mutex_destroy`](../../docs/core_catalog/bindings/os.lm2#L10762)

  **Форма вызова [`cute_mutex_destroy`](../../docs/core_catalog/bindings/os.lm2#L10762):**

  ```lm2
  os.thread\cute_sync\cute_mutex_destroy(input_mutex)
  ```

  **Реализация в заголовке — варианты исходников:** [cute_sync.h:562](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-562) · [LMX adapter: os.lm2:10758](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10758) · [cute_sync.h:708](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-708) · [LMX adapter: os.lm2:10758](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10758) · [cute_sync.h:891](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-891) · [LMX adapter: os.lm2:10758](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10758)

  Источник: [cute_sync.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-97) · [LMX adapter: os.lm2:10758](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10758)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_sync.ru.md#method-capi_8d9fbf7bab4062b0).

  <a id="reading-method-capi_8d9fbf7bab4062b0"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\mutex_destroy`](../../docs/core_catalog/bindings/os.lm2#L11459)

  **Форма вызова [`gb_mutex_destroy`](../../docs/core_catalog/bindings/os.lm2#L11459):**

  ```lm2
  os.thread\gb\mutex_destroy(input_m)
  ```

  **Реализация в заголовке:** [gb.h:4622](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4622) · [LMX adapter: os.lm2:11455](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11455)

  Источник: [gb.h:948](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-948) · [LMX adapter: os.lm2:11455](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11455)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_3ebfe1d1ef728b9c).

  <a id="reading-method-capi_3ebfe1d1ef728b9c"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\thread_mutex_destroy`](../../docs/core_catalog/bindings/os.lm2#L9784)

  Уничтожьте mutex и освободите memory, связанную с lock.

  **Форма вызова [`apr_thread_mutex_destroy`](../../docs/core_catalog/bindings/os.lm2#L9784):**

  ```lm2
  os.thread\apr\thread_mutex_destroy(input_mutex)
  ```

  <details>
  <summary>Реализация C — варианты исходников (5)</summary>

  - [beos/thread_mutex.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fbeos%2Fthread_mutex.c&lang=ru#line-191)
  - [netware/thread_mutex.c:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fnetware%2Fthread_mutex.c&lang=ru#line-166)
  - [os2/thread_mutex.c:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fos2%2Fthread_mutex.c&lang=ru#line-100)
  - [unix/thread_mutex.c:323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Funix%2Fthread_mutex.c&lang=ru#line-323)
  - [win32/thread_mutex.c:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fwin32%2Fthread_mutex.c&lang=ru#line-169)

  </details>

  Источник: [apr_thread_mutex.h:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_mutex.h&lang=ru#line-103) · [LMX adapter: os.lm2:9778](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-9778) · [apr_thread_mutex.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_mutex.h&lang=ru#line-107) · [LMX adapter: os.lm2:9778](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-9778)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_b1f44a2b523467e6).

  <a id="reading-method-capi_b1f44a2b523467e6"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\thread_rwlock_destroy`](../../docs/core_catalog/bindings/os.lm2#L9816)

  Уничтожьте lock чтения и записи и освободите связанную memory.

  **Форма вызова [`apr_thread_rwlock_destroy`](../../docs/core_catalog/bindings/os.lm2#L9816):**

  ```lm2
  os.thread\apr\thread_rwlock_destroy(input_rwlock)
  ```

  <details>
  <summary>Реализация C — варианты исходников (6)</summary>

  - [beos/thread_rwlock.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fbeos%2Fthread_rwlock.c&lang=ru#line-179)
  - [netware/thread_rwlock.c:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fnetware%2Fthread_rwlock.c&lang=ru#line-91)
  - [os2/thread_rwlock.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fos2%2Fthread_rwlock.c&lang=ru#line-179)
  - [unix/thread_rwlock.c:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Funix%2Fthread_rwlock.c&lang=ru#line-135)
  - [unix/thread_rwlock.c:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Funix%2Fthread_rwlock.c&lang=ru#line-173)
  - [win32/thread_rwlock.c:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fwin32%2Fthread_rwlock.c&lang=ru#line-160)

  </details>

  Источник: [apr_thread_rwlock.h:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_rwlock.h&lang=ru#line-109) · [LMX adapter: os.lm2:9810](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-9810) · [apr_thread_rwlock.h:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_rwlock.h&lang=ru#line-113) · [LMX adapter: os.lm2:9810](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-9810)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_3169cadf575645d8).

  <a id="reading-method-capi_3169cadf575645d8"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\mtx_destroy`](../../docs/core_catalog/bindings/os.lm2#L13137)

  Освободите все ресурсы, используемые данным mutex.

  **Форма вызова [`mtx_destroy`](../../docs/core_catalog/bindings/os.lm2#L13137):**

  ```lm2
  os.thread\tinycthread\mtx_destroy(input_mtx)
  ```

  **Реализация C:** [tinycthread.c:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.c&lang=ru#line-71)

  Источник: [tinycthread.h:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=ru#line-202) · [LMX adapter: os.lm2:13132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-13132) · [tinycthread.h:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=ru#line-205) · [LMX adapter: os.lm2:13132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-13132)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_tinycthread.ru.md#method-capi_119d50abe17cb7d6).

  <a id="reading-method-capi_119d50abe17cb7d6"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\cute_rw_lock_destroy`](../../docs/core_catalog/bindings/os.lm2#L10784)

  Уничтожает внутренние semaphore и mutex.

  **Форма вызова [`cute_rw_lock_destroy`](../../docs/core_catalog/bindings/os.lm2#L10784):**

  ```lm2
  os.thread\cute_sync\cute_rw_lock_destroy(input_rw)
  ```

  **Реализация в заголовке:** [cute_sync.h:1203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-1203) · [LMX adapter: os.lm2:10767](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10767)

  Источник: [cute_sync.h:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-262) · [LMX adapter: os.lm2:10767](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10767) · [cute_sync.h:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-265) · [LMX adapter: os.lm2:10767](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10767)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_sync.ru.md#method-capi_47bd4ab7f5be3f30).

  <a id="reading-method-capi_47bd4ab7f5be3f30"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

#### Операции над рабочим состоянием

| Аргументы | Назначение и применение |
| --- | --- |
| `mutex`, `rwlock`, `lock`, `m`, `mtx`, `rw` | Объект `mutex`/`rwlock`/spinlock задаёт синхронизируемое место; `lock`/trylock/unlock выбирает действие, read/write — вид `rwlock`. |
| `timeout`, `ts` | APR timedlock принимает относительный `timeout` в микросекундах; `mtx_timedlock` — абсолютный UTC срок в timespec. |
| `a`, `time_out` | GB atomic spin `lock` использует atomic `a`; `time_out` ограничивает число попыток, отрицательное значение оставляет ожидание без такого предела. |

- [`os.thread\LockMutex`](../../docs/core_catalog/bindings/os.lm2#L12536)

  Заблокируйте mutex.

  **Форма вызова [`SDL_LockMutex`](../../docs/core_catalog/bindings/os.lm2#L12536):**

  ```lm2
  os.thread\sdl\LockMutex(input_mutex)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это будет блокироваться до тех пор, пока mutex не станет доступен, то есть он не окажется в разблокированном состоянии и OS не выберет вызывающую сторону в качестве следующего thread для его lock. Из всех thread, ожидающих lock mutex, только один может сделать это одновременно.

  thread-владельцу разрешено блокировать уже заблокированный mutex. Он должен разблокировать его столько же раз, прежде чем он станет доступным для других thread в системе (это известно как "recursive mutex").

  Эта function не дает сбоя; если mutex NULL, он немедленно вернется, ничего не заблокировав. Если mutex действителен, эта function всегда будет блокироваться до тех пор, пока не сможет заблокировать mutex, и вернется с заблокированным им.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_TryLockMutex
  са: SDL_UnlockMutex

  </details>

  <details>
  <summary>Реализация C — варианты исходников (6)</summary>

  - [generic/SDL_sysmutex.c:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fgeneric%2FSDL_sysmutex.c&lang=ru#line-64)
  - [n3ds/SDL_sysmutex.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fn3ds%2FSDL_sysmutex.c&lang=ru#line-43)
  - [psp/SDL_sysmutex.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fpsp%2FSDL_sysmutex.c&lang=ru#line-67)
  - [pthread/SDL_sysmutex.c:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fpthread%2FSDL_sysmutex.c&lang=ru#line-62)
  - [vita/SDL_sysmutex.c:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fvita%2FSDL_sysmutex.c&lang=ru#line-63)
  - [windows/SDL_sysmutex.c:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fwindows%2FSDL_sysmutex.c&lang=ru#line-214)

  </details>

  Источник: [SDL_mutex.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_mutex.h&lang=ru#line-322) · [LMX adapter: os.lm2:12525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12525) · [SDL_mutex.h:346](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_mutex.h&lang=ru#line-346) · [LMX adapter: os.lm2:12525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12525)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6232e39dd8ae4d1b).

  <a id="reading-method-capi_6232e39dd8ae4d1b"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\LockRWLockForReading`](../../docs/core_catalog/bindings/os.lm2#L12615)

  Заблокируйте lock чтения/записи для операций _read only_.

  **Форма вызова [`SDL_LockRWLockForReading`](../../docs/core_catalog/bindings/os.lm2#L12615):**

  ```lm2
  os.thread\sdl\LockRWLockForReading(input_rwlock)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это будет блокироваться до тех пор, пока не станет доступен rwlock, то есть он не будет заблокирован для записи каким-либо другим thread. Из всех thread, ожидающих lock rwlock, все могут сделать это одновременно, если они запрашивают доступ read-only; если thread хочет заблокировать запись, только один может сделать это одновременно, и никакие другие thread, доступные read-only или нет, не могут одновременно удерживать lock.

  thread-владелец имеет право блокировать уже заблокированный rwlock для чтения. Он должен разблокировать его столько же раз, прежде чем он станет доступным для других thread в системе (это называется "recursive rwlock").

  Обратите внимание, что lock для записи не является рекурсивной (это доступно только для блокировок read-only).

  Незаконно запрашивать lock read-only у thread, который уже удерживает lock записи. Это приводит к неопределенному поведению. Разблокируйте lock записи, прежде чем запрашивать lock read-only. (Но, конечно, если у вас есть lock записи, вам в любом случае не нужны дополнительные lock для чтения.)

  Эта function не дает сбоя; если rwlock равен NULL, он немедленно вернется, ничего не заблокировав. Если rwlock действителен, эта function всегда будет блокироваться до тех пор, пока не сможет заблокировать mutex, и вернется с заблокированным им.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_LockRWLockForWriting
  са: SDL_TryLockRWLockForReading
  са: SDL_UnlockRWLock

  </details>

  **Реализация C — варианты исходников:** [SDL_sysrwlock.c:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fpthread%2FSDL_sysrwlock.c&lang=ru#line-56) · [SDL_sysrwlock_srw.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fwindows%2FSDL_sysrwlock_srw.c&lang=ru#line-193)

  Источник: [SDL_mutex.h:484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_mutex.h&lang=ru#line-484) · [LMX adapter: os.lm2:12604](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12604) · [SDL_mutex.h:521](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_mutex.h&lang=ru#line-521) · [LMX adapter: os.lm2:12604](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12604)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5805e9c5933e5516).

  <a id="reading-method-capi_5805e9c5933e5516"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`os.thread\LockRWLockForWriting`](../../docs/core_catalog/bindings/os.lm2#L12621)

  Заблокируйте lock чтения/записи для операций _write_.

  **Форма вызова [`SDL_LockRWLockForWriting`](../../docs/core_catalog/bindings/os.lm2#L12621):**

  ```lm2
  os.thread\sdl\LockRWLockForWriting(input_rwlock)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это будет блокироваться до тех пор, пока rwlock не станет доступным, то есть он не будет заблокирован для чтения или записи каким-либо другим thread. Только один thread может удерживать lock, когда он запрашивает доступ на запись; все остальные thread, хотят ли они также писать или хотят иметь доступ read-only, должны ждать, пока thread записи не снимет lock.

  thread-владельцу запрещено блокировать уже заблокированный rwlock для записи (read-only можно заблокировать рекурсивно, для записи нельзя). Это приводит к неопределенному поведению.

  Незаконно запрашивать lock записи у thread, который уже имеет lock read-only. Это приводит к неопределенному поведению. Разблокируйте lock read-only, прежде чем запрашивать lock записи.

  Эта function не дает сбоя; если rwlock равен NULL, он немедленно вернется, ничего не заблокировав. Если rwlock действителен, эта function всегда будет блокироваться до тех пор, пока не сможет заблокировать mutex, и вернется с заблокированным им.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_LockRWLockForReading
  са: SDL_TryLockRWLockForWriting
  са: SDL_UnlockRWLock

  </details>

  **Реализация C — варианты исходников:** [SDL_sysrwlock.c:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fpthread%2FSDL_sysrwlock.c&lang=ru#line-64) · [SDL_sysrwlock_srw.c:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fwindows%2FSDL_sysrwlock_srw.c&lang=ru#line-200)

  Источник: [SDL_mutex.h:523](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_mutex.h&lang=ru#line-523) · [LMX adapter: os.lm2:12604](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12604) · [SDL_mutex.h:554](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_mutex.h&lang=ru#line-554) · [LMX adapter: os.lm2:12604](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12604)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_999320833591e84c).

  <a id="reading-method-capi_999320833591e84c"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`os.thread\LockSpinlock`](../../docs/core_catalog/bindings/os.lm2#L12692)

  Заблокируйте спин-lock, установив для нее ненулевое значение.

  **Форма вызова [`SDL_LockSpinlock`](../../docs/core_catalog/bindings/os.lm2#L12692):**

  ```lm2
  os.thread\sdl\LockSpinlock(input_lock)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ***Обратите внимание, что спин-блокировки опасны, если вы не знаете, что делаете. Пожалуйста, будьте осторожны, используя любые спин-блокировки!***

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_TryLockSpinlock
  са: SDL_UnlockSpinlock

  </details>

  **Реализация C:** [SDL_spinlock.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fatomic%2FSDL_spinlock.c&lang=ru#line-150)

  Источник: [SDL_atomic.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_atomic.h&lang=ru#line-102) · [LMX adapter: os.lm2:12687](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12687) · [SDL_atomic.h:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_atomic.h&lang=ru#line-117) · [LMX adapter: os.lm2:12687](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12687)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ef0c05bfe9ef424e).

  <a id="reading-method-capi_ef0c05bfe9ef424e"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`os.thread\TryLockMutex`](../../docs/core_catalog/bindings/os.lm2#L12521)

  Попробуйте заблокировать mutex без lock.

  **Результат:** true в случае успеха и false, если mutex заблокируется.

  **Форма вызова [`SDL_TryLockMutex`](../../docs/core_catalog/bindings/os.lm2#L12521):**

  ```lm2
  os.thread\sdl\TryLockMutex(input_mutex)
  ```

  <a id="worked-capi_b06f069ae97ad589"></a>
  **Пример на LMX · `SDL_TryLockMutex`**

  Для обновления счётчика попробуем занять действительный мьютекс без ожидания.

  ```lm2
  TryAccess:
      mutex :@os.thread\sdl\SDL_Mutex
      return: native_bool
      run:
          return: os.thread\sdl\TryLockMutex(mutex)
  ```

  Если мьютекс занят другим потоком, получим ложь. При успехе после изменения счётчика обязательно вызовите SDL_UnlockMutex.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это работает так же, как SDL_LockMutex(), но если mutex недоступен, эта function немедленно возвращает false.

  Этот метод полезен, если вам нужен монопольный доступ к ресурсу, но вы не хотите его ждать и вернетесь к нему, чтобы повторить попытку позже.

  Эта function возвращает true, если передан mutex NULL.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_LockMutex
  са: SDL_UnlockMutex

  </details>

  <details>
  <summary>Реализация C — варианты исходников (6)</summary>

  - [generic/SDL_sysmutex.c:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fgeneric%2FSDL_sysmutex.c&lang=ru#line-84)
  - [n3ds/SDL_sysmutex.c:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fn3ds%2FSDL_sysmutex.c&lang=ru#line-50)
  - [psp/SDL_sysmutex.c:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fpsp%2FSDL_sysmutex.c&lang=ru#line-75)
  - [pthread/SDL_sysmutex.c:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fpthread%2FSDL_sysmutex.c&lang=ru#line-86)
  - [vita/SDL_sysmutex.c:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fvita%2FSDL_sysmutex.c&lang=ru#line-71)
  - [windows/SDL_sysmutex.c:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fwindows%2FSDL_sysmutex.c&lang=ru#line-221)

  </details>

  Источник: [SDL_mutex.h:348](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_mutex.h&lang=ru#line-348) · [LMX adapter: os.lm2:12514](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12514) · [SDL_mutex.h:369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_mutex.h&lang=ru#line-369) · [LMX adapter: os.lm2:12514](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12514)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b06f069ae97ad589).

  <a id="reading-method-capi_b06f069ae97ad589"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\TryLockRWLockForReading`](../../docs/core_catalog/bindings/os.lm2#L12593)

  Попробуйте заблокировать lock чтения/записи _для reading_ без lock.

  **Результат:** true в случае успеха и false, если lock заблокируется.

  **Форма вызова [`SDL_TryLockRWLockForReading`](../../docs/core_catalog/bindings/os.lm2#L12593):**

  ```lm2
  os.thread\sdl\TryLockRWLockForReading(input_rwlock)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это работает так же, как SDL_LockRWLockForReading(), но если rwlock недоступен, эта function немедленно возвращает false.

  Этот метод полезен, если вам нужен доступ к ресурсу, но вы не хотите его ждать и вернетесь к нему, чтобы повторить попытку позже.

  Попытка заблокировать доступ read-only может оказаться успешной, если другие thread удерживают lock read-only, поскольку это не предотвратит доступ.

  Эта function возвращает true, если передана rwlock NULL.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_LockRWLockForReading
  са: SDL_TryLockRWLockForWriting
  са: SDL_UnlockRWLock

  </details>

  **Реализация C — варианты исходников:** [generic/SDL_sysrwlock.c:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fgeneric%2FSDL_sysrwlock.c&lang=ru#line-142) · [pthread/SDL_sysrwlock.c:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fpthread%2FSDL_sysrwlock.c&lang=ru#line-72) · [SDL_sysrwlock_srw.c:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fwindows%2FSDL_sysrwlock_srw.c&lang=ru#line-207)

  Источник: [SDL_mutex.h:556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_mutex.h&lang=ru#line-556) · [LMX adapter: os.lm2:12586](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12586) · [SDL_mutex.h:581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_mutex.h&lang=ru#line-581) · [LMX adapter: os.lm2:12586](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12586)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_755ebdd0604da3b6).

  <a id="reading-method-capi_755ebdd0604da3b6"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`os.thread\TryLockRWLockForWriting`](../../docs/core_catalog/bindings/os.lm2#L12600)

  Попробуйте заблокировать lock чтения/записи _для writing_ без lock.

  **Результат:** true в случае успеха и false, если lock заблокируется.

  **Форма вызова [`SDL_TryLockRWLockForWriting`](../../docs/core_catalog/bindings/os.lm2#L12600):**

  ```lm2
  os.thread\sdl\TryLockRWLockForWriting(input_rwlock)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это работает так же, как SDL_LockRWLockForWriting(), но если rwlock недоступен, эта function немедленно возвращает false.

  Этот метод полезен, если вам нужен монопольный доступ к ресурсу, но вы не хотите его ждать и вернетесь к нему, чтобы повторить попытку позже.

  thread-владельцу запрещено блокировать уже заблокированный rwlock для записи (только чтение может быть заблокировано рекурсивно, запись — нет). Это приводит к неопределенному поведению.

  Незаконно запрашивать lock записи у thread, который уже имеет lock read-only. Это приводит к неопределенному поведению. Разблокируйте lock read-only, прежде чем запрашивать lock записи.

  Эта function возвращает true, если передана rwlock NULL.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_LockRWLockForWriting
  са: SDL_TryLockRWLockForReading
  са: SDL_UnlockRWLock

  </details>

  **Реализация C — варианты исходников:** [generic/SDL_sysrwlock.c:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fgeneric%2FSDL_sysrwlock.c&lang=ru#line-170) · [pthread/SDL_sysrwlock.c:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fpthread%2FSDL_sysrwlock.c&lang=ru#line-89) · [SDL_sysrwlock_srw.c:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fwindows%2FSDL_sysrwlock_srw.c&lang=ru#line-216)

  Источник: [SDL_mutex.h:583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_mutex.h&lang=ru#line-583) · [LMX adapter: os.lm2:12586](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12586) · [SDL_mutex.h:613](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_mutex.h&lang=ru#line-613) · [LMX adapter: os.lm2:12586](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12586)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_298b0dc658ac8c3b).

  <a id="reading-method-capi_298b0dc658ac8c3b"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`os.thread\TryLockSpinlock`](../../docs/core_catalog/bindings/os.lm2#L12683)

  Попробуйте заблокировать спин-lock, установив для нее ненулевое значение.

  **Результат:** true, если lock прошла успешно, false, если lock уже удержана.

  **Форма вызова [`SDL_TryLockSpinlock`](../../docs/core_catalog/bindings/os.lm2#L12683):**

  ```lm2
  os.thread\sdl\TryLockSpinlock(input_lock)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ***Обратите внимание, что спин-блокировки опасны, если вы не знаете, что делаете. Пожалуйста, будьте осторожны, используя любые спин-блокировки!***

  В этой function происходит вся магия...

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_LockSpinlock
  са: SDL_UnlockSpinlock

  </details>

  **Реализация C:** [SDL_spinlock.c:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fatomic%2FSDL_spinlock.c&lang=ru#line-48)

  Источник: [SDL_spinlock.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fatomic%2FSDL_spinlock.c&lang=ru#line-47) · [SDL_atomic.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_atomic.h&lang=ru#line-84) · [LMX adapter: os.lm2:12676](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12676)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a2230e125c37bf03).

  <a id="reading-method-capi_a2230e125c37bf03"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`os.thread\UnlockMutex`](../../docs/core_catalog/bindings/os.lm2#L12542)

  Разблокируйте mutex.

  **Форма вызова [`SDL_UnlockMutex`](../../docs/core_catalog/bindings/os.lm2#L12542):**

  ```lm2
  os.thread\sdl\UnlockMutex(input_mutex)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  thread-владельцу разрешено блокировать уже заблокированный mutex. Он должен разблокировать его столько же раз, прежде чем он станет доступным для других thread в системе (это называется "recursive mutex").

  Разблокировать mutex, который не был заблокирован текущим thread, запрещено, и это приводит к неопределенному поведению.

  безопасность thread: этот вызов должен быть связан с предыдущим вызовом блокировки в том же thread.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_LockMutex
  са: SDL_TryLockMutex

  </details>

  <details>
  <summary>Реализация C — варианты исходников (6)</summary>

  - [generic/SDL_sysmutex.c:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fgeneric%2FSDL_sysmutex.c&lang=ru#line-108)
  - [n3ds/SDL_sysmutex.c:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fn3ds%2FSDL_sysmutex.c&lang=ru#line-58)
  - [psp/SDL_sysmutex.c:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fpsp%2FSDL_sysmutex.c&lang=ru#line-92)
  - [pthread/SDL_sysmutex.c:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fpthread%2FSDL_sysmutex.c&lang=ru#line-127)
  - [vita/SDL_sysmutex.c:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fvita%2FSDL_sysmutex.c&lang=ru#line-89)
  - [windows/SDL_sysmutex.c:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fwindows%2FSDL_sysmutex.c&lang=ru#line-231)

  </details>

  Источник: [SDL_mutex.h:371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_mutex.h&lang=ru#line-371) · [LMX adapter: os.lm2:12525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12525) · [SDL_mutex.h:391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_mutex.h&lang=ru#line-391) · [LMX adapter: os.lm2:12525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12525)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ae980e51980d06b1).

  <a id="reading-method-capi_ae980e51980d06b1"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\UnlockRWLock`](../../docs/core_catalog/bindings/os.lm2#L12627)

  Разблокируйте lock чтения/записи.

  **Форма вызова [`SDL_UnlockRWLock`](../../docs/core_catalog/bindings/os.lm2#L12627):**

  ```lm2
  os.thread\sdl\UnlockRWLock(input_rwlock)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Используйте эту function, чтобы разблокировать rwlock, независимо от того, был ли он заблокирован для операций только чтения или записи.

  thread-владельцу разрешено блокировать уже заблокированную lock read-only.
  Он должен разблокировать его столько же раз, прежде чем он станет доступным для других thread в системе (это известно как «рекурсивная lock»).

  Разблокировать rwlock, который не был заблокирован текущим thread, запрещено, и это приводит к неопределенному поведению.

  безопасность thread: этот вызов должен быть связан с предыдущим вызовом блокировки в том же thread.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_LockRWLockForReading
  са: SDL_LockRWLockForWriting
  са: SDL_TryLockRWLockForReading
  са: SDL_TryLockRWLockForWriting

  </details>

  **Реализация C — варианты исходников:** [SDL_sysrwlock.c:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fpthread%2FSDL_sysrwlock.c&lang=ru#line-106) · [SDL_sysrwlock_srw.c:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fwindows%2FSDL_sysrwlock_srw.c&lang=ru#line-225)

  Источник: [SDL_mutex.h:615](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_mutex.h&lang=ru#line-615) · [LMX adapter: os.lm2:12604](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12604) · [SDL_mutex.h:641](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_mutex.h&lang=ru#line-641) · [LMX adapter: os.lm2:12604](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12604)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_327379b54fa91454).

  <a id="reading-method-capi_327379b54fa91454"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`os.thread\UnlockSpinlock`](../../docs/core_catalog/bindings/os.lm2#L12698)

  Разблокируйте спин-lock, установив для нее значение 0.

  **Форма вызова [`SDL_UnlockSpinlock`](../../docs/core_catalog/bindings/os.lm2#L12698):**

  ```lm2
  os.thread\sdl\UnlockSpinlock(input_lock)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Всегда возвращается сразу.

  ***Обратите внимание, что спин-блокировки опасны, если вы не знаете, что делаете. Пожалуйста, будьте осторожны, используя любые спин-блокировки!***

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_LockSpinlock
  са: SDL_TryLockSpinlock

  </details>

  **Реализация C:** [SDL_spinlock.c:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fatomic%2FSDL_spinlock.c&lang=ru#line-165)

  Источник: [SDL_atomic.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_atomic.h&lang=ru#line-119) · [LMX adapter: os.lm2:12687](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12687) · [SDL_atomic.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_atomic.h&lang=ru#line-136) · [LMX adapter: os.lm2:12687](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12687)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_485456a6c077d97b).

  <a id="reading-method-capi_485456a6c077d97b"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`os.thread\global_mutex_lock`](../../docs/core_catalog/bindings/os.lm2#L9632)

  Получите lock для данного mutex. Если mutex уже заблокирован, текущий thread будет переведен в режим сна до тех пор, пока lock не станет доступной.

  **Форма вызова [`apr_global_mutex_lock`](../../docs/core_catalog/bindings/os.lm2#L9632):**

  ```lm2
  os.thread\apr\global_mutex_lock(input_mutex)
  ```

  **Реализация C:** [global_mutex.c:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Funix%2Fglobal_mutex.c&lang=ru#line-93)

  Источник: [apr_global_mutex.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_global_mutex.h&lang=ru#line-97) · [LMX adapter: os.lm2:9619](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-9619) · [apr_global_mutex.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_global_mutex.h&lang=ru#line-102) · [LMX adapter: os.lm2:9619](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-9619)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_effb615d036cda06).

  <a id="reading-method-capi_effb615d036cda06"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\global_mutex_lockfile`](../../docs/core_catalog/bindings/os.lm2#L9657)

  Возвращает имя файла lock для mutex или NULL, если mutex не использует файл lock.

  **Форма вызова [`apr_global_mutex_lockfile`](../../docs/core_catalog/bindings/os.lm2#L9657):**

  ```lm2
  os.thread\apr\global_mutex_lockfile(input_mutex)
  ```

  **Реализация C:** [global_mutex.c:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Funix%2Fglobal_mutex.c&lang=ru#line-220)

  Источник: [apr_global_mutex.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_global_mutex.h&lang=ru#line-136) · [LMX adapter: os.lm2:9650](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-9650) · [apr_global_mutex.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_global_mutex.h&lang=ru#line-140) · [LMX adapter: os.lm2:9650](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-9650)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_0dca1ba254f0e266).

  <a id="reading-method-capi_0dca1ba254f0e266"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\global_mutex_mech`](../../docs/core_catalog/bindings/os.lm2#L9615)

  Получите механизм mutex, связанный с фактическим method, используемым для базового apr_proc_mutex_t.

  **Форма вызова [`apr_global_mutex_mech`](../../docs/core_catalog/bindings/os.lm2#L9615):**

  ```lm2
  os.thread\apr\global_mutex_mech(input_mutex)
  ```

  **Реализация C:** [global_mutex.c:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Funix%2Fglobal_mutex.c&lang=ru#line-225)

  Источник: [apr_global_mutex.h:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_global_mutex.h&lang=ru#line-142) · [LMX adapter: os.lm2:9609](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-9609) · [apr_global_mutex.h:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_global_mutex.h&lang=ru#line-147) · [LMX adapter: os.lm2:9609](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-9609)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_67d5333986d167b6).

  <a id="reading-method-capi_67d5333986d167b6"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\global_mutex_timedlock`](../../docs/core_catalog/bindings/os.lm2#L8661)

  Попытка получить lock для данного mutex до истечения timeout. Если время сбора данных истекло, вызов возвращается с APR_TIMEUP.

  **Форма вызова [`apr_global_mutex_timedlock`](../../docs/core_catalog/bindings/os.lm2#L8661):**

  ```lm2
  os.thread\apr\global_mutex_timedlock(input_mutex input_timeout)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. Отрицательный или нулевой timeout означает немедленную попытку, возвращающую APR_TIMEUP без lock, если lock уже получена.

  </details>

  **Реализация C:** [global_mutex.c:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Funix%2Fglobal_mutex.c&lang=ru#line-145)

  Источник: [apr_global_mutex.h:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_global_mutex.h&lang=ru#line-113) · [LMX adapter: os.lm2:8652](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-8652) · [apr_global_mutex.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_global_mutex.h&lang=ru#line-121) · [LMX adapter: os.lm2:8652](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-8652)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_11510d4af85e2399).

  <a id="reading-method-capi_11510d4af85e2399"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\global_mutex_trylock`](../../docs/core_catalog/bindings/os.lm2#L9640)

  Попытка получить lock для данного mutex. Если mutex уже получен, вызов немедленно возвращается с APR_EBUSY. Примечание. Важно, чтобы макрос APR_STATUS_IS_EBUSY(s) использовался для определения того, было ли return value APR_EBUSY, из соображений переносимости.

  **Форма вызова [`apr_global_mutex_trylock`](../../docs/core_catalog/bindings/os.lm2#L9640):**

  ```lm2
  os.thread\apr\global_mutex_trylock(input_mutex)
  ```

  **Реализация C:** [global_mutex.c:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Funix%2Fglobal_mutex.c&lang=ru#line-119)

  Источник: [apr_global_mutex.h:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_global_mutex.h&lang=ru#line-104) · [LMX adapter: os.lm2:9619](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-9619) · [apr_global_mutex.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_global_mutex.h&lang=ru#line-111) · [LMX adapter: os.lm2:9619](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-9619)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_71e3667a6b2b301f).

  <a id="reading-method-capi_71e3667a6b2b301f"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\global_mutex_unlock`](../../docs/core_catalog/bindings/os.lm2#L9646)

  Снимите lock данного mutex.

  **Форма вызова [`apr_global_mutex_unlock`](../../docs/core_catalog/bindings/os.lm2#L9646):**

  ```lm2
  os.thread\apr\global_mutex_unlock(input_mutex)
  ```

  **Реализация C:** [global_mutex.c:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Funix%2Fglobal_mutex.c&lang=ru#line-186)

  Источник: [apr_global_mutex.h:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_global_mutex.h&lang=ru#line-124) · [LMX adapter: os.lm2:9619](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-9619) · [apr_global_mutex.h:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_global_mutex.h&lang=ru#line-128) · [LMX adapter: os.lm2:9619](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-9619)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_e94506c0fe66291d).

  <a id="reading-method-capi_e94506c0fe66291d"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\mutex_lock`](../../docs/core_catalog/bindings/os.lm2#L11469)

  **Форма вызова [`gb_mutex_lock`](../../docs/core_catalog/bindings/os.lm2#L11469):**

  ```lm2
  os.thread\gb\mutex_lock(input_m)
  ```

  **Реализация в заголовке:** [gb.h:4630](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4630) · [LMX adapter: os.lm2:11455](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11455)

  Источник: [gb.h:949](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-949) · [LMX adapter: os.lm2:11455](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11455)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_b1214a9dcd114a1c).

  <a id="reading-method-capi_b1214a9dcd114a1c"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\mutex_try_lock`](../../docs/core_catalog/bindings/os.lm2#L11451)

  **Форма вызова [`gb_mutex_try_lock`](../../docs/core_catalog/bindings/os.lm2#L11451):**

  ```lm2
  os.thread\gb\mutex_try_lock(input_m)
  ```

  **Реализация в заголовке:** [gb.h:4638](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4638) · [LMX adapter: os.lm2:11446](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11446)

  Источник: [gb.h:950](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-950) · [LMX adapter: os.lm2:11446](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11446)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_14f7219be35e9d60).

  <a id="reading-method-capi_14f7219be35e9d60"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\mutex_unlock`](../../docs/core_catalog/bindings/os.lm2#L11474)

  **Форма вызова [`gb_mutex_unlock`](../../docs/core_catalog/bindings/os.lm2#L11474):**

  ```lm2
  os.thread\gb\mutex_unlock(input_m)
  ```

  **Реализация в заголовке:** [gb.h:4646](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4646) · [LMX adapter: os.lm2:11455](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11455)

  Источник: [gb.h:951](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-951) · [LMX adapter: os.lm2:11455](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11455)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_9bcd799f65461f24).

  <a id="reading-method-capi_9bcd799f65461f24"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\thread_mutex_lock`](../../docs/core_catalog/bindings/os.lm2#L9791)

  Получите lock для данного mutex. Если mutex уже заблокирован, текущий thread будет переведен в режим сна до тех пор, пока lock не станет доступной.

  **Форма вызова [`apr_thread_mutex_lock`](../../docs/core_catalog/bindings/os.lm2#L9791):**

  ```lm2
  os.thread\apr\thread_mutex_lock(input_mutex)
  ```

  <details>
  <summary>Реализация C — варианты исходников (5)</summary>

  - [beos/thread_mutex.c:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fbeos%2Fthread_mutex.c&lang=ru#line-84)
  - [netware/thread_mutex.c:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fnetware%2Fthread_mutex.c&lang=ru#line-71)
  - [os2/thread_mutex.c:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fos2%2Fthread_mutex.c&lang=ru#line-58)
  - [unix/thread_mutex.c:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Funix%2Fthread_mutex.c&lang=ru#line-101)
  - [win32/thread_mutex.c:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fwin32%2Fthread_mutex.c&lang=ru#line-87)

  </details>

  Источник: [apr_thread_mutex.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_mutex.h&lang=ru#line-70) · [LMX adapter: os.lm2:9778](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-9778) · [apr_thread_mutex.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_mutex.h&lang=ru#line-75) · [LMX adapter: os.lm2:9778](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-9778)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_00d9f6a1d3377d42).

  <a id="reading-method-capi_00d9f6a1d3377d42"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\thread_mutex_timedlock`](../../docs/core_catalog/bindings/os.lm2#L9065)

  Попытка получить lock для данного mutex до истечения timeout. Если время сбора данных истекло, вызов возвращается с APR_TIMEUP.

  **Форма вызова [`apr_thread_mutex_timedlock`](../../docs/core_catalog/bindings/os.lm2#L9065):**

  ```lm2
  os.thread\apr\thread_mutex_timedlock(input_mutex input_timeout)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. Отрицательный или нулевой timeout означает немедленную попытку, возвращающую APR_TIMEUP без lock, если lock уже получена.

  </details>

  <details>
  <summary>Реализация C — варианты исходников (5)</summary>

  - [beos/thread_mutex.c:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fbeos%2Fthread_mutex.c&lang=ru#line-134)
  - [netware/thread_mutex.c:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fnetware%2Fthread_mutex.c&lang=ru#line-114)
  - [os2/thread_mutex.c:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fos2%2Fthread_mutex.c&lang=ru#line-75)
  - [unix/thread_mutex.c:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Funix%2Fthread_mutex.c&lang=ru#line-196)
  - [win32/thread_mutex.c:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fwin32%2Fthread_mutex.c&lang=ru#line-117)

  </details>

  Источник: [apr_thread_mutex.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_mutex.h&lang=ru#line-86) · [LMX adapter: os.lm2:9056](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-9056) · [apr_thread_mutex.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_mutex.h&lang=ru#line-94) · [LMX adapter: os.lm2:9056](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-9056)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_c26720ecf799ffc5).

  <a id="reading-method-capi_c26720ecf799ffc5"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\thread_mutex_trylock`](../../docs/core_catalog/bindings/os.lm2#L9799)

  Попытка получить lock для данного mutex. Если mutex уже получен, вызов немедленно возвращается с APR_EBUSY. Примечание. Важно, чтобы макрос APR_STATUS_IS_EBUSY(s) использовался для определения того, было ли return value APR_EBUSY, из соображений переносимости.

  **Форма вызова [`apr_thread_mutex_trylock`](../../docs/core_catalog/bindings/os.lm2#L9799):**

  ```lm2
  os.thread\apr\thread_mutex_trylock(input_mutex)
  ```

  <details>
  <summary>Реализация C — варианты исходников (5)</summary>

  - [beos/thread_mutex.c:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fbeos%2Fthread_mutex.c&lang=ru#line-108)
  - [netware/thread_mutex.c:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fnetware%2Fthread_mutex.c&lang=ru#line-93)
  - [os2/thread_mutex.c:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fos2%2Fthread_mutex.c&lang=ru#line-66)
  - [unix/thread_mutex.c:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Funix%2Fthread_mutex.c&lang=ru#line-149)
  - [win32/thread_mutex.c:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fwin32%2Fthread_mutex.c&lang=ru#line-101)

  </details>

  Источник: [apr_thread_mutex.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_mutex.h&lang=ru#line-77) · [LMX adapter: os.lm2:9778](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-9778) · [apr_thread_mutex.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_mutex.h&lang=ru#line-84) · [LMX adapter: os.lm2:9778](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-9778)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_0afb38cf3b106506).

  <a id="reading-method-capi_0afb38cf3b106506"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\thread_mutex_unlock`](../../docs/core_catalog/bindings/os.lm2#L9805)

  Снимите lock данного mutex.

  **Форма вызова [`apr_thread_mutex_unlock`](../../docs/core_catalog/bindings/os.lm2#L9805):**

  ```lm2
  os.thread\apr\thread_mutex_unlock(input_mutex)
  ```

  <details>
  <summary>Реализация C — варианты исходников (5)</summary>

  - [beos/thread_mutex.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fbeos%2Fthread_mutex.c&lang=ru#line-168)
  - [netware/thread_mutex.c:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fnetware%2Fthread_mutex.c&lang=ru#line-144)
  - [os2/thread_mutex.c:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fos2%2Fthread_mutex.c&lang=ru#line-92)
  - [unix/thread_mutex.c:284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Funix%2Fthread_mutex.c&lang=ru#line-284)
  - [win32/thread_mutex.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fwin32%2Fthread_mutex.c&lang=ru#line-151)

  </details>

  Источник: [apr_thread_mutex.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_mutex.h&lang=ru#line-97) · [LMX adapter: os.lm2:9778](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-9778) · [apr_thread_mutex.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_mutex.h&lang=ru#line-101) · [LMX adapter: os.lm2:9778](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-9778)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_0116a22d236ed4c5).

  <a id="reading-method-capi_0116a22d236ed4c5"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\thread_rwlock_rdlock`](../../docs/core_catalog/bindings/os.lm2#L9823)

  Получите общую lock чтения для данной lock чтения-записи. Это позволит нескольким thread войти в одну и ту же критическую секцию, пока они получили lock чтения.

  **Форма вызова [`apr_thread_rwlock_rdlock`](../../docs/core_catalog/bindings/os.lm2#L9823):**

  ```lm2
  os.thread\apr\thread_rwlock_rdlock(input_rwlock)
  ```

  <details>
  <summary>Реализация C — варианты исходников (6)</summary>

  - [beos/thread_rwlock.c:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fbeos%2Fthread_rwlock.c&lang=ru#line-83)
  - [netware/thread_rwlock.c:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fnetware%2Fthread_rwlock.c&lang=ru#line-59)
  - [os2/thread_rwlock.c:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fos2%2Fthread_rwlock.c&lang=ru#line-64)
  - [unix/thread_rwlock.c:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Funix%2Fthread_rwlock.c&lang=ru#line-64)
  - [unix/thread_rwlock.c:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Funix%2Fthread_rwlock.c&lang=ru#line-148)
  - [win32/thread_rwlock.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fwin32%2Fthread_rwlock.c&lang=ru#line-85)

  </details>

  Источник: [apr_thread_rwlock.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_rwlock.h&lang=ru#line-62) · [LMX adapter: os.lm2:9810](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-9810) · [apr_thread_rwlock.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_rwlock.h&lang=ru#line-68) · [LMX adapter: os.lm2:9810](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-9810)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_ee94d01ba0b043c7).

  <a id="reading-method-capi_ee94d01ba0b043c7"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\thread_rwlock_tryrdlock`](../../docs/core_catalog/bindings/os.lm2#L9832)

  Попытайтесь получить lock совместного чтения для данной lock чтения и записи. Это то же самое, что и apr_thread_rwlock_rdlock(), только function завершается сбоем, если есть другой thread, удерживающий lock записи, или если есть какие-либо thread записи, блокирующие lock. Если в этом случае function не сработает, будет возвращен APR_EBUSY. Примечание. Важно, чтобы макрос APR_STATUS_IS_EBUSY(s) использовался для определения того, было ли return value APR_EBUSY, из соображений переносимости.

  **Форма вызова [`apr_thread_rwlock_tryrdlock`](../../docs/core_catalog/bindings/os.lm2#L9832):**

  ```lm2
  os.thread\apr\thread_rwlock_tryrdlock(input_rwlock)
  ```

  <details>
  <summary>Реализация C — варианты исходников (6)</summary>

  - [beos/thread_rwlock.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fbeos%2Fthread_rwlock.c&lang=ru#line-103)
  - [netware/thread_rwlock.c:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fnetware%2Fthread_rwlock.c&lang=ru#line-65)
  - [os2/thread_rwlock.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fos2%2Fthread_rwlock.c&lang=ru#line-85)
  - [unix/thread_rwlock.c:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Funix%2Fthread_rwlock.c&lang=ru#line-77)
  - [unix/thread_rwlock.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Funix%2Fthread_rwlock.c&lang=ru#line-153)
  - [win32/thread_rwlock.c:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fwin32%2Fthread_rwlock.c&lang=ru#line-91)

  </details>

  Источник: [apr_thread_rwlock.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_rwlock.h&lang=ru#line-70) · [LMX adapter: os.lm2:9810](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-9810) · [apr_thread_rwlock.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_rwlock.h&lang=ru#line-80) · [LMX adapter: os.lm2:9810](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-9810)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_2f8f2e4250b44774).

  <a id="reading-method-capi_2f8f2e4250b44774"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\thread_rwlock_trywrlock`](../../docs/core_catalog/bindings/os.lm2#L9841)

  Попытаться получить lock исключительной записи для данной lock чтения-записи. Это то же самое, что и apr_thread_rwlock_wrlock(), только function завершается с ошибкой, если есть какой-либо другой thread, удерживающий lock (для чтения или записи), и в этом случае function вернет APR_EBUSY. Примечание. Важно, чтобы макрос APR_STATUS_IS_EBUSY(s) использовался для определения того, было ли return value APR_EBUSY, из соображений переносимости.

  **Форма вызова [`apr_thread_rwlock_trywrlock`](../../docs/core_catalog/bindings/os.lm2#L9841):**

  ```lm2
  os.thread\apr\thread_rwlock_trywrlock(input_rwlock)
  ```

  <details>
  <summary>Реализация C — варианты исходников (6)</summary>

  - [beos/thread_rwlock.c:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fbeos%2Fthread_rwlock.c&lang=ru#line-139)
  - [netware/thread_rwlock.c:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fnetware%2Fthread_rwlock.c&lang=ru#line-78)
  - [os2/thread_rwlock.c:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fos2%2Fthread_rwlock.c&lang=ru#line-128)
  - [unix/thread_rwlock.c:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Funix%2Fthread_rwlock.c&lang=ru#line-106)
  - [unix/thread_rwlock.c:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Funix%2Fthread_rwlock.c&lang=ru#line-163)
  - [win32/thread_rwlock.c:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fwin32%2Fthread_rwlock.c&lang=ru#line-132)

  </details>

  Источник: [apr_thread_rwlock.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_rwlock.h&lang=ru#line-91) · [LMX adapter: os.lm2:9810](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-9810) · [apr_thread_rwlock.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_rwlock.h&lang=ru#line-100) · [LMX adapter: os.lm2:9810](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-9810)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_9215c67bb1aa4bc7).

  <a id="reading-method-capi_9215c67bb1aa4bc7"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\thread_rwlock_unlock`](../../docs/core_catalog/bindings/os.lm2#L9848)

  Снимите lock чтения или записи, удерживаемую в данный момент вызывающим thread, связанным с данной lock чтения-записи.

  **Форма вызова [`apr_thread_rwlock_unlock`](../../docs/core_catalog/bindings/os.lm2#L9848):**

  ```lm2
  os.thread\apr\thread_rwlock_unlock(input_rwlock)
  ```

  <details>
  <summary>Реализация C — варианты исходников (6)</summary>

  - [beos/thread_rwlock.c:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fbeos%2Fthread_rwlock.c&lang=ru#line-144)
  - [netware/thread_rwlock.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fnetware%2Fthread_rwlock.c&lang=ru#line-85)
  - [os2/thread_rwlock.c:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fos2%2Fthread_rwlock.c&lang=ru#line-152)
  - [unix/thread_rwlock.c:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Funix%2Fthread_rwlock.c&lang=ru#line-122)
  - [unix/thread_rwlock.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Funix%2Fthread_rwlock.c&lang=ru#line-168)
  - [win32/thread_rwlock.c:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fwin32%2Fthread_rwlock.c&lang=ru#line-137)

  </details>

  Источник: [apr_thread_rwlock.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_rwlock.h&lang=ru#line-102) · [LMX adapter: os.lm2:9810](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-9810) · [apr_thread_rwlock.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_rwlock.h&lang=ru#line-107) · [LMX adapter: os.lm2:9810](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-9810)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_1f3200c267743e08).

  <a id="reading-method-capi_1f3200c267743e08"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\thread_rwlock_wrlock`](../../docs/core_catalog/bindings/os.lm2#L9856)

  Получите lock исключительной записи для данной lock чтения и записи. Это позволит только одному thread войти в критические секции. Если в данный момент есть какие-либо thread, удерживающие lock чтения, этот thread приостанавливается до тех пор, пока он не получит монопольный доступ к lock.

  **Форма вызова [`apr_thread_rwlock_wrlock`](../../docs/core_catalog/bindings/os.lm2#L9856):**

  ```lm2
  os.thread\apr\thread_rwlock_wrlock(input_rwlock)
  ```

  <details>
  <summary>Реализация C — варианты исходников (6)</summary>

  - [beos/thread_rwlock.c:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fbeos%2Fthread_rwlock.c&lang=ru#line-108)
  - [netware/thread_rwlock.c:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fnetware%2Fthread_rwlock.c&lang=ru#line-72)
  - [os2/thread_rwlock.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fos2%2Fthread_rwlock.c&lang=ru#line-103)
  - [unix/thread_rwlock.c:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Funix%2Fthread_rwlock.c&lang=ru#line-93)
  - [unix/thread_rwlock.c:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Funix%2Fthread_rwlock.c&lang=ru#line-158)
  - [win32/thread_rwlock.c:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fwin32%2Fthread_rwlock.c&lang=ru#line-127)

  </details>

  Источник: [apr_thread_rwlock.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_rwlock.h&lang=ru#line-82) · [LMX adapter: os.lm2:9810](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-9810) · [apr_thread_rwlock.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_rwlock.h&lang=ru#line-89) · [LMX adapter: os.lm2:9810](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-9810)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_c92499534570acd4).

  <a id="reading-method-capi_c92499534570acd4"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\mtx_lock`](../../docs/core_catalog/bindings/os.lm2#L13112)

  Заблокируйте данный mutex. Блокируется до тех пор, пока данный mutex не будет заблокирован. Если mutex нерекурсивный и вызывающий thread уже заблокировал mutex, этот вызов будет заблокирован навсегда.

  **Результат:** `thrd_success` в случае успеха или `thrd_error`, если запрос не может быть выполнен.

  **Форма вызова [`mtx_lock`](../../docs/core_catalog/bindings/os.lm2#L13112):**

  ```lm2
  os.thread\tinycthread\mtx_lock(input_mtx)
  ```

  **Реализация C:** [tinycthread.c:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.c&lang=ru#line-80)

  Источник: [tinycthread.h:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=ru#line-207) · [LMX adapter: os.lm2:13104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-13104) · [tinycthread.h:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=ru#line-215) · [LMX adapter: os.lm2:13104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-13104)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_tinycthread.ru.md#method-capi_f53e11efe3b3d51e).

  <a id="reading-method-capi_f53e11efe3b3d51e"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\mtx_timedlock`](../../docs/core_catalog/bindings/os.lm2#L12979)

  не YET IMPLEMENTED.

  **Форма вызова [`mtx_timedlock`](../../docs/core_catalog/bindings/os.lm2#L12979):**

  ```lm2
  os.thread\tinycthread\mtx_timedlock(input_mtx input_ts)
  ```

  **Реализация C:** [tinycthread.c:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.c&lang=ru#line-95)

  Источник: [tinycthread.h:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=ru#line-217) · [LMX adapter: os.lm2:12971](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12971) · [tinycthread.h:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=ru#line-219) · [LMX adapter: os.lm2:12971](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12971)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_tinycthread.ru.md#method-capi_f2a12ebae9124e1f).

  <a id="reading-method-capi_f2a12ebae9124e1f"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\mtx_trylock`](../../docs/core_catalog/bindings/os.lm2#L13121)

  Попробуйте заблокировать данный mutex. Указанный mutex должен поддерживать проверку и возврат или timeout. Если mutex уже заблокирован, function возвращается без lock.

  **Результат:** `thrd_success` в случае успеха или `thrd_busy`, если запрошенный ресурс уже используется, или `thrd_error`, если запрос не может быть обработан.

  **Форма вызова [`mtx_trylock`](../../docs/core_catalog/bindings/os.lm2#L13121):**

  ```lm2
  os.thread\tinycthread\mtx_trylock(input_mtx)
  ```

  **Реализация C:** [tinycthread.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.c&lang=ru#line-103)

  Источник: [tinycthread.h:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=ru#line-221) · [LMX adapter: os.lm2:13104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-13104) · [tinycthread.h:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=ru#line-229) · [LMX adapter: os.lm2:13104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-13104)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_tinycthread.ru.md#method-capi_da17b18e1ba435d7).

  <a id="reading-method-capi_da17b18e1ba435d7"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\mtx_unlock`](../../docs/core_catalog/bindings/os.lm2#L13128)

  Разблокируйте данный mutex.

  **Результат:** `thrd_success` в случае успеха или `thrd_error`, если запрос не может быть выполнен.

  **Форма вызова [`mtx_unlock`](../../docs/core_catalog/bindings/os.lm2#L13128):**

  ```lm2
  os.thread\tinycthread\mtx_unlock(input_mtx)
  ```

  **Реализация C:** [tinycthread.c:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.c&lang=ru#line-118)

  Источник: [tinycthread.h:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=ru#line-231) · [LMX adapter: os.lm2:13104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-13104) · [tinycthread.h:236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=ru#line-236) · [LMX adapter: os.lm2:13104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-13104)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_tinycthread.ru.md#method-capi_c4e904628b6bb302).

  <a id="reading-method-capi_c4e904628b6bb302"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\atomic32_spin_lock`](../../docs/core_catalog/bindings/os.lm2#L11145)

  **Форма вызова [`gb_atomic32_spin_lock`](../../docs/core_catalog/bindings/os.lm2#L11145):**

  ```lm2
  os.thread\gb\atomic32_spin_lock(input_a input_time_out)
  ```

  **Реализация в заголовке:** [gb.h:4422](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4422) · [LMX adapter: os.lm2:11137](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11137)

  Источник: [gb.h:884](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-884) · [LMX adapter: os.lm2:11137](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11137)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_9c1ce246a009413f).

  <a id="reading-method-capi_9c1ce246a009413f"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\atomic32_spin_unlock`](../../docs/core_catalog/bindings/os.lm2#L11385)

  **Форма вызова [`gb_atomic32_spin_unlock`](../../docs/core_catalog/bindings/os.lm2#L11385):**

  ```lm2
  os.thread\gb\atomic32_spin_unlock(input_a)
  ```

  **Реализация в заголовке:** [gb.h:4432](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4432) · [LMX adapter: os.lm2:11381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11381)

  Источник: [gb.h:885](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-885) · [LMX adapter: os.lm2:11381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11381)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_cca08a858992820d).

  <a id="reading-method-capi_cca08a858992820d"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\atomic64_spin_lock`](../../docs/core_catalog/bindings/os.lm2#L11216)

  **Форма вызова [`gb_atomic64_spin_lock`](../../docs/core_catalog/bindings/os.lm2#L11216):**

  ```lm2
  os.thread\gb\atomic64_spin_lock(input_a input_time_out)
  ```

  **Реализация в заголовке:** [gb.h:4437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4437) · [LMX adapter: os.lm2:11208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11208)

  Источник: [gb.h:896](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-896) · [LMX adapter: os.lm2:11208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11208)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_8beaceeb143944d7).

  <a id="reading-method-capi_8beaceeb143944d7"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\atomic64_spin_unlock`](../../docs/core_catalog/bindings/os.lm2#L11413)

  **Форма вызова [`gb_atomic64_spin_unlock`](../../docs/core_catalog/bindings/os.lm2#L11413):**

  ```lm2
  os.thread\gb\atomic64_spin_unlock(input_a)
  ```

  **Реализация в заголовке:** [gb.h:4448](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4448) · [LMX adapter: os.lm2:11409](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11409)

  Источник: [gb.h:897](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-897) · [LMX adapter: os.lm2:11409](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11409)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_d4137e44e85e2ae6).

  <a id="reading-method-capi_d4137e44e85e2ae6"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\atomic_ptr_spin_lock`](../../docs/core_catalog/bindings/os.lm2#L11229)

  **Форма вызова [`gb_atomic_ptr_spin_lock`](../../docs/core_catalog/bindings/os.lm2#L11229):**

  ```lm2
  os.thread\gb\atomic_ptr_spin_lock(input_a input_time_out)
  ```

  **Реализация в заголовке — варианты исходников:** [gb.h:4494](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4494) · [LMX adapter: os.lm2:11221](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11221) · [gb.h:4527](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4527) · [LMX adapter: os.lm2:11221](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11221)

  Источник: [gb.h:908](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-908) · [LMX adapter: os.lm2:11221](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11221)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_96894ad2f3b9357d).

  <a id="reading-method-capi_96894ad2f3b9357d"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\atomic_ptr_spin_unlock`](../../docs/core_catalog/bindings/os.lm2#L11441)

  **Форма вызова [`gb_atomic_ptr_spin_unlock`](../../docs/core_catalog/bindings/os.lm2#L11441):**

  ```lm2
  os.thread\gb\atomic_ptr_spin_unlock(input_a)
  ```

  **Реализация в заголовке — варианты исходников:** [gb.h:4497](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4497) · [LMX adapter: os.lm2:11437](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11437) · [gb.h:4530](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4530) · [LMX adapter: os.lm2:11437](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11437)

  Источник: [gb.h:909](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-909) · [LMX adapter: os.lm2:11437](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11437)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_3f97887e05c08afc).

  <a id="reading-method-capi_3f97887e05c08afc"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\cute_lock`](../../docs/core_catalog/bindings/os.lm2#L10742)

  Возвращает 1 в случае успеха, в противном случае — ноль.

  **Форма вызова [`cute_lock`](../../docs/core_catalog/bindings/os.lm2#L10742):**

  ```lm2
  os.thread\cute_sync\cute_lock(input_mutex)
  ```

  **Реализация в заголовке — варианты исходников:** [cute_sync.h:542](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-542) · [LMX adapter: os.lm2:10736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10736) · [cute_sync.h:690](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-690) · [LMX adapter: os.lm2:10736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10736) · [cute_sync.h:874](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-874) · [LMX adapter: os.lm2:10736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10736)

  Источник: [cute_sync.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-82) · [LMX adapter: os.lm2:10736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10736) · [cute_sync.h:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-85) · [LMX adapter: os.lm2:10736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10736)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_sync.ru.md#method-capi_5f88c2dd009e6783).

  <a id="reading-method-capi_5f88c2dd009e6783"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\cute_read_lock`](../../docs/core_catalog/bindings/os.lm2#L10772)

  lock для чтения. Допускается одновременное использование нескольких читателей.

  **Форма вызова [`cute_read_lock`](../../docs/core_catalog/bindings/os.lm2#L10772):**

  ```lm2
  os.thread\cute_sync\cute_read_lock(input_rw)
  ```

  **Реализация в заголовке:** [cute_sync.h:1155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-1155) · [LMX adapter: os.lm2:10767](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10767)

  Источник: [cute_sync.h:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-239) · [LMX adapter: os.lm2:10767](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10767) · [cute_sync.h:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-242) · [LMX adapter: os.lm2:10767](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10767)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_sync.ru.md#method-capi_2f396e4c4b5f2d11).

  <a id="reading-method-capi_2f396e4c4b5f2d11"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\cute_read_unlock`](../../docs/core_catalog/bindings/os.lm2#L10778)

  Отменяет одиночный вызов `cute_read_lock`.

  **Форма вызова [`cute_read_unlock`](../../docs/core_catalog/bindings/os.lm2#L10778):**

  ```lm2
  os.thread\cute_sync\cute_read_unlock(input_rw)
  ```

  **Реализация в заголовке:** [cute_sync.h:1164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-1164) · [LMX adapter: os.lm2:10767](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10767)

  Источник: [cute_sync.h:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-244) · [LMX adapter: os.lm2:10767](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10767) · [cute_sync.h:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-247) · [LMX adapter: os.lm2:10767](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10767)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_sync.ru.md#method-capi_3e88166780ee8498).

  <a id="reading-method-capi_3e88166780ee8498"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\cute_trylock`](../../docs/core_catalog/bindings/os.lm2#L10748)

  Пытается заблокировать mutex без lock. Возвращает единицу, если была получена lock, в противном случае возвращает ноль.

  **Форма вызова [`cute_trylock`](../../docs/core_catalog/bindings/os.lm2#L10748):**

  ```lm2
  os.thread\cute_sync\cute_trylock(input_mutex)
  ```

  **Реализация в заголовке — варианты исходников:** [cute_sync.h:556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-556) · [LMX adapter: os.lm2:10736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10736) · [cute_sync.h:702](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-702) · [LMX adapter: os.lm2:10736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10736) · [cute_sync.h:886](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-886) · [LMX adapter: os.lm2:10736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10736)

  Источник: [cute_sync.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-92) · [LMX adapter: os.lm2:10736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10736) · [cute_sync.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-96) · [LMX adapter: os.lm2:10736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10736)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_sync.ru.md#method-capi_54d4465b6ed2b8a7).

  <a id="reading-method-capi_54d4465b6ed2b8a7"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\cute_unlock`](../../docs/core_catalog/bindings/os.lm2#L10754)

  Возвращает 1 в случае успеха, в противном случае — ноль.

  **Форма вызова [`cute_unlock`](../../docs/core_catalog/bindings/os.lm2#L10754):**

  ```lm2
  os.thread\cute_sync\cute_unlock(input_mutex)
  ```

  **Реализация в заголовке — варианты исходников:** [cute_sync.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-549) · [LMX adapter: os.lm2:10736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10736) · [cute_sync.h:696](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-696) · [LMX adapter: os.lm2:10736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10736) · [cute_sync.h:880](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-880) · [LMX adapter: os.lm2:10736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10736)

  Источник: [cute_sync.h:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-87) · [LMX adapter: os.lm2:10736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10736) · [cute_sync.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-90) · [LMX adapter: os.lm2:10736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10736)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_sync.ru.md#method-capi_8a6f831c599e07f8).

  <a id="reading-method-capi_8a6f831c599e07f8"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\cute_write_lock`](../../docs/core_catalog/bindings/os.lm2#L10790)

  Замки для записи. При lock записи может присутствовать только один писатель и ни один читатель.

  **Форма вызова [`cute_write_lock`](../../docs/core_catalog/bindings/os.lm2#L10790):**

  ```lm2
  os.thread\cute_sync\cute_write_lock(input_rw)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Будет ждать, пока активные читатели позвонят по `cute_read_unlock` или активные писатели позвонят по `cute_write_unlock`.

  </details>

  **Реализация в заголовке:** [cute_sync.h:1175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-1175) · [LMX adapter: os.lm2:10767](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10767)

  Источник: [cute_sync.h:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-249) · [LMX adapter: os.lm2:10767](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10767) · [cute_sync.h:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-255) · [LMX adapter: os.lm2:10767](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10767)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_sync.ru.md#method-capi_daaa4b874469aac3).

  <a id="reading-method-capi_daaa4b874469aac3"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\cute_write_unlock`](../../docs/core_catalog/bindings/os.lm2#L10796)

  Отменяет одиночный вызов `cute_write_lock`.

  **Форма вызова [`cute_write_unlock`](../../docs/core_catalog/bindings/os.lm2#L10796):**

  ```lm2
  os.thread\cute_sync\cute_write_unlock(input_rw)
  ```

  **Реализация в заголовке:** [cute_sync.h:1189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-1189) · [LMX adapter: os.lm2:10767](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10767)

  Источник: [cute_sync.h:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-257) · [LMX adapter: os.lm2:10767](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10767) · [cute_sync.h:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-260) · [LMX adapter: os.lm2:10767](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10767)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_sync.ru.md#method-capi_99ea10d80d5e2f0a).

  <a id="reading-method-capi_99ea10d80d5e2f0a"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

#### Чтение состояния и параметров

`mutex` — APR global `mutex`; результат сообщает имя используемого механизма.

- [`os.thread\global_mutex_name`](../../docs/core_catalog/bindings/os.lm2#L9664)

  Получите имя механизма mutex, поскольку оно относится к фактическому method, используемому для базового apr_proc_mutex_t.

  **Форма вызова [`apr_global_mutex_name`](../../docs/core_catalog/bindings/os.lm2#L9664):**

  ```lm2
  os.thread\apr\global_mutex_name(input_mutex)
  ```

  <a id="worked-capi_e700231df22454ca"></a>
  **Пример на LMX · `apr_global_mutex_name`**

  Сохраним адрес, возвращённый `global_mutex_name`, и проверим его перед обращением к данным.

  ```lm2
  const: address :@char os.thread\apr\global_mutex_name(mutex)
  hasAddress :int (address != 0)
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  **Реализация C:** [global_mutex.c:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Funix%2Fglobal_mutex.c&lang=ru#line-230)

  Источник: [apr_global_mutex.h:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_global_mutex.h&lang=ru#line-149) · [LMX adapter: os.lm2:9650](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-9650) · [apr_global_mutex.h:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_global_mutex.h&lang=ru#line-154) · [LMX adapter: os.lm2:9650](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-9650)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_e700231df22454ca).

  <a id="reading-method-capi_e700231df22454ca"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

### Однократная подготовка

Эти операции согласуют выполнение общей подготовки между участниками.

`state` — SDL_InitState, разделяемый между потоками. ShouldInit/ShouldQuit выбирает поток для перехода; SetInitialized записывает итог в соответствии с `initialized`.

- [`os.thread\SetInitialized`](../../docs/core_catalog/bindings/os.lm2#L12249)

  Завершите переход состояния инициализации.

  **Форма вызова [`SDL_SetInitialized`](../../docs/core_catalog/bindings/os.lm2#L12249):**

  ```lm2
  os.thread\sdl\SetInitialized(input_state input_initialized)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function устанавливает статус переданного состояния на `SDL_INIT_STATUS_INITIALIZED` или `SDL_INIT_STATUS_UNINITIALIZED` и позволяет любым thread, ожидающим продолжения статуса.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_ShouldInit
  са: SDL_ShouldQuit

  </details>

  **Реализация C:** [SDL_thread.c:584](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2FSDL_thread.c&lang=ru#line-584)

  Источник: [SDL_mutex.h:1090](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_mutex.h&lang=ru#line-1090) · [LMX adapter: os.lm2:12242](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12242) · [SDL_mutex.h:1107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_mutex.h&lang=ru#line-1107) · [LMX adapter: os.lm2:12242](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12242)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b0852243c4c3a0a5).

  <a id="reading-method-capi_b0852243c4c3a0a5"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`os.thread\ShouldInit`](../../docs/core_catalog/bindings/os.lm2#L12502)

  Возвращает значение, нужно ли выполнять инициализацию.

  **Результат:** true, если необходимо выполнить инициализацию, в противном случае — false.

  **Форма вызова [`SDL_ShouldInit`](../../docs/core_catalog/bindings/os.lm2#L12502):**

  ```lm2
  os.thread\sdl\ShouldInit(input_state)
  ```

  <a id="worked-capi_0afe37d6128027de"></a>
  **Пример на LMX · `SDL_ShouldInit`**

  Сохраним ответ `ShouldInit` и отметим его в счётчике истинных ответов.

  ```lm2
  matches :int 0
  flag :native_bool os.thread\sdl\ShouldInit(state)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function проверяет переданное состояние и, если инициализация должна быть выполнена, устанавливает статус `SDL_INIT_STATUS_INITIALIZING` и возвращает true.
  Если другой thread уже изменяет это состояние, он будет ждать, пока это не будет сделано, прежде чем вернуться.

  Если эта function возвращает true, вызывающий код должен вызвать SDL_SetInitialized() для завершения инициализации.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_SetInitialized
  са: SDL_ShouldQuit

  </details>

  **Реализация C:** [SDL_thread.c:556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2FSDL_thread.c&lang=ru#line-556)

  Источник: [SDL_mutex.h:1046](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_mutex.h&lang=ru#line-1046) · [LMX adapter: os.lm2:12495](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12495) · [SDL_mutex.h:1067](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_mutex.h&lang=ru#line-1067) · [LMX adapter: os.lm2:12495](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12495)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0afe37d6128027de).

  <a id="reading-method-capi_0afe37d6128027de"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`os.thread\ShouldQuit`](../../docs/core_catalog/bindings/os.lm2#L12509)

  Укажите, следует ли выполнять очистку.

  **Результат:** true, если необходимо выполнить очистку, в противном случае — false.

  **Форма вызова [`SDL_ShouldQuit`](../../docs/core_catalog/bindings/os.lm2#L12509):**

  ```lm2
  os.thread\sdl\ShouldQuit(input_state)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function проверяет переданное состояние и, если необходимо выполнить очистку, устанавливает статус `SDL_INIT_STATUS_UNINITIALIZING` и возвращает true.

  Если эта function возвращает true, вызывающий код должен вызвать SDL_SetInitialized() для завершения очистки.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_SetInitialized
  са: SDL_ShouldInit

  </details>

  **Реализация C:** [SDL_thread.c:570](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2FSDL_thread.c&lang=ru#line-570)

  Источник: [SDL_mutex.h:1069](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_mutex.h&lang=ru#line-1069) · [LMX adapter: os.lm2:12495](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12495) · [SDL_mutex.h:1088](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_mutex.h&lang=ru#line-1088) · [LMX adapter: os.lm2:12495](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12495)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2466b8d0bd34e555).

  <a id="reading-method-capi_2466b8d0bd34e555"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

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

- [`os.thread\cute_semaphore_create`](../../docs/core_catalog/bindings/os.lm2#L10569)

  Создает semaphore с начальным внутренним значением `initial_count`. Возвращает NULL в случае сбоя.

  **Форма вызова [`cute_semaphore_create`](../../docs/core_catalog/bindings/os.lm2#L10569):**

  ```lm2
  os.thread\cute_sync\cute_semaphore_create(input_initial_count)
  ```

  **Реализация в заголовке — варианты исходников:** [cute_sync.h:600](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-600) · [LMX adapter: os.lm2:10563](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10563) · [cute_sync.h:744](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-744) · [LMX adapter: os.lm2:10563](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10563) · [cute_sync.h:928](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-928) · [LMX adapter: os.lm2:10563](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10563) · [cute_sync.h:977](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-977) · [LMX adapter: os.lm2:10563](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10563)

  Источник: [cute_sync.h:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-123) · [LMX adapter: os.lm2:10563](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10563) · [cute_sync.h:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-127) · [LMX adapter: os.lm2:10563](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10563)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_sync.ru.md#method-capi_152910621df72896).

  <a id="reading-method-capi_152910621df72896"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

  <a id="scenario-more_systems_cute_semaphore"></a>
  **Учитывать свободные места семафором**

  Семафор хранит число доступных разрешений. Создадим два разрешения и будем забирать их неблокирующим вызовом try.

  ```lm3
  include: "../bindings/os.lm2"
  include: "../bindings/standard.lm2"

  MoreSystemsCuteSemaphore:
      return: int
      run:
          slots :os.thread\cute_sync\cute_semaphore_t os.thread\cute_sync\cute_semaphore_create(2)
          standard.assert(os.thread\cute_sync\cute_semaphore_try(@slots))
          standard.assert(os.thread\cute_sync\cute_semaphore_try(@slots))
          standard.assert(os.thread\cute_sync\cute_semaphore_try(@slots) = 0)
          standard.assert(os.thread\cute_sync\cute_semaphore_post(@slots))
          standard.assert(os.thread\cute_sync\cute_semaphore_try(@slots))
          standard.assert(os.thread\cute_sync\cute_semaphore_try(@slots) = 0)
          os.thread\cute_sync\cute_semaphore_destroy(@slots)
          standard.puts("semaphore: 2 permits consumed, 1 returned and consumed")
          return: 0
  ```

  Первые две попытки успешны, третья сообщает отсутствие места. Возврат одного разрешения делает следующую попытку успешной.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_cute_semaphore.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_cute_semaphore.lm3&lang=ru&ref=main#line-1)

- [`os.thread\cute_semaphore_destroy`](../../docs/core_catalog/bindings/os.lm2#L10834)

  **Форма вызова [`cute_semaphore_destroy`](../../docs/core_catalog/bindings/os.lm2#L10834):**

  ```lm2
  os.thread\cute_sync\cute_semaphore_destroy(input_semaphore)
  ```

  **Реализация в заголовке — варианты исходников:** [cute_sync.h:633](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-633) · [LMX adapter: os.lm2:10830](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10830) · [cute_sync.h:787](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-787) · [LMX adapter: os.lm2:10830](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10830) · [cute_sync.h:959](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-959) · [LMX adapter: os.lm2:10830](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10830) · [cute_sync.h:1043](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-1043) · [LMX adapter: os.lm2:10830](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10830)

  Источник: [cute_sync.h:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-148) · [LMX adapter: os.lm2:10830](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10830)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_sync.ru.md#method-capi_68cf45f9d492a2f7).

  <a id="reading-method-capi_68cf45f9d492a2f7"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\cute_semaphore_post`](../../docs/core_catalog/bindings/os.lm2#L10808)

  Автоматически увеличивает значение semaphore, а затем пробуждает спящий thread. Возвращает 1 в случае успеха, в противном случае — ноль.

  **Форма вызова [`cute_semaphore_post`](../../docs/core_catalog/bindings/os.lm2#L10808):**

  ```lm2
  os.thread\cute_sync\cute_semaphore_post(input_semaphore)
  ```

  **Реализация в заголовке — варианты исходников:** [cute_sync.h:608](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-608) · [LMX adapter: os.lm2:10801](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10801) · [cute_sync.h:752](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-752) · [LMX adapter: os.lm2:10801](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10801) · [cute_sync.h:937](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-937) · [LMX adapter: os.lm2:10801](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10801) · [cute_sync.h:990](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-990) · [LMX adapter: os.lm2:10801](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10801)

  Источник: [cute_sync.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-129) · [LMX adapter: os.lm2:10801](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10801) · [cute_sync.h:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-133) · [LMX adapter: os.lm2:10801](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10801)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_sync.ru.md#method-capi_2cbf2cb43b92c277).

  <a id="reading-method-capi_2cbf2cb43b92c277"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\cute_semaphore_try`](../../docs/core_catalog/bindings/os.lm2#L10814)

  Неблокирующая версия `cute_semaphore_wait`. Возвращает 1 в случае успеха, в противном случае — ноль.

  **Форма вызова [`cute_semaphore_try`](../../docs/core_catalog/bindings/os.lm2#L10814):**

  ```lm2
  os.thread\cute_sync\cute_semaphore_try(input_semaphore)
  ```

  **Реализация в заголовке — варианты исходников:** [cute_sync.h:615](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-615) · [LMX adapter: os.lm2:10801](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10801) · [cute_sync.h:772](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-772) · [LMX adapter: os.lm2:10801](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10801) · [cute_sync.h:942](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-942) · [LMX adapter: os.lm2:10801](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10801) · [cute_sync.h:1002](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-1002) · [LMX adapter: os.lm2:10801](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10801)

  Источник: [cute_sync.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-135) · [LMX adapter: os.lm2:10801](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10801) · [cute_sync.h:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-139) · [LMX adapter: os.lm2:10801](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10801)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_sync.ru.md#method-capi_324231e1dc372afe).

  <a id="reading-method-capi_324231e1dc372afe"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\cute_semaphore_value`](../../docs/core_catalog/bindings/os.lm2#L10819)

  **Форма вызова [`cute_semaphore_value`](../../docs/core_catalog/bindings/os.lm2#L10819):**

  ```lm2
  os.thread\cute_sync\cute_semaphore_value(input_semaphore)
  ```

  **Реализация в заголовке — варианты исходников:** [cute_sync.h:628](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-628) · [LMX adapter: os.lm2:10801](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10801) · [cute_sync.h:782](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-782) · [LMX adapter: os.lm2:10801](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10801) · [cute_sync.h:952](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-952) · [LMX adapter: os.lm2:10801](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10801) · [cute_sync.h:1033](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-1033) · [LMX adapter: os.lm2:10801](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10801)

  Источник: [cute_sync.h:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-147) · [LMX adapter: os.lm2:10801](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10801)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_sync.ru.md#method-capi_03970cc22bab7d03).

  <a id="reading-method-capi_03970cc22bab7d03"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\cute_semaphore_wait`](../../docs/core_catalog/bindings/os.lm2#L10826)

  Приостанавливает выполнение вызывающего thread, если значение semaphore не является положительным. После этого значение будет уменьшаться атомарно. Возвращает 1 в случае успеха, в противном случае — ноль.

  **Форма вызова [`cute_semaphore_wait`](../../docs/core_catalog/bindings/os.lm2#L10826):**

  ```lm2
  os.thread\cute_sync\cute_semaphore_wait(input_semaphore)
  ```

  **Реализация в заголовке — варианты исходников:** [cute_sync.h:621](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-621) · [LMX adapter: os.lm2:10801](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10801) · [cute_sync.h:777](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-777) · [LMX adapter: os.lm2:10801](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10801) · [cute_sync.h:947](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-947) · [LMX adapter: os.lm2:10801](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10801) · [cute_sync.h:1015](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-1015) · [LMX adapter: os.lm2:10801](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10801)

  Источник: [cute_sync.h:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-141) · [LMX adapter: os.lm2:10801](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10801) · [cute_sync.h:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-146) · [LMX adapter: os.lm2:10801](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10801)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_sync.ru.md#method-capi_f3cbf45c69d469f5).

  <a id="reading-method-capi_f3cbf45c69d469f5"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\semaphore_destroy`](../../docs/core_catalog/bindings/os.lm2#L11483)

  **Форма вызова [`gb_semaphore_destroy`](../../docs/core_catalog/bindings/os.lm2#L11483):**

  ```lm2
  os.thread\gb\semaphore_destroy(input_s)
  ```

  **Реализация в заголовке — варианты исходников:** [gb.h:4592](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4592) · [LMX adapter: os.lm2:11479](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11479) · [gb.h:4598](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4598) · [LMX adapter: os.lm2:11479](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11479) · [gb.h:4604](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4604) · [LMX adapter: os.lm2:11479](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11479)

  Источник: [gb.h:931](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-931) · [LMX adapter: os.lm2:11479](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11479)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_6e4bce6607e93e86).

  <a id="reading-method-capi_6e4bce6607e93e86"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\semaphore_init`](../../docs/core_catalog/bindings/os.lm2#L11488)

  **Форма вызова [`gb_semaphore_init`](../../docs/core_catalog/bindings/os.lm2#L11488):**

  ```lm2
  os.thread\gb\semaphore_init(input_s)
  ```

  **Реализация в заголовке — варианты исходников:** [gb.h:4591](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4591) · [LMX adapter: os.lm2:11479](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11479) · [gb.h:4597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4597) · [LMX adapter: os.lm2:11479](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11479) · [gb.h:4603](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4603) · [LMX adapter: os.lm2:11479](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11479)

  Источник: [gb.h:930](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-930) · [LMX adapter: os.lm2:11479](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11479)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_37afd6d717e2731f).

  <a id="reading-method-capi_37afd6d717e2731f"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\semaphore_post`](../../docs/core_catalog/bindings/os.lm2#L11298)

  **Форма вызова [`gb_semaphore_post`](../../docs/core_catalog/bindings/os.lm2#L11298):**

  ```lm2
  os.thread\gb\semaphore_post(input_s input_count)
  ```

  **Реализация в заголовке — варианты исходников:** [gb.h:4593](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4593) · [LMX adapter: os.lm2:11292](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11292) · [gb.h:4599](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4599) · [LMX adapter: os.lm2:11292](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11292) · [gb.h:4605](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4605) · [LMX adapter: os.lm2:11292](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11292)

  Источник: [gb.h:932](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-932) · [LMX adapter: os.lm2:11292](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11292)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_dfc83f70788bb116).

  <a id="reading-method-capi_dfc83f70788bb116"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\semaphore_release`](../../docs/core_catalog/bindings/os.lm2#L11493)

  **Форма вызова [`gb_semaphore_release`](../../docs/core_catalog/bindings/os.lm2#L11493):**

  ```lm2
  os.thread\gb\semaphore_release(input_s)
  ```

  **Реализация в заголовке:** [gb.h:4588](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4588) · [LMX adapter: os.lm2:11479](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11479)

  Источник: [gb.h:933](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-933) · [LMX adapter: os.lm2:11479](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11479)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_8dd71df9615edfa2).

  <a id="reading-method-capi_8dd71df9615edfa2"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\semaphore_wait`](../../docs/core_catalog/bindings/os.lm2#L11498)

  **Форма вызова [`gb_semaphore_wait`](../../docs/core_catalog/bindings/os.lm2#L11498):**

  ```lm2
  os.thread\gb\semaphore_wait(input_s)
  ```

  **Реализация в заголовке — варианты исходников:** [gb.h:4594](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4594) · [LMX adapter: os.lm2:11479](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11479) · [gb.h:4600](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4600) · [LMX adapter: os.lm2:11479](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11479) · [gb.h:4606](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4606) · [LMX adapter: os.lm2:11479](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11479)

  Источник: [gb.h:934](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-934) · [LMX adapter: os.lm2:11479](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11479)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_06de2943195fe284).

  <a id="reading-method-capi_06de2943195fe284"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\CreateSemaphore`](../../docs/core_catalog/bindings/os.lm2#L12061)

  Создайте semaphore.

  **Результат:** новый semaphore или NULL при сбое; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_CreateSemaphore`](../../docs/core_catalog/bindings/os.lm2#L12061):**

  ```lm2
  os.thread\sdl\CreateSemaphore(input_initial_value)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function создает новый semaphore и инициализирует его значением `initial_value`. Каждая операция ожидания на semaphore будет атомарно уменьшать значение semaphore и потенциально блокироваться, если значение semaphore равно 0. Каждая почтовая операция атомарно увеличивает значение semaphore, пробуждает ожидающие thread и позволяет им повторить операцию ожидания.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_DestroySemaphore
  са: SDL_SignalSemaphore
  са: SDL_TryWaitSemaphore
  са: SDL_GetSemaphoreValue
  са: SDL_WaitSemaphore
  са: SDL_WaitSemaphoreTimeout

  </details>

  <details>
  <summary>Реализация C — варианты исходников (8)</summary>

  - [generic/SDL_syssem.c:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fgeneric%2FSDL_syssem.c&lang=ru#line-29)
  - [generic/SDL_syssem.c:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fgeneric%2FSDL_syssem.c&lang=ru#line-64)
  - [n3ds/SDL_syssem.c:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fn3ds%2FSDL_syssem.c&lang=ru#line-34)
  - [ps2/SDL_syssem.c:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fps2%2FSDL_syssem.c&lang=ru#line-39)
  - [psp/SDL_syssem.c:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fpsp%2FSDL_syssem.c&lang=ru#line-39)
  - [pthread/SDL_syssem.c:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fpthread%2FSDL_syssem.c&lang=ru#line-48)
  - [vita/SDL_syssem.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fvita%2FSDL_syssem.c&lang=ru#line-40)
  - [windows/SDL_syssem.c:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fwindows%2FSDL_syssem.c&lang=ru#line-300)

  </details>

  Источник: [SDL_mutex.h:686](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_mutex.h&lang=ru#line-686) · [LMX adapter: os.lm2:12054](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12054) · [SDL_mutex.h:710](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_mutex.h&lang=ru#line-710) · [LMX adapter: os.lm2:12054](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12054)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_70673d9b11c5de0b).

  <a id="reading-method-capi_70673d9b11c5de0b"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\DestroySemaphore`](../../docs/core_catalog/bindings/os.lm2#L12659)

  Уничтожить semaphore.

  **Форма вызова [`SDL_DestroySemaphore`](../../docs/core_catalog/bindings/os.lm2#L12659):**

  ```lm2
  os.thread\sdl\DestroySemaphore(input_sem)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Небезопасно уничтожать semaphore, если в данный момент его ожидают thread.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_CreateSemaphore

  </details>

  <details>
  <summary>Реализация C — варианты исходников (8)</summary>

  - [generic/SDL_syssem.c:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fgeneric%2FSDL_syssem.c&lang=ru#line-35)
  - [generic/SDL_syssem.c:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fgeneric%2FSDL_syssem.c&lang=ru#line-88)
  - [n3ds/SDL_syssem.c:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fn3ds%2FSDL_syssem.c&lang=ru#line-56)
  - [ps2/SDL_syssem.c:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fps2%2FSDL_syssem.c&lang=ru#line-63)
  - [psp/SDL_syssem.c:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fpsp%2FSDL_syssem.c&lang=ru#line-58)
  - [pthread/SDL_syssem.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fpthread%2FSDL_syssem.c&lang=ru#line-61)
  - [vita/SDL_syssem.c:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fvita%2FSDL_syssem.c&lang=ru#line-59)
  - [windows/SDL_syssem.c:331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fwindows%2FSDL_syssem.c&lang=ru#line-331)

  </details>

  Источник: [SDL_mutex.h:712](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_mutex.h&lang=ru#line-712) · [LMX adapter: os.lm2:12654](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12654) · [SDL_mutex.h:726](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_mutex.h&lang=ru#line-726) · [LMX adapter: os.lm2:12654](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12654)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_907a6d8ed3685f7d).

  <a id="reading-method-capi_907a6d8ed3685f7d"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\GetSemaphoreValue`](../../docs/core_catalog/bindings/os.lm2#L12639)

  Получить текущее значение semaphore.

  **Результат:** текущее значение semaphore.

  **Форма вызова [`SDL_GetSemaphoreValue`](../../docs/core_catalog/bindings/os.lm2#L12639):**

  ```lm2
  os.thread\sdl\GetSemaphoreValue(input_sem)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Возвращает текущий счетчик semaphore

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  <details>
  <summary>Реализация C — варианты исходников (8)</summary>

  - [generic/SDL_syssem.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fgeneric%2FSDL_syssem.c&lang=ru#line-44)
  - [generic/SDL_syssem.c:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fgeneric%2FSDL_syssem.c&lang=ru#line-156)
  - [n3ds/SDL_syssem.c:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fn3ds%2FSDL_syssem.c&lang=ru#line-95)
  - [ps2/SDL_syssem.c:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fps2%2FSDL_syssem.c&lang=ru#line-99)
  - [psp/SDL_syssem.c:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fpsp%2FSDL_syssem.c&lang=ru#line-96)
  - [pthread/SDL_syssem.c:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fpthread%2FSDL_syssem.c&lang=ru#line-141)
  - [vita/SDL_syssem.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fvita%2FSDL_syssem.c&lang=ru#line-97)
  - [windows/SDL_syssem.c:341](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fwindows%2FSDL_syssem.c&lang=ru#line-341)

  </details>

  Источник: [SDL_syssem.c:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fps2%2FSDL_syssem.c&lang=ru#line-98) · [SDL_mutex.h:808](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_mutex.h&lang=ru#line-808) · [LMX adapter: os.lm2:12632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12632)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e5b02904cbe3ee3f).

  <a id="reading-method-capi_e5b02904cbe3ee3f"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\SignalSemaphore`](../../docs/core_catalog/bindings/os.lm2#L12665)

  Атомарно увеличивайте значение semaphore и пробуждайте ожидающие thread.

  **Форма вызова [`SDL_SignalSemaphore`](../../docs/core_catalog/bindings/os.lm2#L12665):**

  ```lm2
  os.thread\sdl\SignalSemaphore(input_sem)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_TryWaitSemaphore
  са: SDL_WaitSemaphore
  са: SDL_WaitSemaphoreTimeout

  </details>

  <details>
  <summary>Реализация C — варианты исходников (8)</summary>

  - [generic/SDL_syssem.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fgeneric%2FSDL_syssem.c&lang=ru#line-49)
  - [generic/SDL_syssem.c:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fgeneric%2FSDL_syssem.c&lang=ru#line-169)
  - [n3ds/SDL_syssem.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fn3ds%2FSDL_syssem.c&lang=ru#line-103)
  - [ps2/SDL_syssem.c:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fps2%2FSDL_syssem.c&lang=ru#line-113)
  - [psp/SDL_syssem.c:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fpsp%2FSDL_syssem.c&lang=ru#line-110)
  - [pthread/SDL_syssem.c:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fpthread%2FSDL_syssem.c&lang=ru#line-156)
  - [vita/SDL_syssem.c:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fvita%2FSDL_syssem.c&lang=ru#line-113)
  - [windows/SDL_syssem.c:346](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fwindows%2FSDL_syssem.c&lang=ru#line-346)

  </details>

  Источник: [SDL_mutex.h:793](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_mutex.h&lang=ru#line-793) · [LMX adapter: os.lm2:12654](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12654) · [SDL_mutex.h:806](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_mutex.h&lang=ru#line-806) · [LMX adapter: os.lm2:12654](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12654)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c5a48287c1db4b1e).

  <a id="reading-method-capi_c5a48287c1db4b1e"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\TryWaitSemaphore`](../../docs/core_catalog/bindings/os.lm2#L12650)

  Посмотрите, имеет ли semaphore положительное значение, и уменьшите его, если оно есть.

  **Результат:** true, если ожидание успешно, и false, если ожидание будет заблокировано.

  **Форма вызова [`SDL_TryWaitSemaphore`](../../docs/core_catalog/bindings/os.lm2#L12650):**

  ```lm2
  os.thread\sdl\TryWaitSemaphore(input_sem)
  ```

  <a id="worked-capi_8cfdb17f4d01142f"></a>
  **Пример на LMX · `SDL_TryWaitSemaphore`**

  Сохраним ответ `TryWaitSemaphore` и отметим его в счётчике истинных ответов.

  ```lm2
  matches :int 0
  flag :native_bool os.thread\sdl\TryWaitSemaphore(sem)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function проверяет, имеет ли semaphore, на который указывает `sem`, положительное значение, и атомарно уменьшает значение semaphore, если оно есть. Если semaphore не имеет положительного значения, function немедленно возвращает false.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_SignalSemaphore
  са: SDL_WaitSemaphore
  са: SDL_WaitSemaphoreTimeout

  </details>

  **Реализация C:** [SDL_thread.c:522](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2FSDL_thread.c&lang=ru#line-522)

  Источник: [SDL_mutex.h:750](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_mutex.h&lang=ru#line-750) · [LMX adapter: os.lm2:12643](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12643) · [SDL_mutex.h:769](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_mutex.h&lang=ru#line-769) · [LMX adapter: os.lm2:12643](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12643)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8cfdb17f4d01142f).

  <a id="reading-method-capi_8cfdb17f4d01142f"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\WaitSemaphore`](../../docs/core_catalog/bindings/os.lm2#L12671)

  Подождите, пока semaphore не примет положительное значение, а затем уменьшите его.

  **Форма вызова [`SDL_WaitSemaphore`](../../docs/core_catalog/bindings/os.lm2#L12671):**

  ```lm2
  os.thread\sdl\WaitSemaphore(input_sem)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function приостанавливает вызывающий thread до тех пор, пока semaphore, на который указывает `sem`, не получит положительное значение, а затем атомарно уменьшает значение semaphore.

  Эта function эквивалентна вызову SDL_WaitSemaphoreTimeout() с длительностью -1.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_SignalSemaphore
  са: SDL_TryWaitSemaphore
  са: SDL_WaitSemaphoreTimeout

  </details>

  **Реализация C:** [SDL_thread.c:517](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2FSDL_thread.c&lang=ru#line-517)

  Источник: [SDL_mutex.h:728](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_mutex.h&lang=ru#line-728) · [LMX adapter: os.lm2:12654](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12654) · [SDL_mutex.h:748](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_mutex.h&lang=ru#line-748) · [LMX adapter: os.lm2:12654](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12654)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_22468c98da2017cd).

  <a id="reading-method-capi_22468c98da2017cd"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\WaitSemaphoreTimeout`](../../docs/core_catalog/bindings/os.lm2#L12311)

  Подождите, пока semaphore не примет положительное значение, а затем уменьшите его.

  **Результат:** true, если ожидание прошло успешно, или false, если время ожидания истекло.

  **Форма вызова [`SDL_WaitSemaphoreTimeout`](../../docs/core_catalog/bindings/os.lm2#L12311):**

  ```lm2
  os.thread\sdl\WaitSemaphoreTimeout(input_sem input_timeoutMS)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function приостанавливает вызывающий thread до тех пор, пока semaphore, на который указывает `sem`, не примет положительное значение или пока не истечет указанное время.
  Если вызов успешен, он автоматически уменьшит значение semaphore.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_SignalSemaphore
  са: SDL_TryWaitSemaphore
  са: SDL_WaitSemaphore

  </details>

  **Реализация C:** [SDL_thread.c:527](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2FSDL_thread.c&lang=ru#line-527)

  Источник: [SDL_mutex.h:771](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_mutex.h&lang=ru#line-771) · [LMX adapter: os.lm2:12302](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12302) · [SDL_mutex.h:791](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_mutex.h&lang=ru#line-791) · [LMX adapter: os.lm2:12302](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12302)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_769c7b1d50571927).

  <a id="reading-method-capi_769c7b1d50571927"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

### Условные переменные

Ожидание связано с mutex и проверяемым условием; сигнал будит ожидающие потоки.

| Аргументы | Назначение и применение |
| --- | --- |
| `cond`, `cv`, `mutex`, `mtx` | Условная переменная связана с проверяемым состоянием под `mutex`. Wait вызывается с захваченным `mutex`, освобождает его на время ожидания и захватывает снова перед возвратом. |
| `timeout`, `timeoutMS`, `ts`, `pool` | APR `timeout` — относительные микросекунды; SDL `timeoutMS` — миллисекунды (-1 без предела); `cnd_timedwait` `ts` — абсолютный UTC срок. `pool` владеет условной переменной APR. |

- [`os.thread\thread_cond_broadcast`](../../docs/core_catalog/bindings/os.lm2#L9759)

  Сигнализирует о блокировке всех thread по данной условной переменной. Затем каждый thread, о котором поступил сигнал, должен проснуться и получить соответствующий mutex. Это будет происходить серийно. Если ни один thread не ожидает условной переменной, ничего не происходит.

  **Форма вызова [`apr_thread_cond_broadcast`](../../docs/core_catalog/bindings/os.lm2#L9759):**

  ```lm2
  os.thread\apr\thread_cond_broadcast(input_cond)
  ```

  <details>
  <summary>Реализация C — варианты исходников (5)</summary>

  - [beos/thread_cond.c:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fbeos%2Fthread_cond.c&lang=ru#line-159)
  - [netware/thread_cond.c:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fnetware%2Fthread_cond.c&lang=ru#line-94)
  - [os2/thread_cond.c:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fos2%2Fthread_cond.c&lang=ru#line-164)
  - [unix/thread_cond.c:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Funix%2Fthread_cond.c&lang=ru#line-125)
  - [win32/thread_cond.c:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fwin32%2Fthread_cond.c&lang=ru#line-169)

  </details>

  Источник: [apr_thread_cond.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_cond.h&lang=ru#line-110) · [LMX adapter: os.lm2:9751](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-9751) · [apr_thread_cond.h:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_cond.h&lang=ru#line-117) · [LMX adapter: os.lm2:9751](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-9751)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_4a4f0d687a25bb69).

  <a id="reading-method-capi_4a4f0d687a25bb69"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\thread_cond_create`](../../docs/core_catalog/bindings/os.lm2#L9278)

  Создайте и инициализируйте переменную условия, которую можно использовать для сигнализации и планирования thread в одном процессе.

  **Форма вызова [`apr_thread_cond_create`](../../docs/core_catalog/bindings/os.lm2#L9278):**

  ```lm2
  os.thread\apr\thread_cond_create(input_cond input_pool)
  ```

  <details>
  <summary>Реализация C — варианты исходников (5)</summary>

  - [beos/thread_cond.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fbeos%2Fthread_cond.c&lang=ru#line-49)
  - [netware/thread_cond.c:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fnetware%2Fthread_cond.c&lang=ru#line-35)
  - [os2/thread_cond.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fos2%2Fthread_cond.c&lang=ru#line-47)
  - [unix/thread_cond.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Funix%2Fthread_cond.c&lang=ru#line-38)
  - [win32/thread_cond.c:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fwin32%2Fthread_cond.c&lang=ru#line-35)

  </details>

  Источник: [apr_thread_cond.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_cond.h&lang=ru#line-52) · [LMX adapter: os.lm2:9270](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-9270) · [apr_thread_cond.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_cond.h&lang=ru#line-59) · [LMX adapter: os.lm2:9270](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-9270)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_658f656c34840ce4).

  <a id="reading-method-capi_658f656c34840ce4"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\thread_cond_destroy`](../../docs/core_catalog/bindings/os.lm2#L9765)

  Уничтожьте переменную условия и освободите связанную с ней memory.

  **Форма вызова [`apr_thread_cond_destroy`](../../docs/core_catalog/bindings/os.lm2#L9765):**

  ```lm2
  os.thread\apr\thread_cond_destroy(input_cond)
  ```

  <details>
  <summary>Реализация C — варианты исходников (5)</summary>

  - [beos/thread_cond.c:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fbeos%2Fthread_cond.c&lang=ru#line-175)
  - [netware/thread_cond.c:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fnetware%2Fthread_cond.c&lang=ru#line-100)
  - [os2/thread_cond.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fos2%2Fthread_cond.c&lang=ru#line-187)
  - [unix/thread_cond.c:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Funix%2Fthread_cond.c&lang=ru#line-138)
  - [win32/thread_cond.c:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fwin32%2Fthread_cond.c&lang=ru#line-59)

  </details>

  Источник: [apr_thread_cond.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_cond.h&lang=ru#line-119) · [LMX adapter: os.lm2:9751](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-9751) · [apr_thread_cond.h:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_cond.h&lang=ru#line-123) · [LMX adapter: os.lm2:9751](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-9751)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_9ad0c362b679e0a7).

  <a id="reading-method-capi_9ad0c362b679e0a7"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\thread_cond_signal`](../../docs/core_catalog/bindings/os.lm2#L9773)

  Сигнализирует об одном thread, если он существует, который блокируется по данной условной переменной. Затем этот thread должен проснуться и получить соответствующий mutex. Хотя это и не обязательно, но если требуется предсказуемое планирование, этот mutex должен быть заблокирован при вызове этой function. Если ни один thread не ожидает условной переменной, ничего не происходит.

  **Форма вызова [`apr_thread_cond_signal`](../../docs/core_catalog/bindings/os.lm2#L9773):**

  ```lm2
  os.thread\apr\thread_cond_signal(input_cond)
  ```

  <details>
  <summary>Реализация C — варианты исходников (5)</summary>

  - [beos/thread_cond.c:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fbeos%2Fthread_cond.c&lang=ru#line-143)
  - [netware/thread_cond.c:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fnetware%2Fthread_cond.c&lang=ru#line-88)
  - [os2/thread_cond.c:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fos2%2Fthread_cond.c&lang=ru#line-141)
  - [unix/thread_cond.c:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Funix%2Fthread_cond.c&lang=ru#line-112)
  - [win32/thread_cond.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fwin32%2Fthread_cond.c&lang=ru#line-150)

  </details>

  Источник: [apr_thread_cond.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_cond.h&lang=ru#line-100) · [LMX adapter: os.lm2:9751](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-9751) · [apr_thread_cond.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_cond.h&lang=ru#line-108) · [LMX adapter: os.lm2:9751](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-9751)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_5a0176a86e5dc358).

  <a id="reading-method-capi_5a0176a86e5dc358"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\thread_cond_timedwait`](../../docs/core_catalog/bindings/os.lm2#L9051)

  Переведите активный вызывающий thread в спящий режим до тех пор, пока не будет получен сигнал о пробуждении или не истечет timeout. Каждая переменная условия должна быть связана с mutex, и этот mutex должен быть заблокирован перед вызовом этой function, иначе поведение будет неопределенным. Когда вызывающий thread переводится в режим сна, данный mutex одновременно освобождается; и когда этот thread просыпается, одновременно снова захватывается lock.

  **Форма вызова [`apr_thread_cond_timedwait`](../../docs/core_catalog/bindings/os.lm2#L9051):**

  ```lm2
  os.thread\apr\thread_cond_timedwait(input_cond input_mutex input_timeout)
  ```

  <details>
  <summary>Реализация C — варианты исходников (5)</summary>

  - [beos/thread_cond.c:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fbeos%2Fthread_cond.c&lang=ru#line-136)
  - [netware/thread_cond.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fnetware%2Fthread_cond.c&lang=ru#line-67)
  - [os2/thread_cond.c:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fos2%2Fthread_cond.c&lang=ru#line-130)
  - [unix/thread_cond.c:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Funix%2Fthread_cond.c&lang=ru#line-77)
  - [win32/thread_cond.c:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fwin32%2Fthread_cond.c&lang=ru#line-143)

  </details>

  Источник: [apr_thread_cond.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_cond.h&lang=ru#line-80) · [LMX adapter: os.lm2:9036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-9036) · [apr_thread_cond.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_cond.h&lang=ru#line-96) · [LMX adapter: os.lm2:9036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-9036)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_8dee70d327cfd42e).

  <a id="reading-method-capi_8dee70d327cfd42e"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\thread_cond_wait`](../../docs/core_catalog/bindings/os.lm2#L9031)

  Поместите активный вызывающий thread в спящий режим до тех пор, пока не будет получен сигнал о пробуждении. Каждая переменная условия должна быть связана с mutex, и этот mutex должен быть заблокирован перед вызовом этой function, иначе поведение будет неопределенным. Когда вызывающий thread переводится в режим сна, данный mutex одновременно освобождается; и когда этот thread просыпается, одновременно снова захватывается lock. Могут возникнуть ложные пробуждения. До и после каждого вызова ожидания условной переменной вызывающая сторона должна проверить, выполнено ли уже условие.

  **Форма вызова [`apr_thread_cond_wait`](../../docs/core_catalog/bindings/os.lm2#L9031):**

  ```lm2
  os.thread\apr\thread_cond_wait(input_cond input_mutex)
  ```

  <details>
  <summary>Реализация C — варианты исходников (5)</summary>

  - [beos/thread_cond.c:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fbeos%2Fthread_cond.c&lang=ru#line-130)
  - [netware/thread_cond.c:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fnetware%2Fthread_cond.c&lang=ru#line-59)
  - [os2/thread_cond.c:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fos2%2Fthread_cond.c&lang=ru#line-122)
  - [unix/thread_cond.c:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Funix%2Fthread_cond.c&lang=ru#line-63)
  - [win32/thread_cond.c:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fwin32%2Fthread_cond.c&lang=ru#line-137)

  </details>

  Источник: [apr_thread_cond.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_cond.h&lang=ru#line-62) · [LMX adapter: os.lm2:9019](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-9019) · [apr_thread_cond.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_cond.h&lang=ru#line-77) · [LMX adapter: os.lm2:9019](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-9019)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_bf894035f4d34ff3).

  <a id="reading-method-capi_bf894035f4d34ff3"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\cnd_broadcast`](../../docs/core_catalog/bindings/os.lm2#L13074)

  Передача условной переменной. Разблокирует все thread, заблокированные для данной условной переменной во время вызова. Если во время вызова ни один thread не заблокирован для условной переменной, function ничего не делает и возвращает успех.

  **Результат:** `thrd_success` в случае успеха или `thrd_error`, если запрос не может быть выполнен.

  **Форма вызова [`cnd_broadcast`](../../docs/core_catalog/bindings/os.lm2#L13074):**

  ```lm2
  os.thread\tinycthread\cnd_broadcast(input_cond)
  ```

  **Реализация C:** [tinycthread.c:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.c&lang=ru#line-205)

  Источник: [tinycthread.h:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=ru#line-271) · [LMX adapter: os.lm2:13065](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-13065) · [tinycthread.h:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=ru#line-279) · [LMX adapter: os.lm2:13065](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-13065)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_tinycthread.ru.md#method-capi_29328a620c741055).

  <a id="reading-method-capi_29328a620c741055"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\cnd_destroy`](../../docs/core_catalog/bindings/os.lm2#L13099)

  Освободите все ресурсы, используемые данной условной переменной.

  **Форма вызова [`cnd_destroy`](../../docs/core_catalog/bindings/os.lm2#L13099):**

  ```lm2
  os.thread\tinycthread\cnd_destroy(input_cond)
  ```

  **Реализация C:** [tinycthread.c:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.c&lang=ru#line-163)

  Источник: [tinycthread.h:256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=ru#line-256) · [LMX adapter: os.lm2:13094](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-13094) · [tinycthread.h:259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=ru#line-259) · [LMX adapter: os.lm2:13094](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-13094)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_tinycthread.ru.md#method-capi_d840eefd9d5ec224).

  <a id="reading-method-capi_d840eefd9d5ec224"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\cnd_init`](../../docs/core_catalog/bindings/os.lm2#L13081)

  Создайте object переменной условия.

  **Результат:** `thrd_success` в случае успеха или `thrd_error`, если запрос не может быть выполнен.

  **Форма вызова [`cnd_init`](../../docs/core_catalog/bindings/os.lm2#L13081):**

  ```lm2
  os.thread\tinycthread\cnd_init(input_cond)
  ```

  **Реализация C:** [tinycthread.c:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.c&lang=ru#line-134)

  Источник: [tinycthread.h:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=ru#line-249) · [LMX adapter: os.lm2:13065](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-13065) · [tinycthread.h:254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=ru#line-254) · [LMX adapter: os.lm2:13065](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-13065)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_tinycthread.ru.md#method-capi_2276719ae21a476a).

  <a id="reading-method-capi_2276719ae21a476a"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\cnd_signal`](../../docs/core_catalog/bindings/os.lm2#L13090)

  Подайте сигнал об условной переменной. Разблокирует один из thread, заблокированных для данной условной переменной во время вызова. Если во время вызова ни один thread не заблокирован для условной переменной, function ничего не делает и возвращает успех.

  **Результат:** `thrd_success` в случае успеха или `thrd_error`, если запрос не может быть выполнен.

  **Форма вызова [`cnd_signal`](../../docs/core_catalog/bindings/os.lm2#L13090):**

  ```lm2
  os.thread\tinycthread\cnd_signal(input_cond)
  ```

  **Реализация C:** [tinycthread.c:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.c&lang=ru#line-180)

  Источник: [tinycthread.h:261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=ru#line-261) · [LMX adapter: os.lm2:13065](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-13065) · [tinycthread.h:269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=ru#line-269) · [LMX adapter: os.lm2:13065](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-13065)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_tinycthread.ru.md#method-capi_f98b5b27791c87b1).

  <a id="reading-method-capi_f98b5b27791c87b1"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\cnd_timedwait`](../../docs/core_catalog/bindings/os.lm2#L12934)

  Подождите, пока условная переменная не станет сигнализированной. function атомарно разблокирует данный mutex и пытается заблокировать его до тех пор, пока данная условная переменная не будет сигнализирована вызовом cnd_signal или cnd_broadcast, или до истечения указанного времени. Когда вызывающий thread разблокируется, он блокирует mutex перед возвратом. thrd_error, если запрос не может быть удовлетворен.

  **Результат:** `thrd_success` в случае успеха или `thrd_timeout`, если время, указанное в вызове, было достигнуто без получения запрошенного ресурса, или

  **Форма вызова [`cnd_timedwait`](../../docs/core_catalog/bindings/os.lm2#L12934):**

  ```lm2
  os.thread\tinycthread\cnd_timedwait(input_cond input_mtx input_ts)
  ```

  **Реализация C:** [tinycthread.c:288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.c&lang=ru#line-288)

  Источник: [tinycthread.h:293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=ru#line-293) · [LMX adapter: os.lm2:12920](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12920) · [tinycthread.h:305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=ru#line-305) · [LMX adapter: os.lm2:12920](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12920)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_tinycthread.ru.md#method-capi_6cd86149e05ecfa6).

  <a id="reading-method-capi_6cd86149e05ecfa6"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\cnd_wait`](../../docs/core_catalog/bindings/os.lm2#L12915)

  Подождите, пока условная переменная не станет сигнализированной. function атомарно разблокирует данный mutex и пытается заблокировать его до тех пор, пока данная условная переменная не будет сигнализирована вызовом cnd_signal или cnd_broadcast. Когда вызывающий thread разблокируется, он блокирует mutex перед возвратом.

  **Результат:** `thrd_success` в случае успеха или `thrd_error`, если запрос не может быть выполнен.

  **Форма вызова [`cnd_wait`](../../docs/core_catalog/bindings/os.lm2#L12915):**

  ```lm2
  os.thread\tinycthread\cnd_wait(input_cond input_mtx)
  ```

  **Реализация C:** [tinycthread.c:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.c&lang=ru#line-279)

  Источник: [tinycthread.h:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=ru#line-281) · [LMX adapter: os.lm2:12904](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12904) · [tinycthread.h:291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=ru#line-291) · [LMX adapter: os.lm2:12904](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12904)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_tinycthread.ru.md#method-capi_7940997da910fc59).

  <a id="reading-method-capi_7940997da910fc59"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\BroadcastCondition`](../../docs/core_catalog/bindings/os.lm2#L12478)

  Перезапустите все thread, ожидающие условной переменной.

  **Форма вызова [`SDL_BroadcastCondition`](../../docs/core_catalog/bindings/os.lm2#L12478):**

  ```lm2
  os.thread\sdl\BroadcastCondition(input_cond)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Перезапустите все thread, ожидающие условной переменной.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_SignalCondition
  са: SDL_WaitCondition
  са: SDL_WaitConditionTimeout

  </details>

  **Реализация C — варианты исходников:** [SDL_syscond.c:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fpthread%2FSDL_syscond.c&lang=ru#line-88) · [SDL_syscond_cv.c:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fwindows%2FSDL_syscond_cv.c&lang=ru#line-210)

  Источник: [SDL_syscond.c:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fpthread%2FSDL_syscond.c&lang=ru#line-87) · [SDL_mutex.h:889](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_mutex.h&lang=ru#line-889) · [LMX adapter: os.lm2:12473](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12473)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_51d43ee2819bc7ea).

  <a id="reading-method-capi_51d43ee2819bc7ea"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\CreateCondition`](../../docs/core_catalog/bindings/os.lm2#L12392)

  Создайте переменную условия.

  **Результат:** новая переменная условия или NULL в случае сбоя; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_CreateCondition`](../../docs/core_catalog/bindings/os.lm2#L12392):**

  ```lm2
  os.thread\sdl\CreateCondition()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Создайте переменную условия

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_BroadcastCondition
  са: SDL_SignalCondition
  са: SDL_WaitCondition
  са: SDL_WaitConditionTimeout
  са: SDL_DestroyCondition

  </details>

  **Реализация C — варианты исходников:** [SDL_syscond.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fpthread%2FSDL_syscond.c&lang=ru#line-43) · [SDL_syscond_cv.c:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fwindows%2FSDL_syscond_cv.c&lang=ru#line-157)

  Источник: [SDL_syscond.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fpthread%2FSDL_syscond.c&lang=ru#line-42) · [SDL_mutex.h:843](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_mutex.h&lang=ru#line-843) · [LMX adapter: os.lm2:12385](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12385)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_90b9fa30a63ee1ff).

  <a id="reading-method-capi_90b9fa30a63ee1ff"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\DestroyCondition`](../../docs/core_catalog/bindings/os.lm2#L12484)

  Уничтожьте переменную условия.

  **Форма вызова [`SDL_DestroyCondition`](../../docs/core_catalog/bindings/os.lm2#L12484):**

  ```lm2
  os.thread\sdl\DestroyCondition(input_cond)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Уничтожить переменную условия

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_CreateCondition

  </details>

  **Реализация C — варианты исходников:** [SDL_syscond.c:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fpthread%2FSDL_syscond.c&lang=ru#line-69) · [SDL_syscond_cv.c:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fwindows%2FSDL_syscond_cv.c&lang=ru#line-194)

  Источник: [SDL_syscond.c:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fpthread%2FSDL_syscond.c&lang=ru#line-68) · [SDL_mutex.h:861](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_mutex.h&lang=ru#line-861) · [LMX adapter: os.lm2:12473](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12473)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2c9d9f8443a7194c).

  <a id="reading-method-capi_2c9d9f8443a7194c"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\SignalCondition`](../../docs/core_catalog/bindings/os.lm2#L12490)

  Перезапустите один из thread, ожидающих условной переменной.

  **Форма вызова [`SDL_SignalCondition`](../../docs/core_catalog/bindings/os.lm2#L12490):**

  ```lm2
  os.thread\sdl\SignalCondition(input_cond)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Перезапустите один из thread, ожидающих условной переменной.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_BroadcastCondition
  са: SDL_WaitCondition
  са: SDL_WaitConditionTimeout

  </details>

  **Реализация C — варианты исходников:** [SDL_syscond.c:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fpthread%2FSDL_syscond.c&lang=ru#line-78) · [SDL_syscond_cv.c:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fwindows%2FSDL_syscond_cv.c&lang=ru#line-201)

  Источник: [SDL_syscond.c:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fpthread%2FSDL_syscond.c&lang=ru#line-77) · [SDL_mutex.h:874](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_mutex.h&lang=ru#line-874) · [LMX adapter: os.lm2:12473](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12473)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_290864872afa3197).

  <a id="reading-method-capi_290864872afa3197"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\WaitCondition`](../../docs/core_catalog/bindings/os.lm2#L12221)

  Подождите, пока не будет сигнализирована условная переменная.

  **Форма вызова [`SDL_WaitCondition`](../../docs/core_catalog/bindings/os.lm2#L12221):**

  ```lm2
  os.thread\sdl\WaitCondition(input_cond input_mutex)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function разблокирует указанный `mutex` и ожидает, пока другой thread вызовет SDL_SignalCondition() или SDL_BroadcastCondition() для условной переменной `cond`. Как только условная переменная сигнализируется, mutex повторно блокируется и function завершает работу.

  Перед вызовом этой function mutex должен быть заблокирован. Рекурсивная блокировка mutex (более одного раза) не поддерживается и приводит к неопределенному поведению.

  Эта function эквивалентна вызову SDL_WaitConditionTimeout() с длительностью -1.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_BroadcastCondition
  са: SDL_SignalCondition
  са: SDL_WaitConditionTimeout

  </details>

  **Реализация C:** [SDL_thread.c:539](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2FSDL_thread.c&lang=ru#line-539)

  Источник: [SDL_mutex.h:904](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_mutex.h&lang=ru#line-904) · [LMX adapter: os.lm2:12214](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12214) · [SDL_mutex.h:930](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_mutex.h&lang=ru#line-930) · [LMX adapter: os.lm2:12214](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12214)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2445621af938320e).

  <a id="reading-method-capi_2445621af938320e"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\WaitConditionTimeout`](../../docs/core_catalog/bindings/os.lm2#L12237)

  Подождите, пока не будет сигнализирована условная переменная или не пройдет определенное время.

  **Результат:** true, если переменная условия сигнализируется, false, если условие не сигнализируется в течение отведенного времени.

  **Форма вызова [`SDL_WaitConditionTimeout`](../../docs/core_catalog/bindings/os.lm2#L12237):**

  ```lm2
  os.thread\sdl\WaitConditionTimeout(input_cond input_mutex input_timeoutMS)
  ```

  <a id="worked-capi_6f804628e2256a20"></a>
  **Пример на LMX · `SDL_WaitConditionTimeout`**

  Сохраним ответ `WaitConditionTimeout` и отметим его в счётчике истинных ответов.

  ```lm2
  matches :int 0
  flag :native_bool os.thread\sdl\WaitConditionTimeout(cond mutex timeoutMS)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function разблокирует указанный `mutex` и ожидает, пока другой thread вызовет SDL_SignalCondition() или SDL_BroadcastCondition() для условной переменной `cond`, или в течение указанного времени. Как только условная переменная сигнализируется или истечет время, mutex повторно блокируется и function завершает работу.

  Перед вызовом этой function mutex должен быть заблокирован. Рекурсивная блокировка mutex (более одного раза) не поддерживается и приводит к неопределенному поведению.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_BroadcastCondition
  са: SDL_SignalCondition
  са: SDL_WaitCondition

  </details>

  **Реализация C:** [SDL_thread.c:544](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2FSDL_thread.c&lang=ru#line-544)

  Источник: [SDL_mutex.h:932](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_mutex.h&lang=ru#line-932) · [LMX adapter: os.lm2:12226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12226) · [SDL_mutex.h:960](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_mutex.h&lang=ru#line-960) · [LMX adapter: os.lm2:12226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12226)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6f804628e2256a20).

  <a id="reading-method-capi_6f804628e2256a20"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\cute_cv_wait`](../../docs/core_catalog/bindings/os.lm2#L10651)

  Размещает thread для ожидания условной переменной. Возвращает 1 в случае успеха, в противном случае — ноль.

  **Форма вызова [`cute_cv_wait`](../../docs/core_catalog/bindings/os.lm2#L10651):**

  ```lm2
  os.thread\cute_sync\cute_cv_wait(input_cv input_mutex)
  ```

  **Реализация в заголовке — варианты исходников:** [cute_sync.h:588](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-588) · [LMX adapter: os.lm2:10643](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10643) · [cute_sync.h:733](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-733) · [LMX adapter: os.lm2:10643](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10643) · [cute_sync.h:916](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-916) · [LMX adapter: os.lm2:10643](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10643)

  Источник: [cute_sync.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-116) · [LMX adapter: os.lm2:10643](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10643) · [cute_sync.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-120) · [LMX adapter: os.lm2:10643](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10643)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_sync.ru.md#method-capi_56735de19e06366b).

  <a id="reading-method-capi_56735de19e06366b"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\cute_cv_create`](../../docs/core_catalog/bindings/help/bundles_extra_cute_sync.md#method-capi_4db5a852c15c5a59)

  Создает условную переменную, используемую для перевода thread в режим сна или пробуждения.

  **Форма вызова `cute_cv_create`:** Объявление f() в C99 не задаёт требования к argument

  **Реализация в заголовке — варианты исходников:** [cute_sync.h:567](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-567) · [Описание LMX: bundles_extra_cute_sync.lmx:60](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_cute_sync.lmx&lang=ru#line-60) · [cute_sync.h:713](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-713) · [Описание LMX: bundles_extra_cute_sync.lmx:60](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_cute_sync.lmx&lang=ru#line-60) · [cute_sync.h:896](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-896) · [Описание LMX: bundles_extra_cute_sync.lmx:60](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_cute_sync.lmx&lang=ru#line-60)

  Источник: [cute_sync.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-99) · [Описание LMX: bundles_extra_cute_sync.lmx:60](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_cute_sync.lmx&lang=ru#line-60) · [cute_sync.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-102) · [Описание LMX: bundles_extra_cute_sync.lmx:60](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_cute_sync.lmx&lang=ru#line-60)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_sync.ru.md#method-capi_4db5a852c15c5a59).

  <a id="reading-method-capi_4db5a852c15c5a59"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\cute_cv_destroy`](../../docs/core_catalog/bindings/os.lm2#L10731)

  **Форма вызова [`cute_cv_destroy`](../../docs/core_catalog/bindings/os.lm2#L10731):**

  ```lm2
  os.thread\cute_sync\cute_cv_destroy(input_cv)
  ```

  **Реализация в заголовке — варианты исходников:** [cute_sync.h:595](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-595) · [LMX adapter: os.lm2:10727](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10727) · [cute_sync.h:738](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-738) · [LMX adapter: os.lm2:10727](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10727) · [cute_sync.h:921](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-921) · [LMX adapter: os.lm2:10727](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10727)

  Источник: [cute_sync.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-121) · [LMX adapter: os.lm2:10727](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10727)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_sync.ru.md#method-capi_463fce82a5ff5123).

  <a id="reading-method-capi_463fce82a5ff5123"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\cute_cv_wake_all`](../../docs/core_catalog/bindings/os.lm2#L10716)

  Сигнализирует о пробуждении всем спящим thread, ожидающим условной переменной. Возвращает 1 в случае успеха, в противном случае — ноль.

  **Форма вызова [`cute_cv_wake_all`](../../docs/core_catalog/bindings/os.lm2#L10716):**

  ```lm2
  os.thread\cute_sync\cute_cv_wake_all(input_cv)
  ```

  **Реализация в заголовке — варианты исходников:** [cute_sync.h:574](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-574) · [LMX adapter: os.lm2:10709](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10709) · [cute_sync.h:721](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-721) · [LMX adapter: os.lm2:10709](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10709) · [cute_sync.h:904](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-904) · [LMX adapter: os.lm2:10709](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10709)

  Источник: [cute_sync.h:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-104) · [LMX adapter: os.lm2:10709](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10709) · [cute_sync.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-108) · [LMX adapter: os.lm2:10709](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10709)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_sync.ru.md#method-capi_bb4c907529177bf3).

  <a id="reading-method-capi_bb4c907529177bf3"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\cute_cv_wake_one`](../../docs/core_catalog/bindings/os.lm2#L10723)

  Сигнализирует о пробуждении одному thread, ожидающему условной переменной. Возвращает 1 в случае успеха, в противном случае — ноль.

  **Форма вызова [`cute_cv_wake_one`](../../docs/core_catalog/bindings/os.lm2#L10723):**

  ```lm2
  os.thread\cute_sync\cute_cv_wake_one(input_cv)
  ```

  **Реализация в заголовке — варианты исходников:** [cute_sync.h:581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-581) · [LMX adapter: os.lm2:10709](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10709) · [cute_sync.h:727](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-727) · [LMX adapter: os.lm2:10709](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10709) · [cute_sync.h:910](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-910) · [LMX adapter: os.lm2:10709](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10709)

  Источник: [cute_sync.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-110) · [LMX adapter: os.lm2:10709](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10709) · [cute_sync.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-114) · [LMX adapter: os.lm2:10709](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10709)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_sync.ru.md#method-capi_8e73aebd5dcff0d1).

  <a id="reading-method-capi_8e73aebd5dcff0d1"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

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

- [`os.thread\AddAtomicInt`](../../docs/core_catalog/bindings/os.lm2#L12143)

  Добавьте к atomic переменной.

  **Результат:** предыдущее значение atomic переменной.

  **Форма вызова [`SDL_AddAtomicInt`](../../docs/core_catalog/bindings/os.lm2#L12143):**

  ```lm2
  os.thread\sdl\AddAtomicInt(input_a input_v)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function также действует как полный барьер memory.

  ***Примечание: если вы не знаете, для чего нужна эта function, не используйте ее!***

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_AtomicDecRef
  са: SDL_AtomicIncRef

  </details>

  **Реализация C:** [SDL_atomic.c:254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fatomic%2FSDL_atomic.c&lang=ru#line-254)

  Источник: [SDL_atomic.h:464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_atomic.h&lang=ru#line-464) · [LMX adapter: os.lm2:12134](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12134) · [SDL_atomic.h:483](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_atomic.h&lang=ru#line-483) · [LMX adapter: os.lm2:12134](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12134)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_cb97dedcb980c32f).

  <a id="reading-method-capi_cb97dedcb980c32f"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\AddAtomicU32`](../../docs/core_catalog/bindings/os.lm2#L12209)

  Добавьте к atomic переменной.

  **Результат:** предыдущее значение atomic переменной.

  **Форма вызова [`SDL_AddAtomicU32`](../../docs/core_catalog/bindings/os.lm2#L12209):**

  ```lm2
  os.thread\sdl\AddAtomicU32(input_a input_v)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function также действует как полный барьер memory.

  ***Примечание: если вы не знаете, для чего нужна эта function, не используйте ее!***

  Функцию можно вызывать из любого потока.

  с: Эта function доступна с SDL 3.4.0..

  </details>

  **Реализация C:** [SDL_atomic.c:275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fatomic%2FSDL_atomic.c&lang=ru#line-275)

  Источник: [SDL_atomic.h:609](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_atomic.h&lang=ru#line-609) · [LMX adapter: os.lm2:12200](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12200) · [SDL_atomic.h:625](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_atomic.h&lang=ru#line-625) · [LMX adapter: os.lm2:12200](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12200)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_56490eb1c5919abd).

  <a id="reading-method-capi_56490eb1c5919abd"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\CompareAndSwapAtomicInt`](../../docs/core_catalog/bindings/os.lm2#L12166)

  Установите для atomic переменной новое значение, если в данный момент это старое значение.

  **Результат:** true, если была установлена atomic переменная, в противном случае — false.

  **Форма вызова [`SDL_CompareAndSwapAtomicInt`](../../docs/core_catalog/bindings/os.lm2#L12166):**

  ```lm2
  os.thread\sdl\CompareAndSwapAtomicInt(input_a input_oldval input_newval)
  ```

  <a id="worked-capi_38e33d8ac808dfd2"></a>
  **Пример на LMX · `SDL_CompareAndSwapAtomicInt`**

  Сохраним ответ `CompareAndSwapAtomicInt` и отметим его в счётчике истинных ответов.

  ```lm2
  matches :int 0
  flag :native_bool os.thread\sdl\CompareAndSwapAtomicInt(a oldval newval)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ***Примечание: если вы не знаете, для чего нужна эта function, не используйте ее!***

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetAtomicInt
  са: SDL_SetAtomicInt

  </details>

  **Реализация C:** [SDL_atomic.c:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fatomic%2FSDL_atomic.c&lang=ru#line-94)

  Источник: [SDL_atomic.h:407](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_atomic.h&lang=ru#line-407) · [LMX adapter: os.lm2:12156](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12156) · [SDL_atomic.h:425](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_atomic.h&lang=ru#line-425) · [LMX adapter: os.lm2:12156](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12156)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_38e33d8ac808dfd2).

  <a id="reading-method-capi_38e33d8ac808dfd2"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\CompareAndSwapAtomicPointer`](../../docs/core_catalog/bindings/os.lm2#L12371)

  Установите pointer на новое значение, если в данный момент это старое значение.

  **Результат:** true, если pointer был установлен, в противном случае — false.

  **Форма вызова [`SDL_CompareAndSwapAtomicPointer`](../../docs/core_catalog/bindings/os.lm2#L12371):**

  ```lm2
  os.thread\sdl\CompareAndSwapAtomicPointer(input_a input_oldval input_newval)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ***Примечание: если вы не знаете, для чего нужна эта function, не используйте ее!***

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_CompareAndSwapAtomicInt
  са: SDL_GetAtomicPointer
  са: SDL_SetAtomicPointer

  </details>

  **Реализация C:** [SDL_atomic.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fatomic%2FSDL_atomic.c&lang=ru#line-150)

  Источник: [SDL_atomic.h:627](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_atomic.h&lang=ru#line-627) · [LMX adapter: os.lm2:12361](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12361) · [SDL_atomic.h:646](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_atomic.h&lang=ru#line-646) · [LMX adapter: os.lm2:12361](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12361)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_92aa93bb85b8e233).

  <a id="reading-method-capi_92aa93bb85b8e233"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\CompareAndSwapAtomicU32`](../../docs/core_catalog/bindings/os.lm2#L12195)

  Установите для atomic переменной новое значение, если в данный момент это старое значение.

  **Результат:** true, если была установлена atomic переменная, в противном случае — false.

  **Форма вызова [`SDL_CompareAndSwapAtomicU32`](../../docs/core_catalog/bindings/os.lm2#L12195):**

  ```lm2
  os.thread\sdl\CompareAndSwapAtomicU32(input_a input_oldval input_newval)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ***Примечание: если вы не знаете, для чего нужна эта function, не используйте ее!***

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetAtomicU32
  са: SDL_SetAtomicU32

  </details>

  **Реализация C:** [SDL_atomic.c:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fatomic%2FSDL_atomic.c&lang=ru#line-122)

  Источник: [SDL_atomic.h:552](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_atomic.h&lang=ru#line-552) · [LMX adapter: os.lm2:12185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12185) · [SDL_atomic.h:570](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_atomic.h&lang=ru#line-570) · [LMX adapter: os.lm2:12185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12185)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_42542b04429833fc).

  <a id="reading-method-capi_42542b04429833fc"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\GetAtomicInt`](../../docs/core_catalog/bindings/os.lm2#L12456)

  Получить значение atomic переменной.

  **Результат:** текущее значение atomic переменной.

  **Форма вызова [`SDL_GetAtomicInt`](../../docs/core_catalog/bindings/os.lm2#L12456):**

  ```lm2
  os.thread\sdl\GetAtomicInt(input_a)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ***Примечание: если вы не знаете, для чего нужна эта function, не используйте ее!***

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_SetAtomicInt

  </details>

  **Реализация C:** [SDL_atomic.c:296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fatomic%2FSDL_atomic.c&lang=ru#line-296)

  Источник: [SDL_atomic.h:447](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_atomic.h&lang=ru#line-447) · [LMX adapter: os.lm2:12449](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12449) · [SDL_atomic.h:462](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_atomic.h&lang=ru#line-462) · [LMX adapter: os.lm2:12449](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12449)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b5ec763bd89dae5b).

  <a id="reading-method-capi_b5ec763bd89dae5b"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\GetAtomicPointer`](../../docs/core_catalog/bindings/os.lm2#L12767)

  Получите значение pointer атомарно.

  **Результат:** текущее значение pointer.

  **Форма вызова [`SDL_GetAtomicPointer`](../../docs/core_catalog/bindings/os.lm2#L12767):**

  ```lm2
  os.thread\sdl\GetAtomicPointer(input_a)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ***Примечание: если вы не знаете, для чего нужна эта function, не используйте ее!***

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_CompareAndSwapAtomicPointer
  са: SDL_SetAtomicPointer

  </details>

  **Реализация C:** [SDL_atomic.c:353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fatomic%2FSDL_atomic.c&lang=ru#line-353)

  Источник: [SDL_atomic.h:667](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_atomic.h&lang=ru#line-667) · [LMX adapter: os.lm2:12760](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12760) · [SDL_atomic.h:683](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_atomic.h&lang=ru#line-683) · [LMX adapter: os.lm2:12760](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12760)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_bdff7beb77e687bf).

  <a id="reading-method-capi_bdff7beb77e687bf"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\GetAtomicU32`](../../docs/core_catalog/bindings/os.lm2#L12468)

  Получить значение atomic переменной.

  **Результат:** текущее значение atomic переменной.

  **Форма вызова [`SDL_GetAtomicU32`](../../docs/core_catalog/bindings/os.lm2#L12468):**

  ```lm2
  os.thread\sdl\GetAtomicU32(input_a)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ***Примечание: если вы не знаете, для чего нужна эта function, не используйте ее!***

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_SetAtomicU32

  </details>

  **Реализация C:** [SDL_atomic.c:324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fatomic%2FSDL_atomic.c&lang=ru#line-324)

  Источник: [SDL_atomic.h:592](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_atomic.h&lang=ru#line-592) · [LMX adapter: os.lm2:12461](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12461) · [SDL_atomic.h:607](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_atomic.h&lang=ru#line-607) · [LMX adapter: os.lm2:12461](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12461)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c33266f88aa19205).

  <a id="reading-method-capi_c33266f88aa19205"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\SetAtomicInt`](../../docs/core_catalog/bindings/os.lm2#L12151)

  Присвойте atomic переменной значение.

  **Результат:** предыдущее значение atomic переменной.

  **Форма вызова [`SDL_SetAtomicInt`](../../docs/core_catalog/bindings/os.lm2#L12151):**

  ```lm2
  os.thread\sdl\SetAtomicInt(input_a input_v)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function также действует как полный барьер memory.

  ***Примечание: если вы не знаете, для чего нужна эта function, не используйте ее!***

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetAtomicInt

  </details>

  **Реализация C:** [SDL_atomic.c:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fatomic%2FSDL_atomic.c&lang=ru#line-178)

  Источник: [SDL_atomic.h:427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_atomic.h&lang=ru#line-427) · [LMX adapter: os.lm2:12134](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12134) · [SDL_atomic.h:445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_atomic.h&lang=ru#line-445) · [LMX adapter: os.lm2:12134](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12134)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_561dae3913b891a4).

  <a id="reading-method-capi_561dae3913b891a4"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\SetAtomicPointer`](../../docs/core_catalog/bindings/os.lm2#L12356)

  Установите pointer на значение атомарно.

  **Результат:** предыдущее значение pointer.

  **Форма вызова [`SDL_SetAtomicPointer`](../../docs/core_catalog/bindings/os.lm2#L12356):**

  ```lm2
  os.thread\sdl\SetAtomicPointer(input_a input_v)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ***Примечание: если вы не знаете, для чего нужна эта function, не используйте ее!***

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_CompareAndSwapAtomicPointer
  са: SDL_GetAtomicPointer

  </details>

  **Реализация C:** [SDL_atomic.c:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fatomic%2FSDL_atomic.c&lang=ru#line-230)

  Источник: [SDL_atomic.h:648](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_atomic.h&lang=ru#line-648) · [LMX adapter: os.lm2:12347](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12347) · [SDL_atomic.h:665](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_atomic.h&lang=ru#line-665) · [LMX adapter: os.lm2:12347](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12347)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8a28119b5d0cc3af).

  <a id="reading-method-capi_8a28119b5d0cc3af"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\SetAtomicU32`](../../docs/core_catalog/bindings/os.lm2#L12180)

  Присвойте atomic переменной значение.

  **Результат:** предыдущее значение atomic переменной.

  **Форма вызова [`SDL_SetAtomicU32`](../../docs/core_catalog/bindings/os.lm2#L12180):**

  ```lm2
  os.thread\sdl\SetAtomicU32(input_a input_v)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function также действует как полный барьер memory.

  ***Примечание: если вы не знаете, для чего нужна эта function, не используйте ее!***

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetAtomicU32

  </details>

  **Реализация C:** [SDL_atomic.c:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fatomic%2FSDL_atomic.c&lang=ru#line-204)

  Источник: [SDL_atomic.h:572](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_atomic.h&lang=ru#line-572) · [LMX adapter: os.lm2:12171](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12171) · [SDL_atomic.h:590](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_atomic.h&lang=ru#line-590) · [LMX adapter: os.lm2:12171](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12171)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e5a52a5bf9d4c404).

  <a id="reading-method-capi_e5a52a5bf9d4c404"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\atomic_add32`](../../docs/core_catalog/bindings/os.lm2#L9431)

  атомарно добавить 'val' к apr_uint32_t

  **Результат:** старое значение, указанное в памяти

  **Форма вызова [`apr_atomic_add32`](../../docs/core_catalog/bindings/os.lm2#L9431):**

  ```lm2
  os.thread\apr\atomic_add32(input_mem input_val)
  ```

  <details>
  <summary>Реализация C — варианты исходников (9)</summary>

  - [netware/apr_atomic.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Fnetware%2Fapr_atomic.c&lang=ru#line-30)
  - [atomic.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Fos390%2Fatomic.c&lang=ru#line-30)
  - [builtins.c:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fbuiltins.c&lang=ru#line-62)
  - [ia32.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fia32.c&lang=ru#line-40)
  - [mutex.c:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fmutex.c&lang=ru#line-111)
  - [ppc.c:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fppc.c&lang=ru#line-59)
  - [s390.c:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fs390.c&lang=ru#line-56)
  - [solaris.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fsolaris.c&lang=ru#line-42)
  - [win32/apr_atomic.c:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Fwin32%2Fapr_atomic.c&lang=ru#line-24)

  </details>

  Источник: [apr_atomic.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_atomic.h&lang=ru#line-68) · [LMX adapter: os.lm2:9422](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-9422) · [apr_atomic.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_atomic.h&lang=ru#line-74) · [LMX adapter: os.lm2:9422](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-9422)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_77f1eca4c5ef643e).

  <a id="reading-method-capi_77f1eca4c5ef643e"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\atomic_add64`](../../docs/core_catalog/bindings/os.lm2#L9486)

  атомарно добавить 'val' к apr_uint64_t

  **Результат:** старое значение, указанное в памяти

  **Форма вызова [`apr_atomic_add64`](../../docs/core_catalog/bindings/os.lm2#L9486):**

  ```lm2
  os.thread\apr\atomic_add64(input_mem input_val)
  ```

  **Реализация C — варианты исходников:** [builtins64.c:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fbuiltins64.c&lang=ru#line-53) · [mutex64.c:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fmutex64.c&lang=ru#line-118) · [apr_atomic64.c:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Fwin32%2Fapr_atomic64.c&lang=ru#line-26)

  Источник: [apr_atomic.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_atomic.h&lang=ru#line-135) · [LMX adapter: os.lm2:9477](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-9477) · [apr_atomic.h:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_atomic.h&lang=ru#line-141) · [LMX adapter: os.lm2:9477](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-9477)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_3b69c55fe7ebdd1a).

  <a id="reading-method-capi_3b69c55fe7ebdd1a"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\atomic_cas32`](../../docs/core_catalog/bindings/os.lm2#L9472)

  сравните значение apr_uint32_t со значением 'cmp'. Если они одинаковые, замените значение на 'with'.

  **Результат:** старое значение *mem

  **Форма вызова [`apr_atomic_cas32`](../../docs/core_catalog/bindings/os.lm2#L9472):**

  ```lm2
  os.thread\apr\atomic_cas32(input_mem input_with input_cmp)
  ```

  <details>
  <summary>Реализация C — варианты исходников (9)</summary>

  - [netware/apr_atomic.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Fnetware%2Fapr_atomic.c&lang=ru#line-55)
  - [atomic.c:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Fos390%2Fatomic.c&lang=ru#line-78)
  - [builtins.c:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fbuiltins.c&lang=ru#line-98)
  - [ia32.c:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fia32.c&lang=ru#line-74)
  - [mutex.c:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fmutex.c&lang=ru#line-149)
  - [ppc.c:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fppc.c&lang=ru#line-134)
  - [s390.c:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fs390.c&lang=ru#line-92)
  - [solaris.c:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fsolaris.c&lang=ru#line-62)
  - [win32/apr_atomic.c:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Fwin32%2Fapr_atomic.c&lang=ru#line-80)

  </details>

  Источник: [apr_atomic.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_atomic.h&lang=ru#line-97) · [LMX adapter: os.lm2:9462](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-9462) · [apr_atomic.h:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_atomic.h&lang=ru#line-105) · [LMX adapter: os.lm2:9462](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-9462)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_12665e4fc12cd068).

  <a id="reading-method-capi_12665e4fc12cd068"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\atomic_cas64`](../../docs/core_catalog/bindings/os.lm2#L9527)

  сравните значение apr_uint64_t со значением 'cmp'. Если они одинаковые, замените значение на 'with'.

  **Результат:** старое значение *mem

  **Форма вызова [`apr_atomic_cas64`](../../docs/core_catalog/bindings/os.lm2#L9527):**

  ```lm2
  os.thread\apr\atomic_cas64(input_mem input_with input_cmp)
  ```

  **Реализация C — варианты исходников:** [builtins64.c:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fbuiltins64.c&lang=ru#line-89) · [mutex64.c:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fmutex64.c&lang=ru#line-156) · [apr_atomic64.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Fwin32%2Fapr_atomic64.c&lang=ru#line-73)

  Источник: [apr_atomic.h:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_atomic.h&lang=ru#line-164) · [LMX adapter: os.lm2:9517](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-9517) · [apr_atomic.h:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_atomic.h&lang=ru#line-172) · [LMX adapter: os.lm2:9517](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-9517)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_c1c7ee2bd6f657a8).

  <a id="reading-method-capi_c1c7ee2bd6f657a8"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\atomic_casptr`](../../docs/core_catalog/bindings/os.lm2#L9557)

  сравните значение pointer с cmp. Если они одинаковые, замените значение на 'with'.

  **Результат:** старое значение pointer

  **Форма вызова [`apr_atomic_casptr`](../../docs/core_catalog/bindings/os.lm2#L9557):**

  ```lm2
  os.thread\apr\atomic_casptr(input_mem input_with input_cmp)
  ```

  <details>
  <summary>Реализация C — варианты исходников (10)</summary>

  - [netware/apr_atomic.c:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Fnetware%2Fapr_atomic.c&lang=ru#line-70)
  - [atomic.c:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Fos390%2Fatomic.c&lang=ru#line-88)
  - [atomic.c:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Fos390%2Fatomic.c&lang=ru#line-98)
  - [builtins.c:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fbuiltins.c&lang=ru#line-119)
  - [ia32.c:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fia32.c&lang=ru#line-96)
  - [mutex.c:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fmutex.c&lang=ru#line-178)
  - [ppc.c:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fppc.c&lang=ru#line-174)
  - [s390.c:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fs390.c&lang=ru#line-117)
  - [solaris.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fsolaris.c&lang=ru#line-73)
  - [win32/apr_atomic.c:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Fwin32%2Fapr_atomic.c&lang=ru#line-90)

  </details>

  Источник: [apr_atomic.h:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_atomic.h&lang=ru#line-183) · [LMX adapter: os.lm2:9546](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-9546) · [apr_atomic.h:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_atomic.h&lang=ru#line-191) · [LMX adapter: os.lm2:9546](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-9546)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_87f87f4135af563a).

  <a id="reading-method-capi_87f87f4135af563a"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\atomic_dec32`](../../docs/core_catalog/bindings/os.lm2#L9919)

  атомарно уменьшить apr_uint32_t на 1

  **Результат:** ноль, если значение становится нулевым при уменьшении, в противном случае ненулевое значение

  **Форма вызова [`apr_atomic_dec32`](../../docs/core_catalog/bindings/os.lm2#L9919):**

  ```lm2
  os.thread\apr\atomic_dec32(input_mem)
  ```

  <details>
  <summary>Реализация C — варианты исходников (9)</summary>

  - [netware/apr_atomic.c:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Fnetware%2Fapr_atomic.c&lang=ru#line-65)
  - [atomic.c:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Fos390%2Fatomic.c&lang=ru#line-56)
  - [builtins.c:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fbuiltins.c&lang=ru#line-89)
  - [ia32.c:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fia32.c&lang=ru#line-62)
  - [mutex.c:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fmutex.c&lang=ru#line-136)
  - [ppc.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fppc.c&lang=ru#line-115)
  - [s390.c:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fs390.c&lang=ru#line-87)
  - [solaris.c:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fsolaris.c&lang=ru#line-57)
  - [win32/apr_atomic.c:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Fwin32%2Fapr_atomic.c&lang=ru#line-57)

  </details>

  Источник: [apr_atomic.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_atomic.h&lang=ru#line-90) · [LMX adapter: os.lm2:9912](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-9912) · [apr_atomic.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_atomic.h&lang=ru#line-95) · [LMX adapter: os.lm2:9912](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-9912)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_20ae26dad1f950e0).

  <a id="reading-method-capi_20ae26dad1f950e0"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\atomic_dec64`](../../docs/core_catalog/bindings/os.lm2#L9948)

  атомарно уменьшить apr_uint64_t на 1

  **Результат:** ноль, если значение становится нулевым при уменьшении, в противном случае ненулевое значение

  **Форма вызова [`apr_atomic_dec64`](../../docs/core_catalog/bindings/os.lm2#L9948):**

  ```lm2
  os.thread\apr\atomic_dec64(input_mem)
  ```

  **Реализация C — варианты исходников:** [builtins64.c:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fbuiltins64.c&lang=ru#line-80) · [mutex64.c:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fmutex64.c&lang=ru#line-143) · [apr_atomic64.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Fwin32%2Fapr_atomic64.c&lang=ru#line-42)

  Источник: [apr_atomic.h:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_atomic.h&lang=ru#line-157) · [LMX adapter: os.lm2:9941](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-9941) · [apr_atomic.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_atomic.h&lang=ru#line-162) · [LMX adapter: os.lm2:9941](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-9941)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_cb0cbd1745c47af9).

  <a id="reading-method-capi_cb0cbd1745c47af9"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\atomic_inc32`](../../docs/core_catalog/bindings/os.lm2#L9902)

  атомарно увеличить apr_uint32_t на 1

  **Результат:** старое значение, указанное в памяти

  **Форма вызова [`apr_atomic_inc32`](../../docs/core_catalog/bindings/os.lm2#L9902):**

  ```lm2
  os.thread\apr\atomic_inc32(input_mem)
  ```

  <details>
  <summary>Реализация C — варианты исходников (9)</summary>

  - [netware/apr_atomic.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Fnetware%2Fapr_atomic.c&lang=ru#line-40)
  - [atomic.c:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Fos390%2Fatomic.c&lang=ru#line-51)
  - [builtins.c:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fbuiltins.c&lang=ru#line-80)
  - [ia32.c:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fia32.c&lang=ru#line-57)
  - [mutex.c:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fmutex.c&lang=ru#line-131)
  - [ppc.c:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fppc.c&lang=ru#line-95)
  - [s390.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fs390.c&lang=ru#line-61)
  - [solaris.c:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fsolaris.c&lang=ru#line-52)
  - [win32/apr_atomic.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Fwin32%2Fapr_atomic.c&lang=ru#line-47)

  </details>

  Источник: [apr_atomic.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_atomic.h&lang=ru#line-83) · [LMX adapter: os.lm2:9895](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-9895) · [apr_atomic.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_atomic.h&lang=ru#line-88) · [LMX adapter: os.lm2:9895](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-9895)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_87c940f161b9501b).

  <a id="reading-method-capi_87c940f161b9501b"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\atomic_inc64`](../../docs/core_catalog/bindings/os.lm2#L9931)

  атомарно увеличить apr_uint64_t на 1

  **Результат:** старое значение, указанное в памяти

  **Форма вызова [`apr_atomic_inc64`](../../docs/core_catalog/bindings/os.lm2#L9931):**

  ```lm2
  os.thread\apr\atomic_inc64(input_mem)
  ```

  **Реализация C — варианты исходников:** [builtins64.c:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fbuiltins64.c&lang=ru#line-71) · [mutex64.c:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fmutex64.c&lang=ru#line-138) · [apr_atomic64.c:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Fwin32%2Fapr_atomic64.c&lang=ru#line-36)

  Источник: [apr_atomic.h:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_atomic.h&lang=ru#line-150) · [LMX adapter: os.lm2:9924](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-9924) · [apr_atomic.h:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_atomic.h&lang=ru#line-155) · [LMX adapter: os.lm2:9924](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-9924)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_62b5b2b442cea557).

  <a id="reading-method-capi_62b5b2b442cea557"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\atomic_init`](../../docs/core_catalog/bindings/os.lm2#L9677)

  эта function требуется на некоторых платформах для инициализации внутренних structure atomic операции. Программам не нужно вызывать ее напрямую. APR автоматически вызовет это из apr_initialize().

  **Результат:** APR_SUCCESS при успешном завершении

  **Форма вызова [`apr_atomic_init`](../../docs/core_catalog/bindings/os.lm2#L9677):**

  ```lm2
  os.thread\apr\atomic_init(input_p)
  ```

  <details>
  <summary>Реализация C — варианты исходников (10)</summary>

  - [netware/apr_atomic.c:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Fnetware%2Fapr_atomic.c&lang=ru#line-21)
  - [atomic.c:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Fos390%2Fatomic.c&lang=ru#line-21)
  - [builtins.c:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fbuiltins.c&lang=ru#line-28)
  - [ia32.c:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fia32.c&lang=ru#line-21)
  - [mutex.c:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fmutex.c&lang=ru#line-54)
  - [mutex.c:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fmutex.c&lang=ru#line-90)
  - [ppc.c:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fppc.c&lang=ru#line-27)
  - [s390.c:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fs390.c&lang=ru#line-21)
  - [solaris.c:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fsolaris.c&lang=ru#line-23)
  - [win32/apr_atomic.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Fwin32%2Fapr_atomic.c&lang=ru#line-19)

  </details>

  Источник: [apr_atomic.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_atomic.h&lang=ru#line-38) · [LMX adapter: os.lm2:9669](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-9669) · [apr_atomic.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_atomic.h&lang=ru#line-47) · [LMX adapter: os.lm2:9669](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-9669)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_2404a740fc7b054d).

  <a id="reading-method-capi_2404a740fc7b054d"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\atomic_read32`](../../docs/core_catalog/bindings/os.lm2#L9908)

  атомарно прочитать apr_uint32_t из memory

  **Форма вызова [`apr_atomic_read32`](../../docs/core_catalog/bindings/os.lm2#L9908):**

  ```lm2
  os.thread\apr\atomic_read32(input_mem)
  ```

  <details>
  <summary>Реализация C — варианты исходников (9)</summary>

  - [netware/apr_atomic.c:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Fnetware%2Fapr_atomic.c&lang=ru#line-50)
  - [atomic.c:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Fos390%2Fatomic.c&lang=ru#line-68)
  - [builtins.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fbuiltins.c&lang=ru#line-37)
  - [ia32.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fia32.c&lang=ru#line-30)
  - [mutex.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fmutex.c&lang=ru#line-97)
  - [ppc.c:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fppc.c&lang=ru#line-36)
  - [s390.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fs390.c&lang=ru#line-30)
  - [solaris.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fsolaris.c&lang=ru#line-32)
  - [win32/apr_atomic.c:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Fwin32%2Fapr_atomic.c&lang=ru#line-75)

  </details>

  Источник: [apr_atomic.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_atomic.h&lang=ru#line-55) · [LMX adapter: os.lm2:9895](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-9895) · [apr_atomic.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_atomic.h&lang=ru#line-59) · [LMX adapter: os.lm2:9895](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-9895)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_373b08403921b3b5).

  <a id="reading-method-capi_373b08403921b3b5"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\atomic_read64`](../../docs/core_catalog/bindings/os.lm2#L9937)

  атомарно прочитать apr_uint64_t из memory

  **Форма вызова [`apr_atomic_read64`](../../docs/core_catalog/bindings/os.lm2#L9937):**

  ```lm2
  os.thread\apr\atomic_read64(input_mem)
  ```

  **Реализация C — варианты исходников:** [builtins64.c:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fbuiltins64.c&lang=ru#line-28) · [mutex64.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fmutex64.c&lang=ru#line-97) · [apr_atomic64.c:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Fwin32%2Fapr_atomic64.c&lang=ru#line-59)

  Источник: [apr_atomic.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_atomic.h&lang=ru#line-122) · [LMX adapter: os.lm2:9924](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-9924) · [apr_atomic.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_atomic.h&lang=ru#line-126) · [LMX adapter: os.lm2:9924](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-9924)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_862ad80b30756355).

  <a id="reading-method-capi_862ad80b30756355"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\atomic_set32`](../../docs/core_catalog/bindings/os.lm2#L9450)

  атомарно установить apr_uint32_t в memory

  **Форма вызова [`apr_atomic_set32`](../../docs/core_catalog/bindings/os.lm2#L9450):**

  ```lm2
  os.thread\apr\atomic_set32(input_mem input_val)
  ```

  <details>
  <summary>Реализация C — варианты исходников (9)</summary>

  - [netware/apr_atomic.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Fnetware%2Fapr_atomic.c&lang=ru#line-45)
  - [atomic.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Fos390%2Fatomic.c&lang=ru#line-73)
  - [builtins.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fbuiltins.c&lang=ru#line-49)
  - [ia32.c:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fia32.c&lang=ru#line-35)
  - [mutex.c:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fmutex.c&lang=ru#line-102)
  - [ppc.c:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fppc.c&lang=ru#line-50)
  - [s390.c:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fs390.c&lang=ru#line-35)
  - [solaris.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fsolaris.c&lang=ru#line-37)
  - [win32/apr_atomic.c:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Fwin32%2Fapr_atomic.c&lang=ru#line-66)

  </details>

  Источник: [apr_atomic.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_atomic.h&lang=ru#line-61) · [LMX adapter: os.lm2:9443](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-9443) · [apr_atomic.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_atomic.h&lang=ru#line-66) · [LMX adapter: os.lm2:9443](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-9443)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_39316844b3acdee7).

  <a id="reading-method-capi_39316844b3acdee7"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\atomic_set64`](../../docs/core_catalog/bindings/os.lm2#L9505)

  атомарно установить apr_uint64_t в memory

  **Форма вызова [`apr_atomic_set64`](../../docs/core_catalog/bindings/os.lm2#L9505):**

  ```lm2
  os.thread\apr\atomic_set64(input_mem input_val)
  ```

  **Реализация C — варианты исходников:** [builtins64.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fbuiltins64.c&lang=ru#line-40) · [mutex64.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fmutex64.c&lang=ru#line-109) · [apr_atomic64.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Fwin32%2Fapr_atomic64.c&lang=ru#line-47)

  Источник: [apr_atomic.h:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_atomic.h&lang=ru#line-128) · [LMX adapter: os.lm2:9498](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-9498) · [apr_atomic.h:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_atomic.h&lang=ru#line-133) · [LMX adapter: os.lm2:9498](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-9498)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_0d093b8e71723400).

  <a id="reading-method-capi_0d093b8e71723400"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\atomic_sub32`](../../docs/core_catalog/bindings/os.lm2#L9457)

  атомарно вычесть 'val' из apr_uint32_t

  **Форма вызова [`apr_atomic_sub32`](../../docs/core_catalog/bindings/os.lm2#L9457):**

  ```lm2
  os.thread\apr\atomic_sub32(input_mem input_val)
  ```

  <details>
  <summary>Реализация C — варианты исходников (9)</summary>

  - [netware/apr_atomic.c:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Fnetware%2Fapr_atomic.c&lang=ru#line-35)
  - [atomic.c:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Fos390%2Fatomic.c&lang=ru#line-41)
  - [builtins.c:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fbuiltins.c&lang=ru#line-71)
  - [ia32.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fia32.c&lang=ru#line-49)
  - [mutex.c:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fmutex.c&lang=ru#line-124)
  - [ppc.c:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fppc.c&lang=ru#line-78)
  - [s390.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fs390.c&lang=ru#line-82)
  - [solaris.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fsolaris.c&lang=ru#line-47)
  - [win32/apr_atomic.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Fwin32%2Fapr_atomic.c&lang=ru#line-38)

  </details>

  Источник: [apr_atomic.h:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_atomic.h&lang=ru#line-76) · [LMX adapter: os.lm2:9443](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-9443) · [apr_atomic.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_atomic.h&lang=ru#line-81) · [LMX adapter: os.lm2:9443](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-9443)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_00b136861fbc657a).

  <a id="reading-method-capi_00b136861fbc657a"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\atomic_sub64`](../../docs/core_catalog/bindings/os.lm2#L9512)

  атомарно вычесть 'val' из apr_uint64_t

  **Форма вызова [`apr_atomic_sub64`](../../docs/core_catalog/bindings/os.lm2#L9512):**

  ```lm2
  os.thread\apr\atomic_sub64(input_mem input_val)
  ```

  **Реализация C — варианты исходников:** [builtins64.c:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fbuiltins64.c&lang=ru#line-62) · [mutex64.c:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fmutex64.c&lang=ru#line-131) · [apr_atomic64.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Fwin32%2Fapr_atomic64.c&lang=ru#line-31)

  Источник: [apr_atomic.h:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_atomic.h&lang=ru#line-143) · [LMX adapter: os.lm2:9498](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-9498) · [apr_atomic.h:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_atomic.h&lang=ru#line-148) · [LMX adapter: os.lm2:9498](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-9498)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_953ee642f88ce588).

  <a id="reading-method-capi_953ee642f88ce588"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\atomic_xchg32`](../../docs/core_catalog/bindings/os.lm2#L9439)

  обменять значение apr_uint32_t на 'val'.

  **Результат:** старое значение *mem

  **Форма вызова [`apr_atomic_xchg32`](../../docs/core_catalog/bindings/os.lm2#L9439):**

  ```lm2
  os.thread\apr\atomic_xchg32(input_mem input_val)
  ```

  <details>
  <summary>Реализация C — варианты исходников (9)</summary>

  - [netware/apr_atomic.c:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Fnetware%2Fapr_atomic.c&lang=ru#line-60)
  - [atomic.c:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Fos390%2Fatomic.c&lang=ru#line-111)
  - [builtins.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fbuiltins.c&lang=ru#line-109)
  - [ia32.c:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fia32.c&lang=ru#line-86)
  - [mutex.c:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fmutex.c&lang=ru#line-165)
  - [ppc.c:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fppc.c&lang=ru#line-156)
  - [s390.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fs390.c&lang=ru#line-103)
  - [solaris.c:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fsolaris.c&lang=ru#line-68)
  - [win32/apr_atomic.c:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Fwin32%2Fapr_atomic.c&lang=ru#line-99)

  </details>

  Источник: [apr_atomic.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_atomic.h&lang=ru#line-108) · [LMX adapter: os.lm2:9422](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-9422) · [apr_atomic.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_atomic.h&lang=ru#line-114) · [LMX adapter: os.lm2:9422](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-9422)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_4b2ccf03812ad8db).

  <a id="reading-method-capi_4b2ccf03812ad8db"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\atomic_xchg64`](../../docs/core_catalog/bindings/os.lm2#L9494)

  обменять значение apr_uint64_t на 'val'.

  **Результат:** старое значение *mem

  **Форма вызова [`apr_atomic_xchg64`](../../docs/core_catalog/bindings/os.lm2#L9494):**

  ```lm2
  os.thread\apr\atomic_xchg64(input_mem input_val)
  ```

  **Реализация C — варианты исходников:** [builtins64.c:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fbuiltins64.c&lang=ru#line-100) · [mutex64.c:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fmutex64.c&lang=ru#line-172) · [apr_atomic64.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Fwin32%2Fapr_atomic64.c&lang=ru#line-79)

  Источник: [apr_atomic.h:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_atomic.h&lang=ru#line-175) · [LMX adapter: os.lm2:9477](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-9477) · [apr_atomic.h:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_atomic.h&lang=ru#line-181) · [LMX adapter: os.lm2:9477](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-9477)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_f12c4351973db402).

  <a id="reading-method-capi_f12c4351973db402"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\atomic_xchgptr`](../../docs/core_catalog/bindings/os.lm2#L9541)

  обменяться парой значений pointer

  **Результат:** старое значение pointer

  **Форма вызова [`apr_atomic_xchgptr`](../../docs/core_catalog/bindings/os.lm2#L9541):**

  ```lm2
  os.thread\apr\atomic_xchgptr(input_mem input_with)
  ```

  <details>
  <summary>Реализация C — варианты исходников (9)</summary>

  - [netware/apr_atomic.c:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Fnetware%2Fapr_atomic.c&lang=ru#line-75)
  - [atomic.c:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Fos390%2Fatomic.c&lang=ru#line-123)
  - [builtins.c:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fbuiltins.c&lang=ru#line-129)
  - [ia32.c:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fia32.c&lang=ru#line-114)
  - [mutex.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fmutex.c&lang=ru#line-193)
  - [ppc.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fppc.c&lang=ru#line-211)
  - [s390.c:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fs390.c&lang=ru#line-136)
  - [solaris.c:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fsolaris.c&lang=ru#line-78)
  - [win32/apr_atomic.c:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Fwin32%2Fapr_atomic.c&lang=ru#line-108)

  </details>

  Источник: [apr_atomic.h:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_atomic.h&lang=ru#line-193) · [LMX adapter: os.lm2:9532](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-9532) · [apr_atomic.h:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_atomic.h&lang=ru#line-199) · [LMX adapter: os.lm2:9532](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-9532)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_0cbd9ff42723f5c9).

  <a id="reading-method-capi_0cbd9ff42723f5c9"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\cute_atomic_add`](../../docs/core_catalog/bindings/os.lm2#L10612)

  Реализация атомики. Используйте реализацию SDL3, если она доступна, в противном случае compiler, подобные WIN32 и GCC, поддерживаются «из коробки».

  **Форма вызова [`cute_atomic_add`](../../docs/core_catalog/bindings/os.lm2#L10612):**

  ```lm2
  os.thread\cute_sync\cute_atomic_add(input_atomic input_addend)
  ```

  **Реализация в заголовке — варианты исходников:** [cute_sync.h:399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-399) · [LMX adapter: os.lm2:10603](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10603) · [cute_sync.h:436](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-436) · [LMX adapter: os.lm2:10603](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10603) · [cute_sync.h:482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-482) · [LMX adapter: os.lm2:10603](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10603)

  Источник: [cute_sync.h:395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-395) · [LMX adapter: os.lm2:10603](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10603) · [cute_sync.h:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-190) · [LMX adapter: os.lm2:10603](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10603)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_sync.ru.md#method-capi_3b197b4c8378747a).

  <a id="reading-method-capi_3b197b4c8378747a"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\cute_atomic_cas`](../../docs/core_catalog/bindings/os.lm2#L10638)

  atomic устанавливает `atomic` в `value`, если `expected` равен `atomic`. Возвращает 1 установленного значения, в противном случае — 0.

  **Форма вызова [`cute_atomic_cas`](../../docs/core_catalog/bindings/os.lm2#L10638):**

  ```lm2
  os.thread\cute_sync\cute_atomic_cas(input_atomic input_expected input_value)
  ```

  **Реализация в заголовке — варианты исходников:** [cute_sync.h:414](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-414) · [LMX adapter: os.lm2:10629](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10629) · [cute_sync.h:451](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-451) · [LMX adapter: os.lm2:10629](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10629) · [cute_sync.h:504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-504) · [LMX adapter: os.lm2:10629](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10629)

  Источник: [cute_sync.h:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-202) · [LMX adapter: os.lm2:10629](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10629) · [cute_sync.h:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-206) · [LMX adapter: os.lm2:10629](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10629)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_sync.ru.md#method-capi_9b0f17d04a998de7).

  <a id="reading-method-capi_9b0f17d04a998de7"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\cute_atomic_get`](../../docs/core_catalog/bindings/os.lm2#L10704)

  atomic извлекает значение по адресу `atomic`.

  **Форма вызова [`cute_atomic_get`](../../docs/core_catalog/bindings/os.lm2#L10704):**

  ```lm2
  os.thread\cute_sync\cute_atomic_get(input_atomic)
  ```

  **Реализация в заголовке — варианты исходников:** [cute_sync.h:409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-409) · [LMX adapter: os.lm2:10698](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10698) · [cute_sync.h:446](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-446) · [LMX adapter: os.lm2:10698](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10698) · [cute_sync.h:499](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-499) · [LMX adapter: os.lm2:10698](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10698)

  Источник: [cute_sync.h:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-197) · [LMX adapter: os.lm2:10698](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10698) · [cute_sync.h:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-200) · [LMX adapter: os.lm2:10698](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10698)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_sync.ru.md#method-capi_1485a27592554898).

  <a id="reading-method-capi_1485a27592554898"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\cute_atomic_ptr_cas`](../../docs/core_catalog/bindings/os.lm2#L10693)

  atomic устанавливает `atomic` в `value`, если `expected` равен `atomic`. Возвращает 1 установленного значения, в противном случае — 0.

  **Форма вызова [`cute_atomic_ptr_cas`](../../docs/core_catalog/bindings/os.lm2#L10693):**

  ```lm2
  os.thread\cute_sync\cute_atomic_ptr_cas(input_atomic input_expected input_value)
  ```

  **Реализация в заголовке — варианты исходников:** [cute_sync.h:429](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-429) · [LMX adapter: os.lm2:10684](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10684) · [cute_sync.h:468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-468) · [LMX adapter: os.lm2:10684](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10684) · [cute_sync.h:526](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-526) · [LMX adapter: os.lm2:10684](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10684)

  Источник: [cute_sync.h:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-218) · [LMX adapter: os.lm2:10684](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10684) · [cute_sync.h:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-222) · [LMX adapter: os.lm2:10684](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10684)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_sync.ru.md#method-capi_9a15bfa1eda3f4fa).

  <a id="reading-method-capi_9a15bfa1eda3f4fa"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\cute_atomic_ptr_get`](../../docs/core_catalog/bindings/os.lm2#L10904)

  atomic извлекает значение по адресу `atomic`.

  **Форма вызова [`cute_atomic_ptr_get`](../../docs/core_catalog/bindings/os.lm2#L10904):**

  ```lm2
  os.thread\cute_sync\cute_atomic_ptr_get(input_atomic)
  ```

  **Реализация в заголовке — варианты исходников:** [cute_sync.h:424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-424) · [LMX adapter: os.lm2:10898](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10898) · [cute_sync.h:463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-463) · [LMX adapter: os.lm2:10898](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10898) · [cute_sync.h:521](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-521) · [LMX adapter: os.lm2:10898](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10898)

  Источник: [cute_sync.h:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-213) · [LMX adapter: os.lm2:10898](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10898) · [cute_sync.h:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-216) · [LMX adapter: os.lm2:10898](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10898)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_sync.ru.md#method-capi_0e1dd35e3e87f689).

  <a id="reading-method-capi_0e1dd35e3e87f689"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\cute_atomic_ptr_set`](../../docs/core_catalog/bindings/os.lm2#L10679)

  atomic устанавливает `value` в `atomic` и возвращает старое значение в `atomic`.

  **Форма вызова [`cute_atomic_ptr_set`](../../docs/core_catalog/bindings/os.lm2#L10679):**

  ```lm2
  os.thread\cute_sync\cute_atomic_ptr_set(input_atomic input_value)
  ```

  **Реализация в заголовке — варианты исходников:** [cute_sync.h:419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-419) · [LMX adapter: os.lm2:10671](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10671) · [cute_sync.h:458](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-458) · [LMX adapter: os.lm2:10671](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10671) · [cute_sync.h:509](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-509) · [LMX adapter: os.lm2:10671](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10671)

  Источник: [cute_sync.h:208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-208) · [LMX adapter: os.lm2:10671](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10671) · [cute_sync.h:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-211) · [LMX adapter: os.lm2:10671](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10671)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_sync.ru.md#method-capi_0110f724f313e669).

  <a id="reading-method-capi_0110f724f313e669"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\cute_atomic_set`](../../docs/core_catalog/bindings/os.lm2#L10624)

  atomic устанавливает `value` в `atomic` и возвращает старое значение в `atomic`.

  **Форма вызова [`cute_atomic_set`](../../docs/core_catalog/bindings/os.lm2#L10624):**

  ```lm2
  os.thread\cute_sync\cute_atomic_set(input_atomic input_value)
  ```

  **Реализация в заголовке — варианты исходников:** [cute_sync.h:404](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-404) · [LMX adapter: os.lm2:10616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10616) · [cute_sync.h:441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-441) · [LMX adapter: os.lm2:10616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10616) · [cute_sync.h:487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-487) · [LMX adapter: os.lm2:10616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10616)

  Источник: [cute_sync.h:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-192) · [LMX adapter: os.lm2:10616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10616) · [cute_sync.h:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-195) · [LMX adapter: os.lm2:10616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10616)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_sync.ru.md#method-capi_fb5c01c55b8ba325).

  <a id="reading-method-capi_fb5c01c55b8ba325"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\atomic32_compare_exchange`](../../docs/core_catalog/bindings/os.lm2#L11132)

  **Форма вызова [`gb_atomic32_compare_exchange`](../../docs/core_catalog/bindings/os.lm2#L11132):**

  ```lm2
  os.thread\gb\atomic32_compare_exchange(input_a input_expected input_desired)
  ```

  **Реализация в заголовке — варианты исходников:** [gb.h:4093](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4093) · [LMX adapter: os.lm2:11124](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11124) · [gb.h:4222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4222) · [LMX adapter: os.lm2:11124](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11124)

  Источник: [gb.h:879](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-879) · [LMX adapter: os.lm2:11124](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11124)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_f54f4e32384c5fad).

  <a id="reading-method-capi_f54f4e32384c5fad"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\atomic32_exchanged`](../../docs/core_catalog/bindings/os.lm2#L11086)

  **Форма вызова [`gb_atomic32_exchanged`](../../docs/core_catalog/bindings/os.lm2#L11086):**

  ```lm2
  os.thread\gb\atomic32_exchanged(input_a input_desired)
  ```

  **Реализация в заголовке — варианты исходников:** [gb.h:4096](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4096) · [LMX adapter: os.lm2:11079](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11079) · [gb.h:4232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4232) · [LMX adapter: os.lm2:11079](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11079)

  Источник: [gb.h:880](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-880) · [LMX adapter: os.lm2:11079](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11079)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_e5d351c0454c9e63).

  <a id="reading-method-capi_e5d351c0454c9e63"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\atomic32_fetch_add`](../../docs/core_catalog/bindings/os.lm2#L11097)

  **Форма вызова [`gb_atomic32_fetch_add`](../../docs/core_catalog/bindings/os.lm2#L11097):**

  ```lm2
  os.thread\gb\atomic32_fetch_add(input_a input_operand)
  ```

  **Реализация в заголовке — варианты исходников:** [gb.h:4099](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4099) · [LMX adapter: os.lm2:11090](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11090) · [gb.h:4243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4243) · [LMX adapter: os.lm2:11090](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11090)

  Источник: [gb.h:881](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-881) · [LMX adapter: os.lm2:11090](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11090)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_7f67492a8d992893).

  <a id="reading-method-capi_7f67492a8d992893"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\atomic32_fetch_and`](../../docs/core_catalog/bindings/os.lm2#L11103)

  **Форма вызова [`gb_atomic32_fetch_and`](../../docs/core_catalog/bindings/os.lm2#L11103):**

  ```lm2
  os.thread\gb\atomic32_fetch_and(input_a input_operand)
  ```

  **Реализация в заголовке — варианты исходников:** [gb.h:4102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4102) · [LMX adapter: os.lm2:11090](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11090) · [gb.h:4253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4253) · [LMX adapter: os.lm2:11090](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11090)

  Источник: [gb.h:882](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-882) · [LMX adapter: os.lm2:11090](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11090)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_273997d76ed17613).

  <a id="reading-method-capi_273997d76ed17613"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\atomic32_fetch_or`](../../docs/core_catalog/bindings/os.lm2#L11109)

  **Форма вызова [`gb_atomic32_fetch_or`](../../docs/core_catalog/bindings/os.lm2#L11109):**

  ```lm2
  os.thread\gb\atomic32_fetch_or(input_a input_operand)
  ```

  **Реализация в заголовке — варианты исходников:** [gb.h:4105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4105) · [LMX adapter: os.lm2:11090](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11090) · [gb.h:4268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4268) · [LMX adapter: os.lm2:11090](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11090)

  Источник: [gb.h:883](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-883) · [LMX adapter: os.lm2:11090](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11090)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_b567a624e913d51d).

  <a id="reading-method-capi_b567a624e913d51d"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\atomic32_load`](../../docs/core_catalog/bindings/os.lm2#L11367)

  **Форма вызова [`gb_atomic32_load`](../../docs/core_catalog/bindings/os.lm2#L11367):**

  ```lm2
  os.thread\gb\atomic32_load(input_a)
  ```

  **Реализация в заголовке — варианты исходников:** [gb.h:4090](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4090) · [LMX adapter: os.lm2:11362](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11362) · [gb.h:4219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4219) · [LMX adapter: os.lm2:11362](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11362)

  Источник: [gb.h:877](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-877) · [LMX adapter: os.lm2:11362](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11362)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_25b286ffc58179e9).

  <a id="reading-method-capi_25b286ffc58179e9"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\atomic32_store`](../../docs/core_catalog/bindings/os.lm2#L11119)

  **Форма вызова [`gb_atomic32_store`](../../docs/core_catalog/bindings/os.lm2#L11119):**

  ```lm2
  os.thread\gb\atomic32_store(input_a input_value)
  ```

  **Реализация в заголовке — варианты исходников:** [gb.h:4091](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4091) · [LMX adapter: os.lm2:11113](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11113) · [gb.h:4220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4220) · [LMX adapter: os.lm2:11113](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11113)

  Источник: [gb.h:878](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-878) · [LMX adapter: os.lm2:11113](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11113)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_d4c1c8a57d9282ec).

  <a id="reading-method-capi_d4c1c8a57d9282ec"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\atomic32_try_acquire_lock`](../../docs/core_catalog/bindings/os.lm2#L11377)

  **Форма вызова [`gb_atomic32_try_acquire_lock`](../../docs/core_catalog/bindings/os.lm2#L11377):**

  ```lm2
  os.thread\gb\atomic32_try_acquire_lock(input_a)
  ```

  **Реализация в заголовке:** [gb.h:4453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4453) · [LMX adapter: os.lm2:11372](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11372)

  Источник: [gb.h:886](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-886) · [LMX adapter: os.lm2:11372](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11372)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_8314e52a83f37d04).

  <a id="reading-method-capi_8314e52a83f37d04"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\atomic64_compare_exchange`](../../docs/core_catalog/bindings/os.lm2#L11203)

  **Форма вызова [`gb_atomic64_compare_exchange`](../../docs/core_catalog/bindings/os.lm2#L11203):**

  ```lm2
  os.thread\gb\atomic64_compare_exchange(input_a input_expected input_desired)
  ```

  **Реализация в заголовке — варианты исходников:** [gb.h:4147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4147) · [LMX adapter: os.lm2:11195](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11195) · [gb.h:4314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4314) · [LMX adapter: os.lm2:11195](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11195)

  Источник: [gb.h:891](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-891) · [LMX adapter: os.lm2:11195](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11195)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_9c6312391a5cbaac).

  <a id="reading-method-capi_9c6312391a5cbaac"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\atomic64_exchanged`](../../docs/core_catalog/bindings/os.lm2#L11157)

  **Форма вызова [`gb_atomic64_exchanged`](../../docs/core_catalog/bindings/os.lm2#L11157):**

  ```lm2
  os.thread\gb\atomic64_exchanged(input_a input_desired)
  ```

  **Реализация в заголовке — варианты исходников:** [gb.h:4151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4151) · [LMX adapter: os.lm2:11150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11150) · [gb.h:4334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4334) · [LMX adapter: os.lm2:11150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11150)

  Источник: [gb.h:892](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-892) · [LMX adapter: os.lm2:11150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11150)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_9bdbbb1686a1271b).

  <a id="reading-method-capi_9bdbbb1686a1271b"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\atomic64_fetch_add`](../../docs/core_catalog/bindings/os.lm2#L11168)

  **Форма вызова [`gb_atomic64_fetch_add`](../../docs/core_catalog/bindings/os.lm2#L11168):**

  ```lm2
  os.thread\gb\atomic64_fetch_add(input_a input_operand)
  ```

  **Реализация в заголовке — варианты исходников:** [gb.h:4167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4167) · [LMX adapter: os.lm2:11161](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11161) · [gb.h:4354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4354) · [LMX adapter: os.lm2:11161](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11161)

  Источник: [gb.h:893](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-893) · [LMX adapter: os.lm2:11161](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11161)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_15bb78830ccc624b).

  <a id="reading-method-capi_15bb78830ccc624b"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\atomic64_fetch_and`](../../docs/core_catalog/bindings/os.lm2#L11174)

  **Форма вызова [`gb_atomic64_fetch_and`](../../docs/core_catalog/bindings/os.lm2#L11174):**

  ```lm2
  os.thread\gb\atomic64_fetch_and(input_a input_operand)
  ```

  **Реализация в заголовке — варианты исходников:** [gb.h:4183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4183) · [LMX adapter: os.lm2:11161](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11161) · [gb.h:4372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4372) · [LMX adapter: os.lm2:11161](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11161)

  Источник: [gb.h:894](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-894) · [LMX adapter: os.lm2:11161](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11161)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_d21104d9bec842c5).

  <a id="reading-method-capi_d21104d9bec842c5"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\atomic64_fetch_or`](../../docs/core_catalog/bindings/os.lm2#L11180)

  **Форма вызова [`gb_atomic64_fetch_or`](../../docs/core_catalog/bindings/os.lm2#L11180):**

  ```lm2
  os.thread\gb\atomic64_fetch_or(input_a input_operand)
  ```

  **Реализация в заголовке — варианты исходников:** [gb.h:4199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4199) · [LMX adapter: os.lm2:11161](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11161) · [gb.h:4395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4395) · [LMX adapter: os.lm2:11161](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11161)

  Источник: [gb.h:895](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-895) · [LMX adapter: os.lm2:11161](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11161)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_cd623e8bffdeb63b).

  <a id="reading-method-capi_cd623e8bffdeb63b"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\atomic64_load`](../../docs/core_catalog/bindings/os.lm2#L11395)

  **Форма вызова [`gb_atomic64_load`](../../docs/core_catalog/bindings/os.lm2#L11395):**

  ```lm2
  os.thread\gb\atomic64_load(input_a)
  ```

  **Реализация в заголовке — варианты исходников:** [gb.h:4109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4109) · [LMX adapter: os.lm2:11390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11390) · [gb.h:4284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4284) · [LMX adapter: os.lm2:11390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11390)

  Источник: [gb.h:889](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-889) · [LMX adapter: os.lm2:11390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11390)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_9056b3ea06998072).

  <a id="reading-method-capi_9056b3ea06998072"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\atomic64_store`](../../docs/core_catalog/bindings/os.lm2#L11190)

  **Форма вызова [`gb_atomic64_store`](../../docs/core_catalog/bindings/os.lm2#L11190):**

  ```lm2
  os.thread\gb\atomic64_store(input_a input_value)
  ```

  **Реализация в заголовке — варианты исходников:** [gb.h:4129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4129) · [LMX adapter: os.lm2:11184](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11184) · [gb.h:4300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4300) · [LMX adapter: os.lm2:11184](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11184)

  Источник: [gb.h:890](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-890) · [LMX adapter: os.lm2:11184](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11184)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_5aee15c9092c7c95).

  <a id="reading-method-capi_5aee15c9092c7c95"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\atomic64_try_acquire_lock`](../../docs/core_catalog/bindings/os.lm2#L11405)

  **Форма вызова [`gb_atomic64_try_acquire_lock`](../../docs/core_catalog/bindings/os.lm2#L11405):**

  ```lm2
  os.thread\gb\atomic64_try_acquire_lock(input_a)
  ```

  **Реализация в заголовке:** [gb.h:4461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4461) · [LMX adapter: os.lm2:11400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11400)

  Источник: [gb.h:898](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-898) · [LMX adapter: os.lm2:11400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11400)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_2898191b2cc70826).

  <a id="reading-method-capi_2898191b2cc70826"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\atomic_ptr_compare_exchange`](../../docs/core_catalog/bindings/os.lm2#L11287)

  **Форма вызова [`gb_atomic_ptr_compare_exchange`](../../docs/core_catalog/bindings/os.lm2#L11287):**

  ```lm2
  os.thread\gb\atomic_ptr_compare_exchange(input_a input_expected input_desired)
  ```

  **Реализация в заголовке — варианты исходников:** [gb.h:4479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4479) · [LMX adapter: os.lm2:11279](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11279) · [gb.h:4512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4512) · [LMX adapter: os.lm2:11279](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11279)

  Источник: [gb.h:903](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-903) · [LMX adapter: os.lm2:11279](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11279)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_d78092521ca9d8c8).

  <a id="reading-method-capi_d78092521ca9d8c8"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\atomic_ptr_exchanged`](../../docs/core_catalog/bindings/os.lm2#L11241)

  **Форма вызова [`gb_atomic_ptr_exchanged`](../../docs/core_catalog/bindings/os.lm2#L11241):**

  ```lm2
  os.thread\gb\atomic_ptr_exchanged(input_a input_desired)
  ```

  **Реализация в заголовке — варианты исходников:** [gb.h:4482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4482) · [LMX adapter: os.lm2:11234](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11234) · [gb.h:4515](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4515) · [LMX adapter: os.lm2:11234](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11234)

  Источник: [gb.h:904](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-904) · [LMX adapter: os.lm2:11234](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11234)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_48d13eb9b1d236d8).

  <a id="reading-method-capi_48d13eb9b1d236d8"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\atomic_ptr_fetch_add`](../../docs/core_catalog/bindings/os.lm2#L11252)

  **Форма вызова [`gb_atomic_ptr_fetch_add`](../../docs/core_catalog/bindings/os.lm2#L11252):**

  ```lm2
  os.thread\gb\atomic_ptr_fetch_add(input_a input_operand)
  ```

  **Реализация в заголовке — варианты исходников:** [gb.h:4485](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4485) · [LMX adapter: os.lm2:11245](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11245) · [gb.h:4518](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4518) · [LMX adapter: os.lm2:11245](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11245)

  Источник: [gb.h:905](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-905) · [LMX adapter: os.lm2:11245](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11245)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_5df121df5b3b34af).

  <a id="reading-method-capi_5df121df5b3b34af"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\atomic_ptr_fetch_and`](../../docs/core_catalog/bindings/os.lm2#L11258)

  **Форма вызова [`gb_atomic_ptr_fetch_and`](../../docs/core_catalog/bindings/os.lm2#L11258):**

  ```lm2
  os.thread\gb\atomic_ptr_fetch_and(input_a input_operand)
  ```

  **Реализация в заголовке — варианты исходников:** [gb.h:4488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4488) · [LMX adapter: os.lm2:11245](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11245) · [gb.h:4521](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4521) · [LMX adapter: os.lm2:11245](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11245)

  Источник: [gb.h:906](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-906) · [LMX adapter: os.lm2:11245](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11245)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_49f377f870e73f01).

  <a id="reading-method-capi_49f377f870e73f01"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\atomic_ptr_fetch_or`](../../docs/core_catalog/bindings/os.lm2#L11264)

  **Форма вызова [`gb_atomic_ptr_fetch_or`](../../docs/core_catalog/bindings/os.lm2#L11264):**

  ```lm2
  os.thread\gb\atomic_ptr_fetch_or(input_a input_operand)
  ```

  **Реализация в заголовке — варианты исходников:** [gb.h:4491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4491) · [LMX adapter: os.lm2:11245](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11245) · [gb.h:4524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4524) · [LMX adapter: os.lm2:11245](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11245)

  Источник: [gb.h:907](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-907) · [LMX adapter: os.lm2:11245](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11245)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_954be83385c5ec5e).

  <a id="reading-method-capi_954be83385c5ec5e"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\atomic_ptr_load`](../../docs/core_catalog/bindings/os.lm2#L11423)

  **Форма вызова [`gb_atomic_ptr_load`](../../docs/core_catalog/bindings/os.lm2#L11423):**

  ```lm2
  os.thread\gb\atomic_ptr_load(input_a)
  ```

  **Реализация в заголовке — варианты исходников:** [gb.h:4473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4473) · [LMX adapter: os.lm2:11418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11418) · [gb.h:4506](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4506) · [LMX adapter: os.lm2:11418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11418)

  Источник: [gb.h:901](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-901) · [LMX adapter: os.lm2:11418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11418)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_d5a0368b58d59949).

  <a id="reading-method-capi_d5a0368b58d59949"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\atomic_ptr_store`](../../docs/core_catalog/bindings/os.lm2#L11274)

  **Форма вызова [`gb_atomic_ptr_store`](../../docs/core_catalog/bindings/os.lm2#L11274):**

  ```lm2
  os.thread\gb\atomic_ptr_store(input_a input_value)
  ```

  **Реализация в заголовке — варианты исходников:** [gb.h:4476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4476) · [LMX adapter: os.lm2:11268](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11268) · [gb.h:4509](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4509) · [LMX adapter: os.lm2:11268](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11268)

  Источник: [gb.h:902](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-902) · [LMX adapter: os.lm2:11268](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11268)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_317b9eb67565626b).

  <a id="reading-method-capi_317b9eb67565626b"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\atomic_ptr_try_acquire_lock`](../../docs/core_catalog/bindings/os.lm2#L11433)

  **Форма вызова [`gb_atomic_ptr_try_acquire_lock`](../../docs/core_catalog/bindings/os.lm2#L11433):**

  ```lm2
  os.thread\gb\atomic_ptr_try_acquire_lock(input_a)
  ```

  **Реализация в заголовке — варианты исходников:** [gb.h:4500](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4500) · [LMX adapter: os.lm2:11428](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11428) · [gb.h:4533](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4533) · [LMX adapter: os.lm2:11428](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11428)

  Источник: [gb.h:910](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-910) · [LMX adapter: os.lm2:11428](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11428)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_2855f56f3e3b4fa7).

  <a id="reading-method-capi_2855f56f3e3b4fa7"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

<a id="example-capi_1485a27592554898"></a>
#### Пример на LMX · `cute_atomic_get`

В атомарном счётчике хранится число завершённых задач из 50. Пусть `cute_atomic_set` записал туда 42.

```lm2
JobsLeft:
    completed :@os.thread\cute_sync\cute_atomic_int_t
    return: int
    run:
        finished :int os.thread\cute_sync\cute_atomic_get(completed)
        return: 50 - finished
```

В момент чтения осталось 8 задач. Следующее чтение может дать другой результат, если работу продолжает соседний поток.

[`cute_atomic_get`](../../docs/core_catalog/bindings/help/bundles_extra_cute_sync.ru.md#method-capi_1485a27592554898) · [Исходные данные](../../docs/core_catalog/bindings/bundles_extra_cute_sync.help.lm2#L47) · [Проверка вызова](../../docs/core_catalog/bindings/bundles_extra_cute_sync.help.lm2#L60)

**Практические примеры**

- [Учитывать свободные места семафором](../../docs/core_catalog/bindings/help/bundles_extra_cute_sync.ru.md#scenario-more_systems_cute_semaphore)

### Барьеры памяти и синхронизации

Барьеры задают порядок наблюдения операций или согласуют продвижение участников по своему контракту.

Явных аргументов нет. Барьеры компилятора и барьеры acquire/release задают соответствующее упорядочивание доступа к памяти; CPU pause служит инструкцией ожидания в цикле активного ожидания.

- [`os.thread\CPUPauseInstruction`](../../docs/core_catalog/bindings/os.lm2#L12420)

  **Форма вызова [`SDL_CPUPauseInstruction`](../../docs/core_catalog/bindings/os.lm2#L12420):**

  ```lm2
  os.thread\sdl\CPUPauseInstruction()
  ```

  Источник: [SDL_atomic.h:371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_atomic.h&lang=ru#line-371) · [LMX adapter: os.lm2:12416](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12416)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a21640f0170a488d).

  <a id="reading-method-capi_a21640f0170a488d"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`os.thread\CompilerBarrier`](../../docs/core_catalog/bindings/os.lm2#L12432)

  Это верно для всех CPU при использовании GCC или Solaris Studio 12.1+.

  **Форма вызова [`SDL_CompilerBarrier`](../../docs/core_catalog/bindings/os.lm2#L12432):**

  ```lm2
  os.thread\sdl\CompilerBarrier()
  ```

  <a id="worked-capi_d7513c337714ce3d"></a>
  **Пример на LMX · `SDL_CompilerBarrier`**

  Посчитаем вызовы `CompilerBarrier` при обработке очередного элемента.

  ```lm2
  if: hasItem
      os.thread\sdl\CompilerBarrier()
      calls += 1
  ```

  Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

  Источник: [SDL_atomic.h:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_atomic.h&lang=ru#line-166) · [LMX adapter: os.lm2:12416](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12416) · [SDL_atomic.h:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_atomic.h&lang=ru#line-169) · [LMX adapter: os.lm2:12416](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12416)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d7513c337714ce3d).

  <a id="reading-method-capi_d7513c337714ce3d"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`os.thread\MemoryBarrierAcquireFunction`](../../docs/core_catalog/bindings/os.lm2#L12438)

  Вставьте барьер захвата memory (версия function).

  **Форма вызова [`SDL_MemoryBarrierAcquireFunction`](../../docs/core_catalog/bindings/os.lm2#L12438):**

  ```lm2
  os.thread\sdl\MemoryBarrierAcquireFunction()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Подробную информацию см. в SDL_MemoryBarrierRelease. Это версия function, которая может быть полезна, если вам нужно использовать эту функциональность из языка сценариев и т. д. Кроме того, некоторые версии макросов вызывают эту function «за кулисами», где внутри SDL может произойти более тяжелая работа. Однако, как правило, приложение, написанное на C/C++/etc, должно использовать версию макроса, поскольку она будет более эффективной.

  безопасность thread: очевидно, что эту function можно безопасно использовать из любого thread в любое время, но если вам это понадобится, вы, вероятно, имеете дело с очень конфиденциальным кодом; будь осторожен!

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_MemoryBarrierAcquire

  </details>

  **Реализация C:** [SDL_atomic.c:387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fatomic%2FSDL_atomic.c&lang=ru#line-387)

  Источник: [SDL_atomic.h:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_atomic.h&lang=ru#line-197) · [LMX adapter: os.lm2:12416](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12416) · [SDL_atomic.h:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_atomic.h&lang=ru#line-215) · [LMX adapter: os.lm2:12416](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12416)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9adfa9dc19610e4a).

  <a id="reading-method-capi_9adfa9dc19610e4a"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`os.thread\MemoryBarrierReleaseFunction`](../../docs/core_catalog/bindings/os.lm2#L12444)

  Вставьте барьер освобождения memory (функциональная версия).

  **Форма вызова [`SDL_MemoryBarrierReleaseFunction`](../../docs/core_catalog/bindings/os.lm2#L12444):**

  ```lm2
  os.thread\sdl\MemoryBarrierReleaseFunction()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Подробную информацию см. в SDL_MemoryBarrierRelease. Это версия function, которая может быть полезна, если вам нужно использовать эту функциональность из языка сценариев и т. д. Кроме того, некоторые версии макросов вызывают эту function «за кулисами», где внутри SDL может произойти более тяжелая работа. Однако, как правило, приложение, написанное на C/C++/etc, должно использовать версию макроса, поскольку она будет более эффективной.

  безопасность thread: очевидно, что эту function можно безопасно использовать из любого thread в любое время, но если вам это понадобится, вы, вероятно, имеете дело с очень конфиденциальным кодом; будь осторожен!

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_MemoryBarrierRelease

  </details>

  **Реализация C:** [SDL_atomic.c:382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fatomic%2FSDL_atomic.c&lang=ru#line-382)

  Источник: [SDL_atomic.h:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_atomic.h&lang=ru#line-177) · [LMX adapter: os.lm2:12416](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12416) · [SDL_atomic.h:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_atomic.h&lang=ru#line-195) · [LMX adapter: os.lm2:12416](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12416)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_fd7683a52daafdda).

  <a id="reading-method-capi_fd7683a52daafdda"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

<a id="purpose-workers"></a>
## Рабочие очереди и пулы

Очередь сохраняет задания, а рабочие потоки извлекают и выполняют их.

### Согласование этапов работы

Объект синхронизации учитывает участников и завершение текущего этапа.

`s` — gbSync, координирующий достижение этапа потоками; `count` задаёт число участников, после которого этап считается достигнутым.

- [`os.thread\sync_reach_and_wait`](../../docs/core_catalog/bindings/os.lm2#L11526)

  **Форма вызова [`gb_sync_reach_and_wait`](../../docs/core_catalog/bindings/os.lm2#L11526):**

  ```lm2
  os.thread\gb\sync_reach_and_wait(input_s)
  ```

  **Реализация в заголовке:** [gb.h:4851](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4851) · [LMX adapter: os.lm2:11512](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11512)

  Источник: [gb.h:1015](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1015) · [LMX adapter: os.lm2:11512](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11512)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_10442620d7714b1f).

  <a id="reading-method-capi_10442620d7714b1f"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`os.thread\sync_destroy`](../../docs/core_catalog/bindings/os.lm2#L11516)

  **Форма вызова [`gb_sync_destroy`](../../docs/core_catalog/bindings/os.lm2#L11516):**

  ```lm2
  os.thread\gb\sync_destroy(input_s)
  ```

  **Реализация в заголовке:** [gb.h:4811](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4811) · [LMX adapter: os.lm2:11512](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11512)

  Источник: [gb.h:1011](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1011) · [LMX adapter: os.lm2:11512](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11512)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_8068f30f748b3db7).

  <a id="reading-method-capi_8068f30f748b3db7"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`os.thread\sync_init`](../../docs/core_catalog/bindings/os.lm2#L11521)

  **Форма вызова [`gb_sync_init`](../../docs/core_catalog/bindings/os.lm2#L11521):**

  ```lm2
  os.thread\gb\sync_init(input_s)
  ```

  **Реализация в заголовке:** [gb.h:4804](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4804) · [LMX adapter: os.lm2:11512](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11512)

  Источник: [gb.h:1010](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1010) · [LMX adapter: os.lm2:11512](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11512)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_68cfc9028daf6365).

  <a id="reading-method-capi_68cfc9028daf6365"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`os.thread\sync_reach`](../../docs/core_catalog/bindings/os.lm2#L11508)

  **Форма вызова [`gb_sync_reach`](../../docs/core_catalog/bindings/os.lm2#L11508):**

  ```lm2
  os.thread\gb\sync_reach(input_s)
  ```

  <a id="worked-capi_d2e04f9d115524eb"></a>
  **Пример на LMX · `gb_sync_reach`**

  Соберём входные данные для `sync_reach` в одном описании метода.

  ```lm2
  ReadSyncReach:
      s :@os.thread\gb\gbSync
      return: os.thread\gb\i32
      run:
          return: os.thread\gb\sync_reach(s)
  ```

  При вызове `run` получим значение типа `i32`. Его можно передать следующему методу с таким же типом входа.

  **Реализация в заголовке:** [gb.h:4840](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4840) · [LMX adapter: os.lm2:11503](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11503)

  Источник: [gb.h:1014](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1014) · [LMX adapter: os.lm2:11503](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11503)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_d2e04f9d115524eb).

  <a id="reading-method-capi_d2e04f9d115524eb"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`os.thread\sync_release`](../../docs/core_catalog/bindings/os.lm2#L11531)

  **Форма вызова [`gb_sync_release`](../../docs/core_catalog/bindings/os.lm2#L11531):**

  ```lm2
  os.thread\gb\sync_release(input_s)
  ```

  **Реализация в заголовке:** [gb.h:4831](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4831) · [LMX adapter: os.lm2:11512](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11512)

  Источник: [gb.h:1013](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1013) · [LMX adapter: os.lm2:11512](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11512)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_e4758038f1c0727a).

  <a id="reading-method-capi_e4758038f1c0727a"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`os.thread\sync_set_target`](../../docs/core_catalog/bindings/os.lm2#L11309)

  **Форма вызова [`gb_sync_set_target`](../../docs/core_catalog/bindings/os.lm2#L11309):**

  ```lm2
  os.thread\gb\sync_set_target(input_s input_count)
  ```

  **Реализация в заголовке:** [gb.h:4820](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4820) · [LMX adapter: os.lm2:11303](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11303)

  Источник: [gb.h:1012](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1012) · [LMX adapter: os.lm2:11303](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11303)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_ce319e7fecf193c8).

  <a id="reading-method-capi_ce319e7fecf193c8"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

### Очереди работ

Работа помещается в очередь и выполняется рабочими потоками; завершение согласуется с оставшимися заданиями.

| Аргументы | Назначение и применение |
| --- | --- |
| `me`, `pool`, `init_threads`, `max_threads`, `thread_count`, `cnt`, `mem_ctx` | `pool` выбирает очередь работ; init/max/`thread_count` задают число рабочих потоков, APR `pool` или `mem_ctx` — хранение объекта. |
| `func`, `param`, `priority`, `owner`, `time` | Задание — callback `func` с `param`; `priority` задаёт порядок, `owner` помечает задания для групповой отмены. APR schedule `time` — задержка в микросекундах. |
| `timeout`, `thd`, `val` | APR `timeout` — время ожидания свободного потока в микросекундах. `thd` выбирает поток для запроса владельца задания, который записывается через `owner`. `val` — порог числа заданий, после которого создаётся дополнительный рабочий поток. |

- [`os.thread\thread_pool_busy_count`](../../docs/core_catalog/bindings/os.lm2#L10441)

  Получить текущее количество занятых thread

  **Результат:** Количество занятых thread

  **Форма вызова [`apr_thread_pool_busy_count`](../../docs/core_catalog/bindings/os.lm2#L10441):**

  ```lm2
  os.thread\apr_util\thread_pool_busy_count(input_me)
  ```

  <a id="worked-capi_204596c318ad5316"></a>
  **Пример на LMX · `apr_thread_pool_busy_count`**

  Соберём входные данные для `thread_pool_busy_count` в одном описании метода.

  ```lm2
  ReadThreadPoolBusyCount:
      me :@os.thread\apr_util\apr_thread_pool_t
      return: os.thread\apr_util\apr_size_t
      run:
          return: os.thread\apr_util\thread_pool_busy_count(me)
  ```

  При вызове `run` получим значение типа `apr_size_t`. Его можно передать следующему методу с таким же типом входа.

  **Реализация C:** [apr_thread_pool.c:821](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_thread_pool.c&lang=ru#line-821)

  Источник: [apr_thread_pool.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_thread_pool.h&lang=ru#line-165) · [LMX adapter: os.lm2:10434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10434) · [apr_thread_pool.h:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_thread_pool.h&lang=ru#line-170) · [LMX adapter: os.lm2:10434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10434)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_204596c318ad5316).

  <a id="reading-method-capi_204596c318ad5316"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\thread_pool_create`](../../docs/core_catalog/bindings/os.lm2#L10420)

  Создать thread pool

  **Результат:** APR_SUCCESS, если thread pool был создан успешно. В противном случае error code.

  **Форма вызова [`apr_thread_pool_create`](../../docs/core_catalog/bindings/os.lm2#L10420):**

  ```lm2
  os.thread\apr_util\thread_pool_create(input_me input_init_threads input_max_threads input_pool)
  ```

  **Реализация C:** [apr_thread_pool.c:413](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_thread_pool.c&lang=ru#line-413)

  Источник: [apr_thread_pool.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_thread_pool.h&lang=ru#line-66) · [LMX adapter: os.lm2:10406](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10406) · [apr_thread_pool.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_thread_pool.h&lang=ru#line-77) · [LMX adapter: os.lm2:10406](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10406)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_bfd9d89b0197d32c).

  <a id="reading-method-capi_bfd9d89b0197d32c"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\thread_pool_destroy`](../../docs/core_catalog/bindings/os.lm2#L10521)

  Уничтожить thread pool и остановить все thread

  **Результат:** APR_SUCCESS, если все thread остановлены.

  **Форма вызова [`apr_thread_pool_destroy`](../../docs/core_catalog/bindings/os.lm2#L10521):**

  ```lm2
  os.thread\apr_util\thread_pool_destroy(input_me)
  ```

  **Реализация C:** [apr_thread_pool.c:453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_thread_pool.c&lang=ru#line-453)

  Источник: [apr_thread_pool.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_thread_pool.h&lang=ru#line-82) · [LMX adapter: os.lm2:10514](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10514) · [apr_thread_pool.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_thread_pool.h&lang=ru#line-86) · [LMX adapter: os.lm2:10514](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10514)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_88df12da0f7d12c4).

  <a id="reading-method-capi_88df12da0f7d12c4"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\thread_pool_idle_count`](../../docs/core_catalog/bindings/os.lm2#L10448)

  Получить текущее количество простаивающих thread

  **Результат:** Количество простаивающих thread

  **Форма вызова [`apr_thread_pool_idle_count`](../../docs/core_catalog/bindings/os.lm2#L10448):**

  ```lm2
  os.thread\apr_util\thread_pool_idle_count(input_me)
  ```

  **Реализация C:** [apr_thread_pool.c:826](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_thread_pool.c&lang=ru#line-826)

  Источник: [apr_thread_pool.h:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_thread_pool.h&lang=ru#line-172) · [LMX adapter: os.lm2:10434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10434) · [apr_thread_pool.h:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_thread_pool.h&lang=ru#line-177) · [LMX adapter: os.lm2:10434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10434)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_7fdc8f58edf28c2f).

  <a id="reading-method-capi_7fdc8f58edf28c2f"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\thread_pool_idle_max_get`](../../docs/core_catalog/bindings/os.lm2#L10455)

  function доступа для максимального количества простаивающих thread

  **Результат:** Текущее максимальное количество

  **Форма вызова [`apr_thread_pool_idle_max_get`](../../docs/core_catalog/bindings/os.lm2#L10455):**

  ```lm2
  os.thread\apr_util\thread_pool_idle_max_get(input_me)
  ```

  **Реализация C:** [apr_thread_pool.c:856](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_thread_pool.c&lang=ru#line-856)

  Источник: [apr_thread_pool.h:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_thread_pool.h&lang=ru#line-221) · [LMX adapter: os.lm2:10434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10434) · [apr_thread_pool.h:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_thread_pool.h&lang=ru#line-226) · [LMX adapter: os.lm2:10434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10434)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_c0124367dbcfa6ba).

  <a id="reading-method-capi_c0124367dbcfa6ba"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\thread_pool_idle_max_set`](../../docs/core_catalog/bindings/os.lm2#L10300)

  function доступа для максимального количества простаивающих thread. Количество текущих простаивающих thread будет уменьшено до нового предела.

  **Результат:** Количество остановленных thread.

  **Форма вызова [`apr_thread_pool_idle_max_set`](../../docs/core_catalog/bindings/os.lm2#L10300):**

  ```lm2
  os.thread\apr_util\thread_pool_idle_max_set(input_me input_cnt)
  ```

  **Реализация C:** [apr_thread_pool.c:930](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_thread_pool.c&lang=ru#line-930)

  Источник: [apr_thread_pool.h:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_thread_pool.h&lang=ru#line-179) · [LMX adapter: os.lm2:10290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10290) · [apr_thread_pool.h:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_thread_pool.h&lang=ru#line-186) · [LMX adapter: os.lm2:10290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10290)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_7dbe38e14bd04a33).

  <a id="reading-method-capi_7dbe38e14bd04a33"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\thread_pool_idle_wait_get`](../../docs/core_catalog/bindings/os.lm2#L10430)

  **Форма вызова [`apr_thread_pool_idle_wait_get`](../../docs/core_catalog/bindings/os.lm2#L10430):**

  ```lm2
  os.thread\apr_util\thread_pool_idle_wait_get(input_me)
  ```

  **Реализация C:** [apr_thread_pool.c:862](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_thread_pool.c&lang=ru#line-862)

  Источник: [apr_thread_pool.h:258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_thread_pool.h&lang=ru#line-258) · [LMX adapter: os.lm2:10425](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10425) · [apr_thread_pool.h:254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_thread_pool.h&lang=ru#line-254) · [LMX adapter: os.lm2:10425](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10425)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_711e0dafd1334b8d).

  <a id="reading-method-capi_711e0dafd1334b8d"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\thread_pool_idle_wait_set`](../../docs/core_catalog/bindings/os.lm2#L10285)

  **Форма вызова [`apr_thread_pool_idle_wait_set`](../../docs/core_catalog/bindings/os.lm2#L10285):**

  ```lm2
  os.thread\apr_util\thread_pool_idle_wait_set(input_me input_timeout)
  ```

  **Реализация C:** [apr_thread_pool.c:938](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_thread_pool.c&lang=ru#line-938)

  Источник: [apr_thread_pool.h:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_thread_pool.h&lang=ru#line-248) · [LMX adapter: os.lm2:10278](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10278) · [apr_thread_pool.h:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_thread_pool.h&lang=ru#line-242) · [LMX adapter: os.lm2:10278](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10278)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_63de5dbbfd2ba162).

  <a id="reading-method-capi_63de5dbbfd2ba162"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\thread_pool_push`](../../docs/core_catalog/bindings/os.lm2#L10341)

  Запланируйте задачу ниже задач с тем же приоритетом.

  **Результат:** APR_SUCCESS, если задача была запланирована успешно

  **Форма вызова [`apr_thread_pool_push`](../../docs/core_catalog/bindings/os.lm2#L10341):**

  ```lm2
  os.thread\apr_util\thread_pool_push(input_me input_func input_param input_priority input_owner)
  ```

  **Реализация C:** [apr_thread_pool.c:671](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_thread_pool.c&lang=ru#line-671)

  Источник: [apr_thread_pool.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_thread_pool.h&lang=ru#line-88) · [LMX adapter: os.lm2:10326](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10326) · [apr_thread_pool.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_thread_pool.h&lang=ru#line-97) · [LMX adapter: os.lm2:10326](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10326)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_d53e43e5987cda07).

  <a id="reading-method-capi_d53e43e5987cda07"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\thread_pool_schedule`](../../docs/core_catalog/bindings/os.lm2#L10372)

  Запланируйте запуск задачи после задержки

  **Результат:** APR_SUCCESS, если задача была запланирована успешно

  **Форма вызова [`apr_thread_pool_schedule`](../../docs/core_catalog/bindings/os.lm2#L10372):**

  ```lm2
  os.thread\apr_util\thread_pool_schedule(input_me input_func input_param input_time input_owner)
  ```

  **Реализация C:** [apr_thread_pool.c:680](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_thread_pool.c&lang=ru#line-680)

  Источник: [apr_thread_pool.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_thread_pool.h&lang=ru#line-102) · [LMX adapter: os.lm2:10357](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10357) · [apr_thread_pool.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_thread_pool.h&lang=ru#line-111) · [LMX adapter: os.lm2:10357](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10357)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_b8f8bbae54ccd615).

  <a id="reading-method-capi_b8f8bbae54ccd615"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\thread_pool_scheduled_tasks_count`](../../docs/core_catalog/bindings/os.lm2#L10462)

  Получить текущее количество запланированных задач, ожидающих в queue.

  **Результат:** Количество запланированных задач в queue

  **Форма вызова [`apr_thread_pool_scheduled_tasks_count`](../../docs/core_catalog/bindings/os.lm2#L10462):**

  ```lm2
  os.thread\apr_util\thread_pool_scheduled_tasks_count(input_me)
  ```

  **Реализация C:** [apr_thread_pool.c:811](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_thread_pool.c&lang=ru#line-811)

  Источник: [apr_thread_pool.h:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_thread_pool.h&lang=ru#line-151) · [LMX adapter: os.lm2:10434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10434) · [apr_thread_pool.h:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_thread_pool.h&lang=ru#line-156) · [LMX adapter: os.lm2:10434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10434)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_509f92dc1b8e975e).

  <a id="reading-method-capi_509f92dc1b8e975e"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\thread_pool_task_owner_get`](../../docs/core_catalog/bindings/os.lm2#L10401)

  Получить владельца задачи, которая в данный момент выполняется thread.

  **Результат:** APR_SUCCESS, если владелец найден успешно

  **Форма вызова [`apr_thread_pool_task_owner_get`](../../docs/core_catalog/bindings/os.lm2#L10401):**

  ```lm2
  os.thread\apr_util\thread_pool_task_owner_get(input_thd input_owner)
  ```

  **Реализация C:** [apr_thread_pool.c:995](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_thread_pool.c&lang=ru#line-995)

  Источник: [apr_thread_pool.h:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_thread_pool.h&lang=ru#line-283) · [LMX adapter: os.lm2:10392](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10392) · [apr_thread_pool.h:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_thread_pool.h&lang=ru#line-289) · [LMX adapter: os.lm2:10392](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10392)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_5cefbb7a8cf8eed5).

  <a id="reading-method-capi_5cefbb7a8cf8eed5"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\thread_pool_tasks_cancel`](../../docs/core_catalog/bindings/os.lm2#L10387)

  Отменить задачи, отправленные владельцем. Если в данный момент выполняется какая-либо задача от владельца, function будет вращаться до тех пор, пока задача не завершится.

  **Результат:** APR_SUCCESS, если задача была успешно отменена

  **Форма вызова [`apr_thread_pool_tasks_cancel`](../../docs/core_catalog/bindings/os.lm2#L10387):**

  ```lm2
  os.thread\apr_util\thread_pool_tasks_cancel(input_me input_owner)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. function задачи не должна вызывать отмену, иначе function может зависнуть навсегда. function утверждает, если обнаруживает такой случай.

  </details>

  **Реализация C:** [apr_thread_pool.c:784](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_thread_pool.c&lang=ru#line-784)

  Источник: [apr_thread_pool.h:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_thread_pool.h&lang=ru#line-132) · [LMX adapter: os.lm2:10377](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10377) · [apr_thread_pool.h:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_thread_pool.h&lang=ru#line-141) · [LMX adapter: os.lm2:10377](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10377)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_35a5859698f17857).

  <a id="reading-method-capi_35a5859698f17857"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\thread_pool_tasks_count`](../../docs/core_catalog/bindings/os.lm2#L10469)

  Получить текущее количество задач, ожидающих в queue

  **Результат:** Количество задач в queue

  **Форма вызова [`apr_thread_pool_tasks_count`](../../docs/core_catalog/bindings/os.lm2#L10469):**

  ```lm2
  os.thread\apr_util\thread_pool_tasks_count(input_me)
  ```

  **Реализация C:** [apr_thread_pool.c:805](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_thread_pool.c&lang=ru#line-805)

  Источник: [apr_thread_pool.h:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_thread_pool.h&lang=ru#line-144) · [LMX adapter: os.lm2:10434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10434) · [apr_thread_pool.h:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_thread_pool.h&lang=ru#line-149) · [LMX adapter: os.lm2:10434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10434)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_f2c3ffecdf6cda05).

  <a id="reading-method-capi_f2c3ffecdf6cda05"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\thread_pool_tasks_high_count`](../../docs/core_catalog/bindings/os.lm2#L10474)

  **Форма вызова [`apr_thread_pool_tasks_high_count`](../../docs/core_catalog/bindings/os.lm2#L10474):**

  ```lm2
  os.thread\apr_util\thread_pool_tasks_high_count(input_me)
  ```

  **Реализация C:** [apr_thread_pool.c:838](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_thread_pool.c&lang=ru#line-838)

  Источник: [apr_thread_pool.h:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_thread_pool.h&lang=ru#line-203) · [LMX adapter: os.lm2:10434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10434) · [apr_thread_pool.h:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_thread_pool.h&lang=ru#line-199) · [LMX adapter: os.lm2:10434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10434)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_b97b7bdca6125821).

  <a id="reading-method-capi_b97b7bdca6125821"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\thread_pool_tasks_run_count`](../../docs/core_catalog/bindings/os.lm2#L10479)

  **Форма вызова [`apr_thread_pool_tasks_run_count`](../../docs/core_catalog/bindings/os.lm2#L10479):**

  ```lm2
  os.thread\apr_util\thread_pool_tasks_run_count(input_me)
  ```

  **Реализация C:** [apr_thread_pool.c:832](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_thread_pool.c&lang=ru#line-832)

  Источник: [apr_thread_pool.h:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_thread_pool.h&lang=ru#line-195) · [LMX adapter: os.lm2:10434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10434) · [apr_thread_pool.h:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_thread_pool.h&lang=ru#line-191) · [LMX adapter: os.lm2:10434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10434)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_3c84192d1f572ae8).

  <a id="reading-method-capi_3c84192d1f572ae8"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\thread_pool_thread_max_get`](../../docs/core_catalog/bindings/os.lm2#L10486)

  function доступа для максимального количества thread

  **Результат:** Текущее максимальное количество

  **Форма вызова [`apr_thread_pool_thread_max_get`](../../docs/core_catalog/bindings/os.lm2#L10486):**

  ```lm2
  os.thread\apr_util\thread_pool_thread_max_get(input_me)
  ```

  **Реализация C:** [apr_thread_pool.c:949](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_thread_pool.c&lang=ru#line-949)

  Источник: [apr_thread_pool.h:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_thread_pool.h&lang=ru#line-260) · [LMX adapter: os.lm2:10434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10434) · [apr_thread_pool.h:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_thread_pool.h&lang=ru#line-265) · [LMX adapter: os.lm2:10434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10434)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_e23172f7a633e45b).

  <a id="reading-method-capi_e23172f7a633e45b"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\thread_pool_thread_max_set`](../../docs/core_catalog/bindings/os.lm2#L10308)

  function доступа для максимального количества thread.

  **Результат:** Исходное максимальное количество thread

  **Форма вызова [`apr_thread_pool_thread_max_set`](../../docs/core_catalog/bindings/os.lm2#L10308):**

  ```lm2
  os.thread\apr_util\thread_pool_thread_max_set(input_me input_cnt)
  ```

  **Реализация C:** [apr_thread_pool.c:958](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_thread_pool.c&lang=ru#line-958)

  Источник: [apr_thread_pool.h:228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_thread_pool.h&lang=ru#line-228) · [LMX adapter: os.lm2:10290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10290) · [apr_thread_pool.h:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_thread_pool.h&lang=ru#line-234) · [LMX adapter: os.lm2:10290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10290)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_2d3832a4be273cb2).

  <a id="reading-method-capi_2d3832a4be273cb2"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\thread_pool_threads_count`](../../docs/core_catalog/bindings/os.lm2#L10493)

  Получить текущее количество thread

  **Результат:** Общее количество thread

  **Форма вызова [`apr_thread_pool_threads_count`](../../docs/core_catalog/bindings/os.lm2#L10493):**

  ```lm2
  os.thread\apr_util\thread_pool_threads_count(input_me)
  ```

  **Реализация C:** [apr_thread_pool.c:816](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_thread_pool.c&lang=ru#line-816)

  Источник: [apr_thread_pool.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_thread_pool.h&lang=ru#line-158) · [LMX adapter: os.lm2:10434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10434) · [apr_thread_pool.h:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_thread_pool.h&lang=ru#line-163) · [LMX adapter: os.lm2:10434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10434)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_d8f0aadb4c652ec3).

  <a id="reading-method-capi_d8f0aadb4c652ec3"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\thread_pool_threads_high_count`](../../docs/core_catalog/bindings/os.lm2#L10498)

  **Форма вызова [`apr_thread_pool_threads_high_count`](../../docs/core_catalog/bindings/os.lm2#L10498):**

  ```lm2
  os.thread\apr_util\thread_pool_threads_high_count(input_me)
  ```

  **Реализация C:** [apr_thread_pool.c:844](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_thread_pool.c&lang=ru#line-844)

  Источник: [apr_thread_pool.h:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_thread_pool.h&lang=ru#line-211) · [LMX adapter: os.lm2:10434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10434) · [apr_thread_pool.h:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_thread_pool.h&lang=ru#line-207) · [LMX adapter: os.lm2:10434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10434)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_419298c4e0b7c3a6).

  <a id="reading-method-capi_419298c4e0b7c3a6"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\thread_pool_threads_idle_timeout_count`](../../docs/core_catalog/bindings/os.lm2#L10503)

  **Форма вызова [`apr_thread_pool_threads_idle_timeout_count`](../../docs/core_catalog/bindings/os.lm2#L10503):**

  ```lm2
  os.thread\apr_util\thread_pool_threads_idle_timeout_count(input_me)
  ```

  **Реализация C:** [apr_thread_pool.c:850](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_thread_pool.c&lang=ru#line-850)

  Источник: [apr_thread_pool.h:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_thread_pool.h&lang=ru#line-219) · [LMX adapter: os.lm2:10434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10434) · [apr_thread_pool.h:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_thread_pool.h&lang=ru#line-215) · [LMX adapter: os.lm2:10434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10434)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_5265a2d5e74dc28a).

  <a id="reading-method-capi_5265a2d5e74dc28a"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\thread_pool_threshold_get`](../../docs/core_catalog/bindings/os.lm2#L10510)

  function доступа к порогу задач в queue для запуска нового thread.

  **Результат:** Текущий порог

  **Форма вызова [`apr_thread_pool_threshold_get`](../../docs/core_catalog/bindings/os.lm2#L10510):**

  ```lm2
  os.thread\apr_util\thread_pool_threshold_get(input_me)
  ```

  **Реализация C:** [apr_thread_pool.c:980](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_thread_pool.c&lang=ru#line-980)

  Источник: [apr_thread_pool.h:276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_thread_pool.h&lang=ru#line-276) · [LMX adapter: os.lm2:10434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10434) · [apr_thread_pool.h:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_thread_pool.h&lang=ru#line-281) · [LMX adapter: os.lm2:10434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10434)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_63c46f447c13c4e3).

  <a id="reading-method-capi_63c46f447c13c4e3"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\thread_pool_threshold_set`](../../docs/core_catalog/bindings/os.lm2#L10321)

  function доступа к порогу задач в queue для запуска нового thread.

  **Результат:** Исходный порог

  **Форма вызова [`apr_thread_pool_threshold_set`](../../docs/core_catalog/bindings/os.lm2#L10321):**

  ```lm2
  os.thread\apr_util\thread_pool_threshold_set(input_me input_val)
  ```

  **Реализация C:** [apr_thread_pool.c:985](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_thread_pool.c&lang=ru#line-985)

  Источник: [apr_thread_pool.h:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_thread_pool.h&lang=ru#line-267) · [LMX adapter: os.lm2:10312](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10312) · [apr_thread_pool.h:273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_thread_pool.h&lang=ru#line-273) · [LMX adapter: os.lm2:10312](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10312)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_0b4b73150f470152).

  <a id="reading-method-capi_0b4b73150f470152"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\thread_pool_top`](../../docs/core_catalog/bindings/os.lm2#L10352)

  Поставьте задачу выше задач с одинаковым приоритетом.

  **Результат:** APR_SUCCESS, если задача была запланирована успешно

  **Форма вызова [`apr_thread_pool_top`](../../docs/core_catalog/bindings/os.lm2#L10352):**

  ```lm2
  os.thread\apr_util\thread_pool_top(input_me input_func input_param input_priority input_owner)
  ```

  **Реализация C:** [apr_thread_pool.c:689](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_thread_pool.c&lang=ru#line-689)

  Источник: [apr_thread_pool.h:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_thread_pool.h&lang=ru#line-117) · [LMX adapter: os.lm2:10326](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10326) · [apr_thread_pool.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_thread_pool.h&lang=ru#line-126) · [LMX adapter: os.lm2:10326](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10326)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_9af599ef291c5f7b).

  <a id="reading-method-capi_9af599ef291c5f7b"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\cute_threadpool_add_task`](../../docs/core_catalog/bindings/os.lm2#L10666)

  Атомарно добавляет одну задачу во внутренний stack задач (порядок FIFO). Задача представлена ​​в виде function pointer `func`, которая работает. `param` передается `func` при запуске задачи.

  **Форма вызова [`cute_threadpool_add_task`](../../docs/core_catalog/bindings/os.lm2#L10666):**

  ```lm2
  os.thread\cute_sync\cute_threadpool_add_task(input_pool input_func input_param)
  ```

  **Реализация в заголовке:** [cute_sync.h:1307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-1307) · [LMX adapter: os.lm2:10656](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10656)

  Источник: [cute_sync.h:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-281) · [LMX adapter: os.lm2:10656](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10656) · [cute_sync.h:286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-286) · [LMX adapter: os.lm2:10656](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10656)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_sync.ru.md#method-capi_5309bdba957c9aad).

  <a id="reading-method-capi_5309bdba957c9aad"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\cute_threadpool_create`](../../docs/core_catalog/bindings/os.lm2#L10598)

  Создает пул потоков, содержащий `thread_count`, полезный для реализации систем заданий/задач. `mem_ctx` может быть NULL и используется для целей пользовательского распределения.

  **Форма вызова [`cute_threadpool_create`](../../docs/core_catalog/bindings/os.lm2#L10598):**

  ```lm2
  os.thread\cute_sync\cute_threadpool_create(input_thread_count input_mem_ctx)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Возвращает NULL в случае ошибки. Возвращает NULL, если `CUTE_SYNC_CACHELINE_SIZE` меньше фактического размера строки cache на данной машине. `CUTE_SYNC_CACHELINE_SIZE` по умолчанию равен 128 byte, и его можно переопределить, определив CUTE_SYNC_CACHELINE_SIZE перед включением cute_sync.h.

  Делает скромную попытку выравнивания memory, чтобы избежать ложного разделения в качестве оптимизации.

  </details>

  **Реализация в заголовке:** [cute_sync.h:1285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-1285) · [LMX adapter: os.lm2:10588](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10588)

  Источник: [cute_sync.h:269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-269) · [LMX adapter: os.lm2:10588](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10588) · [cute_sync.h:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-279) · [LMX adapter: os.lm2:10588](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10588)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_sync.ru.md#method-capi_0f6eb245efb585b9).

  <a id="reading-method-capi_0f6eb245efb585b9"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\cute_threadpool_destroy`](../../docs/core_catalog/bindings/os.lm2#L10880)

  Очищает все ресурсы, созданные из `cute_threadpool_create`.

  **Форма вызова [`cute_threadpool_destroy`](../../docs/core_catalog/bindings/os.lm2#L10880):**

  ```lm2
  os.thread\cute_sync\cute_threadpool_destroy(input_pool)
  ```

  **Реализация в заголовке:** [cute_sync.h:1363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-1363) · [LMX adapter: os.lm2:10875](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10875)

  Источник: [cute_sync.h:299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-299) · [LMX adapter: os.lm2:10875](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10875) · [cute_sync.h:302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-302) · [LMX adapter: os.lm2:10875](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10875)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_sync.ru.md#method-capi_c826adbcc3ff62e6).

  <a id="reading-method-capi_c826adbcc3ff62e6"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\cute_threadpool_kick`](../../docs/core_catalog/bindings/os.lm2#L10886)

  Пробуждает внутренние thread для выполнения задач и немедленно возвращается.

  **Форма вызова [`cute_threadpool_kick`](../../docs/core_catalog/bindings/os.lm2#L10886):**

  ```lm2
  os.thread\cute_sync\cute_threadpool_kick(input_pool)
  ```

  **Реализация в заголовке:** [cute_sync.h:1348](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-1348) · [LMX adapter: os.lm2:10875](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10875)

  Источник: [cute_sync.h:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-294) · [LMX adapter: os.lm2:10875](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10875) · [cute_sync.h:297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-297) · [LMX adapter: os.lm2:10875](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10875)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_sync.ru.md#method-capi_7ca1d6785cfa4b14).

  <a id="reading-method-capi_7ca1d6785cfa4b14"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\cute_threadpool_kick_and_wait`](../../docs/core_catalog/bindings/os.lm2#L10893)

  Пробуждает внутренние thread для выполнения задач и ожидает завершения всех задач перед возвратом. Вызывающий thread поможет выполнить доступные задачи во время ожидания.

  **Форма вызова [`cute_threadpool_kick_and_wait`](../../docs/core_catalog/bindings/os.lm2#L10893):**

  ```lm2
  os.thread\cute_sync\cute_threadpool_kick_and_wait(input_pool)
  ```

  **Реализация в заголовке:** [cute_sync.h:1328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-1328) · [LMX adapter: os.lm2:10875](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10875)

  Источник: [cute_sync.h:288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-288) · [LMX adapter: os.lm2:10875](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10875) · [cute_sync.h:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-292) · [LMX adapter: os.lm2:10875](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10875)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_sync.ru.md#method-capi_892a8321564b6f4c).

  <a id="reading-method-capi_892a8321564b6f4c"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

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

- [`os.thread\CreateProcess`](../../docs/core_catalog/bindings/os.lm2#L12129)

  Создайте новый процесс.

  **Результат:** вновь созданный и запущенный процесс или NULL, если процесс не удалось создать.

  **Форма вызова [`SDL_CreateProcess`](../../docs/core_catalog/bindings/os.lm2#L12129):**

  ```lm2
  os.thread\sdl\CreateProcess(input_args input_pipe_stdio)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Путь к исполняемому файлу указывается в args[0]. args[1..N] — это дополнительные argument, передаваемые в командной строке нового процесса, а список argument должен завершаться NULL, например:

  ```c
  const char *args[] = { "myprogram", "argument", NULL };
  ```

  Установка для pipe_stdio значения true эквивалентна установке для `SDL_PROP_PROCESS_CREATE_STDIN_NUMBER` и `SDL_PROP_PROCESS_CREATE_STDOUT_NUMBER` значения `SDL_PROCESS_STDIO_APP` и позволит использовать SDL_ReadProcess() или SDL_GetProcessInput() и SDL_GetProcessOutput().

  См. SDL_CreateProcessWithProperties() для более подробной информации.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_CreateProcessWithProperties
  са: SDL_GetProcessProperties
  са: SDL_ReadProcess
  са: SDL_GetProcessInput
  са: SDL_GetProcessOutput
  са: SDL_KillProcess
  са: SDL_WaitProcess
  са: SDL_DestroyProcess

  </details>

  **Реализация C:** [SDL_process.c:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fprocess%2FSDL_process.c&lang=ru#line-26)

  Источник: [SDL_process.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_process.h&lang=ru#line-66) · [LMX adapter: os.lm2:12119](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12119) · [SDL_process.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_process.h&lang=ru#line-106) · [LMX adapter: os.lm2:12119](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12119)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_fd0bfabb5834d5df).

  <a id="reading-method-capi_fd0bfabb5834d5df"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`os.thread\CreateProcessWithProperties`](../../docs/core_catalog/bindings/os.lm2#L12025)

  Создайте новый процесс с указанными свойствами.

  **Результат:** вновь созданный и запущенный процесс или NULL, если процесс не удалось создать.

  **Форма вызова [`SDL_CreateProcessWithProperties`](../../docs/core_catalog/bindings/os.lm2#L12025):**

  ```lm2
  os.thread\sdl\CreateProcessWithProperties(input_props)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вот поддерживаемые свойства:

  - `SDL_PROP_PROCESS_CREATE_ARGS_POINTER`: array строк, содержащий программу для запуска, любые argument и pointer NULL, например. константа char
  *args[] = { "myprogram", "argument", NULL }. Это обязательное свойство.
  - `SDL_PROP_PROCESS_CREATE_ENVIRONMENT_POINTER`: pointer SDL_Environment. Если это свойство установлено, это будет вся среда процесса, в противном случае используется текущая среда.
  - `SDL_PROP_PROCESS_CREATE_WORKING_DIRECTORY_STRING`: строка в коде UTF-8 , представляющая рабочий каталог процесса, по умолчанию используется текущий рабочий каталог.
  - `SDL_PROP_PROCESS_CREATE_STDIN_NUMBER`: значение SDL_ProcessIO, описывающее, откуда поступает стандартный ввод для процесса, по умолчанию равно `SDL_PROCESS_STDIO_NULL`.
  - `SDL_PROP_PROCESS_CREATE_STDIN_POINTER`: an. SDL_IOStream pointer, используемый для стандартного ввода, когда для `SDL_PROP_PROCESS_CREATE_STDIN_NUMBER` установлено значение `SDL_PROCESS_STDIO_REDIRECT`.
  - `SDL_PROP_PROCESS_CREATE_STDOUT_NUMBER`: an. Значение SDL_ProcessIO, описывающее, куда идет стандартный вывод процесса, по умолчанию `SDL_PROCESS_STDIO_INHERITED`.
  - `SDL_PROP_PROCESS_CREATE_STDOUT_POINTER`: an. SDL_IOStream pointer, используемый для стандартного вывода, когда для `SDL_PROP_PROCESS_CREATE_STDOUT_NUMBER` установлено значение `SDL_PROCESS_STDIO_REDIRECT`.
  - `SDL_PROP_PROCESS_CREATE_STDERR_NUMBER`: an. Значение SDL_ProcessIO, описывающее, куда переходит стандартная ошибка процесса, по умолчанию `SDL_PROCESS_STDIO_INHERITED`.
  - `SDL_PROP_PROCESS_CREATE_STDERR_POINTER`: an. SDL_IOStream pointer, используемый для стандартной ошибки, когда Для `SDL_PROP_PROCESS_CREATE_STDERR_NUMBER` устанавливается значение `SDL_PROCESS_STDIO_REDIRECT`.
  - `SDL_PROP_PROCESS_CREATE_STDERR_TO_STDOUT_BOOLEAN`: true, если вывод ошибок процесса должен быть перенаправлен в стандартный вывод процесса. Это свойство не имеет никакого эффекта, если установлено `SDL_PROP_PROCESS_CREATE_STDERR_NUMBER`.
  - `SDL_PROP_PROCESS_CREATE_BACKGROUND_BOOLEAN`: true, если процесс должен работать в фоновом режиме. В этом случае ввод и вывод по умолчанию — `SDL_PROCESS_STDIO_NULL`, а код выхода процесса недоступен и всегда будет строкой 0.
  - `SDL_PROP_PROCESS_CREATE_CMDLINE_STRING`: a, содержащей программу для запуска и любые parameter. Эта строка передается непосредственно в `CreateProcess` в Windows и ничего не делает на других платформах. Это свойство важно только в том случае, если вы хотите запускать программы, выполняющие нестандартную обработку командной строки, и в большинстве случаев достаточно использовать `SDL_PROP_PROCESS_CREATE_ARGS_POINTER`.

  На платформах POSIX функции wait() и waitpid(-1, ...) вызывать не следует, и
  SIGCHLD не следует игнорировать или обрабатывать, поскольку это помешает SDL правильно отслеживать lifetime базового процесса. Вместо этого вам следует использовать SDL_WaitProcess().

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_CreateProcess
  са: SDL_GetProcessProperties
  са: SDL_ReadProcess
  са: SDL_GetProcessInput
  са: SDL_GetProcessOutput
  са: SDL_KillProcess
  са: SDL_WaitProcess
  са: SDL_DestroyProcess

  </details>

  **Реализация C:** [SDL_process.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fprocess%2FSDL_process.c&lang=ru#line-45)

  Источник: [SDL_process.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_process.h&lang=ru#line-158) · [LMX adapter: os.lm2:12018](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12018) · [SDL_process.h:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_process.h&lang=ru#line-227) · [LMX adapter: os.lm2:12018](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12018)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_385ed41e633741d3).

  <a id="reading-method-capi_385ed41e633741d3"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`os.thread\DestroyProcess`](../../docs/core_catalog/bindings/os.lm2#L12581)

  Уничтожить ранее созданный object процесса.

  **Форма вызова [`SDL_DestroyProcess`](../../docs/core_catalog/bindings/os.lm2#L12581):**

  ```lm2
  os.thread\sdl\DestroyProcess(input_process)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Обратите внимание, что это не останавливает процесс, а просто уничтожает object SDL, используемый для его отслеживания. Если вы хотите остановить процесс, вам следует использовать SDL_KillProcess().

  thread-safe: эта function не является thread-safe.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_CreateProcess
  са: SDL_CreateProcessWithProperties
  са: SDL_KillProcess

  </details>

  **Реализация C:** [SDL_process.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fprocess%2FSDL_process.c&lang=ru#line-190)

  Источник: [SDL_process.h:416](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_process.h&lang=ru#line-416) · [LMX adapter: os.lm2:12576](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12576) · [SDL_process.h:433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_process.h&lang=ru#line-433) · [LMX adapter: os.lm2:12576](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12576)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d9d41927ec4d19a4).

  <a id="reading-method-capi_d9d41927ec4d19a4"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`os.thread\GetProcessInput`](../../docs/core_catalog/bindings/os.lm2#L12565)

  Получите SDL_IOStream, связанный со стандартным вводом процесса.

  **Результат:** input stream или NULL в случае сбоя; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_GetProcessInput`](../../docs/core_catalog/bindings/os.lm2#L12565):**

  ```lm2
  os.thread\sdl\GetProcessInput(input_process)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Процесс должен быть создан с SDL_CreateProcess() и pipe_stdio, установленными в true, или с SDL_CreateProcessWithProperties() и `SDL_PROP_PROCESS_CREATE_STDIN_NUMBER`, установленными в `SDL_PROCESS_STDIO_APP`.

  Запись в этот stream может вернуть меньше данных, чем ожидалось, если процесс не прочитал входные данные. Он может быть заблокирован в ожидании чтения его вывода, в этом случае вам может потребоваться вызвать SDL_GetProcessOutput() и прочитать вывод параллельно с записью ввода.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_CreateProcess
  са: SDL_CreateProcessWithProperties
  са: SDL_GetProcessOutput

  </details>

  **Реализация C:** [SDL_process.c:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fprocess%2FSDL_process.c&lang=ru#line-119)

  Источник: [SDL_process.h:310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_process.h&lang=ru#line-310) · [LMX adapter: os.lm2:12558](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12558) · [SDL_process.h:334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_process.h&lang=ru#line-334) · [LMX adapter: os.lm2:12558](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12558)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_fb04d02478c31de2).

  <a id="reading-method-capi_fb04d02478c31de2"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`os.thread\GetProcessOutput`](../../docs/core_catalog/bindings/os.lm2#L12572)

  Получите SDL_IOStream, связанный со стандартным выводом процесса.

  **Результат:** output stream или NULL в случае сбоя; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_GetProcessOutput`](../../docs/core_catalog/bindings/os.lm2#L12572):**

  ```lm2
  os.thread\sdl\GetProcessOutput(input_process)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Процесс должен быть создан с SDL_CreateProcess() и pipe_stdio, установленными в true, или с SDL_CreateProcessWithProperties() и `SDL_PROP_PROCESS_CREATE_STDOUT_NUMBER`, установленными в `SDL_PROCESS_STDIO_APP`.

  Чтение из этого stream может вернуть 0, а SDL_GetIOStatus() вернет SDL_IO_STATUS_NOT_READY, если вывод еще не доступен.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_CreateProcess
  са: SDL_CreateProcessWithProperties
  са: SDL_GetProcessInput

  </details>

  **Реализация C:** [SDL_process.c:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fprocess%2FSDL_process.c&lang=ru#line-135)

  Источник: [SDL_process.h:336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_process.h&lang=ru#line-336) · [LMX adapter: os.lm2:12558](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12558) · [SDL_process.h:358](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_process.h&lang=ru#line-358) · [LMX adapter: os.lm2:12558](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12558)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2c62d9bd4545cea2).

  <a id="reading-method-capi_2c62d9bd4545cea2"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`os.thread\GetProcessProperties`](../../docs/core_catalog/bindings/os.lm2#L12554)

  Получите свойства, связанные с процессом.

  **Результат:** допустимое свойство ID в случае успеха или 0 в случае неудачи; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_GetProcessProperties`](../../docs/core_catalog/bindings/os.lm2#L12554):**

  ```lm2
  os.thread\sdl\GetProcessProperties(input_process)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  SDL предоставляет следующие read-only properties:

  - `SDL_PROP_PROCESS_PID_NUMBER`: process ID процесса.
  - `SDL_PROP_PROCESS_STDIN_POINTER`: SDL_IOStream, через который можно
  записывать input процесса, если он создан с
  `SDL_PROP_PROCESS_CREATE_STDIN_NUMBER`, равным `SDL_PROCESS_STDIO_APP`.
  - `SDL_PROP_PROCESS_STDOUT_POINTER`: non-blocking SDL_IOStream, через который
  можно читать output процесса, если он создан с
  `SDL_PROP_PROCESS_CREATE_STDOUT_NUMBER`, равным `SDL_PROCESS_STDIO_APP`.
  - `SDL_PROP_PROCESS_STDERR_POINTER`: non-blocking SDL_IOStream, через который
  можно читать error output процесса, если он создан с
  Для `SDL_PROP_PROCESS_CREATE_STDERR_NUMBER` установлено значение `SDL_PROCESS_STDIO_APP`.
  - `SDL_PROP_PROCESS_BACKGROUND_BOOLEAN`: true, если процесс выполняется в фоновом режиме.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_CreateProcess
  са: SDL_CreateProcessWithProperties

  </details>

  **Реализация C:** [SDL_process.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fprocess%2FSDL_process.c&lang=ru#line-82)

  Источник: [SDL_process.h:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_process.h&lang=ru#line-242) · [LMX adapter: os.lm2:12547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12547) · [SDL_process.h:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_process.h&lang=ru#line-271) · [LMX adapter: os.lm2:12547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12547)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_cd088d382b32750b).

  <a id="reading-method-capi_cd088d382b32750b"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`os.thread\KillProcess`](../../docs/core_catalog/bindings/os.lm2#L12265)

  Остановить процесс.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_KillProcess`](../../docs/core_catalog/bindings/os.lm2#L12265):**

  ```lm2
  os.thread\sdl\KillProcess(input_process input_force)
  ```

  <a id="worked-capi_3e3ff47f2a17bf3c"></a>
  **Пример на LMX · `SDL_KillProcess`**

  Сохраним ответ `KillProcess` и отметим его в счётчике истинных ответов.

  ```lm2
  matches :int 0
  flag :native_bool os.thread\sdl\KillProcess(process force)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  thread-safe: эта function не является thread-safe.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_CreateProcess
  са: SDL_CreateProcessWithProperties
  са: SDL_WaitProcess
  са: SDL_DestroyProcess

  </details>

  **Реализация C:** [SDL_process.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fprocess%2FSDL_process.c&lang=ru#line-151)

  Источник: [SDL_process.h:360](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_process.h&lang=ru#line-360) · [LMX adapter: os.lm2:12254](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12254) · [SDL_process.h:381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_process.h&lang=ru#line-381) · [LMX adapter: os.lm2:12254](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12254)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3e3ff47f2a17bf3c).

  <a id="reading-method-capi_3e3ff47f2a17bf3c"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`os.thread\ReadProcess`](../../docs/core_catalog/bindings/os.lm2#L12297)

  Прочитайте весь вывод процесса.

  **Результат:** данные или NULL в случае сбоя; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_ReadProcess`](../../docs/core_catalog/bindings/os.lm2#L12297):**

  ```lm2
  os.thread\sdl\ReadProcess(input_process input_datasize input_exitcode)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если процесс был создан с включенным вводом-выводом, вы можете использовать эту function для чтения выходных данных. Эта function блокируется до завершения процесса, захватывая весь вывод и предоставляя код завершения процесса.

  Для удобства данные выделяются нулевым byte в конце (оканчивающимся нулем). Этот дополнительный byte не включен в значение, сообщаемое через `datasize`.

  Данные должны быть освобождены с помощью SDL_free().

  thread-safe: эта function не является thread-safe.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_CreateProcess
  са: SDL_CreateProcessWithProperties
  са: SDL_DestroyProcess

  </details>

  **Реализация C:** [SDL_process.c:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fprocess%2FSDL_process.c&lang=ru#line-90)

  Источник: [SDL_process.h:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_process.h&lang=ru#line-279) · [LMX adapter: os.lm2:12286](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12286) · [SDL_process.h:308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_process.h&lang=ru#line-308) · [LMX adapter: os.lm2:12286](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12286)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d762e8cbef3fd974).

  <a id="reading-method-capi_d762e8cbef3fd974"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`os.thread\pool_note_subprocess`](../../docs/core_catalog/bindings/os.lm2#L8691)

  Зарегистрируйте процесс, который будет завершен при выходе из строя пула.

  **Форма вызова [`apr_pool_note_subprocess`](../../docs/core_catalog/bindings/os.lm2#L8691):**

  ```lm2
  os.thread\apr\pool_note_subprocess(input_a input_proc input_how)
  ```

  **Реализация C:** [apr_pools.c:2729](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=ru#line-2729)

  Источник: [apr_thread_proc.h:787](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_proc.h&lang=ru#line-787) · [LMX adapter: os.lm2:8679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-8679) · [apr_thread_proc.h:800](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_proc.h&lang=ru#line-800) · [LMX adapter: os.lm2:8679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-8679)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_64768c8245805e25).

  <a id="reading-method-capi_64768c8245805e25"></a>

  [По теме: Как allocation и lifetime определяют работу с памятью](../read.html?doc=html/reading/memory.ru.md&lang=ru)

- [`os.thread\proc_create`](../../docs/core_catalog/bindings/os.lm2#L8751)

  Создайте новый процесс и выполните новую программу внутри этого процесса.

  **Форма вызова [`apr_proc_create`](../../docs/core_catalog/bindings/os.lm2#L8751):**

  ```lm2
  os.thread\apr\proc_create(input_new_proc input_progname input_args input_env input_attr input_pool)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  примечание: эта function возвращается, не дожидаясь завершения нового процесса; используйте для этого apr_proc_wait.

  </details>

  <details>
  <summary>Реализация C — варианты исходников (5)</summary>

  - [beos/proc.c:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fbeos%2Fproc.c&lang=ru#line-207)
  - [netware/proc.c:309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fnetware%2Fproc.c&lang=ru#line-309)
  - [os2/proc.c:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fos2%2Fproc.c&lang=ru#line-298)
  - [unix/proc.c:344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Funix%2Fproc.c&lang=ru#line-344)
  - [win32/proc.c:448](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fwin32%2Fproc.c&lang=ru#line-448)

  </details>

  Источник: [apr_thread_proc.h:607](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_proc.h&lang=ru#line-607) · [LMX adapter: os.lm2:8733](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-8733) · [apr_thread_proc.h:623](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_proc.h&lang=ru#line-623) · [LMX adapter: os.lm2:8733](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-8733)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_8082b29d759e385d).

  <a id="reading-method-capi_8082b29d759e385d"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`os.thread\proc_detach`](../../docs/core_catalog/bindings/os.lm2#L8548)

  Отсоедините процесс от управляющего терминала.

  **Форма вызова [`apr_proc_detach`](../../docs/core_catalog/bindings/os.lm2#L8548):**

  ```lm2
  os.thread\apr\proc_detach(input_daemonize)
  ```

  **Реализация C — варианты исходников:** [netware/procsup.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fnetware%2Fprocsup.c&lang=ru#line-19) · [os2/proc.c:648](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fos2%2Fproc.c&lang=ru#line-648) · [unix/procsup.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Funix%2Fprocsup.c&lang=ru#line-19) · [win32/proc.c:1147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fwin32%2Fproc.c&lang=ru#line-1147)

  Источник: [apr_thread_proc.h:695](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_proc.h&lang=ru#line-695) · [LMX adapter: os.lm2:8541](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-8541) · [apr_thread_proc.h:701](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_proc.h&lang=ru#line-701) · [LMX adapter: os.lm2:8541](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-8541)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_6393b7e1c6aa72b4).

  <a id="reading-method-capi_6393b7e1c6aa72b4"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`os.thread\proc_fork`](../../docs/core_catalog/bindings/os.lm2#L8793)

  На данный момент это единственный непереносимый вызов в APR. Это выполняет стандартную вилку Unix. возвращает APR_INCHILD для дочернего элемента и APR_INPARENT для родительского элемента или ошибку.

  **Форма вызова [`apr_proc_fork`](../../docs/core_catalog/bindings/os.lm2#L8793):**

  ```lm2
  os.thread\apr\proc_fork(input_proc input_cont)
  ```

  **Реализация C — варианты исходников:** [beos/proc.c:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fbeos%2Fproc.c&lang=ru#line-133) · [netware/proc.c:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fnetware%2Fproc.c&lang=ru#line-221) · [os2/proc.c:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fos2%2Fproc.c&lang=ru#line-222) · [unix/proc.c:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Funix%2Fproc.c&lang=ru#line-219)

  Источник: [apr_thread_proc.h:596](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_proc.h&lang=ru#line-596) · [LMX adapter: os.lm2:8784](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-8784) · [apr_thread_proc.h:604](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_proc.h&lang=ru#line-604) · [LMX adapter: os.lm2:8784](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-8784)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_abfc3e230f98aaba).

  <a id="reading-method-capi_abfc3e230f98aaba"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`os.thread\proc_kill`](../../docs/core_catalog/bindings/os.lm2#L8764)

  Завершить процесс.

  **Форма вызова [`apr_proc_kill`](../../docs/core_catalog/bindings/os.lm2#L8764):**

  ```lm2
  os.thread\apr\proc_kill(input_proc input_sig)
  ```

  **Реализация C — варианты исходников:** [netware/signals.c:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fnetware%2Fsignals.c&lang=ru#line-28) · [unix/signals.c:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Funix%2Fsignals.c&lang=ru#line-35) · [win32/signals.c:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fwin32%2Fsignals.c&lang=ru#line-36)

  Источник: [apr_thread_proc.h:780](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_proc.h&lang=ru#line-780) · [LMX adapter: os.lm2:8756](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-8756) · [apr_thread_proc.h:785](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_proc.h&lang=ru#line-785) · [LMX adapter: os.lm2:8756](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-8756)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_2bdce5611f79d8a4).

  <a id="reading-method-capi_2bdce5611f79d8a4"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`os.thread\proc_other_child_alert`](../../docs/core_catalog/bindings/os.lm2#L8779)

  Сообщите callback обслуживания зарегистрированного другого дочернего процесса о том, что приложение обнаружило событие, например смерть. Пример кода, использующего такое поведение;

  **Форма вызова [`apr_proc_other_child_alert`](../../docs/core_catalog/bindings/os.lm2#L8779):**

  ```lm2
  os.thread\apr\proc_other_child_alert(input_proc input_reason input_status)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  rv = apr_proc_wait_all_procs(&proc, &код выхода, &статус, APR_WAIT, p); if (APR_STATUS_IS_CHILD_DONE(rv)) { \#if APR_HAS_OTHER_CHILD if (apr_proc_other_child_alert(&proc, APR_OC_REASON_DEATH, status) == APR_SUCCESS) { ;  (уже обработано) } else \#endif [... обработка смерти процессов, не являющихся другими дочерними процессами...]

  </details>

  **Реализация C — варианты исходников:** [otherchild.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmisc%2Funix%2Fotherchild.c&lang=ru#line-103) · [otherchild.c:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmisc%2Funix%2Fotherchild.c&lang=ru#line-203)

  Источник: [apr_thread_proc.h:738](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_proc.h&lang=ru#line-738) · [LMX adapter: os.lm2:8769](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-8769) · [apr_thread_proc.h:758](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_proc.h&lang=ru#line-758) · [LMX adapter: os.lm2:8769](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-8769)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_a0f99c20c20ebb3f).

  <a id="reading-method-capi_a0f99c20c20ebb3f"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`os.thread\proc_other_child_refresh`](../../docs/core_catalog/bindings/os.lm2#L8674)

  Протестируйте один конкретный другой дочерний процесс и вызовите callback обслуживания с соответствующим кодом причины, если он все еще работает, или с соответствующим кодом причины, если процесс больше не работоспособен.

  **Форма вызова [`apr_proc_other_child_refresh`](../../docs/core_catalog/bindings/os.lm2#L8674):**

  ```lm2
  os.thread\apr\proc_other_child_refresh(input_ocr input_reason)
  ```

  **Реализация C — варианты исходников:** [otherchild.c:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmisc%2Funix%2Fotherchild.c&lang=ru#line-121) · [otherchild.c:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmisc%2Funix%2Fotherchild.c&lang=ru#line-210)

  Источник: [apr_thread_proc.h:762](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_proc.h&lang=ru#line-762) · [LMX adapter: os.lm2:8666](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-8666) · [apr_thread_proc.h:769](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_proc.h&lang=ru#line-769) · [LMX adapter: os.lm2:8666](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-8666)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_b8a86d42524ca2eb).

  <a id="reading-method-capi_b8a86d42524ca2eb"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`os.thread\proc_other_child_refresh_all`](../../docs/core_catalog/bindings/os.lm2#L8558)

  Протестируйте все зарегистрированные другие дочерние процессы и вызовите callback обслуживания с соответствующим кодом причины, если он все еще работает, или соответствующим кодом причины, если процесс больше не работоспособен.

  **Форма вызова [`apr_proc_other_child_refresh_all`](../../docs/core_catalog/bindings/os.lm2#L8558):**

  ```lm2
  os.thread\apr\proc_other_child_refresh_all(input_reason)
  ```

  **Реализация C — варианты исходников:** [otherchild.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmisc%2Funix%2Fotherchild.c&lang=ru#line-179) · [otherchild.c:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmisc%2Funix%2Fotherchild.c&lang=ru#line-216)

  Источник: [apr_thread_proc.h:772](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_proc.h&lang=ru#line-772) · [LMX adapter: os.lm2:8552](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-8552) · [apr_thread_proc.h:778](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_proc.h&lang=ru#line-778) · [LMX adapter: os.lm2:8552](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-8552)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_2bdb404b47081028).

  <a id="reading-method-capi_2bdb404b47081028"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`os.thread\proc_other_child_register`](../../docs/core_catalog/bindings/os.lm2#L8728)

  Зарегистрируйте other_child — дочерний элемент, связанный с зарегистрированным callback обслуживания. Этот callback вызывается, когда процесс умирает, отключается или исчезает. write_fd дублирует stream proc->out, он действительно избыточен и должен быть заменен в APR 1.0 API  битовым флагом того, какие handle proc->in/out/err должны быть проверены на работоспособность. ни одна платформа в настоящее время не проверяет работоспособность каналов.

  **Форма вызова [`apr_proc_other_child_register`](../../docs/core_catalog/bindings/os.lm2#L8728):**

  ```lm2
  os.thread\apr\proc_other_child_register(input_proc input_maintenance input_data input_write_fd input_p)
  ```

  **Реализация C — варианты исходников:** [otherchild.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmisc%2Funix%2Fotherchild.c&lang=ru#line-55) · [otherchild.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmisc%2Funix%2Fotherchild.c&lang=ru#line-191)

  Источник: [apr_thread_proc.h:703](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_proc.h&lang=ru#line-703) · [LMX adapter: os.lm2:8710](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-8710) · [apr_thread_proc.h:720](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_proc.h&lang=ru#line-720) · [LMX adapter: os.lm2:8710](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-8710)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_9e25d0cf0feb594e).

  <a id="reading-method-capi_9e25d0cf0feb594e"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`os.thread\proc_other_child_unregister`](../../docs/core_catalog/bindings/os.lm2#L9594)

  Прекратите наблюдать за указанным другим ребенком.

  **Форма вызова [`apr_proc_other_child_unregister`](../../docs/core_catalog/bindings/os.lm2#L9594):**

  ```lm2
  os.thread\apr\proc_other_child_unregister(input_data)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  предупреждение: поскольку это может быть вызвано function обслуживания во время сканирования списка other_children, все сканеры должны защитить себя, загрузив ocr->next перед вызовом любой function обслуживания.

  </details>

  **Реализация C — варианты исходников:** [otherchild.c:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmisc%2Funix%2Fotherchild.c&lang=ru#line-86) · [otherchild.c:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmisc%2Funix%2Fotherchild.c&lang=ru#line-198)

  Источник: [apr_thread_proc.h:727](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_proc.h&lang=ru#line-727) · [LMX adapter: os.lm2:9589](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-9589) · [apr_thread_proc.h:736](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_proc.h&lang=ru#line-736) · [LMX adapter: os.lm2:9589](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-9589)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_6e5a622c84fbf213).

  <a id="reading-method-capi_6e5a622c84fbf213"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`os.thread\proc_wait`](../../docs/core_catalog/bindings/os.lm2#L8815)

  Подождите, пока дочерний процесс завершится. Статус дочернего процесса указан в коде возврата этого процесса. Это один из:

  **Форма вызова [`apr_proc_wait`](../../docs/core_catalog/bindings/os.lm2#L8815):**

  ```lm2
  os.thread\apr\proc_wait(input_proc input_exitcode input_exitwhy input_waithow)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  APR_CHILD_DONE — дочерний элемент больше не работает.
  APR_CHILD_NOTDONE -- дочерний элемент все еще работает.

  </details>

  <details>
  <summary>Реализация C — варианты исходников (5)</summary>

  - [beos/proc.c:299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fbeos%2Fproc.c&lang=ru#line-299)
  - [netware/proc.c:390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fnetware%2Fproc.c&lang=ru#line-390)
  - [os2/proc.c:627](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fos2%2Fproc.c&lang=ru#line-627)
  - [unix/proc.c:622](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Funix%2Fproc.c&lang=ru#line-622)
  - [win32/proc.c:1118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fwin32%2Fproc.c&lang=ru#line-1118)

  </details>

  Источник: [apr_thread_proc.h:630](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_proc.h&lang=ru#line-630) · [LMX adapter: os.lm2:8798](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-8798) · [apr_thread_proc.h:656](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_proc.h&lang=ru#line-656) · [LMX adapter: os.lm2:8798](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-8798)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_d68365ba7ac6d9cc).

  <a id="reading-method-capi_d68365ba7ac6d9cc"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`os.thread\proc_wait_all_procs`](../../docs/core_catalog/bindings/os.lm2#L8840)

  Подождите, пока любой текущий дочерний процесс завершится, и верните информацию об этом дочернем процессе. Передача proc как *proc, а не **proc была странным выбором для некоторых платформ... к этому следует вернуться в 1.0.

  **Форма вызова [`apr_proc_wait_all_procs`](../../docs/core_catalog/bindings/os.lm2#L8840):**

  ```lm2
  os.thread\apr\proc_wait_all_procs(input_proc input_exitcode input_exitwhy input_waithow input_p)
  ```

  <details>
  <summary>Реализация C — варианты исходников (5)</summary>

  - [beos/proc.c:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fbeos%2Fproc.c&lang=ru#line-289)
  - [netware/proc.c:380](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fnetware%2Fproc.c&lang=ru#line-380)
  - [os2/proc.c:602](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fos2%2Fproc.c&lang=ru#line-602)
  - [unix/proc.c:612](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Funix%2Fproc.c&lang=ru#line-612)
  - [win32/proc.c:992](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fwin32%2Fproc.c&lang=ru#line-992)

  </details>

  Источник: [apr_thread_proc.h:660](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_proc.h&lang=ru#line-660) · [LMX adapter: os.lm2:8820](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-8820) · [apr_thread_proc.h:686](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_proc.h&lang=ru#line-686) · [LMX adapter: os.lm2:8820](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-8820)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_98595f99f92a2c81).

  <a id="reading-method-capi_98595f99f92a2c81"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`os.thread\procattr_addrspace_set`](../../docs/core_catalog/bindings/os.lm2#L8869)

  Определите, должен ли дочерний элемент начинать работу в собственном address space или использовать текущее address space своего родителя.

  **Форма вызова [`apr_procattr_addrspace_set`](../../docs/core_catalog/bindings/os.lm2#L8869):**

  ```lm2
  os.thread\apr\procattr_addrspace_set(input_attr input_addrspace)
  ```

  <details>
  <summary>Реализация C — варианты исходников (5)</summary>

  - [beos/proc.c:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fbeos%2Fproc.c&lang=ru#line-200)
  - [netware/proc.c:302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fnetware%2Fproc.c&lang=ru#line-302)
  - [os2/proc.c:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fos2%2Fproc.c&lang=ru#line-289)
  - [unix/proc.c:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Funix%2Fproc.c&lang=ru#line-307)
  - [win32/proc.c:400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fwin32%2Fproc.c&lang=ru#line-400)

  </details>

  Источник: [apr_thread_proc.h:552](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_proc.h&lang=ru#line-552) · [LMX adapter: os.lm2:8860](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-8860) · [apr_thread_proc.h:559](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_proc.h&lang=ru#line-559) · [LMX adapter: os.lm2:8860](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-8860)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_c5a55bd9366b6a6a).

  <a id="reading-method-capi_c5a55bd9366b6a6a"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`os.thread\procattr_child_err_set`](../../docs/core_catalog/bindings/os.lm2#L9385)

  Установите для значений child_err и parent_err существующие значения apr_file_t. Это не обязательная function инициализатора. Это полезно, если вы уже открыли канал (или несколько файлов), который хотите использовать, возможно, постоянно при нескольких вызовах процесса, например файл журнала. Обратите внимание, что вызов этой function с двумя файлами NULL на некоторых платформах создает канал APR_FULL_BLOCK, но такое поведение не является переносимым и не поддерживается. Вместо этого для простых труб см. apr_procattr_io_set.

  **Форма вызова [`apr_procattr_child_err_set`](../../docs/core_catalog/bindings/os.lm2#L9385):**

  ```lm2
  os.thread\apr\procattr_child_err_set(input_attr input_child_err input_parent_err)
  ```

  <details>
  <summary>Реализация C — варианты исходников (5)</summary>

  - [beos/proc.c:401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fbeos%2Fproc.c&lang=ru#line-401)
  - [netware/proc.c:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fnetware%2Fproc.c&lang=ru#line-170)
  - [os2/proc.c:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fos2%2Fproc.c&lang=ru#line-171)
  - [unix/proc.c:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Funix%2Fproc.c&lang=ru#line-161)
  - [win32/proc.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fwin32%2Fproc.c&lang=ru#line-179)

  </details>

  Источник: [apr_thread_proc.h:456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_proc.h&lang=ru#line-456) · [LMX adapter: os.lm2:9373](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-9373) · [apr_thread_proc.h:469](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_proc.h&lang=ru#line-469) · [LMX adapter: os.lm2:9373](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-9373)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_74302cb3fcc9cad2).

  <a id="reading-method-capi_74302cb3fcc9cad2"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`os.thread\procattr_child_errfn_set`](../../docs/core_catalog/bindings/os.lm2#L8984)

  Укажите function ошибки, которая будет вызываться в дочернем процессе, если APR обнаружит ошибку в дочернем процессе перед запуском указанной программы. В настоящее время он будет вызываться только из apr_proc_create() на платформах, где используется fork(). Он никогда не будет вызываться на других платформах, на этих платформах apr_proc_create() вернет ошибку в родительском процессе, а не вызовет callback в теперь разветвленном дочернем процессе.

  **Форма вызова [`apr_procattr_child_errfn_set`](../../docs/core_catalog/bindings/os.lm2#L8984):**

  ```lm2
  os.thread\apr\procattr_child_errfn_set(input_attr input_errfn)
  ```

  <details>
  <summary>Реализация C — варианты исходников (5)</summary>

  - [beos/proc.c:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fbeos%2Fproc.c&lang=ru#line-186)
  - [netware/proc.c:288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fnetware%2Fproc.c&lang=ru#line-288)
  - [os2/proc.c:273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fos2%2Fproc.c&lang=ru#line-273)
  - [unix/proc.c:293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Funix%2Fproc.c&lang=ru#line-293)
  - [win32/proc.c:386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fwin32%2Fproc.c&lang=ru#line-386)

  </details>

  Источник: [apr_thread_proc.h:523](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_proc.h&lang=ru#line-523) · [LMX adapter: os.lm2:8973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-8973) · [apr_thread_proc.h:534](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_proc.h&lang=ru#line-534) · [LMX adapter: os.lm2:8973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-8973)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_49dc93b444814606).

  <a id="reading-method-capi_49dc93b444814606"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`os.thread\procattr_child_in_set`](../../docs/core_catalog/bindings/os.lm2#L9401)

  Установите для значений child_in и/или parent_in существующие значения apr_file_t.

  **Форма вызова [`apr_procattr_child_in_set`](../../docs/core_catalog/bindings/os.lm2#L9401):**

  ```lm2
  os.thread\apr\procattr_child_in_set(input_attr input_child_in input_parent_in)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Установите для значений child_in и/или parent_in существующие значения apr_file_t. Это не обязательная function инициализатора. Это полезно, если вы уже открыли канал (или несколько файлов), который хотите использовать, возможно, постоянно при нескольких вызовах процесса, например файл журнала. Вы можете сэкономить некоторые дополнительные вызовы function, не создавая собственный канал, поскольку при этом он создается для вас в пространстве процесса. Обратите внимание, что вызов этой function с двумя файлами NULL на некоторых платформах создает канал APR_FULL_BLOCK, но такое поведение не является переносимым и не поддерживается. Вместо этого для простых труб см. apr_procattr_io_set.

  </details>

  <details>
  <summary>Реализация C — варианты исходников (5)</summary>

  - [beos/proc.c:345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fbeos%2Fproc.c&lang=ru#line-345)
  - [netware/proc.c:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fnetware%2Fproc.c&lang=ru#line-110)
  - [os2/proc.c:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fos2%2Fproc.c&lang=ru#line-113)
  - [unix/proc.c:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Funix%2Fproc.c&lang=ru#line-93)
  - [win32/proc.c:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fwin32%2Fproc.c&lang=ru#line-127)

  </details>

  Источник: [apr_thread_proc.h:420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_proc.h&lang=ru#line-420) · [LMX adapter: os.lm2:9389](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-9389) · [apr_thread_proc.h:435](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_proc.h&lang=ru#line-435) · [LMX adapter: os.lm2:9389](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-9389)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_aaa739b070aad5d0).

  <a id="reading-method-capi_aaa739b070aad5d0"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`os.thread\procattr_child_out_set`](../../docs/core_catalog/bindings/os.lm2#L9417)

  Установите для значений child_out и parent_out существующие значения apr_file_t. Это не обязательная function инициализатора. Это полезно, если вы уже открыли канал (или несколько файлов), который хотите использовать, возможно, постоянно при нескольких вызовах процесса, например файл журнала. Обратите внимание, что вызов этой function с двумя файлами NULL на некоторых платформах создает канал APR_FULL_BLOCK, но такое поведение не является переносимым и не поддерживается. Вместо этого для простых труб см. apr_procattr_io_set.

  **Форма вызова [`apr_procattr_child_out_set`](../../docs/core_catalog/bindings/os.lm2#L9417):**

  ```lm2
  os.thread\apr\procattr_child_out_set(input_attr input_child_out input_parent_out)
  ```

  <details>
  <summary>Реализация C — варианты исходников (5)</summary>

  - [beos/proc.c:373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fbeos%2Fproc.c&lang=ru#line-373)
  - [netware/proc.c:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fnetware%2Fproc.c&lang=ru#line-140)
  - [os2/proc.c:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fos2%2Fproc.c&lang=ru#line-142)
  - [unix/proc.c:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Funix%2Fproc.c&lang=ru#line-127)
  - [win32/proc.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fwin32%2Fproc.c&lang=ru#line-153)

  </details>

  Источник: [apr_thread_proc.h:439](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_proc.h&lang=ru#line-439) · [LMX adapter: os.lm2:9405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-9405) · [apr_thread_proc.h:452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_proc.h&lang=ru#line-452) · [LMX adapter: os.lm2:9405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-9405)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_0a5385c48d26640d).

  <a id="reading-method-capi_0a5385c48d26640d"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`os.thread\procattr_cmdtype_set`](../../docs/core_catalog/bindings/os.lm2#L8855)

  Установите type команды, которую будет вызывать дочерний процесс.

  **Форма вызова [`apr_procattr_cmdtype_set`](../../docs/core_catalog/bindings/os.lm2#L8855):**

  ```lm2
  os.thread\apr\procattr_cmdtype_set(input_attr input_cmd)
  ```

  <details>
  <summary>Реализация C — варианты исходников (5)</summary>

  - [beos/proc.c:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fbeos%2Fproc.c&lang=ru#line-120)
  - [netware/proc.c:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fnetware%2Fproc.c&lang=ru#line-207)
  - [os2/proc.c:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fos2%2Fproc.c&lang=ru#line-209)
  - [unix/proc.c:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Funix%2Fproc.c&lang=ru#line-205)
  - [win32/proc.c:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fwin32%2Fproc.c&lang=ru#line-215)

  </details>

  Источник: [apr_thread_proc.h:483](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_proc.h&lang=ru#line-483) · [LMX adapter: os.lm2:8845](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-8845) · [apr_thread_proc.h:494](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_proc.h&lang=ru#line-494) · [LMX adapter: os.lm2:8845](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-8845)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_269e91fef18b4dbb).

  <a id="reading-method-capi_269e91fef18b4dbb"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`os.thread\procattr_create`](../../docs/core_catalog/bindings/os.lm2#L9265)

  Создайте и инициализируйте новую переменную procattr.

  **Форма вызова [`apr_procattr_create`](../../docs/core_catalog/bindings/os.lm2#L9265):**

  ```lm2
  os.thread\apr\procattr_create(input_new_attr input_cont)
  ```

  <details>
  <summary>Реализация C — варианты исходников (5)</summary>

  - [beos/proc.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fbeos%2Fproc.c&lang=ru#line-31)
  - [netware/proc.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fnetware%2Fproc.c&lang=ru#line-43)
  - [os2/proc.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fos2%2Fproc.c&lang=ru#line-42)
  - [unix/proc.c:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Funix%2Fproc.c&lang=ru#line-28)
  - [win32/proc.c:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fwin32%2Fproc.c&lang=ru#line-68)

  </details>

  Источник: [apr_thread_proc.h:394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_proc.h&lang=ru#line-394) · [LMX adapter: os.lm2:9257](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-9257) · [apr_thread_proc.h:399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_proc.h&lang=ru#line-399) · [LMX adapter: os.lm2:9257](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-9257)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_73c23d7931ea7f08).

  <a id="reading-method-capi_73c23d7931ea7f08"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`os.thread\procattr_detach_set`](../../docs/core_catalog/bindings/os.lm2#L8897)

  Определите, следует ли ребенку начинать в отсоединенном состоянии.

  **Форма вызова [`apr_procattr_detach_set`](../../docs/core_catalog/bindings/os.lm2#L8897):**

  ```lm2
  os.thread\apr\procattr_detach_set(input_attr input_detach)
  ```

  <details>
  <summary>Реализация C — варианты исходников (5)</summary>

  - [beos/proc.c:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fbeos%2Fproc.c&lang=ru#line-127)
  - [netware/proc.c:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fnetware%2Fproc.c&lang=ru#line-214)
  - [os2/proc.c:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fos2%2Fproc.c&lang=ru#line-216)
  - [unix/proc.c:212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Funix%2Fproc.c&lang=ru#line-212)
  - [win32/proc.c:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fwin32%2Fproc.c&lang=ru#line-222)

  </details>

  Источник: [apr_thread_proc.h:497](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_proc.h&lang=ru#line-497) · [LMX adapter: os.lm2:8889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-8889) · [apr_thread_proc.h:502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_proc.h&lang=ru#line-502) · [LMX adapter: os.lm2:8889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-8889)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_04d669c849cce5ce).

  <a id="reading-method-capi_04d669c849cce5ce"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`os.thread\procattr_dir_set`](../../docs/core_catalog/bindings/os.lm2#L8941)

  Установите, в каком каталоге должен начать выполнение дочерний процесс.

  **Форма вызова [`apr_procattr_dir_set`](../../docs/core_catalog/bindings/os.lm2#L8941):**

  ```lm2
  os.thread\apr\procattr_dir_set(input_attr input_dir)
  ```

  <details>
  <summary>Реализация C — варианты исходников (5)</summary>

  - [beos/proc.c:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fbeos%2Fproc.c&lang=ru#line-102)
  - [netware/proc.c:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fnetware%2Fproc.c&lang=ru#line-200)
  - [os2/proc.c:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fos2%2Fproc.c&lang=ru#line-200)
  - [unix/proc.c:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Funix%2Fproc.c&lang=ru#line-194)
  - [win32/proc.c:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fwin32%2Fproc.c&lang=ru#line-205)

  </details>

  Источник: [apr_thread_proc.h:473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_proc.h&lang=ru#line-473) · [LMX adapter: os.lm2:8932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-8932) · [apr_thread_proc.h:480](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_proc.h&lang=ru#line-480) · [LMX adapter: os.lm2:8932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-8932)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_a599a995339db2c0).

  <a id="reading-method-capi_a599a995339db2c0"></a>

  [По теме: Как path, file handle и filesystem связывают имя с хранилищем](../read.html?doc=html/reading/files-paths.ru.md&lang=ru)

- [`os.thread\procattr_error_check_set`](../../docs/core_catalog/bindings/os.lm2#L8885)

  Укажите, что apr_proc_create() должен делать все возможное, чтобы сообщать об ошибках вызывающей стороне apr_proc_create(), а не выяснять это у дочернего процесса. Этот flag влияет только на apr_proc_create() на платформах, где используется fork(). Это приводит к дополнительным издержкам в вызывающем процессе, но может помочь приложению более корректно обрабатывать такие ошибки.

  **Форма вызова [`apr_procattr_error_check_set`](../../docs/core_catalog/bindings/os.lm2#L8885):**

  ```lm2
  os.thread\apr\procattr_error_check_set(input_attr input_chk)
  ```

  <details>
  <summary>Реализация C — варианты исходников (5)</summary>

  - [beos/proc.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fbeos%2Fproc.c&lang=ru#line-193)
  - [netware/proc.c:295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fnetware%2Fproc.c&lang=ru#line-295)
  - [os2/proc.c:282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fos2%2Fproc.c&lang=ru#line-282)
  - [unix/proc.c:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Funix%2Fproc.c&lang=ru#line-300)
  - [win32/proc.c:393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fwin32%2Fproc.c&lang=ru#line-393)

  </details>

  Источник: [apr_thread_proc.h:537](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_proc.h&lang=ru#line-537) · [LMX adapter: os.lm2:8873](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-8873) · [apr_thread_proc.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_proc.h&lang=ru#line-549) · [LMX adapter: os.lm2:8873](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-8873)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_5f97ecd763560aac).

  <a id="reading-method-capi_5f97ecd763560aac"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`os.thread\procattr_group_set`](../../docs/core_catalog/bindings/os.lm2#L8953)

  Установите группу, используемую для запуска процесса

  **Форма вызова [`apr_procattr_group_set`](../../docs/core_catalog/bindings/os.lm2#L8953):**

  ```lm2
  os.thread\apr\procattr_group_set(input_attr input_groupname)
  ```

  <details>
  <summary>Реализация C — варианты исходников (5)</summary>

  - [beos/proc.c:442](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fbeos%2Fproc.c&lang=ru#line-442)
  - [netware/proc.c:502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fnetware%2Fproc.c&lang=ru#line-502)
  - [os2/proc.c:660](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fos2%2Fproc.c&lang=ru#line-660)
  - [unix/proc.c:334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Funix%2Fproc.c&lang=ru#line-334)
  - [win32/proc.c:337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fwin32%2Fproc.c&lang=ru#line-337)

  </details>

  Источник: [apr_thread_proc.h:574](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_proc.h&lang=ru#line-574) · [LMX adapter: os.lm2:8945](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-8945) · [apr_thread_proc.h:579](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_proc.h&lang=ru#line-579) · [LMX adapter: os.lm2:8945](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-8945)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_929599908ab0d436).

  <a id="reading-method-capi_929599908ab0d436"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`os.thread\procattr_io_set`](../../docs/core_catalog/bindings/os.lm2#L8912)

  Определите, должны ли какие-либо из stdin, stdout или stderr быть связаны с каналами при запуске дочернего процесса.

  **Форма вызова [`apr_procattr_io_set`](../../docs/core_catalog/bindings/os.lm2#L8912):**

  ```lm2
  os.thread\apr\procattr_io_set(input_attr input_in input_out input_err)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. Если APR_NO_PIPE, специального канала не будет, дочерний элемент наследует соответствующий stream stdio родителя.  Если указан APR_NO_FILE, соответствующий stream закрывается в дочернем элементе (и будет INVALID_HANDLE_VALUE при проверке в Win32). Это может иметь неприятные побочные эффекты, поскольку следующий файл, открытый в дочернем элементе в Unix, попадет в слот fd stream stdio!

  </details>

  <details>
  <summary>Реализация C — варианты исходников (5)</summary>

  - [beos/proc.c:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fbeos%2Fproc.c&lang=ru#line-52)
  - [netware/proc.c:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fnetware%2Fproc.c&lang=ru#line-59)
  - [os2/proc.c:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fos2%2Fproc.c&lang=ru#line-63)
  - [unix/proc.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Funix%2Fproc.c&lang=ru#line-42)
  - [win32/proc.c:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fwin32%2Fproc.c&lang=ru#line-77)

  </details>

  Источник: [apr_thread_proc.h:402](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_proc.h&lang=ru#line-402) · [LMX adapter: os.lm2:8902](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-8902) · [apr_thread_proc.h:416](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_proc.h&lang=ru#line-416) · [LMX adapter: os.lm2:8902](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-8902)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_2aca5ad89811b014).

  <a id="reading-method-capi_2aca5ad89811b014"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`os.thread\procattr_limit_set`](../../docs/core_catalog/bindings/os.lm2#L8927)

  Установите ограничения использования ресурсов при запуске нового процесса.

  **Форма вызова [`apr_procattr_limit_set`](../../docs/core_catalog/bindings/os.lm2#L8927):**

  ```lm2
  os.thread\apr\procattr_limit_set(input_attr input_what input_limit)
  ```

  **Реализация C — варианты исходников:** [beos/proc.c:429](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fbeos%2Fproc.c&lang=ru#line-429) · [netware/proc.c:452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fnetware%2Fproc.c&lang=ru#line-452) · [unix/proc.c:681](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Funix%2Fproc.c&lang=ru#line-681)

  Источник: [apr_thread_proc.h:506](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_proc.h&lang=ru#line-506) · [LMX adapter: os.lm2:8917](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-8917) · [apr_thread_proc.h:518](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_proc.h&lang=ru#line-518) · [LMX adapter: os.lm2:8917](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-8917)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_7dfe5d7c867548fd).

  <a id="reading-method-capi_7dfe5d7c867548fd"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`os.thread\procattr_perms_set_register`](../../docs/core_catalog/bindings/os.lm2#L9001)

  Регистрация function установки разрешений

  **Форма вызова [`apr_procattr_perms_set_register`](../../docs/core_catalog/bindings/os.lm2#L9001):**

  ```lm2
  os.thread\apr\procattr_perms_set_register(input_attr input_perms_set_fn input_data input_perms)
  ```

  <details>
  <summary>Реализация C — варианты исходников (5)</summary>

  - [beos/proc.c:448](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fbeos%2Fproc.c&lang=ru#line-448)
  - [netware/proc.c:509](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fnetware%2Fproc.c&lang=ru#line-509)
  - [os2/proc.c:666](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fos2%2Fproc.c&lang=ru#line-666)
  - [unix/proc.c:724](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Funix%2Fproc.c&lang=ru#line-724)
  - [win32/proc.c:1152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fwin32%2Fproc.c&lang=ru#line-1152)

  </details>

  Источник: [apr_thread_proc.h:583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_proc.h&lang=ru#line-583) · [LMX adapter: os.lm2:8989](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-8989) · [apr_thread_proc.h:590](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_proc.h&lang=ru#line-590) · [LMX adapter: os.lm2:8989](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-8989)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_fdfc8af80a29aed3).

  <a id="reading-method-capi_fdfc8af80a29aed3"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`os.thread\procattr_user_set`](../../docs/core_catalog/bindings/os.lm2#L8968)

  Установите имя пользователя, используемое для запуска процесса

  **Форма вызова [`apr_procattr_user_set`](../../docs/core_catalog/bindings/os.lm2#L8968):**

  ```lm2
  os.thread\apr\procattr_user_set(input_attr input_username input_password)
  ```

  <details>
  <summary>Реализация C — варианты исходников (5)</summary>

  - [beos/proc.c:435](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fbeos%2Fproc.c&lang=ru#line-435)
  - [netware/proc.c:494](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fnetware%2Fproc.c&lang=ru#line-494)
  - [os2/proc.c:653](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fos2%2Fproc.c&lang=ru#line-653)
  - [unix/proc.c:314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Funix%2Fproc.c&lang=ru#line-314)
  - [win32/proc.c:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fwin32%2Fproc.c&lang=ru#line-240)

  </details>

  Источник: [apr_thread_proc.h:562](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_proc.h&lang=ru#line-562) · [LMX adapter: os.lm2:8958](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-8958) · [apr_thread_proc.h:570](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_proc.h&lang=ru#line-570) · [LMX adapter: os.lm2:8958](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-8958)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_6b2dc9fc33ec48df).

  <a id="reading-method-capi_6b2dc9fc33ec48df"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`os.thread\proc_mutex_child_init`](../../docs/core_catalog/bindings/os.lm2#L9252)

  Повторно откройте mutex в дочернем процессе. Эту function необходимо вызывать для обеспечения переносимости, даже если базовый механизм lock этого не требует.

  **Форма вызова [`apr_proc_mutex_child_init`](../../docs/core_catalog/bindings/os.lm2#L9252):**

  ```lm2
  os.thread\apr\proc_mutex_child_init(input_mutex input_fname input_pool)
  ```

  <details>
  <summary>Реализация C — варианты исходников (5)</summary>

  - [beos/proc_mutex.c:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fbeos%2Fproc_mutex.c&lang=ru#line-74)
  - [netware/proc_mutex.c:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fnetware%2Fproc_mutex.c&lang=ru#line-54)
  - [os2/proc_mutex.c:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fos2%2Fproc_mutex.c&lang=ru#line-110)
  - [unix/proc_mutex.c:1568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Funix%2Fproc_mutex.c&lang=ru#line-1568)
  - [win32/proc_mutex.c:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fwin32%2Fproc_mutex.c&lang=ru#line-87)

  </details>

  Источник: [apr_proc_mutex.h:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_proc_mutex.h&lang=ru#line-87) · [LMX adapter: os.lm2:9239](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-9239) · [apr_proc_mutex.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_proc_mutex.h&lang=ru#line-98) · [LMX adapter: os.lm2:9239](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-9239)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_a228df205062c310).

  <a id="reading-method-capi_a228df205062c310"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\proc_mutex_cleanup`](../../docs/core_catalog/bindings/os.lm2#L9604)

  Уничтожьте mutex и освободите memory, связанную с lock.

  **Форма вызова [`apr_proc_mutex_cleanup`](../../docs/core_catalog/bindings/os.lm2#L9604):**

  ```lm2
  os.thread\apr\proc_mutex_cleanup(input_mutex)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. Эта function обычно используется для прекращения очистки уже созданного mutex.

  </details>

  <details>
  <summary>Реализация C — варианты исходников (5)</summary>

  - [beos/proc_mutex.c:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fbeos%2Fproc_mutex.c&lang=ru#line-158)
  - [netware/proc_mutex.c:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fnetware%2Fproc_mutex.c&lang=ru#line-90)
  - [os2/proc_mutex.c:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fos2%2Fproc_mutex.c&lang=ru#line-52)
  - [unix/proc_mutex.c:1600](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Funix%2Fproc_mutex.c&lang=ru#line-1600)
  - [win32/proc_mutex.c:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fwin32%2Fproc_mutex.c&lang=ru#line-219)

  </details>

  Источник: [apr_proc_mutex.h:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_proc_mutex.h&lang=ru#line-141) · [LMX adapter: os.lm2:9598](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-9598) · [apr_proc_mutex.h:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_proc_mutex.h&lang=ru#line-147) · [LMX adapter: os.lm2:9598](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-9598)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_4dac23351169cce9).

  <a id="reading-method-capi_4dac23351169cce9"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\proc_mutex_create`](../../docs/core_catalog/bindings/os.lm2#L9234)

  Создайте и инициализируйте mutex, который можно использовать для синхронизации процессов.

  **Форма вызова [`apr_proc_mutex_create`](../../docs/core_catalog/bindings/os.lm2#L9234):**

  ```lm2
  os.thread\apr\proc_mutex_create(input_mutex input_fname input_mech input_pool)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  см.: apr_lockmech_e
  предупреждение: проверьте, что APR_HAS_foo_SERIALIZE определяет, поддерживает ли платформа APR_LOCK_foo.  Портативным является только APR_LOCK_DEFAULT.

  </details>

  <details>
  <summary>Реализация C — варианты исходников (5)</summary>

  - [beos/proc_mutex.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fbeos%2Fproc_mutex.c&lang=ru#line-42)
  - [netware/proc_mutex.c:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fnetware%2Fproc_mutex.c&lang=ru#line-23)
  - [os2/proc_mutex.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fos2%2Fproc_mutex.c&lang=ru#line-79)
  - [unix/proc_mutex.c:1550](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Funix%2Fproc_mutex.c&lang=ru#line-1550)
  - [win32/proc_mutex.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fwin32%2Fproc_mutex.c&lang=ru#line-38)

  </details>

  Источник: [apr_proc_mutex.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_proc_mutex.h&lang=ru#line-61) · [LMX adapter: os.lm2:9219](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-9219) · [apr_proc_mutex.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_proc_mutex.h&lang=ru#line-82) · [LMX adapter: os.lm2:9219](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-9219)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_c08bfc73b1d4dd26).

  <a id="reading-method-capi_c08bfc73b1d4dd26"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\proc_mutex_defname`](../../docs/core_catalog/bindings/os.lm2#L9576)

  Отображение имени mutex по умолчанию: APR_LOCK_DEFAULT.

  **Форма вызова [`apr_proc_mutex_defname`](../../docs/core_catalog/bindings/os.lm2#L9576):**

  ```lm2
  os.thread\apr\proc_mutex_defname()
  ```

  <details>
  <summary>Реализация C — варианты исходников (5)</summary>

  - [beos/proc_mutex.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fbeos%2Fproc_mutex.c&lang=ru#line-179)
  - [netware/proc_mutex.c:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fnetware%2Fproc_mutex.c&lang=ru#line-117)
  - [os2/proc_mutex.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fos2%2Fproc_mutex.c&lang=ru#line-73)
  - [unix/proc_mutex.c:1522](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Funix%2Fproc_mutex.c&lang=ru#line-1522)
  - [win32/proc_mutex.c:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fwin32%2Fproc_mutex.c&lang=ru#line-239)

  </details>

  Источник: [apr_proc_mutex.h:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_proc_mutex.h&lang=ru#line-170) · [LMX adapter: os.lm2:9570](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-9570) · [apr_proc_mutex.h:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_proc_mutex.h&lang=ru#line-173) · [LMX adapter: os.lm2:9570](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-9570)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_0d736cb8fc874bcc).

  <a id="reading-method-capi_0d736cb8fc874bcc"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\proc_mutex_destroy`](../../docs/core_catalog/bindings/os.lm2#L9707)

  Уничтожьте mutex и освободите memory, связанную с lock.

  **Форма вызова [`apr_proc_mutex_destroy`](../../docs/core_catalog/bindings/os.lm2#L9707):**

  ```lm2
  os.thread\apr\proc_mutex_destroy(input_mutex)
  ```

  <details>
  <summary>Реализация C — варианты исходников (5)</summary>

  - [beos/proc_mutex.c:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fbeos%2Fproc_mutex.c&lang=ru#line-148)
  - [netware/proc_mutex.c:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fnetware%2Fproc_mutex.c&lang=ru#line-95)
  - [os2/proc_mutex.c:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fos2%2Fproc_mutex.c&lang=ru#line-201)
  - [unix/proc_mutex.c:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Funix%2Fproc_mutex.c&lang=ru#line-24)
  - [win32/proc_mutex.c:208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fwin32%2Fproc_mutex.c&lang=ru#line-208)

  </details>

  Источник: [apr_proc_mutex.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_proc_mutex.h&lang=ru#line-135) · [LMX adapter: os.lm2:9701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-9701) · [apr_proc_mutex.h:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_proc_mutex.h&lang=ru#line-139) · [LMX adapter: os.lm2:9701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-9701)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_5183c36b875fc808).

  <a id="reading-method-capi_5183c36b875fc808"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\proc_mutex_lock`](../../docs/core_catalog/bindings/os.lm2#L9714)

  Получите lock для данного mutex. Если mutex уже заблокирован, текущий thread будет переведен в режим сна до тех пор, пока lock не станет доступной.

  **Форма вызова [`apr_proc_mutex_lock`](../../docs/core_catalog/bindings/os.lm2#L9714):**

  ```lm2
  os.thread\apr\proc_mutex_lock(input_mutex)
  ```

  <details>
  <summary>Реализация C — варианты исходников (5)</summary>

  - [beos/proc_mutex.c:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fbeos%2Fproc_mutex.c&lang=ru#line-81)
  - [netware/proc_mutex.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fnetware%2Fproc_mutex.c&lang=ru#line-61)
  - [os2/proc_mutex.c:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fos2%2Fproc_mutex.c&lang=ru#line-136)
  - [unix/proc_mutex.c:1575](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Funix%2Fproc_mutex.c&lang=ru#line-1575)
  - [win32/proc_mutex.c:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fwin32%2Fproc_mutex.c&lang=ru#line-140)

  </details>

  Источник: [apr_proc_mutex.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_proc_mutex.h&lang=ru#line-102) · [LMX adapter: os.lm2:9701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-9701) · [apr_proc_mutex.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_proc_mutex.h&lang=ru#line-107) · [LMX adapter: os.lm2:9701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-9701)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_f3b484c45f5f183c).

  <a id="reading-method-capi_f3b484c45f5f183c"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\proc_mutex_lockfile`](../../docs/core_catalog/bindings/os.lm2#L9739)

  Возвращает имя файла lock для mutex или NULL, если mutex не использует файл lock.

  **Форма вызова [`apr_proc_mutex_lockfile`](../../docs/core_catalog/bindings/os.lm2#L9739):**

  ```lm2
  os.thread\apr\proc_mutex_lockfile(input_mutex)
  ```

  <details>
  <summary>Реализация C — варианты исходников (5)</summary>

  - [beos/proc_mutex.c:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fbeos%2Fproc_mutex.c&lang=ru#line-164)
  - [netware/proc_mutex.c:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fnetware%2Fproc_mutex.c&lang=ru#line-102)
  - [os2/proc_mutex.c:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fos2%2Fproc_mutex.c&lang=ru#line-58)
  - [unix/proc_mutex.c:1615](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Funix%2Fproc_mutex.c&lang=ru#line-1615)
  - [win32/proc_mutex.c:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fwin32%2Fproc_mutex.c&lang=ru#line-224)

  </details>

  Источник: [apr_proc_mutex.h:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_proc_mutex.h&lang=ru#line-149) · [LMX adapter: os.lm2:9732](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-9732) · [apr_proc_mutex.h:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_proc_mutex.h&lang=ru#line-154) · [LMX adapter: os.lm2:9732](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-9732)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_e0bacd822e283019).

  <a id="reading-method-capi_e0bacd822e283019"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\proc_mutex_mech`](../../docs/core_catalog/bindings/os.lm2#L9697)

  Получите механизм mutex, связанный с фактическим method, используемым для базового apr_proc_mutex_t.

  **Форма вызова [`apr_proc_mutex_mech`](../../docs/core_catalog/bindings/os.lm2#L9697):**

  ```lm2
  os.thread\apr\proc_mutex_mech(input_mutex)
  ```

  <details>
  <summary>Реализация C — варианты исходников (5)</summary>

  - [beos/proc_mutex.c:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fbeos%2Fproc_mutex.c&lang=ru#line-169)
  - [netware/proc_mutex.c:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fnetware%2Fproc_mutex.c&lang=ru#line-107)
  - [os2/proc_mutex.c:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fos2%2Fproc_mutex.c&lang=ru#line-63)
  - [unix/proc_mutex.c:1605](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Funix%2Fproc_mutex.c&lang=ru#line-1605)
  - [win32/proc_mutex.c:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fwin32%2Fproc_mutex.c&lang=ru#line-229)

  </details>

  Источник: [apr_proc_mutex.h:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_proc_mutex.h&lang=ru#line-156) · [LMX adapter: os.lm2:9691](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-9691) · [apr_proc_mutex.h:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_proc_mutex.h&lang=ru#line-161) · [LMX adapter: os.lm2:9691](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-9691)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_c87de296cd827bea).

  <a id="reading-method-capi_c87de296cd827bea"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\proc_mutex_name`](../../docs/core_catalog/bindings/os.lm2#L9746)

  Получите имя механизма mutex, поскольку оно относится к фактическому method, используемому для базового apr_proc_mutex_t.

  **Форма вызова [`apr_proc_mutex_name`](../../docs/core_catalog/bindings/os.lm2#L9746):**

  ```lm2
  os.thread\apr\proc_mutex_name(input_mutex)
  ```

  <details>
  <summary>Реализация C — варианты исходников (5)</summary>

  - [beos/proc_mutex.c:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fbeos%2Fproc_mutex.c&lang=ru#line-174)
  - [netware/proc_mutex.c:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fnetware%2Fproc_mutex.c&lang=ru#line-112)
  - [os2/proc_mutex.c:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fos2%2Fproc_mutex.c&lang=ru#line-68)
  - [unix/proc_mutex.c:1610](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Funix%2Fproc_mutex.c&lang=ru#line-1610)
  - [win32/proc_mutex.c:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fwin32%2Fproc_mutex.c&lang=ru#line-234)

  </details>

  Источник: [apr_proc_mutex.h:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_proc_mutex.h&lang=ru#line-163) · [LMX adapter: os.lm2:9732](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-9732) · [apr_proc_mutex.h:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_proc_mutex.h&lang=ru#line-168) · [LMX adapter: os.lm2:9732](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-9732)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_7def6ba9a5a09d98).

  <a id="reading-method-capi_7def6ba9a5a09d98"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\proc_mutex_timedlock`](../../docs/core_catalog/bindings/os.lm2#L8705)

  Попытка получить lock для данного mutex до истечения timeout. Если время сбора данных истекло, вызов возвращается с APR_TIMEUP.

  **Форма вызова [`apr_proc_mutex_timedlock`](../../docs/core_catalog/bindings/os.lm2#L8705):**

  ```lm2
  os.thread\apr\proc_mutex_timedlock(input_mutex input_timeout)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. Отрицательный или нулевой timeout означает немедленную попытку, возвращающую APR_TIMEUP без lock, если lock уже получена.

  </details>

  <details>
  <summary>Реализация C — варианты исходников (5)</summary>

  - [beos/proc_mutex.c:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fbeos%2Fproc_mutex.c&lang=ru#line-111)
  - [netware/proc_mutex.c:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fnetware%2Fproc_mutex.c&lang=ru#line-75)
  - [os2/proc_mutex.c:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fos2%2Fproc_mutex.c&lang=ru#line-164)
  - [unix/proc_mutex.c:1585](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Funix%2Fproc_mutex.c&lang=ru#line-1585)
  - [win32/proc_mutex.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fwin32%2Fproc_mutex.c&lang=ru#line-167)

  </details>

  Источник: [apr_proc_mutex.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_proc_mutex.h&lang=ru#line-118) · [LMX adapter: os.lm2:8696](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-8696) · [apr_proc_mutex.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_proc_mutex.h&lang=ru#line-126) · [LMX adapter: os.lm2:8696](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-8696)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_5fc86599d92fc5ca).

  <a id="reading-method-capi_5fc86599d92fc5ca"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\proc_mutex_trylock`](../../docs/core_catalog/bindings/os.lm2#L9722)

  Попытка получить lock для данного mutex. Если mutex уже получен, вызов немедленно возвращается с APR_EBUSY. Примечание. Важно, чтобы макрос APR_STATUS_IS_EBUSY(s) использовался для определения того, было ли return value APR_EBUSY, из соображений переносимости.

  **Форма вызова [`apr_proc_mutex_trylock`](../../docs/core_catalog/bindings/os.lm2#L9722):**

  ```lm2
  os.thread\apr\proc_mutex_trylock(input_mutex)
  ```

  <details>
  <summary>Реализация C — варианты исходников (5)</summary>

  - [beos/proc_mutex.c:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fbeos%2Fproc_mutex.c&lang=ru#line-94)
  - [netware/proc_mutex.c:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fnetware%2Fproc_mutex.c&lang=ru#line-68)
  - [os2/proc_mutex.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fos2%2Fproc_mutex.c&lang=ru#line-150)
  - [unix/proc_mutex.c:1580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Funix%2Fproc_mutex.c&lang=ru#line-1580)
  - [win32/proc_mutex.c:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fwin32%2Fproc_mutex.c&lang=ru#line-152)

  </details>

  Источник: [apr_proc_mutex.h:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_proc_mutex.h&lang=ru#line-109) · [LMX adapter: os.lm2:9701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-9701) · [apr_proc_mutex.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_proc_mutex.h&lang=ru#line-116) · [LMX adapter: os.lm2:9701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-9701)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_a1299c8ead96ee28).

  <a id="reading-method-capi_a1299c8ead96ee28"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\proc_mutex_unlock`](../../docs/core_catalog/bindings/os.lm2#L9728)

  Снимите lock данного mutex.

  **Форма вызова [`apr_proc_mutex_unlock`](../../docs/core_catalog/bindings/os.lm2#L9728):**

  ```lm2
  os.thread\apr\proc_mutex_unlock(input_mutex)
  ```

  <details>
  <summary>Реализация C — варианты исходников (5)</summary>

  - [beos/proc_mutex.c:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fbeos%2Fproc_mutex.c&lang=ru#line-135)
  - [netware/proc_mutex.c:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fnetware%2Fproc_mutex.c&lang=ru#line-83)
  - [os2/proc_mutex.c:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fos2%2Fproc_mutex.c&lang=ru#line-186)
  - [unix/proc_mutex.c:1595](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Funix%2Fproc_mutex.c&lang=ru#line-1595)
  - [win32/proc_mutex.c:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fwin32%2Fproc_mutex.c&lang=ru#line-200)

  </details>

  Источник: [apr_proc_mutex.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_proc_mutex.h&lang=ru#line-129) · [LMX adapter: os.lm2:9701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-9701) · [apr_proc_mutex.h:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_proc_mutex.h&lang=ru#line-133) · [LMX adapter: os.lm2:9701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-9701)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_96be46d91cb2f282).

  <a id="reading-method-capi_96be46d91cb2f282"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\WaitProcess`](../../docs/core_catalog/bindings/os.lm2#L12281)

  Подождите завершения процесса.

  **Результат:** true, если процесс завершился, в противном случае — false.

  **Форма вызова [`SDL_WaitProcess`](../../docs/core_catalog/bindings/os.lm2#L12281):**

  ```lm2
  os.thread\sdl\WaitProcess(input_process input_block input_exitcode)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Его можно вызывать несколько раз, чтобы получить статус процесса.

  Кодом завершения будет код завершения процесса, если он завершается нормально, отрицательный сигнал, если он завершился из-за сигнала, или -255 в противном случае. Он не будет изменен, если процесс все еще выполняется.

  Если вы создаете процесс со стандартным выводом, передаваемым по конвейеру приложению (`pipe_stdio` имеет значение true), вам следует прочитать весь вывод процесса перед вызовом SDL_WaitProcess(). Если вы этого не сделаете, процесс может быть заблокирован на неопределенный срок в ожидании чтения вывода, и SDL_WaitProcess() никогда не вернет true;

  thread-safe: эта function не является thread-safe.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_CreateProcess
  са: SDL_CreateProcessWithProperties
  са: SDL_KillProcess
  са: SDL_DestroyProcess

  </details>

  **Реализация C:** [SDL_process.c:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fprocess%2FSDL_process.c&lang=ru#line-164)

  Источник: [SDL_process.h:383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_process.h&lang=ru#line-383) · [LMX adapter: os.lm2:12270](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12270) · [SDL_process.h:414](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_process.h&lang=ru#line-414) · [LMX adapter: os.lm2:12270](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12270)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ed478c7ff5a671ff).

  <a id="reading-method-capi_ed478c7ff5a671ff"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

### Сигналы и их обработчики

Сигнал можно направить обработчику или изменить его блокировку в текущем контексте.

`signo`/`signum` выбирает сигнал; `func` — его handler. Block/unblock меняет маску сигнала, description_get возвращает описание; init получает pool `pglobal`.

- [`os.thread\signal`](../../docs/core_catalog/bindings/os.lm2#L8600)

  Установите function обработчика сигнала для данного сигнала

  **Форма вызова [`apr_signal`](../../docs/core_catalog/bindings/os.lm2#L8600):**

  ```lm2
  os.thread\apr\signal(input_signo input_func)
  ```

  **Реализация C:** [signals.c:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Funix%2Fsignals.c&lang=ru#line-74)

  Источник: [apr_signal.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_signal.h&lang=ru#line-59) · [LMX adapter: os.lm2:8592](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-8592) · [apr_signal.h:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_signal.h&lang=ru#line-64) · [LMX adapter: os.lm2:8592](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-8592)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_4f0e92b8d9167b02).

  <a id="reading-method-capi_4f0e92b8d9167b02"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`os.thread\signal_block`](../../docs/core_catalog/bindings/os.lm2#L8569)

  Блокировать доставку определенного сигнала

  **Результат:** статус

  **Форма вызова [`apr_signal_block`](../../docs/core_catalog/bindings/os.lm2#L8569):**

  ```lm2
  os.thread\apr\signal_block(input_signum)
  ```

  **Реализация C — варианты исходников:** [netware/signals.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fnetware%2Fsignals.c&lang=ru#line-73) · [unix/signals.c:429](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Funix%2Fsignals.c&lang=ru#line-429) · [win32/signals.c:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fwin32%2Fsignals.c&lang=ru#line-59)

  Источник: [apr_signal.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_signal.h&lang=ru#line-89) · [LMX adapter: os.lm2:8562](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-8562) · [apr_signal.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_signal.h&lang=ru#line-94) · [LMX adapter: os.lm2:8562](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-8562)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_7c2f7cddeb7efffa).

  <a id="reading-method-capi_7c2f7cddeb7efffa"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`os.thread\signal_description_get`](../../docs/core_catalog/bindings/os.lm2#L8587)

  Получить описание для конкретного номера сигнала

  **Результат:** Описание сигнала

  **Форма вызова [`apr_signal_description_get`](../../docs/core_catalog/bindings/os.lm2#L8587):**

  ```lm2
  os.thread\apr\signal_description_get(input_signum)
  ```

  <a id="worked-capi_d40215d10b5e8da7"></a>
  **Пример на LMX · `apr_signal_description_get`**

  Сохраним адрес, возвращённый `signal_description_get`, и проверим его перед обращением к данным.

  ```lm2
  const: address :@char os.thread\apr\signal_description_get(signum)
  hasAddress :int (address != 0)
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  **Реализация C — варианты исходников:** [netware/signals.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fnetware%2Fsignals.c&lang=ru#line-38) · [unix/signals.c:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Funix%2Fsignals.c&lang=ru#line-117) · [unix/signals.c:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Funix%2Fsignals.c&lang=ru#line-262) · [win32/signals.c:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fwin32%2Fsignals.c&lang=ru#line-54)

  Источник: [apr_signal.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_signal.h&lang=ru#line-75) · [LMX adapter: os.lm2:8580](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-8580) · [apr_signal.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_signal.h&lang=ru#line-80) · [LMX adapter: os.lm2:8580](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-8580)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_d40215d10b5e8da7).

  <a id="reading-method-capi_d40215d10b5e8da7"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`os.thread\signal_init`](../../docs/core_catalog/bindings/os.lm2#L9686)

  APR-приватная function для инициализации пакета сигналов

  **Форма вызова [`apr_signal_init`](../../docs/core_catalog/bindings/os.lm2#L9686):**

  ```lm2
  os.thread\apr\signal_init(input_pglobal)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  AC_DECL_SYS_SIGLIST определяет любой из этих символов в зависимости от используемой версии autoconf.

  </details>

  **Реализация C — варианты исходников:** [netware/signals.c:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fnetware%2Fsignals.c&lang=ru#line-34) · [unix/signals.c:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Funix%2Fsignals.c&lang=ru#line-114) · [unix/signals.c:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Funix%2Fsignals.c&lang=ru#line-148) · [win32/signals.c:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fwin32%2Fsignals.c&lang=ru#line-50)

  Источник: [signals.c:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Funix%2Fsignals.c&lang=ru#line-110) · [apr_signal.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_signal.h&lang=ru#line-82) · [LMX adapter: os.lm2:9681](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-9681)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_3353b4a9098d206f).

  <a id="reading-method-capi_3353b4a9098d206f"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`os.thread\signal_unblock`](../../docs/core_catalog/bindings/os.lm2#L8576)

  Включить доставку определенного сигнала

  **Результат:** статус

  **Форма вызова [`apr_signal_unblock`](../../docs/core_catalog/bindings/os.lm2#L8576):**

  ```lm2
  os.thread\apr\signal_unblock(input_signum)
  ```

  **Реализация C — варианты исходников:** [netware/signals.c:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fnetware%2Fsignals.c&lang=ru#line-78) · [unix/signals.c:456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Funix%2Fsignals.c&lang=ru#line-456) · [win32/signals.c:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fwin32%2Fsignals.c&lang=ru#line-64)

  Источник: [apr_signal.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_signal.h&lang=ru#line-96) · [LMX adapter: os.lm2:8562](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-8562) · [apr_signal.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_signal.h&lang=ru#line-101) · [LMX adapter: os.lm2:8562](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-8562)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_78d2cfce5229a4ab).

  <a id="reading-method-capi_78d2cfce5229a4ab"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

### Ресурсы компьютера

Для выбора числа рабочих потоков полезно знать, сколько логических процессоров доступно системе. При распределении данных между потоками пригодятся ещё две величины — размер строки кеша и общий объём оперативной памяти. Все три метода вызываются без аргументов.

- [`os.thread\cute_sync\cute_cacheline_size`](../../docs/core_catalog/bindings/typed/os.lm2#L136)

  Возвращает длину строки кеша первого уровня в байтах.

  **Форма вызова [`cute_cacheline_size`](../../docs/core_catalog/bindings/typed/os.lm2#L136):**

  ```lm2
  os.thread\cute_sync\cute_cacheline_size()
  ```

  <a id="worked-capi_093da2395376c214"></a>
  **Пример на LMX · `cute_cacheline_size`**

  Расположим счётчики в разных строках кеша. Найдём смещение четвёртого счётчика от начала выровненного буфера.

  ```lm2
  int:
      lineBytes := os.thread\cute_sync\cute_cacheline_size()
      offset := lineBytes > 0 ? 3 * lineBytes : 0
  ```

  Для строки в 64 байта смещение равно 192 байтам. Нулевое смещение здесь означает, что длину строки определить не удалось.

  **Реализация C** [cute_sync.h:1121 (cute_cacheline_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-1121) · [LMX adapter: os.lm2:132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftyped%2Fos.lm2&lang=ru#line-132)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_sync.ru.md#method-capi_093da2395376c214).

  <a id="reading-method-capi_093da2395376c214"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\cute_sync\cute_core_count`](../../docs/core_catalog/bindings/typed/os.lm2#L140)

  Возвращает число логических процессоров, доступных системе.

  **Форма вызова [`cute_core_count`](../../docs/core_catalog/bindings/typed/os.lm2#L140):**

  ```lm2
  os.thread\cute_sync\cute_core_count()
  ```

  <a id="worked-capi_1e5cf3e629de3a08"></a>
  **Пример на LMX · `cute_core_count`**

  Оставим один логический процессор для интерфейса программы, остальные выделим рабочим потокам.

  ```lm2
  int:
      cores := os.thread\cute_sync\cute_core_count(), workers := cores > 1 ? cores - 1 : 1
  ```

  При восьми процессорах получим семь рабочих потоков. Если процессор один или число неизвестно, создадим один поток.

  **Реализация C** [cute_sync.h:1116 (cute_core_count)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-1116) · [LMX adapter: os.lm2:132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftyped%2Fos.lm2&lang=ru#line-132)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_sync.ru.md#method-capi_1e5cf3e629de3a08).

  <a id="reading-method-capi_1e5cf3e629de3a08"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.thread\cute_sync\cute_ram_size`](../../docs/core_catalog/bindings/typed/os.lm2#L144)

  Возвращает общий объём оперативной памяти в мегабайтах.

  **Форма вызова [`cute_ram_size`](../../docs/core_catalog/bindings/typed/os.lm2#L144):**

  ```lm2
  os.thread\cute_sync\cute_ram_size()
  ```

  <a id="worked-capi_60b26145a6d4b5f6"></a>
  **Пример на LMX · `cute_ram_size`**

  Ограничим размер кеша изображений одной шестнадцатой всей оперативной памяти.

  ```lm2
  int:
      memoryMB := os.thread\cute_sync\cute_ram_size()
      cacheMB := memoryMB > 0 ? memoryMB / 16 : 0
  ```

  Если функция вернула 8192 МБ, верхняя граница равна 512 МБ. Свободной памяти может оказаться меньше.

  **Реализация C** [cute_sync.h:1133 (cute_ram_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-1133) · [LMX adapter: os.lm2:132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftyped%2Fos.lm2&lang=ru#line-132)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_sync.ru.md#method-capi_60b26145a6d4b5f6).

  <a id="reading-method-capi_60b26145a6d4b5f6"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

<a id="base-synchronized"></a>
## Структурная синхронизация L2

| Форма | Действие |
| --- | --- |
| `synchronized: lock code` | Выполнить структурную область взаимного исключения; освободить monitor при выходе. |

[Synchronized](../../docs/spec/L2_spec_ru.md#lowlevel-sync)

[Все группы операторов](../operators.ru.md)
