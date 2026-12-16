# Время

Время — библиотеки Apache APR, Apache APR-util, gb и SDL 3.

[Все группы операторов](../operators.ru.md)

**Adapter** — метод LMX, который передаёт аргументы функции внешней библиотеки. Таблицы используют имена её параметров. [Имена полей LMX, вызов и результат adapter](../operators.ru.md#adapter-use).

Группа: `os.time`.

Для длительности используют разность показаний часов, а для даты — календарное представление и часовой пояс. Единицы измерения зависят от метода; частота счётчика позволяет перевести его показания в секунды.

| Библиотека | Справка | Adapters | Что делает |
| --- | --- | --- | --- |
| gb | [Справка](../../docs/core_catalog/bindings/bundles_extra_gb.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/os.lm2#L13897) | Память, строки, контейнеры, файлы и системные службы. |
| Apache APR | [Справка](../../docs/core_catalog/bindings/platform_extra_apr.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/os.lm2#L13611) | Apache Portable Runtime предоставляет пулы, коллекции и абстракции операционной системы. |
| Apache APR-util | [Справка](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/os.lm2#L13845) | Дополнительные службы APR: кодирование, контейнеры, XML и доступ к данным. |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/os.lm2#L13920) | Платформенные службы, ввод, звук, графика и переносимые операции стандартной библиотеки. |

## Содержание

- [Часы и измерение времени](#purpose-clock)
- [Календарь и преобразования](#purpose-calendar)
- [Ожидание и интервалы](#purpose-waiting)

<a id="purpose-clock"></a>
## Часы и измерение времени

Разность показаний и частота счётчика задают прошедший интервал.

| Аргументы | Назначение и применение |
| --- | --- |
| `interval` | Начальная задержка таймера: миллисекунды у SDL_AddTimer, наносекунды у SDL_AddTimerNS. |
| `callback`, `userdata` | Обработчик получает userdata, идентификатор таймера и текущий интервал. Возвращает следующий интервал в тех же единицах; 0 отменяет повторение. SDL вызывает его в отдельном потоке, поэтому данные обработчика должны оставаться доступны и синхронизироваться при совместном доступе. |
| `ms`, `ns` | Продолжительность ожидания: SDL_Delay принимает миллисекунды, SDL_DelayNS и SDL_DelayPrecise — наносекунды. Фактическое ожидание может оказаться дольше. |
| `id` | Идентификатор, возвращённый SDL_AddTimer или SDL_AddTimerNS; SDL_RemoveTimer отменяет выбранный таймер. |
| `p` | Пул APR, с временем жизни которого связывается повышенное разрешение часов в apr_time_clock_hires. Это владелец ресурса, а не значение времени. |

Методы чтения часов вызываются без аргументов. SDL_GetTicks/SDL_GetTicksNS возвращают миллисекунды/наносекунды с инициализации SDL. Разность SDL_GetPerformanceCounter делят на SDL_GetPerformanceFrequency, чтобы получить секунды. apr_time_now возвращает микросекунды от начала эпохи Unix; gb_time_now — показание высокоточных часов в секундах, пригодное для вычисления интервала по разности.

- [`os.time\AddTimer`](../../docs/core_catalog/bindings/os.lm2#L14141)

  Вызовите callback в будущем.

  **Результат:** таймер ID или 0 при сбое; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_AddTimer`](../../docs/core_catalog/bindings/os.lm2#L14141):**

  ```lm2
  os.time\sdl\AddTimer(input_interval input_callback input_userdata)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  В callback передается текущий интервал таймера и предоставленный пользователем parameter из вызова SDL_AddTimer(), и она должна возвращать следующий интервал таймера. Если значение, возвращаемое callback, равно 0, таймер отменяется и будет удален.

  callback выполняется в отдельном thread и в случае коротких timeout потенциально может быть вызван до возврата этой function.

  Таймеры учитывают время, необходимое для выполнения callback. Например, если callback потребовал 250 мс для выполнения и вернул 1000 (мс), таймер будет ждать только еще 750 мс перед следующей итерацией.

  Время может быть неточным из-за расписания OS. Обязательно запишите текущее время с помощью SDL_GetTicksNS() или SDL_GetPerformanceCounter() на случай, если вашему callback потребуется скорректировать отклонения.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_AddTimerNS
  са: SDL_RemoveTimer

  </details>

  **Реализация C — варианты исходников:** [SDL_timer.c:361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftimer%2FSDL_timer.c&lang=ru#line-361) · [SDL_timer.c:495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftimer%2FSDL_timer.c&lang=ru#line-495)

  Источник: [SDL_timer.h:334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_timer.h&lang=ru#line-334) · [LMX adapter: os.lm2:14130](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-14130) · [SDL_timer.h:368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_timer.h&lang=ru#line-368) · [LMX adapter: os.lm2:14130](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-14130)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d3bf12b1989356ab).

  <a id="reading-method-capi_d3bf12b1989356ab"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`os.time\AddTimerNS`](../../docs/core_catalog/bindings/os.lm2#L14157)

  Вызовите callback в будущем.

  **Результат:** таймер ID или 0 при сбое; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_AddTimerNS`](../../docs/core_catalog/bindings/os.lm2#L14157):**

  ```lm2
  os.time\sdl\AddTimerNS(input_interval input_callback input_userdata)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  В callback передается текущий интервал таймера и предоставленный пользователем parameter из вызова SDL_AddTimerNS(), и она должна возвращать следующий интервал таймера. Если значение, возвращаемое callback, равно 0, таймер отменяется и будет удален.

  callback выполняется в отдельном thread и в случае коротких timeout потенциально может быть вызван до возврата этой function.

  Таймеры учитывают время, необходимое для выполнения callback. Например, если callback потребовал для выполнения 250 нс и вернул 1000 (нс), таймер будет ждать только еще 750 нс перед следующей итерацией.

  Время может быть неточным из-за расписания OS. Обязательно запишите текущее время с помощью SDL_GetTicksNS() или SDL_GetPerformanceCounter() на случай, если вашему callback потребуется скорректировать отклонения.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_AddTimer
  са: SDL_RemoveTimer

  </details>

  **Реализация C — варианты исходников:** [SDL_timer.c:366](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftimer%2FSDL_timer.c&lang=ru#line-366) · [SDL_timer.c:500](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftimer%2FSDL_timer.c&lang=ru#line-500)

  Источник: [SDL_timer.h:396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_timer.h&lang=ru#line-396) · [LMX adapter: os.lm2:14146](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-14146) · [SDL_timer.h:430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_timer.h&lang=ru#line-430) · [LMX adapter: os.lm2:14146](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-14146)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6f4d504457f74755).

  <a id="reading-method-capi_6f4d504457f74755"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`os.time\Delay`](../../docs/core_catalog/bindings/os.lm2#L14043)

  Подождите указанное количество миллисекунд, прежде чем вернуться.

  **Форма вызова [`SDL_Delay`](../../docs/core_catalog/bindings/os.lm2#L14043):**

  ```lm2
  os.time\sdl\Delay(input_ms)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function ожидает заданное количество миллисекунд перед возвратом. Он ожидает как минимум указанное время, но возможно и дольше из-за планирования OS.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_DelayNS
  са: SDL_DelayPrecise

  </details>

  **Реализация C:** [SDL_timer.c:676](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftimer%2FSDL_timer.c&lang=ru#line-676)

  Источник: [SDL_timer.h:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_timer.h&lang=ru#line-247) · [LMX adapter: os.lm2:14038](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-14038) · [SDL_timer.h:263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_timer.h&lang=ru#line-263) · [LMX adapter: os.lm2:14038](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-14038)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c2b23fe8bba21011).

  <a id="reading-method-capi_c2b23fe8bba21011"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`os.time\DelayNS`](../../docs/core_catalog/bindings/os.lm2#L14053)

  Подождите указанное количество наносекунд, прежде чем вернуться.

  **Форма вызова [`SDL_DelayNS`](../../docs/core_catalog/bindings/os.lm2#L14053):**

  ```lm2
  os.time\sdl\DelayNS(input_ns)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function ожидает заданное количество наносекунд перед возвратом. Он ожидает как минимум указанное время, но возможно и дольше из-за планирования OS.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_Delay
  са: SDL_DelayPrecise

  </details>

  **Реализация C:** [SDL_timer.c:681](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftimer%2FSDL_timer.c&lang=ru#line-681)

  Источник: [SDL_timer.h:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_timer.h&lang=ru#line-265) · [LMX adapter: os.lm2:14048](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-14048) · [SDL_timer.h:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_timer.h&lang=ru#line-281) · [LMX adapter: os.lm2:14048](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-14048)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1c6747d77230be93).

  <a id="reading-method-capi_1c6747d77230be93"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`os.time\DelayPrecise`](../../docs/core_catalog/bindings/os.lm2#L14059)

  Подождите указанное количество наносекунд, прежде чем вернуться.

  **Форма вызова [`SDL_DelayPrecise`](../../docs/core_catalog/bindings/os.lm2#L14059):**

  ```lm2
  os.time\sdl\DelayPrecise(input_ns)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function ожидает заданное количество наносекунд перед возвратом. Он попытается подождать как можно ближе к запрошенному времени, при необходимости занят ожиданием, но может вернуться позже из-за расписания OS.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_Delay
  са: SDL_DelayNS

  </details>

  **Реализация C:** [SDL_timer.c:686](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftimer%2FSDL_timer.c&lang=ru#line-686)

  Источник: [SDL_timer.h:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_timer.h&lang=ru#line-283) · [LMX adapter: os.lm2:14048](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-14048) · [SDL_timer.h:299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_timer.h&lang=ru#line-299) · [LMX adapter: os.lm2:14048](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-14048)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_973e356b3d09498b).

  <a id="reading-method-capi_973e356b3d09498b"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`os.time\GetPerformanceCounter`](../../docs/core_catalog/bindings/os.lm2#L14196)

  Получите текущее значение счетчика высокого разрешения.

  **Результат:** текущее значение счетчика.

  **Форма вызова [`SDL_GetPerformanceCounter`](../../docs/core_catalog/bindings/os.lm2#L14196):**

  ```lm2
  os.time\sdl\GetPerformanceCounter()
  ```

  <a id="worked-capi_6bb413ce873e9c02"></a>
  **Пример на LMX · `SDL_GetPerformanceCounter`**

  Соберём входные данные для `GetPerformanceCounter` в одном описании метода.

  ```lm2
  ReadGetPerformanceCounter:
      return: os.time\sdl\Uint64
      run:
          return: os.time\sdl\GetPerformanceCounter()
  ```

  При вызове `run` получим значение типа `Uint64`. Его можно передать следующему методу с таким же типом входа.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function обычно используется для профилирования.

  Значения счетчика имеют смысл только относительно друг друга. Разности между значениями можно преобразовать во времена с помощью SDL_GetPerformanceFrequency().

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetPerformanceFrequency

  </details>

  <details>
  <summary>Реализация C — варианты исходников (7)</summary>

  - [haiku/SDL_systimer.c:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftimer%2Fhaiku%2FSDL_systimer.c&lang=ru#line-28)
  - [n3ds/SDL_systimer.c:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftimer%2Fn3ds%2FSDL_systimer.c&lang=ru#line-28)
  - [ps2/SDL_systimer.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftimer%2Fps2%2FSDL_systimer.c&lang=ru#line-32)
  - [psp/SDL_systimer.c:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftimer%2Fpsp%2FSDL_systimer.c&lang=ru#line-33)
  - [unix/SDL_systimer.c:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftimer%2Funix%2FSDL_systimer.c&lang=ru#line-87)
  - [vita/SDL_systimer.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftimer%2Fvita%2FSDL_systimer.c&lang=ru#line-32)
  - [windows/SDL_systimer.c:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftimer%2Fwindows%2FSDL_systimer.c&lang=ru#line-27)

  </details>

  Источник: [SDL_timer.h:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_timer.h&lang=ru#line-215) · [LMX adapter: os.lm2:14189](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-14189) · [SDL_timer.h:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_timer.h&lang=ru#line-232) · [LMX adapter: os.lm2:14189](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-14189)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6bb413ce873e9c02).

  <a id="reading-method-capi_6bb413ce873e9c02"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`os.time\GetPerformanceFrequency`](../../docs/core_catalog/bindings/os.lm2#L14203)

  Получите счетчик в секунду счетчика высокого разрешения.

  **Результат:** счетчик в секунду зависит от платформы.

  **Форма вызова [`SDL_GetPerformanceFrequency`](../../docs/core_catalog/bindings/os.lm2#L14203):**

  ```lm2
  os.time\sdl\GetPerformanceFrequency()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetPerformanceCounter

  </details>

  <details>
  <summary>Реализация C — варианты исходников (7)</summary>

  - [haiku/SDL_systimer.c:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftimer%2Fhaiku%2FSDL_systimer.c&lang=ru#line-33)
  - [n3ds/SDL_systimer.c:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftimer%2Fn3ds%2FSDL_systimer.c&lang=ru#line-33)
  - [ps2/SDL_systimer.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftimer%2Fps2%2FSDL_systimer.c&lang=ru#line-37)
  - [psp/SDL_systimer.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftimer%2Fpsp%2FSDL_systimer.c&lang=ru#line-40)
  - [unix/SDL_systimer.c:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftimer%2Funix%2FSDL_systimer.c&lang=ru#line-120)
  - [vita/SDL_systimer.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftimer%2Fvita%2FSDL_systimer.c&lang=ru#line-37)
  - [windows/SDL_systimer.c:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftimer%2Fwindows%2FSDL_systimer.c&lang=ru#line-35)

  </details>

  Источник: [SDL_timer.h:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_timer.h&lang=ru#line-234) · [LMX adapter: os.lm2:14189](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-14189) · [SDL_timer.h:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_timer.h&lang=ru#line-245) · [LMX adapter: os.lm2:14189](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-14189)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2819ceea3baf7ee2).

  <a id="reading-method-capi_2819ceea3baf7ee2"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`os.time\GetTicks`](../../docs/core_catalog/bindings/os.lm2#L14211)

  Получите количество миллисекунд, прошедших с момента инициализации библиотеки SDL.

  **Результат:** unsigned integer 64, представляющее количество миллисекунд, прошедших с момента инициализации библиотеки SDL (обычно посредством вызова SDL_Init).

  **Форма вызова [`SDL_GetTicks`](../../docs/core_catalog/bindings/os.lm2#L14211):**

  ```lm2
  os.time\sdl\GetTicks()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetTicksNS

  </details>

  **Реализация C:** [SDL_timer.c:658](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftimer%2FSDL_timer.c&lang=ru#line-658)

  Источник: [SDL_timer.h:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_timer.h&lang=ru#line-187) · [LMX adapter: os.lm2:14189](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-14189) · [SDL_timer.h:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_timer.h&lang=ru#line-201) · [LMX adapter: os.lm2:14189](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-14189)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0b2f3e40e04eb624).

  <a id="reading-method-capi_0b2f3e40e04eb624"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`os.time\GetTicksNS`](../../docs/core_catalog/bindings/os.lm2#L14218)

  Получите количество наносекунд с момента инициализации библиотеки SDL.

  **Результат:** unsigned битовое значение 64, представляющее количество наносекунд с момента инициализации библиотеки SDL.

  **Форма вызова [`SDL_GetTicksNS`](../../docs/core_catalog/bindings/os.lm2#L14218):**

  ```lm2
  os.time\sdl\GetTicksNS()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_timer.c:640](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftimer%2FSDL_timer.c&lang=ru#line-640)

  Источник: [SDL_timer.h:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_timer.h&lang=ru#line-203) · [LMX adapter: os.lm2:14189](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-14189) · [SDL_timer.h:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_timer.h&lang=ru#line-213) · [LMX adapter: os.lm2:14189](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-14189)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c3fde2fa3172db35).

  <a id="reading-method-capi_c3fde2fa3172db35"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`os.time\RemoveTimer`](../../docs/core_catalog/bindings/os.lm2#L14021)

  Удалите таймер, созданный с помощью SDL_AddTimer().

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_RemoveTimer`](../../docs/core_catalog/bindings/os.lm2#L14021):**

  ```lm2
  os.time\sdl\RemoveTimer(input_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_AddTimer

  </details>

  **Реализация C — варианты исходников:** [SDL_timer.c:371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftimer%2FSDL_timer.c&lang=ru#line-371) · [SDL_timer.c:505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftimer%2FSDL_timer.c&lang=ru#line-505)

  Источник: [SDL_timer.h:432](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_timer.h&lang=ru#line-432) · [LMX adapter: os.lm2:14014](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-14014) · [SDL_timer.h:445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_timer.h&lang=ru#line-445) · [LMX adapter: os.lm2:14014](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-14014)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6d29de24a6119a60).

  <a id="reading-method-capi_6d29de24a6119a60"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`os.time\time_clock_hires`](../../docs/core_catalog/bindings/os.lm2#L13821)

  Улучшите разрешение часов на время существования данного пула. Обычно это желательно только для бенчмаркинга и других очень чувствительных ко времени приложений и не оказывает никакого влияния на большинство платформ.

  **Форма вызова [`apr_time_clock_hires`](../../docs/core_catalog/bindings/os.lm2#L13821):**

  ```lm2
  os.time\apr\time_clock_hires(input_p)
  ```

  **Реализация C — варианты исходников:** [unix/time.c:347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftime%2Funix%2Ftime.c&lang=ru#line-347) · [win32/time.c:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftime%2Fwin32%2Ftime.c&lang=ru#line-322) · [win32/time.c:334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftime%2Fwin32%2Ftime.c&lang=ru#line-334)

  Источник: [apr_time.h:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_time.h&lang=ru#line-223) · [LMX adapter: os.lm2:13815](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-13815) · [apr_time.h:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_time.h&lang=ru#line-229) · [LMX adapter: os.lm2:13815](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-13815)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_ed2162fe7a0e0f9e).

  <a id="reading-method-capi_ed2162fe7a0e0f9e"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`os.time\time_now`](../../docs/core_catalog/bindings/os.lm2#L13810)

  **Результат:** текущее время

  **Форма вызова [`apr_time_now`](../../docs/core_catalog/bindings/os.lm2#L13810):**

  ```lm2
  os.time\apr\time_now()
  ```

  **Реализация C — варианты исходников:** [unix/time.c:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftime%2Funix%2Ftime.c&lang=ru#line-74) · [win32/time.c:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftime%2Fwin32%2Ftime.c&lang=ru#line-90)

  Источник: [apr_time.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_time.h&lang=ru#line-84) · [LMX adapter: os.lm2:13804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-13804) · [apr_time.h:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_time.h&lang=ru#line-87) · [LMX adapter: os.lm2:13804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-13804)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_ec5bf39100b0e76b).

  <a id="reading-method-capi_ec5bf39100b0e76b"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`os.time\gb\time_now`](../../docs/core_catalog/bindings/os.lm2#L13905)

  **Форма вызова [`gb_time_now`](../../docs/core_catalog/bindings/os.lm2#L13905):**

  ```lm2
  os.time\gb\time_now()
  ```

  **Реализация в заголовке — варианты исходников:** [gb.h:8719](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-8719) · [LMX adapter: os.lm2:13900](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-13900) · [gb.h:8752](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-8752) · [LMX adapter: os.lm2:13900](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-13900)

  Источник: [gb.h:2119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2119) · [LMX adapter: os.lm2:13900](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-13900)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_fe7bf01dad07fbb7).

  <a id="reading-method-capi_fe7bf01dad07fbb7"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

<a id="purpose-calendar"></a>
## Календарь и преобразования

Календарная запись раскладывает время на дату и время суток с выбранными правилами часового пояса.

| Аргументы | Назначение и применение |
| --- | --- |
| `dt`, `ticks`, `localTime` | SDL_DateTimeToTime читает календарные поля dt и записывает ticks; SDL_TimeToDateTime читает ticks и заполняет dt. SDL_Time измеряется в наносекундах от эпохи Unix. localTime выбирает местное время при разборе ticks, false — UTC. |
| `dateFormat`, `timeFormat` | Выходные указатели для предпочтительных форматов даты и времени системной локали. Любой из них можно передать как NULL, если соответствующий результат не нужен. |
| `t`, `date_str` | t — исходное время APR в микросекундах от эпохи Unix; date_str — выходная строка. Для apr_ctime требуется APR_CTIME_LEN (25) байтов, для apr_rfc822_date — APR_RFC822_DATE_LEN (30), включая завершающий NUL. |
| `s`, `max`, `retsize` | В apr_strftime s — выходной буфер, max — его ёмкость в байтах с местом для NUL, retsize принимает длину записанной строки без NUL. |
| `format`, `tm` | format — строка формата strftime, tm — входные календарные поля apr_time_exp_t; обе используются при записи s. |
| `input`, `result` | apr_time_exp_gmt читает числовое время input и записывает календарные поля result. apr_time_exp_gmt_get делает обратное: читает поля input и записывает числовое время result с учётом смещения часового пояса. Числовой тип apr_time_t измеряется в микросекундах от эпохи Unix. |
| `date` | Входная строка для apr_date_parse_http или apr_date_parse_rfc. Результат — время APR в микросекундах; 0 означает недопустимую дату или выход за диапазон. |
| `data`, `mask` | Проверяемая строка и маска apr_date_checkmask: @ — заглавная буква, $ — строчная, & — шестнадцатеричная цифра, # — цифра, ~ — цифра или пробел, * — остаток строки. Остальные символы сравниваются буквально; результат равен 1 при совпадении и 0 иначе. |

- [`os.time\DateTimeToTime`](../../docs/core_catalog/bindings/os.lm2#L14185)

  Преобразует календарное время в SDL_Time в наносекундах с начала эпохи.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_DateTimeToTime`](../../docs/core_catalog/bindings/os.lm2#L14185):**

  ```lm2
  os.time\sdl\DateTimeToTime(input_dt input_ticks)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function игнорирует member day_of_week структуры SDL_DateTime, поэтому он может остаться неустановленным.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_time.c:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftime%2FSDL_time.c&lang=ru#line-164)

  Источник: [SDL_time.h:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_time.h&lang=ru#line-147) · [LMX adapter: os.lm2:14176](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-14176) · [SDL_time.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_time.h&lang=ru#line-162) · [LMX adapter: os.lm2:14176](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-14176)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f331d2e63dcccbe8).

  <a id="reading-method-capi_f331d2e63dcccbe8"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`os.time\GetDateTimeLocalePreferences`](../../docs/core_catalog/bindings/os.lm2#L14171)

  Получает текущий предпочтительный format даты и времени для языкового стандарта системы.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_GetDateTimeLocalePreferences`](../../docs/core_catalog/bindings/os.lm2#L14171):**

  ```lm2
  os.time\sdl\GetDateTimeLocalePreferences(input_dateFormat input_timeFormat)
  ```

  <a id="worked-capi_babd77ff8381c511"></a>
  **Пример на LMX · `SDL_GetDateTimeLocalePreferences`**

  Сохраним ответ `GetDateTimeLocalePreferences` и отметим его в счётчике истинных ответов.

  ```lm2
  matches :int 0
  flag :native_bool os.time\sdl\GetDateTimeLocalePreferences(dateFormat timeFormat)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это может быть вызов "slow", который должен запросить операционную систему. Лучше всего запросить это один раз и сохранить результаты. Однако предпочтительные format могут измениться, обычно потому, что пользователь изменил системные настройки за пределами вашей программы.

  thread-safe: эта function не является thread-safe.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_time.c:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftime%2FSDL_time.c&lang=ru#line-59)

  Источник: [SDL_time.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_time.h&lang=ru#line-94) · [LMX adapter: os.lm2:14162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-14162) · [SDL_time.h:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_time.h&lang=ru#line-113) · [LMX adapter: os.lm2:14162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-14162)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_babd77ff8381c511).

  <a id="reading-method-capi_babd77ff8381c511"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`os.time\TimeToDateTime`](../../docs/core_catalog/bindings/os.lm2#L14112)

  Преобразует SDL_Time в наносекундах с начала эпохи в календарное время в format SDL_DateTime.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_TimeToDateTime`](../../docs/core_catalog/bindings/os.lm2#L14112):**

  ```lm2
  os.time\sdl\TimeToDateTime(input_ticks input_dt input_localTime)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  <details>
  <summary>Реализация C — варианты исходников (6)</summary>

  - [n3ds/SDL_systime.c:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftime%2Fn3ds%2FSDL_systime.c&lang=ru#line-124)
  - [ps2/SDL_systime.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftime%2Fps2%2FSDL_systime.c&lang=ru#line-46)
  - [psp/SDL_systime.c:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftime%2Fpsp%2FSDL_systime.c&lang=ru#line-96)
  - [unix/SDL_systime.c:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftime%2Funix%2FSDL_systime.c&lang=ru#line-154)
  - [vita/SDL_systime.c:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftime%2Fvita%2FSDL_systime.c&lang=ru#line-101)
  - [windows/SDL_systime.c:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftime%2Fwindows%2FSDL_systime.c&lang=ru#line-111)

  </details>

  Источник: [SDL_time.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_time.h&lang=ru#line-129) · [LMX adapter: os.lm2:14100](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-14100) · [SDL_time.h:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_time.h&lang=ru#line-145) · [LMX adapter: os.lm2:14100](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-14100)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c549fd1ba9cd3131).

  <a id="reading-method-capi_c549fd1ba9cd3131"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`os.time\ctime`](../../docs/core_catalog/bindings/os.lm2#L13773)

  apr_ctime эффективно форматирует даты в format ctime(). Это format фиксированной длины, для которого требуется APR_CTIME_LEN byte памяти, включая завершающий терминатор NUL. В отличие от ANSI/ISO C ctime(), apr_ctime() не включает \\n в конце string.

  **Форма вызова [`apr_ctime`](../../docs/core_catalog/bindings/os.lm2#L13773):**

  ```lm2
  os.time\apr\ctime(input_date_str input_t)
  ```

  **Реализация C — варианты исходников:** [unix/timestr.c:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftime%2Funix%2Ftimestr.c&lang=ru#line-90) · [win32/timestr.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftime%2Fwin32%2Ftimestr.c&lang=ru#line-82)

  Источник: [apr_time.h:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_time.h&lang=ru#line-199) · [LMX adapter: os.lm2:13763](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-13763) · [apr_time.h:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_time.h&lang=ru#line-209) · [LMX adapter: os.lm2:13763](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-13763)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_cb65e57320ae16da).

  <a id="reading-method-capi_cb65e57320ae16da"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`os.time\date_checkmask`](../../docs/core_catalog/bindings/os.lm2#L13868)

  Сравнение string с mask. mask проверяет точное совпадение любого другого символа.

  **Результат:** 1, если string совпадает, 0 в противном случае.

  **Форма вызова [`apr_date_checkmask`](../../docs/core_catalog/bindings/os.lm2#L13868):**

  ```lm2
  os.time\apr_util\date_checkmask(input_data input_mask)
  ```

  **Реализация C:** [apr_date.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_date.c&lang=ru#line-55)

  Источник: [apr_date.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_date.h&lang=ru#line-45) · [LMX adapter: os.lm2:13859](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-13859) · [apr_date.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_date.h&lang=ru#line-60) · [LMX adapter: os.lm2:13859](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-13859)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_c811f3898dfb9c57).

  <a id="reading-method-capi_c811f3898dfb9c57"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`os.time\date_parse_http`](../../docs/core_catalog/bindings/os.lm2#L13880)

  Анализирует дату HTTP в одной из трех стандартных форм:

  **Результат:** количество микросекунд apr_time_t с момента 1 января 1970 GMT,  или 0, если оно выходит за пределы диапазона или если дата недействительна.

  **Форма вызова [`apr_date_parse_http`](../../docs/core_catalog/bindings/os.lm2#L13880):**

  ```lm2
  os.time\apr_util\date_parse_http(input_date)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вс, 06 ноя 1994 08:49:37 GMT  ; RFC 822, обновлено RFC 1123
  воскресенье, 06-ноябрь-94 08:49:37 GMT ; RFC 850, устарело RFC 1036
  Sun ноя 6 08:49:37 1994       ; ANSI C's asctime() format

  </details>

  **Реализация C:** [apr_date.c:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_date.c&lang=ru#line-145)

  Источник: [apr_date.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_date.h&lang=ru#line-62) · [LMX adapter: os.lm2:13872](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-13872) · [apr_date.h:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_date.h&lang=ru#line-73) · [LMX adapter: os.lm2:13872](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-13872)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_6b368021b454eb48).

  <a id="reading-method-capi_6b368021b454eb48"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`os.time\date_parse_rfc`](../../docs/core_catalog/bindings/os.lm2#L13889)

  Анализирует string, похожую на RFC 822 date. Это сделано для облегчения анализа дат. Следовательно, это будет анализировать более широкий диапазон дат, чем apr_date_parse_http.

  **Результат:** количество микросекунд apr_time_t с момента 1 января 1970 GMT,  или 0, если оно выходит за пределы диапазона или если дата недействительна.

  **Форма вызова [`apr_date_parse_rfc`](../../docs/core_catalog/bindings/os.lm2#L13889):**

  ```lm2
  os.time\apr_util\date_parse_rfc(input_date)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Известная почтовая программа (или плакат, если почтовая программа неизвестна), которую видели в дикой природе, включена в неизвестные format.

  Воскресенье, 06 ноябрь 1994 08:49:37 GMT  ; RFC 822, Обновлено RFC 1123
  Воскресенье, 06-ноябрь-94 08:49:37 GMT ; RFC 850, устарело RFC 1036
  Sun Nov 6 08:49:37 1994       ; ANSI C format asctime() Sun, 6 ноя 1994 08:49:37 GMT   ; RFC 822, обновлен RFC 1123
  Вс, 06 ноя 94 08:49:37 GMT    ; RFC 822
  Вс, 6 ноя 94 08:49:37 GMT     ; RFC 822
  Вс, 06 ноя 94 08:49 GMT       ; Unknown [drtr\@ast.cam.ac.uk] Вс, 6 ноя 94 08:49 GMT        ; Unknown [drtr\@ast.cam.ac.uk] Вс, 06 ноя 94 8:49:37 GMT     ; Unknown [Elm 70.85] Вс, 6 ноя 94 8:49:37 GMT      ; Неизвестно [Вяз 70.85]

  </details>

  **Реализация C:** [apr_date.c:319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_date.c&lang=ru#line-319)

  Источник: [apr_date.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_date.h&lang=ru#line-75) · [LMX adapter: os.lm2:13872](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-13872) · [apr_date.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_date.h&lang=ru#line-99) · [LMX adapter: os.lm2:13872](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-13872)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_6bc8f1e28e0ba5d1).

  <a id="reading-method-capi_6bc8f1e28e0ba5d1"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`os.time\rfc822_date`](../../docs/core_catalog/bindings/os.lm2#L13781)

  apr_rfc822_date эффективно форматирует даты в format RFC822. Это format фиксированной длины, для которого требуется APR_RFC822_DATA_LEN byte памяти, включая завершающий терминатор NUL.

  **Форма вызова [`apr_rfc822_date`](../../docs/core_catalog/bindings/os.lm2#L13781):**

  ```lm2
  os.time\apr\rfc822_date(input_date_str input_t)
  ```

  **Реализация C — варианты исходников:** [unix/timestr.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftime%2Funix%2Ftimestr.c&lang=ru#line-42) · [win32/timestr.c:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftime%2Fwin32%2Ftimestr.c&lang=ru#line-34)

  Источник: [apr_time.h:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_time.h&lang=ru#line-187) · [LMX adapter: os.lm2:13763](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-13763) · [apr_time.h:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_time.h&lang=ru#line-195) · [LMX adapter: os.lm2:13763](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-13763)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_3376efedcb637eec).

  <a id="reading-method-capi_3376efedcb637eec"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`os.time\strftime`](../../docs/core_catalog/bindings/os.lm2#L13800)

  Форматирует развернутое время в соответствии с указанным format.

  **Форма вызова [`apr_strftime`](../../docs/core_catalog/bindings/os.lm2#L13800):**

  ```lm2
  os.time\apr\strftime(input_s input_retsize input_max input_format input_tm)
  ```

  **Реализация C — варианты исходников:** [unix/timestr.c:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftime%2Funix%2Ftimestr.c&lang=ru#line-132) · [win32/timestr.c:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftime%2Fwin32%2Ftimestr.c&lang=ru#line-199)

  Источник: [apr_time.h:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_time.h&lang=ru#line-211) · [LMX adapter: os.lm2:13786](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-13786) · [apr_time.h:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_time.h&lang=ru#line-219) · [LMX adapter: os.lm2:13786](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-13786)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_6e56d70812d582f8).

  <a id="reading-method-capi_6e56d70812d582f8"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`os.time\time_exp_gmt`](../../docs/core_catalog/bindings/os.lm2#L13703)

  Преобразуйте время в его удобочитаемые компоненты (GMT).

  **Форма вызова [`apr_time_exp_gmt`](../../docs/core_catalog/bindings/os.lm2#L13703):**

  ```lm2
  os.time\apr\time_exp_gmt(input_result input_input)
  ```

  **Реализация C — варианты исходников:** [unix/time.c:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftime%2Funix%2Ftime.c&lang=ru#line-120) · [win32/time.c:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftime%2Fwin32%2Ftime.c&lang=ru#line-105)

  Источник: [apr_time.h:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_time.h&lang=ru#line-144) · [LMX adapter: os.lm2:13695](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-13695) · [apr_time.h:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_time.h&lang=ru#line-149) · [LMX adapter: os.lm2:13695](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-13695)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_adc89d8f25415d8c).

  <a id="reading-method-capi_adc89d8f25415d8c"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`os.time\time_exp_gmt_get`](../../docs/core_catalog/bindings/os.lm2#L13745)

  Преобразуйте значение времени из удобочитаемого format в числовое значение apr_time_t, которое всегда представляет GMT.

  **Форма вызова [`apr_time_exp_gmt_get`](../../docs/core_catalog/bindings/os.lm2#L13745):**

  ```lm2
  os.time\apr\time_exp_gmt_get(input_result input_input)
  ```

  **Реализация C — варианты исходников:** [unix/time.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftime%2Funix%2Ftime.c&lang=ru#line-167) · [win32/time.c:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftime%2Fwin32%2Ftime.c&lang=ru#line-257)

  Источник: [apr_time.h:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_time.h&lang=ru#line-169) · [LMX adapter: os.lm2:13730](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-13730) · [apr_time.h:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_time.h&lang=ru#line-175) · [LMX adapter: os.lm2:13730](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-13730)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_0f84c73a934ea3e9).

  <a id="reading-method-capi_0f84c73a934ea3e9"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

<a id="purpose-waiting"></a>
## Ожидание и интервалы

Ожидание приостанавливает работу на заданный интервал или до указанного условия.

| Аргументы | Назначение и применение |
| --- | --- |
| `ticks` | В SDL_GetCurrentTime — выходной указатель для текущего времени; в SDL_TimeToWindows — входное значение. SDL_Time содержит наносекунды от эпохи Unix. |
| `year`, `month`, `day` | Календарная дата: год, месяц 1–12 и день месяца. SDL_GetDayOfWeek возвращает 0–6, начиная с воскресенья; SDL_GetDayOfYear — 0–365. Недопустимая дата даёт -1. SDL_GetDaysInMonth использует только год и месяц. |
| `dwLowDateTime`, `dwHighDateTime` | Младшее и старшее 32-битные слова Windows FILETIME. SDL_TimeFromWindows читает их и возвращает SDL_Time; SDL_TimeToWindows записывает их по переданным указателям. |
| `t` | Интервал apr_sleep в микросекундах. Это длительность ожидания, а не абсолютная дата; фактическое ожидание может быть дольше. |
| `input`, `result` | apr_time_ansi_put читает time_t и записывает время APR. apr_time_exp_get читает календарную структуру и записывает числовое время; apr_time_exp_lt и apr_time_exp_tz читают числовое время и заполняют календарную структуру. result всегда обозначает выходное место; числовое время APR измеряется в микросекундах от эпохи Unix. |
| `offs` | Смещение от GMT в секундах для apr_time_exp_tz; положительное значение задаёт часовой пояс восточнее UTC. apr_time_exp_lt выбирает местный часовой пояс без этого аргумента. |

- [`os.time\GetCurrentTime`](../../docs/core_catalog/bindings/os.lm2#L14231)

  Получает текущее значение системных часов реального времени в наносекундах с января 1, 1970  по всемирному координированному времени (UTC).

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_GetCurrentTime`](../../docs/core_catalog/bindings/os.lm2#L14231):**

  ```lm2
  os.time\sdl\GetCurrentTime(input_ticks)
  ```

  <a id="worked-capi_58c79cf81c6945f7"></a>
  **Пример на LMX · `SDL_GetCurrentTime`**

  Сохраним ответ `GetCurrentTime` и отметим его в счётчике истинных ответов.

  ```lm2
  matches :int 0
  flag :native_bool os.time\sdl\GetCurrentTime(ticks)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  <details>
  <summary>Реализация C — варианты исходников (6)</summary>

  - [n3ds/SDL_systime.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftime%2Fn3ds%2FSDL_systime.c&lang=ru#line-109)
  - [ps2/SDL_systime.c:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftime%2Fps2%2FSDL_systime.c&lang=ru#line-35)
  - [psp/SDL_systime.c:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftime%2Fpsp%2FSDL_systime.c&lang=ru#line-68)
  - [unix/SDL_systime.c:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftime%2Funix%2FSDL_systime.c&lang=ru#line-102)
  - [vita/SDL_systime.c:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftime%2Fvita%2FSDL_systime.c&lang=ru#line-74)
  - [windows/SDL_systime.c:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftime%2Fwindows%2FSDL_systime.c&lang=ru#line-78)

  </details>

  Источник: [SDL_time.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_time.h&lang=ru#line-115) · [LMX adapter: os.lm2:14223](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-14223) · [SDL_time.h:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_time.h&lang=ru#line-127) · [LMX adapter: os.lm2:14223](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-14223)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_58c79cf81c6945f7).

  <a id="reading-method-capi_58c79cf81c6945f7"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`os.time\GetDayOfWeek`](../../docs/core_catalog/bindings/os.lm2#L14086)

  Получите день недели для календарной даты.

  **Результат:** значение между 0 и 6 (0  означает воскресенье), если дата действительна, или -1 в случае сбоя; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_GetDayOfWeek`](../../docs/core_catalog/bindings/os.lm2#L14086):**

  ```lm2
  os.time\sdl\GetDayOfWeek(input_year input_month input_day)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_time.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftime%2FSDL_time.c&lang=ru#line-115)

  Источник: [SDL_time.h:228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_time.h&lang=ru#line-228) · [LMX adapter: os.lm2:14076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-14076) · [SDL_time.h:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_time.h&lang=ru#line-241) · [LMX adapter: os.lm2:14076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-14076)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_23a8169279f48bde).

  <a id="reading-method-capi_23a8169279f48bde"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`os.time\GetDayOfYear`](../../docs/core_catalog/bindings/os.lm2#L14095)

  Получите день года для календарной даты.

  **Результат:** день года [0-365] , если дата действительна, или -1 в случае неудачи; вызовите SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_GetDayOfYear`](../../docs/core_catalog/bindings/os.lm2#L14095):**

  ```lm2
  os.time\sdl\GetDayOfYear(input_year input_month input_day)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_time.c:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftime%2FSDL_time.c&lang=ru#line-98)

  Источник: [SDL_time.h:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_time.h&lang=ru#line-213) · [LMX adapter: os.lm2:14076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-14076) · [SDL_time.h:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_time.h&lang=ru#line-226) · [LMX adapter: os.lm2:14076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-14076)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_12f235b24ecd6e20).

  <a id="reading-method-capi_12f235b24ecd6e20"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`os.time\GetDaysInMonth`](../../docs/core_catalog/bindings/os.lm2#L14072)

  Получить количество дней в месяце для данного года.

  **Результат:** количество дней в запрошенном месяце или -1 в случае неудачи; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_GetDaysInMonth`](../../docs/core_catalog/bindings/os.lm2#L14072):**

  ```lm2
  os.time\sdl\GetDaysInMonth(input_year input_month)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_time.c:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftime%2FSDL_time.c&lang=ru#line-74)

  Источник: [SDL_time.h:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_time.h&lang=ru#line-199) · [LMX adapter: os.lm2:14064](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-14064) · [SDL_time.h:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_time.h&lang=ru#line-211) · [LMX adapter: os.lm2:14064](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-14064)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6b6b34a096f4c7c7).

  <a id="reading-method-capi_6b6b34a096f4c7c7"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`os.time\TimeFromWindows`](../../docs/core_catalog/bindings/os.lm2#L14034)

  Преобразует наносекундные интервалы Windows FILETIME (100- с января 1, 1601)  во время SDL.

  **Результат:** преобразованное время SDL.

  **Форма вызова [`SDL_TimeFromWindows`](../../docs/core_catalog/bindings/os.lm2#L14034):**

  ```lm2
  os.time\sdl\TimeFromWindows(input_dwLowDateTime input_dwHighDateTime)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function принимает два битовых значения 32 structure FILETIME в качестве parameter.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_time.c:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftime%2FSDL_time.c&lang=ru#line-210)

  Источник: [SDL_time.h:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_time.h&lang=ru#line-182) · [LMX adapter: os.lm2:14026](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-14026) · [SDL_time.h:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_time.h&lang=ru#line-197) · [LMX adapter: os.lm2:14026](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-14026)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ce8458c3fc93a838).

  <a id="reading-method-capi_ce8458c3fc93a838"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`os.time\TimeToWindows`](../../docs/core_catalog/bindings/os.lm2#L14125)

  Преобразует время SDL в интервалы времени Windows FILETIME (100-наносекунды с января 1, 1601)..

  **Форма вызова [`SDL_TimeToWindows`](../../docs/core_catalog/bindings/os.lm2#L14125):**

  ```lm2
  os.time\sdl\TimeToWindows(input_ticks input_dwLowDateTime input_dwHighDateTime)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function заполняет два битовых значения 32 structure FILETIME.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_time.c:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftime%2FSDL_time.c&lang=ru#line-194)

  Источник: [SDL_time.h:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_time.h&lang=ru#line-164) · [LMX adapter: os.lm2:14117](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-14117) · [SDL_time.h:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_time.h&lang=ru#line-180) · [LMX adapter: os.lm2:14117](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-14117)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a60710deae84b656).

  <a id="reading-method-capi_a60710deae84b656"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`os.time\sleep`](../../docs/core_catalog/bindings/os.lm2#L13690)

  Сон на указанное количество микросекунд.

  **Форма вызова [`apr_sleep`](../../docs/core_catalog/bindings/os.lm2#L13690):**

  ```lm2
  os.time\apr\sleep(input_t)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  предупреждение: может спать дольше указанного времени.

  </details>

  **Реализация C — варианты исходников:** [unix/time.c:237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftime%2Funix%2Ftime.c&lang=ru#line-237) · [win32/time.c:312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftime%2Fwin32%2Ftime.c&lang=ru#line-312)

  Источник: [apr_time.h:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_time.h&lang=ru#line-178) · [LMX adapter: os.lm2:13685](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-13685) · [apr_time.h:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_time.h&lang=ru#line-183) · [LMX adapter: os.lm2:13685](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-13685)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_157454e1a40ae3f8).

  <a id="reading-method-capi_157454e1a40ae3f8"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`os.time\time_ansi_put`](../../docs/core_catalog/bindings/os.lm2#L13758)

  Преобразование ansi time_t в apr_time_t.

  **Форма вызова [`apr_time_ansi_put`](../../docs/core_catalog/bindings/os.lm2#L13758):**

  ```lm2
  os.time\apr\time_ansi_put(input_result input_input)
  ```

  **Реализация C — варианты исходников:** [unix/time.c:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftime%2Funix%2Ftime.c&lang=ru#line-66) · [win32/time.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftime%2Fwin32%2Ftime.c&lang=ru#line-82)

  Источник: [apr_time.h:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_time.h&lang=ru#line-125) · [LMX adapter: os.lm2:13750](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-13750) · [apr_time.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_time.h&lang=ru#line-130) · [LMX adapter: os.lm2:13750](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-13750)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_4e36f93219853dcb).

  <a id="reading-method-capi_4e36f93219853dcb"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`os.time\time_exp_get`](../../docs/core_catalog/bindings/os.lm2#L13738)

  Преобразование значения времени из удобочитаемого format в числовое значение apr_time_t (микросекунды, прошедшие с эпохи).

  **Форма вызова [`apr_time_exp_get`](../../docs/core_catalog/bindings/os.lm2#L13738):**

  ```lm2
  os.time\apr\time_exp_get(input_result input_input)
  ```

  **Реализация C — варианты исходников:** [unix/time.c:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftime%2Funix%2Ftime.c&lang=ru#line-138) · [win32/time.c:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftime%2Fwin32%2Ftime.c&lang=ru#line-226)

  Источник: [apr_time.h:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_time.h&lang=ru#line-160) · [LMX adapter: os.lm2:13730](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-13730) · [apr_time.h:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_time.h&lang=ru#line-166) · [LMX adapter: os.lm2:13730](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-13730)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_fc31fd26b23c19cf).

  <a id="reading-method-capi_fc31fd26b23c19cf"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`os.time\time_exp_lt`](../../docs/core_catalog/bindings/os.lm2#L13710)

  Преобразуйте время в его удобочитаемые компоненты в местном часовом поясе.

  **Форма вызова [`apr_time_exp_lt`](../../docs/core_catalog/bindings/os.lm2#L13710):**

  ```lm2
  os.time\apr\time_exp_lt(input_result input_input)
  ```

  **Реализация C — варианты исходников:** [unix/time.c:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftime%2Funix%2Ftime.c&lang=ru#line-126) · [win32/time.c:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftime%2Fwin32%2Ftime.c&lang=ru#line-139)

  Источник: [apr_time.h:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_time.h&lang=ru#line-152) · [LMX adapter: os.lm2:13695](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-13695) · [apr_time.h:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_time.h&lang=ru#line-157) · [LMX adapter: os.lm2:13695](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-13695)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_f0d846bd4809ec2f).

  <a id="reading-method-capi_f0d846bd4809ec2f"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`os.time\time_exp_tz`](../../docs/core_catalog/bindings/os.lm2#L13725)

  Преобразуйте время в его удобочитаемые компоненты, используя offset от GMT.

  **Форма вызова [`apr_time_exp_tz`](../../docs/core_catalog/bindings/os.lm2#L13725):**

  ```lm2
  os.time\apr\time_exp_tz(input_result input_input input_offs)
  ```

  **Реализация C — варианты исходников:** [unix/time.c:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftime%2Funix%2Ftime.c&lang=ru#line-112) · [win32/time.c:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftime%2Fwin32%2Ftime.c&lang=ru#line-121)

  Источник: [apr_time.h:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_time.h&lang=ru#line-133) · [LMX adapter: os.lm2:13715](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-13715) · [apr_time.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_time.h&lang=ru#line-140) · [LMX adapter: os.lm2:13715](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-13715)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_84a38d165422abb1).

  <a id="reading-method-capi_84a38d165422abb1"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

[Все группы операторов](../operators.ru.md)
