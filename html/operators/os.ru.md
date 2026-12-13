# Операционная система

Операционная система — библиотеки Apache APR, Apache APR-util, gb и SDL 3.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `os`.

Системные операции дают доступ к процессам, окружению, платформе и общим ресурсам приложения. Выбирайте раздел по ресурсу: загрузка модуля, запуск процесса, журналирование и время имеют собственный порядок подготовки и завершения.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| gb | [Справка](../../docs/core_catalog/bindings/bundles_extra_gb.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/os.lm2#L2005) | Память, строки, контейнеры, файлы и системные службы. |
| Apache APR | [Справка](../../docs/core_catalog/bindings/platform_extra_apr.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/os.lm2#L14) | Apache Portable Runtime предоставляет пулы, коллекции и абстракции операционной системы. |
| Apache APR-util | [Справка](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/os.lm2#L1738) | Дополнительные службы APR: кодирование, контейнеры, XML и доступ к данным. |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/os.lm2#L6658) | Платформенные службы, ввод, звук, графика и переносимые операции стандартной библиотеки. |

## Связанные группы

- [Память](os-memory.ru.md) — `os\memory`.
- [Пути файловой системы](os-path.ru.md) — `os\path`.
- [Потоки и синхронизация](os-thread.ru.md) — `os\thread`.
- [Время](os-time.ru.md) — `os\time`.

## Содержание

- [Процессы и окружение](#purpose-process)
- [Динамические модули](#purpose-libraries)
- [Сведения о платформе](#purpose-platform)
- [Время, задержки и планирование](#purpose-timing)
- [Сигналы, события и callback](#purpose-hooks)
- [Инициализация и завершение](#purpose-initialization)
- [Системные вспомогательные операции](#purpose-support)

<a id="purpose-process"></a>
## Процессы и окружение

Процесс получает аргументы и окружение при запуске; окружение также доступно как набор именованных значений.

### Цикл жизни приложения

Точки входа и уведомления связывают запуск приложения, обработку событий и завершение.

| Аргументы | Назначение и применение |
| --- | --- |
| `argc`, `argv`, `mainFunction`, `reserved` | Командная строка и функция входа приложения. `reserved` в `RunApp` передают как `NULL`. |
| `appinit`, `appiter`, `appevent`, `appquit`, `appstate` | Callbacks и состояние приложения: init записывает адрес состояния в `appstate`, остальные callbacks получают этот адрес. |
| `event`, `result` | Входное событие для `appevent` и результат приложения для `appquit`. |
| `callback`, `userdata`, `wait_complete` | Функция для главного потока и её данные; `wait_complete` задаёт ожидание завершения вызова. |
| `name`, `style`, `hInst` | Имя класса окна Windows, флаги его стиля и дескриптор экземпляра приложения для RegisterApp. |

- [`os\AppEvent`](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_16433e8a99b7f38b)

  Точка входа событий, реализованная в приложении, для приложений SDL_MAIN_USE_CALLBACKS.

  **Результат:** SDL_APP_FAILURE для завершения с ошибкой, SDL_APP_SUCCESS для успешного завершения, SDL_APP_CONTINUE для продолжения.

  **Форма вызова `SDL_AppEvent`:** Обработчик, предоставляемый приложением или платформенным переносом, требует явной реализации со стороны владельца

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Приложения реализуют эту function при использовании SDL_MAIN_USE_CALLBACKS. Если вы используете стандартную function "main", вам не следует ее указывать.

  Эта function вызывается SDL по мере необходимости после того, как SDL_AppInit возвращает SDL_APP_CONTINUE. Он вызывается один раз для каждого нового события.

  (В настоящее время) нет никакой гарантии относительно того, из какого thread это будет вызвано; любой thread, помещающий событие в queue SDL, вызовет эту function. SDL отвечает за прокачку queue событий между каждым вызовом SDL_AppIterate, поэтому при нормальной работе следует получать события только последовательным образом, но будьте осторожны, если у вас есть thread, который явно вызывает SDL_PushEvent. SDL , который сам будет помещать события в queue в main thread.

  События, отправленные в эту function, не принадлежат приложению; если вам нужно сохранить данные, вам следует скопировать их.

  Эта function не должна переходить в бесконечный основной цикл; он должен соответствующим образом обработать предоставленное событие и вернуться.

  parameter `appstate` — это необязательный pointer, предоставляемый приложением во время SDL_AppInit(). Если приложение никогда не предоставляло pointer, это будет NULL.

  Если эта function возвращает SDL_APP_CONTINUE, приложение продолжит нормальную работу, получая повторные вызовы SDL_AppIterate и SDL_AppEvent на протяжении всего срока службы программы. Если эта function возвращает значение, SDL_APP_FAILURE, SDL  вызовет SDL_AppQuit и завершит процесс с кодом завершения, который сообщает платформе об ошибке. Если он возвращает SDL_APP_SUCCESS, SDL , вызывает SDL_AppQuit и завершается кодом завершения, который сообщает платформе об успехе.

  Эта function запускается при возникновении нового события (ввод мыши, нажатие клавиш и т. д.).

  потокобезопасность: эта function может вызываться одновременно с SDL_AppIterate() или SDL_AppQuit() для событий, не отправленных из main thread.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_AppInit
  са: SDL_AppIterate

  </details>

  Источник: [load-bitmaps.c:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fexamples%2Fasyncio%2F01-load-bitmaps%2Fload-bitmaps.c&lang=ru#line-60) · [SDL_main.h:398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_main.h&lang=ru#line-398) · [Описание LMX: platform_extra_sdl3.lmx:4657](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_sdl3.lmx&lang=ru#line-4657)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_16433e8a99b7f38b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_AppEvent](https://wiki.libsdl.org/SDL3/SDL_AppEvent) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`os\AppInit`](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1777e9ffd18d1ac6)

  Реализованная в приложении начальная точка входа для приложений SDL_MAIN_USE_CALLBACKS.

  **Результат:** SDL_APP_FAILURE для завершения с ошибкой, SDL_APP_SUCCESS для успешного завершения, SDL_APP_CONTINUE для продолжения.

  **Форма вызова `SDL_AppInit`:** Обработчик, предоставляемый приложением или платформенным переносом, требует явной реализации со стороны владельца

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Приложения реализуют эту function при использовании SDL_MAIN_USE_CALLBACKS. Если вы используете стандартную function "main", вам не следует ее указывать.

  Эта function вызывается SDL один раз при запуске. function должна инициализировать все необходимое, возможно, создавать окна, открывать аудиоустройства и т. д. parameter `argc` и `argv` работают так же, как и со стандартной function "main".

  Эта function не должна переходить в бесконечный основной цикл; он должен выполнить любую требуемую одноразовую настройку, а затем вернуться.

  Приложение может дополнительно назначить pointer на `*appstate`. Этот pointer будет предоставляться при каждом будущем вызове других точек входа, чтобы позволить сохранять состояние приложения между function без необходимости использования глобальной переменной. Если этот parameter не установлен, в будущих точках входа pointer будет NULL.

  Если эта function вернет SDL_APP_CONTINUE, приложение перейдет к нормальной работе и начнет получать повторные вызовы SDL_AppIterate и SDL_AppEvent на протяжении всего срока службы программы. Если эта function вернет значение, SDL_APP_FAILURE, SDL  вызовет SDL_AppQuit и завершит процесс с кодом завершения, который сообщает платформе об ошибке. Если он возвращает SDL_APP_SUCCESS, SDL , вызывает SDL_AppQuit и завершается кодом завершения, который сообщает платформе об успехе.

  Эта function вызывается SDL в main thread.

  Эта function запускается один раз при запуске.

  потокобезопасность: эта function вызывается SDL один раз при запуске в одном thread.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_AppIterate
  са: SDL_AppEvent
  са: SDL_AppQuit

  </details>

  Источник: [load-bitmaps.c:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fexamples%2Fasyncio%2F01-load-bitmaps%2Fload-bitmaps.c&lang=ru#line-26) · [SDL_main.h:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_main.h&lang=ru#line-298) · [Описание LMX: platform_extra_sdl3.lmx:4659](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_sdl3.lmx&lang=ru#line-4659)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1777e9ffd18d1ac6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_AppInit](https://wiki.libsdl.org/SDL3/SDL_AppInit) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`os\AppIterate`](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7f7223a500a4c7b4)

  Реализованная в приложении точка входа итерации для приложений SDL_MAIN_USE_CALLBACKS.

  **Результат:** SDL_APP_FAILURE для завершения с ошибкой, SDL_APP_SUCCESS для успешного завершения, SDL_APP_CONTINUE для продолжения.

  **Форма вызова `SDL_AppIterate`:** Обработчик, предоставляемый приложением или платформенным переносом, требует явной реализации со стороны владельца

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Приложения реализуют эту function при использовании SDL_MAIN_USE_CALLBACKS. Если вы используете стандартную function "main", вам не следует ее указывать.

  Эта function вызывается SDL повторно после того, как SDL_AppInit возвращает SDL_APP_CONTINUE. function должна работать как одна итерация основного цикла программы; обычно он должен обновлять любое необходимое состояние и рисовать новый frame видео.

  На некоторых платформах эта function будет вызываться с частотой обновления дисплея (которая может меняться в течение срока службы вашего приложения!). Никаких обещаний относительно того, с какой частотой может работать эта function, не дано. Вам следует использовать function таймера SDL, если вам нужно узнать, сколько времени прошло с момента последней итерации.

  Во время этой function нет необходимости обрабатывать queue событий SDL; SDL будет отправлять события по мере их поступления в SDL_AppEvent, и в большинстве случаев queue событий будет пустой, когда эта function так или иначе запускается.

  Эта function не должна переходить в бесконечный основной цикл; он должен выполнить одну итерацию того, что делает программа, и вернуться.

  parameter `appstate` — это необязательный pointer, предоставляемый приложением во время SDL_AppInit(). Если приложение никогда не предоставляло pointer, это будет NULL.

  Если эта function возвращает SDL_APP_CONTINUE, приложение продолжит нормальную работу, получая повторные вызовы SDL_AppIterate и SDL_AppEvent на протяжении всего срока службы программы. Если эта function возвращает значение, SDL_APP_FAILURE, SDL  вызовет SDL_AppQuit и завершит процесс с кодом завершения, который сообщает платформе об ошибке. Если он возвращает SDL_APP_SUCCESS, SDL , вызывает SDL_AppQuit и завершается кодом завершения, который сообщает платформе об успехе.

  Эта function вызывается SDL в main thread.

  Эта function запускается один раз за frame и является сердцем программы.

  безопасность thread: эта function может вызываться одновременно с SDL_AppEvent() для событий, не отправленных в main thread.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_AppInit
  са: SDL_AppEvent

  </details>

  Источник: [load-bitmaps.c:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fexamples%2Fasyncio%2F01-load-bitmaps%2Fload-bitmaps.c&lang=ru#line-70) · [SDL_main.h:347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_main.h&lang=ru#line-347) · [Описание LMX: platform_extra_sdl3.lmx:4661](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_sdl3.lmx&lang=ru#line-4661)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7f7223a500a4c7b4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_AppIterate](https://wiki.libsdl.org/SDL3/SDL_AppIterate) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`os\AppQuit`](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ebd2fb37871bcc9c)

  Реализованная в приложении точка входа deinit для приложений SDL_MAIN_USE_CALLBACKS.

  **Форма вызова `SDL_AppQuit`:** Обработчик, предоставляемый приложением или платформенным переносом, требует явной реализации со стороны владельца

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Приложения реализуют эту function при использовании SDL_MAIN_USE_CALLBACKS. Если вы используете стандартную function "main", вам не следует ее указывать.

  Эта function вызывается SDL один раз перед завершением программы.

  Эта function будет вызываться во всех случаях, даже если SDL_AppInit запрашивает завершение при запуске.

  Эта function не должна переходить в бесконечный основной цикл; он должен деинициализировать все необходимые ресурсы, выполнить все действия по завершению работы и вернуться.

  Вам не нужно вызывать SDL_Quit() в этой function, так как SDL вызовет ее после возврата из этой function и до завершения процесса, но это безопасно.

  parameter `appstate` — это необязательный pointer, предоставляемый приложением во время SDL_AppInit(). Если приложение никогда не предоставляло pointer, это будет NULL. Этот вызов function — это последний раз, когда этот pointer предоставляется, поэтому все ресурсы, связанные с ним, должны быть очищены здесь.

  Эта function вызывается SDL в main thread.

  Эта function запускается один раз при выключении.

  безопасность thread: SDL_AppEvent() может вызываться одновременно с этой function, если другие thread, отправляющие события, все еще активны.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_AppInit

  </details>

  Источник: [load-bitmaps.c:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fexamples%2Fasyncio%2F01-load-bitmaps%2Fload-bitmaps.c&lang=ru#line-113) · [SDL_main.h:447](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_main.h&lang=ru#line-447) · [Описание LMX: platform_extra_sdl3.lmx:4663](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_sdl3.lmx&lang=ru#line-4663)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ebd2fb37871bcc9c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_AppQuit](https://wiki.libsdl.org/SDL3/SDL_AppQuit) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`os\EnterAppMainCallbacks`](../../docs/core_catalog/bindings/os.lm2#L7430)

  Точка входа для использования SDL в SDL_MAIN_USE_CALLBACKS.

  **Результат:** стандартное основное return value Unix.

  **Форма вызова [`SDL_EnterAppMainCallbacks`](../../docs/core_catalog/bindings/os.lm2#L7430):**

  ```lm2
  os\sdl\EnterAppMainCallbacks(input_argc input_argv input_appinit input_appiter input_appevent input_appquit)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Как правило, вам не следует вызывать эту function напрямую. Это существует только для того, чтобы как можно скорее передать работу SDL, где у него гораздо больше контроля и функциональности, и сделать встроенный код в SDL_main.h как можно меньшим.

  Не все платформы используют это, фактическое использование скрыто в волшебной библиотеке только для заголовков, и вам не следует вызывать ее напрямую, если вы _really_ не знаете, что делаете.

  безопасность потоков: небезопасно вызывать это где-либо, кроме как единственного вызова function в SDL_main.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C — варианты исходников:** [emscripten/SDL_sysmain_callbacks.c:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fmain%2Femscripten%2FSDL_sysmain_callbacks.c&lang=ru#line-89) · [generic/SDL_sysmain_callbacks.c:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fmain%2Fgeneric%2FSDL_sysmain_callbacks.c&lang=ru#line-54) · [ngage/SDL_sysmain_callbacks.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fmain%2Fngage%2FSDL_sysmain_callbacks.c&lang=ru#line-25)

  Источник: [SDL_main.h:584](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_main.h&lang=ru#line-584) · [Адаптер LMX: os.lm2:7413](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-7413) · [SDL_main.h:609](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_main.h&lang=ru#line-609) · [Адаптер LMX: os.lm2:7413](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-7413)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d2a983008b88633a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_EnterAppMainCallbacks](https://wiki.libsdl.org/SDL3/SDL_EnterAppMainCallbacks) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`os\IsMainThread`](../../docs/core_catalog/bindings/os.lm2#L7827)

  Возвращает значение, является ли это main thread.

  **Результат:** true, если этот thread является основным, или false в противном случае.

  **Форма вызова [`SDL_IsMainThread`](../../docs/core_catalog/bindings/os.lm2#L7827):**

  ```lm2
  os\sdl\IsMainThread()
  ```

  <a id="worked-capi_d101cc35c238a113"></a>
  **Пример на LMX · `SDL_IsMainThread`**

  Перед операцией с окном проверим, выполняется ли код в главном потоке SDL.

  ```lm2
  OnMainThread:
      return: native_bool
      run:
          return: os\sdl\IsMainThread()
  ```

  При ложном результате работу с окном нужно передать главному потоку.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  На платформах Apple main thread является thread, который запускает точку входа main() вашей программы. На других платформах main thread является тот, который вызывает SDL_Init(SDL_INIT_VIDEO), , который обычно должен запускать точку входа main() вашей программы. Если вы используете основные callback, SDL_AppInit(), SDL_AppIterate(),  и SDL_AppQuit() вызываются в main thread.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_RunOnMainThread

  </details>

  **Реализация C:** [SDL.c:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2FSDL.c&lang=ru#line-272)

  Источник: [SDL_init.h:312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_init.h&lang=ru#line-312) · [Адаптер LMX: os.lm2:7701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-7701) · [SDL_init.h:330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_init.h&lang=ru#line-330) · [Адаптер LMX: os.lm2:7701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-7701)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d101cc35c238a113).

  **По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Параллельные вычисления](https://ru.wikipedia.org/wiki/%D0%9F%D0%B0%D1%80%D0%B0%D0%BB%D0%BB%D0%B5%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D0%B2%D1%8B%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_IsMainThread](https://wiki.libsdl.org/SDL3/SDL_IsMainThread) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`os\RegisterApp`](../../docs/core_catalog/bindings/os.lm2#L7313)

  Зарегистрируйте class окна win32 для использования SDL.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_RegisterApp`](../../docs/core_catalog/bindings/os.lm2#L7313):**

  ```lm2
  os\sdl\RegisterApp(input_name input_style input_hInst)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Его можно вызвать для установки class окна приложения при запуске. Можно безопасно вызывать это несколько раз, пока каждый вызов в конечном итоге соединяется с вызовом SDL_UnregisterApp, но вторая попытка регистрации, пока предыдущая регистрация все еще активна, будет игнорироваться, за исключением увеличения счетчика.

  Большинству приложений не нужно и не следует вызывать это напрямую; SDL вызовет его при инициализации видеоподсистемы.

  Если `name` — это NULL, SDL , в настоящее время для стиля используется `(CS_BYTEALIGNCLIENT | CS_OWNDC)`, независимо от того, что здесь указано.

  thread-safe: эта function не является thread-safe.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C — варианты исходников:** [SDL_core_unsupported.c:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fcore%2FSDL_core_unsupported.c&lang=ru#line-76) · [SDL_video_unsupported.c:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video_unsupported.c&lang=ru#line-29) · [SDL_windowsevents.c:2807](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2Fwindows%2FSDL_windowsevents.c&lang=ru#line-2807)

  Источник: [SDL_main.h:614](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_main.h&lang=ru#line-614) · [Адаптер LMX: os.lm2:7300](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-7300) · [SDL_main.h:641](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_main.h&lang=ru#line-641) · [Адаптер LMX: os.lm2:7300](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-7300)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f2c3d41a0b2497a3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_RegisterApp](https://wiki.libsdl.org/SDL3/SDL_RegisterApp) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`os\RunApp`](../../docs/core_catalog/bindings/os.lm2#L7454)

  Инициализирует и запускает приложение SDL, выполняя инициализацию для конкретной платформы перед вызовом вашего mainFunction и очистку после его возврата, если это необходимо для конкретной платформы, в противном случае он просто вызывает mainFunction.

  **Результат:** return value из mainFunction: 0  в случае успеха, в противном случае — неудачи; SDL_GetError() может содержать дополнительную информацию об ошибке.

  **Форма вызова [`SDL_RunApp`](../../docs/core_catalog/bindings/os.lm2#L7454):**

  ```lm2
  os\sdl\RunApp(input_argc input_argv input_mainFunction input_reserved)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вы можете использовать это, если хотите использовать свою собственную реализацию main() без использования SDL_main (например, при использовании SDL_MAIN_HANDLED). Используя это, вы делаете
  *не* нужен SDL_SetMainReady().

  Если `argv` — это NULL, SDL , он предоставит argument командной строки, либо запросив их у OS, если это возможно, либо предоставив array-заполнитель, если нет.

  SDL_RunApp(), специфичный для Win32, который выполняет большую часть работы SDL_main, на основе SDL_windows_main.c, размещенного в открытом доступе Сэмом Лантингой 4/13/98.

  безопасность thread: обычно вызывается один раз, перед запуском, из начального thread процесса.

  Функция доступна с версии SDL 3.2.0.

  </details>

  <details>
  <summary>Реализация C — варианты исходников (6)</summary>

  - [SDL_runapp.c:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fmain%2FSDL_runapp.c&lang=ru#line-34)
  - [emscripten/SDL_sysmain_runapp.c:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fmain%2Femscripten%2FSDL_sysmain_runapp.c&lang=ru#line-36)
  - [n3ds/SDL_sysmain_runapp.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fmain%2Fn3ds%2FSDL_sysmain_runapp.c&lang=ru#line-30)
  - [ps2/SDL_sysmain_runapp.c:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fmain%2Fps2%2FSDL_sysmain_runapp.c&lang=ru#line-69)
  - [psp/SDL_sysmain_runapp.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fmain%2Fpsp%2FSDL_sysmain_runapp.c&lang=ru#line-73)
  - [windows/SDL_sysmain_runapp.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fmain%2Fwindows%2FSDL_sysmain_runapp.c&lang=ru#line-31)

  </details>

  Источник: [SDL_sysmain_runapp.c:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fmain%2Fwindows%2FSDL_sysmain_runapp.c&lang=ru#line-28) · [SDL_main.h:551](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_main.h&lang=ru#line-551) · [Адаптер LMX: os.lm2:7435](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-7435)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_58b8860345fb186f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_RunApp](https://wiki.libsdl.org/SDL3/SDL_RunApp) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`os\RunOnMainThread`](../../docs/core_catalog/bindings/os.lm2#L7181)

  Вызов function в main thread во время обработки события.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_RunOnMainThread`](../../docs/core_catalog/bindings/os.lm2#L7181):**

  ```lm2
  os\sdl\RunOnMainThread(input_callback input_userdata input_wait_complete)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если это вызывается в main thread, callback выполняется немедленно.
  Если это вызывается в другом thread, этот callback ставится в очередь для выполнения в main thread во время обработки событий.

  Будьте осторожны с взаимоблокировками при использовании этой function. Вы не должны заставлять main thread ждать текущего thread, пока эта function вызывается с `wait_complete` true.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_IsMainThread

  </details>

  **Реализация C:** [SDL_events.c:1405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fevents%2FSDL_events.c&lang=ru#line-1405)

  Источник: [SDL_init.h:343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_init.h&lang=ru#line-343) · [Адаптер LMX: os.lm2:7170](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-7170) · [SDL_init.h:367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_init.h&lang=ru#line-367) · [Адаптер LMX: os.lm2:7170](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-7170)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_47a3c881b263302a).

  **По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Параллельные вычисления](https://ru.wikipedia.org/wiki/%D0%9F%D0%B0%D1%80%D0%B0%D0%BB%D0%BB%D0%B5%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D0%B2%D1%8B%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_RunOnMainThread](https://wiki.libsdl.org/SDL3/SDL_RunOnMainThread) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`os\SetMainReady`](../../docs/core_catalog/bindings/os.lm2#L7968)

  Обход сбоя SDL_Init(), если SDL_main() не используется в качестве точки входа.

  **Форма вызова [`SDL_SetMainReady`](../../docs/core_catalog/bindings/os.lm2#L7968):**

  ```lm2
  os\sdl\SetMainReady()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function определена в SDL_main.h вместе с правилом препроцессора переопределить main() как SDL_main(). Таким образом, чтобы гарантировать, что ваша function main() не будет изменена, необходимо определить SDL_MAIN_HANDLED перед включением SDL.h.

  thread-safe: эта function не является thread-safe.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_Init

  </details>

  **Реализация C:** [SDL.c:263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2FSDL.c&lang=ru#line-263)

  Источник: [SDL_main.h:534](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_main.h&lang=ru#line-534) · [Адаптер LMX: os.lm2:7891](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-7891) · [SDL_main.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_main.h&lang=ru#line-549) · [Адаптер LMX: os.lm2:7891](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-7891)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3e399e4afaaea0e0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_SetMainReady](https://wiki.libsdl.org/SDL3/SDL_SetMainReady) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`os\UnregisterApp`](../../docs/core_catalog/bindings/os.lm2#L7974)

  Отмените регистрацию class окна win32 из вызова SDL_RegisterApp.

  **Форма вызова [`SDL_UnregisterApp`](../../docs/core_catalog/bindings/os.lm2#L7974):**

  ```lm2
  os\sdl\UnregisterApp()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это можно вызвать для отмены эффектов SDL_RegisterApp.

  Большинству приложений не нужно и не следует вызывать это напрямую; SDL будет вызывать его при деинициализации видеоподсистемы.

  Можно безопасно вызывать это несколько раз, если каждый вызов в конечном итоге будет связан с предыдущим вызовом SDL_RegisterApp. Регистрация class окна будет отменена только тогда, когда счетчик регистрации в SDL_RegisterApp уменьшится до нуля посредством вызовов этой function.

  Отменяет регистрацию class окна, зарегистрированного в SDL_RegisterApp выше.

  thread-safe: эта function не является thread-safe.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C — варианты исходников:** [SDL_core_unsupported.c:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fcore%2FSDL_core_unsupported.c&lang=ru#line-91) · [SDL_video_unsupported.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video_unsupported.c&lang=ru#line-37) · [SDL_windowsevents.c:2863](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2Fwindows%2FSDL_windowsevents.c&lang=ru#line-2863)

  Источник: [SDL_windowsevents.c:2862](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2Fwindows%2FSDL_windowsevents.c&lang=ru#line-2862) · [SDL_main.h:643](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_main.h&lang=ru#line-643) · [Адаптер LMX: os.lm2:7891](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-7891)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_39150ed3c0075b9f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_UnregisterApp](https://wiki.libsdl.org/SDL3/SDL_UnregisterApp) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`os\main`](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_293475c79c20503d)

  Предоставляемая приложением function для входа в программу.

  **Результат:** основной код возврата ANSI-C; обычно 0 считается успешным завершением программы, а небольшие ненулевые значения считаются ошибками.

  **Форма вызова `SDL_main`:** Обработчик, предоставляемый приложением или платформенным переносом, требует явной реализации со стороны владельца

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Приложения не создают эту function напрямую; вместо этого им следует создать стандартную function ANSI-C `main`. Если SDL необходимо вставить некоторый код запуска перед запуском `main` или платформа на самом деле не поддерживает _use_, function под названием "main", SDL  совершит магическую макрос, чтобы переопределить `main` в `SDL_main` и предоставить свой собственный `main`.

  Приложения должны включать `SDL_main.h` в тот же файл, что и их function `main`, и им не следует использовать этот символ для чего-либо еще в этом файле, поскольку он может быть переопределен.

  Эта function предоставляется приложением только в том случае, если оно не использует SDL_MAIN_USE_CALLBACKS.

  Запуск программы — удивительно сложная тема. Более подробное объяснение см. в [README-main-functions](README-main-functions) (или в docs/README-main-functions.md в дереве исходного кода).

  потокобезопасность: это точка входа в программу.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация в заголовке:** [SDL_main_impl.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_main_impl.h&lang=ru#line-55) · [Описание LMX: platform_extra_sdl3.lmx:6297](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_sdl3.lmx&lang=ru#line-6297)

  Источник: [SDL_main.h:501](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_main.h&lang=ru#line-501) · [Описание LMX: platform_extra_sdl3.lmx:6297](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_sdl3.lmx&lang=ru#line-6297) · [SDL_main.h:532](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_main.h&lang=ru#line-532) · [Описание LMX: platform_extra_sdl3.lmx:6297](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_sdl3.lmx&lang=ru#line-6297)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_293475c79c20503d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_main](https://wiki.libsdl.org/SDL3/SDL_main) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

### Окружение и свойства приложения

Именованные параметры хранят значения окружения, настройки и свойства приложения.

| Аргументы | Назначение и применение |
| --- | --- |
| `env`, `populated` | SDL environment хранит набор переменных; `populated` выбирает копирование текущего process environment при создании. |
| `name`, `envvar`, `value`, `overwrite` | Имя выбирает переменную; setter записывает `value`, `overwrite` разрешает замену. APR env_get записывает найденное значение через выходной `value`. |
| `pool` | APR `pool` владеет возвращённой копией строкового значения. |

- [`os\CreateEnvironment`](../../docs/core_catalog/bindings/os.lm2#L7579)

  Создайте набор переменных среды

  **Результат:** pointer на новую среду или NULL в случае сбоя; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_CreateEnvironment`](../../docs/core_catalog/bindings/os.lm2#L7579):**

  ```lm2
  os\sdl\CreateEnvironment(input_populated)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  безопасность thread: если `populated` имеет значение false, можно безопасно вызывать эту function из любого thread, в противном случае это безопасно, если никакие другие thread не вызывают setenv() или unsetenv().

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetEnvironmentVariable
  са: SDL_GetEnvironmentVariables
  са: SDL_SetEnvironmentVariable
  са: SDL_UnsetEnvironmentVariable
  са: SDL_DestroyEnvironment

  </details>

  **Реализация C:** [SDL_getenv.c:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_getenv.c&lang=ru#line-89)

  Источник: [SDL_stdinc.h:1675](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-1675) · [Адаптер LMX: os.lm2:7572](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-7572) · [SDL_stdinc.h:1695](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-1695) · [Адаптер LMX: os.lm2:7572](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-7572)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_49e2d8e9e0cf1f7a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_CreateEnvironment](https://wiki.libsdl.org/SDL3/SDL_CreateEnvironment) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`os\DestroyEnvironment`](../../docs/core_catalog/bindings/os.lm2#L7997)

  Уничтожить набор переменных среды.

  **Форма вызова [`SDL_DestroyEnvironment`](../../docs/core_catalog/bindings/os.lm2#L7997):**

  ```lm2
  os\sdl\DestroyEnvironment(input_env)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  безопасность thread: эту function можно безопасно вызывать из любого thread, пока среда больше не используется.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_CreateEnvironment

  </details>

  **Реализация C:** [SDL_getenv.c:318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_getenv.c&lang=ru#line-318)

  Источник: [SDL_stdinc.h:1783](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-1783) · [Адаптер LMX: os.lm2:7992](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-7992) · [SDL_stdinc.h:1795](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-1795) · [Адаптер LMX: os.lm2:7992](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-7992)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0b176b03917fb8f2).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_DestroyEnvironment](https://wiki.libsdl.org/SDL3/SDL_DestroyEnvironment) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`os\GetEnvironment`](../../docs/core_catalog/bindings/os.lm2#L7878)

  Получите среду процесса.

  **Результат:** pointer на среду процесса или NULL при сбое; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_GetEnvironment`](../../docs/core_catalog/bindings/os.lm2#L7878):**

  ```lm2
  os\sdl\GetEnvironment()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Он инициализируется при запуске приложения и на него не влияют вызовы setenv() и unsetenv() после этого момента. Используйте SDL_SetEnvironmentVariable() и SDL_UnsetEnvironmentVariable(), если вы хотите изменить эту среду, или SDL_setenv_unsafe() или SDL_unsetenv_unsafe(), если вы хотите, чтобы изменения сохранялись в среде выполнения C после SDL_Quit().

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetEnvironmentVariable
  са: SDL_GetEnvironmentVariables
  са: SDL_SetEnvironmentVariable
  са: SDL_UnsetEnvironmentVariable

  </details>

  **Реализация C:** [SDL_getenv.c:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_getenv.c&lang=ru#line-66)

  Источник: [SDL_stdinc.h:1652](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-1652) · [Адаптер LMX: os.lm2:7870](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-7870) · [SDL_stdinc.h:1673](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-1673) · [Адаптер LMX: os.lm2:7870](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-7870)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0dd8ca0d8e317684).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetEnvironment](https://wiki.libsdl.org/SDL3/SDL_GetEnvironment) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`os\GetEnvironmentVariable`](../../docs/core_catalog/bindings/os.lm2#L7468)

  Получите значение переменной в среде.

  **Результат:** pointer на значение переменной или NULL, если его невозможно найти.

  **Форма вызова [`SDL_GetEnvironmentVariable`](../../docs/core_catalog/bindings/os.lm2#L7468):**

  ```lm2
  os\sdl\GetEnvironmentVariable(input_env input_name)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetEnvironment
  са: SDL_CreateEnvironment
  са: SDL_GetEnvironmentVariables
  са: SDL_SetEnvironmentVariable
  са: SDL_UnsetEnvironmentVariable

  </details>

  **Реализация C:** [SDL_getenv.c:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_getenv.c&lang=ru#line-155)

  Источник: [SDL_stdinc.h:1697](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-1697) · [Адаптер LMX: os.lm2:7459](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-7459) · [SDL_stdinc.h:1715](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-1715) · [Адаптер LMX: os.lm2:7459](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-7459)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5ac6eab9fd1974fe).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetEnvironmentVariable](https://wiki.libsdl.org/SDL3/SDL_GetEnvironmentVariable) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`os\GetEnvironmentVariables`](../../docs/core_catalog/bindings/os.lm2#L7988)

  Получите все переменные в среде.

  **Результат:** NULL завершаемый array pointer на переменные среды в форме "variable=value" или NULL в случае сбоя; вызовите SDL_GetError() для получения дополнительной информации. Это единственное выделение, которое следует освободить с помощью SDL_free(), когда оно больше не нужно.

  **Форма вызова [`SDL_GetEnvironmentVariables`](../../docs/core_catalog/bindings/os.lm2#L7988):**

  ```lm2
  os\sdl\GetEnvironmentVariables(input_env)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetEnvironment
  са: SDL_CreateEnvironment
  са: SDL_GetEnvironmentVariables
  са: SDL_SetEnvironmentVariable
  са: SDL_UnsetEnvironmentVariable

  </details>

  **Реализация C:** [SDL_getenv.c:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_getenv.c&lang=ru#line-221)

  Источник: [SDL_stdinc.h:1717](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-1717) · [Адаптер LMX: os.lm2:7979](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-7979) · [SDL_stdinc.h:1736](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-1736) · [Адаптер LMX: os.lm2:7979](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-7979)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7e2f2a62dfd4e5bf).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetEnvironmentVariables](https://wiki.libsdl.org/SDL3/SDL_GetEnvironmentVariables) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`os\SetEnvironmentVariable`](../../docs/core_catalog/bindings/os.lm2#L7500)

  Установите значение переменной в среде.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_SetEnvironmentVariable`](../../docs/core_catalog/bindings/os.lm2#L7500):**

  ```lm2
  os\sdl\SetEnvironmentVariable(input_env input_name input_value input_overwrite)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetEnvironment
  са: SDL_CreateEnvironment
  са: SDL_GetEnvironmentVariable
  са: SDL_GetEnvironmentVariables
  са: SDL_UnsetEnvironmentVariable

  </details>

  **Реализация C:** [SDL_getenv.c:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_getenv.c&lang=ru#line-252)

  Источник: [SDL_stdinc.h:1738](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-1738) · [Адаптер LMX: os.lm2:7486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-7486) · [SDL_stdinc.h:1760](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-1760) · [Адаптер LMX: os.lm2:7486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-7486)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ae736995ea2c6229).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_SetEnvironmentVariable](https://wiki.libsdl.org/SDL3/SDL_SetEnvironmentVariable) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`os\UnsetEnvironmentVariable`](../../docs/core_catalog/bindings/os.lm2#L7481)

  Очистите переменную из среды.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_UnsetEnvironmentVariable`](../../docs/core_catalog/bindings/os.lm2#L7481):**

  ```lm2
  os\sdl\UnsetEnvironmentVariable(input_env input_name)
  ```

  <a id="worked-capi_2cd888fe531c9cf6"></a>
  **Пример на LMX · `SDL_UnsetEnvironmentVariable`**

  Сохраним ответ `UnsetEnvironmentVariable` и отметим его в счётчике истинных ответов.

  ```lm2
  int: matches := 0
  native_bool: flag := os\sdl\UnsetEnvironmentVariable(env name)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetEnvironment
  са: SDL_CreateEnvironment
  са: SDL_GetEnvironmentVariable
  са: SDL_GetEnvironmentVariables
  са: SDL_SetEnvironmentVariable
  са: SDL_UnsetEnvironmentVariable

  </details>

  **Реализация C:** [SDL_getenv.c:293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_getenv.c&lang=ru#line-293)

  Источник: [SDL_stdinc.h:1762](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-1762) · [Адаптер LMX: os.lm2:7472](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-7472) · [SDL_stdinc.h:1781](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-1781) · [Адаптер LMX: os.lm2:7472](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-7472)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2cd888fe531c9cf6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_UnsetEnvironmentVariable](https://wiki.libsdl.org/SDL3/SDL_UnsetEnvironmentVariable) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`os\getenv`](../../docs/core_catalog/bindings/os.lm2#L7052)

  Получите значение переменной в среде.

  **Результат:** pointer на значение переменной или NULL, если его невозможно найти.

  **Форма вызова [`SDL_getenv`](../../docs/core_catalog/bindings/os.lm2#L7052):**

  ```lm2
  os\sdl\getenv(input_name)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Имя переменной чувствительно к регистру на всех платформах.

  Эта function использует кэшированную копию среды SDL и является thread-safe.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_getenv.c:620](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_getenv.c&lang=ru#line-620)

  Источник: [SDL_stdinc.h:1797](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-1797) · [Адаптер LMX: os.lm2:7030](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-7030) · [SDL_stdinc.h:1812](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-1812) · [Адаптер LMX: os.lm2:7030](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-7030)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_da1d10744d2ccfef).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_getenv](https://wiki.libsdl.org/SDL3/SDL_getenv) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`os\getenv_unsafe`](../../docs/core_catalog/bindings/os.lm2#L7059)

  Получите значение переменной в среде.

  **Результат:** pointer на значение переменной или NULL, если его невозможно найти.

  **Форма вызова [`SDL_getenv_unsafe`](../../docs/core_catalog/bindings/os.lm2#L7059):**

  ```lm2
  os\sdl\getenv_unsafe(input_name)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function обходит кэшированную копию среды SDL и не является thread-safe.

  На некоторых платформах это может привести к совпадению без учета регистра, в то время как на других платформах регистр учитывается. Лучше всего быть точным со string, используемыми для запросов через этот интерфейс. Однако SDL_getenv всегда чувствителен к регистру.

  thread-safe: эта function не является thread-safe, вместо нее рассмотрите возможность использования SDL_getenv().

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_getenv

  </details>

  **Реализация C — варианты исходников:** [SDL_getenv.c:544](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_getenv.c&lang=ru#line-544) · [SDL_getenv.c:559](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_getenv.c&lang=ru#line-559) · [SDL_getenv.c:596](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_getenv.c&lang=ru#line-596)

  Источник: [SDL_stdinc.h:1814](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-1814) · [Адаптер LMX: os.lm2:7030](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-7030) · [SDL_stdinc.h:1836](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-1836) · [Адаптер LMX: os.lm2:7030](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-7030)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7f72c3a1b39c910a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_getenv_unsafe](https://wiki.libsdl.org/SDL3/SDL_getenv_unsafe) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`os\setenv_unsafe`](../../docs/core_catalog/bindings/os.lm2#L7346)

  Установите значение переменной в среде.

  **Результат:** 0 в случае успеха, -1 в случае ошибки.

  **Форма вызова [`SDL_setenv_unsafe`](../../docs/core_catalog/bindings/os.lm2#L7346):**

  ```lm2
  os\sdl\setenv_unsafe(input_name input_value input_overwrite)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  thread-safe: эта function не является thread-safe, вместо нее рассмотрите возможность использования SDL_SetEnvironmentVariable().

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_SetEnvironmentVariable

  </details>

  **Реализация C — варианты исходников:** [SDL_getenv.c:333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_getenv.c&lang=ru#line-333) · [SDL_getenv.c:348](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_getenv.c&lang=ru#line-348) · [SDL_getenv.c:376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_getenv.c&lang=ru#line-376) · [SDL_getenv.c:399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_getenv.c&lang=ru#line-399)

  Источник: [SDL_stdinc.h:1838](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-1838) · [Адаптер LMX: os.lm2:7334](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-7334) · [SDL_stdinc.h:1854](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-1854) · [Адаптер LMX: os.lm2:7334](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-7334)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e5793bd5f4d36ffd).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_setenv_unsafe](https://wiki.libsdl.org/SDL3/SDL_setenv_unsafe) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`os\unsetenv_unsafe`](../../docs/core_catalog/bindings/os.lm2#L7070)

  Очистите переменную из среды.

  **Результат:** 0 в случае успеха, -1 в случае ошибки.

  **Форма вызова [`SDL_unsetenv_unsafe`](../../docs/core_catalog/bindings/os.lm2#L7070):**

  ```lm2
  os\sdl\unsetenv_unsafe(input_name)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  У нас есть реальная таблица окружения, но нет unsetenv? Подделайте это с помощью putenv.

  thread-safe: эта function не является thread-safe, вместо нее рассмотрите возможность использования SDL_UnsetEnvironmentVariable().

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_UnsetEnvironmentVariable

  </details>

  **Реализация C — варианты исходников:** [SDL_getenv.c:466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_getenv.c&lang=ru#line-466) · [SDL_getenv.c:481](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_getenv.c&lang=ru#line-481) · [SDL_getenv.c:497](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_getenv.c&lang=ru#line-497) · [SDL_getenv.c:514](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_getenv.c&lang=ru#line-514)

  Источник: [SDL_getenv.c:479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_getenv.c&lang=ru#line-479) · [SDL_stdinc.h:1856](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-1856) · [Адаптер LMX: os.lm2:7063](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-7063)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6dfc0e14e44717b5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_unsetenv_unsafe](https://wiki.libsdl.org/SDL3/SDL_unsetenv_unsafe) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`os\env_delete`](../../docs/core_catalog/bindings/os.lm2#L486)

  Удаление переменной из среды

  **Форма вызова [`apr_env_delete`](../../docs/core_catalog/bindings/os.lm2#L486):**

  ```lm2
  os\apr\env_delete(input_envvar input_pool)
  ```

  **Реализация C — варианты исходников:** [unix/env.c:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmisc%2Funix%2Fenv.c&lang=ru#line-71) · [win32/env.c:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmisc%2Fwin32%2Fenv.c&lang=ru#line-163)

  Источник: [apr_env.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_env.h&lang=ru#line-54) · [Адаптер LMX: os.lm2:478](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-478) · [apr_env.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_env.h&lang=ru#line-59) · [Адаптер LMX: os.lm2:478](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-478)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_07eebfbbe25f6baf).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\env_get`](../../docs/core_catalog/bindings/os.lm2#L1383)

  Получить значение переменной среды

  **Форма вызова [`apr_env_get`](../../docs/core_catalog/bindings/os.lm2#L1383):**

  ```lm2
  os\apr\env_get(input_value input_envvar input_pool)
  ```

  **Реализация C — варианты исходников:** [unix/env.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmisc%2Funix%2Fenv.c&lang=ru#line-31) · [win32/env.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmisc%2Fwin32%2Fenv.c&lang=ru#line-45)

  Источник: [apr_env.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_env.h&lang=ru#line-36) · [Адаптер LMX: os.lm2:1373](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-1373) · [apr_env.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_env.h&lang=ru#line-42) · [Адаптер LMX: os.lm2:1373](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-1373)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_ba986ba3495420e2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\env_set`](../../docs/core_catalog/bindings/os.lm2#L459)

  Установите значение переменной среды

  **Форма вызова [`apr_env_set`](../../docs/core_catalog/bindings/os.lm2#L459):**

  ```lm2
  os\apr\env_set(input_envvar input_value input_pool)
  ```

  **Реализация C — варианты исходников:** [unix/env.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmisc%2Funix%2Fenv.c&lang=ru#line-49) · [win32/env.c:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmisc%2Fwin32%2Fenv.c&lang=ru#line-121)

  Источник: [apr_env.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_env.h&lang=ru#line-45) · [Адаптер LMX: os.lm2:449](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-449) · [apr_env.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_env.h&lang=ru#line-51) · [Адаптер LMX: os.lm2:449](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-449)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_a171191e79501ac3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\set_env`](../../docs/core_catalog/bindings/os.lm2#L2101)

  **Форма вызова [`gb_set_env`](../../docs/core_catalog/bindings/os.lm2#L2101):**

  ```lm2
  os\gb\set_env(input_name input_value)
  ```

  **Реализация в заголовке:** [gb.h:8984](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-8984) · [Адаптер LMX: os.lm2:2095](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2095)

  Источник: [gb.h:2150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2150) · [Адаптер LMX: os.lm2:2095](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2095)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_f56591458d7bf7d7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:2150 (gb: gb_set_env)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2150) · [Адаптер LMX: os.lm2:2095](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2095)

- [`os\unset_env`](../../docs/core_catalog/bindings/os.lm2#L2091)

  **Форма вызова [`gb_unset_env`](../../docs/core_catalog/bindings/os.lm2#L2091):**

  ```lm2
  os\gb\unset_env(input_name)
  ```

  **Реализация в заголовке:** [gb.h:8993](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-8993) · [Адаптер LMX: os.lm2:2087](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2087)

  Источник: [gb.h:2151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2151) · [Адаптер LMX: os.lm2:2087](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2087)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_2d35e76072c95fdd).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:2151 (gb: gb_unset_env)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2151) · [Адаптер LMX: os.lm2:2087](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2087)

### Платформа и возможности процессора

Запросы возвращают свойства текущей платформы, устройств и доступных наборов инструкций.

Аргументов нет: `SDL_GDKSuspendComplete` сообщает системе о завершении подготовки к suspend; `SDL_GetAndroidJNIEnv` возвращает JNI environment текущего потока.

- [`os\GDKSuspendComplete`](../../docs/core_catalog/bindings/os.lm2#L7896)

  callback из приложения, чтобы продолжить приостановку.

  **Форма вызова [`SDL_GDKSuspendComplete`](../../docs/core_catalog/bindings/os.lm2#L7896):**

  ```lm2
  os\sdl\GDKSuspendComplete()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Его следует вызывать из наблюдения за событиями в ответ на событие `SDL_EVENT_DID_ENTER_BACKGROUND`.

  При использовании SDL_Render к вашим часам событий следует добавить _after_, создав `SDL_Renderer`; это позволяет выполнить приостановку queue команд D3D12 в правильном порядке.

  При использовании SDL_GPU его следует вызывать после вызова SDL_GDKSuspendGPU.

  Если вы пишете свой собственный рендерер D3D12, его следует вызывать после вызова `ID3D12CommandQueue::SuspendX`.

  Эта function необходима только для поддержки Xbox GDK; все остальные платформы ничего не сделают и выдадут сообщение об ошибке "unsupported".

  thread-safe: эта function не является thread-safe.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_AddEventWatch

  </details>

  **Реализация C:** [SDL_core_unsupported.c:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fcore%2FSDL_core_unsupported.c&lang=ru#line-54)

  Источник: [SDL_main.h:664](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_main.h&lang=ru#line-664) · [Адаптер LMX: os.lm2:7891](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-7891) · [SDL_main.h:688](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_main.h&lang=ru#line-688) · [Адаптер LMX: os.lm2:7891](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-7891)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2291481e9710e35a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GDKSuspendComplete](https://wiki.libsdl.org/SDL3/SDL_GDKSuspendComplete) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`os\GetAndroidJNIEnv`](../../docs/core_catalog/bindings/os.lm2#L7867)

  Получите среду собственного интерфейса Android Java текущего thread.

  **Результат:** pointer на object собственного интерфейса Java (JNIEnv), к которому прикреплен текущий thread, или NULL в случае сбоя; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_GetAndroidJNIEnv`](../../docs/core_catalog/bindings/os.lm2#L7867):**

  ```lm2
  os\sdl\GetAndroidJNIEnv()
  ```

  <a id="worked-capi_f213fa675fa533a2"></a>
  **Пример на LMX · `SDL_GetAndroidJNIEnv`**

  Сохраним адрес, возвращённый `GetAndroidJNIEnv`, и проверим его перед обращением к данным.

  ```lm2
  @: address := os\sdl\GetAndroidJNIEnv()
  int: hasAddress := address != 0
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это JNIEnv, необходимый для доступа к виртуальной машине Java из собственного кода, а также для того, чтобы многие API Android можно было использовать из C.

  Прототип function в коде SDL фактически объявляет возвращаемый type void*, даже если реализация возвращает pointer на JNIEnv. Причина в том, что заголовки SDL позволяют избежать включения jni.h.

  ////////////////////////////////////////////////////////////////////////////

  function, доступные приложениям SDL в SDL_system.h //////////////////////////////////////////////////////////////////////////

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetAndroidActivity

  </details>

  **Реализация C — варианты исходников:** [SDL_core_unsupported.c:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fcore%2FSDL_core_unsupported.c&lang=ru#line-135) · [SDL_android.c:2822](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fcore%2Fandroid%2FSDL_android.c&lang=ru#line-2822)

  Источник: [SDL_android.c:2815](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fcore%2Fandroid%2FSDL_android.c&lang=ru#line-2815) · [SDL_system.h:306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_system.h&lang=ru#line-306) · [Адаптер LMX: os.lm2:7851](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-7851)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f213fa675fa533a2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetAndroidJNIEnv](https://wiki.libsdl.org/SDL3/SDL_GetAndroidJNIEnv) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

### Создание и завершение процессов

Процесс запускают с аргументами и окружением; отдельные методы читают его потоки и ожидают завершения.

| Аргументы | Назначение и применение |
| --- | --- |
| `ospmutex`, `pmutex`, `mech`, `cont`, `register_cleanup` | APR преобразует системный межпроцессный mutex и APR mutex; `mech` задаёт механизм, `cont` — pool, `register_cleanup` — регистрацию очистки. |
| `dll`, `proc_name` | GB `dll` handle и имя экспортируемой функции; результат — адрес найденной функции. |

- [`os\os_proc_mutex_get`](../../docs/core_catalog/bindings/os.lm2#L599)

  Преобразование mutex proc из type apr в type, специфичный для ОС.

  **Форма вызова [`apr_os_proc_mutex_get`](../../docs/core_catalog/bindings/os.lm2#L599):**

  ```lm2
  os\apr\os_proc_mutex_get(input_ospmutex input_pmutex)
  ```

  <a id="worked-capi_f73beff92e8eee36"></a>
  **Пример на LMX · `apr_os_proc_mutex_get`**

  Вызовем `os_proc_mutex_get` один раз и сравним код с ожидаемым для этого случая.

  ```lm2
  os\apr\apr_status_t: observed := os\apr\os_proc_mutex_get(ospmutex pmutex)
  int: matched := observed = expectedStatus
  ```

  Пусть `expectedStatus` содержит ожидаемый код того же типа. Тогда 1 означает совпадение, в том числе при проверке ожидаемой ошибки.

  <details>
  <summary>Реализация C — варианты исходников (5)</summary>

  - [beos/proc_mutex.c:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fbeos%2Fproc_mutex.c&lang=ru#line-202)
  - [netware/proc_mutex.c:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fnetware%2Fproc_mutex.c&lang=ru#line-147)
  - [os2/proc_mutex.c:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fos2%2Fproc_mutex.c&lang=ru#line-248)
  - [unix/proc_mutex.c:1653](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Funix%2Fproc_mutex.c&lang=ru#line-1653)
  - [win32/proc_mutex.c:261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fwin32%2Fproc_mutex.c&lang=ru#line-261)

  </details>

  Источник: [apr_portable.h:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_portable.h&lang=ru#line-250) · [Адаптер LMX: os.lm2:591](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-591) · [apr_portable.h:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_portable.h&lang=ru#line-255) · [Адаптер LMX: os.lm2:591](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-591)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_f73beff92e8eee36).

  **По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Мьютекс](https://ru.wikipedia.org/wiki/%D0%9C%D1%8C%D1%8E%D1%82%D0%B5%D0%BA%D1%81) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\os_proc_mutex_get_ex`](../../docs/core_catalog/bindings/os.lm2#L615)

  Преобразование mutex proc из type apr в type, специфичный для ОС, а также предоставление механизма, используемого mutex apr. Позволяет устранить неоднозначность для платформ с несколькими доступными механизмами.

  **Форма вызова [`apr_os_proc_mutex_get_ex`](../../docs/core_catalog/bindings/os.lm2#L615):**

  ```lm2
  os\apr\os_proc_mutex_get_ex(input_ospmutex input_pmutex input_mech)
  ```

  <details>
  <summary>Реализация C — варианты исходников (5)</summary>

  - [beos/proc_mutex.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fbeos%2Fproc_mutex.c&lang=ru#line-190)
  - [netware/proc_mutex.c:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fnetware%2Fproc_mutex.c&lang=ru#line-128)
  - [os2/proc_mutex.c:237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fos2%2Fproc_mutex.c&lang=ru#line-237)
  - [unix/proc_mutex.c:1642](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Funix%2Fproc_mutex.c&lang=ru#line-1642)
  - [win32/proc_mutex.c:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fwin32%2Fproc_mutex.c&lang=ru#line-250)

  </details>

  Источник: [apr_portable.h:258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_portable.h&lang=ru#line-258) · [Адаптер LMX: os.lm2:604](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-604) · [apr_portable.h:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_portable.h&lang=ru#line-267) · [Адаптер LMX: os.lm2:604](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-604)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_103e1f21caace1ff).

  **По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Мьютекс](https://ru.wikipedia.org/wiki/%D0%9C%D1%8C%D1%8E%D1%82%D0%B5%D0%BA%D1%81) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\os_proc_mutex_put`](../../docs/core_catalog/bindings/os.lm2#L1228)

  Преобразование mutex proc из type, специфичного для ОС, в type APR

  **Форма вызова [`apr_os_proc_mutex_put`](../../docs/core_catalog/bindings/os.lm2#L1228):**

  ```lm2
  os\apr\os_proc_mutex_put(input_pmutex input_ospmutex input_cont)
  ```

  <details>
  <summary>Реализация C — варианты исходников (5)</summary>

  - [beos/proc_mutex.c:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fbeos%2Fproc_mutex.c&lang=ru#line-235)
  - [netware/proc_mutex.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fnetware%2Fproc_mutex.c&lang=ru#line-187)
  - [os2/proc_mutex.c:282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fos2%2Fproc_mutex.c&lang=ru#line-282)
  - [unix/proc_mutex.c:1690](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Funix%2Fproc_mutex.c&lang=ru#line-1690)
  - [win32/proc_mutex.c:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fwin32%2Fproc_mutex.c&lang=ru#line-294)

  </details>

  Источник: [apr_portable.h:431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_portable.h&lang=ru#line-431) · [Адаптер LMX: os.lm2:1218](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-1218) · [apr_portable.h:437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_portable.h&lang=ru#line-437) · [Адаптер LMX: os.lm2:1218](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-1218)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_380e841a4697e681).

  **По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Мьютекс](https://ru.wikipedia.org/wiki/%D0%9C%D1%8C%D1%8E%D1%82%D0%B5%D0%BA%D1%81) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\os_proc_mutex_put_ex`](../../docs/core_catalog/bindings/os.lm2#L1213)

  Преобразуйте mutex proc из type, специфичного для операционной системы, в type apr, используя указанный механизм. Позволяет устранить неоднозначность для платформ с несколькими доступными механизмами.

  **Форма вызова [`apr_os_proc_mutex_put_ex`](../../docs/core_catalog/bindings/os.lm2#L1213):**

  ```lm2
  os\apr\os_proc_mutex_put_ex(input_pmutex input_ospmutex input_mech input_register_cleanup input_cont)
  ```

  <details>
  <summary>Реализация C — варианты исходников (5)</summary>

  - [beos/proc_mutex.c:208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fbeos%2Fproc_mutex.c&lang=ru#line-208)
  - [netware/proc_mutex.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fnetware%2Fproc_mutex.c&lang=ru#line-153)
  - [os2/proc_mutex.c:254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fos2%2Fproc_mutex.c&lang=ru#line-254)
  - [unix/proc_mutex.c:1659](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Funix%2Fproc_mutex.c&lang=ru#line-1659)
  - [win32/proc_mutex.c:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fwin32%2Fproc_mutex.c&lang=ru#line-267)

  </details>

  Источник: [apr_portable.h:441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_portable.h&lang=ru#line-441) · [Адаптер LMX: os.lm2:1197](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-1197) · [apr_portable.h:453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_portable.h&lang=ru#line-453) · [Адаптер LMX: os.lm2:1197](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-1197)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_daf00ada496a008e).

  **По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Мьютекс](https://ru.wikipedia.org/wiki/%D0%9C%D1%8C%D1%8E%D1%82%D0%B5%D0%BA%D1%81) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\dll_proc_address`](../../docs/core_catalog/bindings/os.lm2#L2437)

  **Форма вызова [`gb_dll_proc_address`](../../docs/core_catalog/bindings/os.lm2#L2437):**

  ```lm2
  os\gb\dll_proc_address(input_dll input_proc_name)
  ```

  **Реализация в заголовке — варианты исходников:** [gb.h:8661](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-8661) · [Адаптер LMX: os.lm2:2430](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2430) · [gb.h:8671](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-8671) · [Адаптер LMX: os.lm2:2430](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2430)

  Источник: [gb.h:2109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2109) · [Адаптер LMX: os.lm2:2430](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2430)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_b34e3a65d224ff34).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:2109 (gb: gb_dll_proc_address)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2109) · [Адаптер LMX: os.lm2:2430](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2430)

### Побайтовые и низкоуровневые операции

Методы преобразуют значения, адреса и диапазоны памяти, используемые системными службами.

`code` — код завершения процесса, передаваемый `gb_exit`.

- [`os\exit`](../../docs/core_catalog/bindings/os.lm2#L2972)

  **Форма вызова [`gb_exit`](../../docs/core_catalog/bindings/os.lm2#L2972):**

  ```lm2
  os\gb\exit(input_code)
  ```

  <a id="worked-capi_67bdb86ff98eddd6"></a>
  **Пример на LMX · `gb_exit`**

  Посчитаем вызовы `exit` при обработке очередного элемента.

  ```lm2
  if: hasItem
      os\gb\exit(code)
      calls += 1
  ```

  Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

  **Реализация в заголовке — варианты исходников:** [gb.h:8971](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-8971) · [Адаптер LMX: os.lm2:2968](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2968) · [gb.h:8973](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-8973) · [Адаптер LMX: os.lm2:2968](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2968)

  Источник: [gb.h:2148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2148) · [Адаптер LMX: os.lm2:2968](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2968)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_67bdb86ff98eddd6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:2148 (gb: gb_exit)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2148) · [Адаптер LMX: os.lm2:2968](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2968)

<a id="purpose-libraries"></a>
## Динамические модули

Модуль загружают, находят в нём именованный символ и удерживают загруженным на время использования найденного адреса.

| Аргументы | Назначение и применение |
| --- | --- |
| `handle`, `name`, `sofile`, `path`, `ctx`, `pool` | Load открывает dynamic module по пути; symbol lookup получает `handle` и имя export. `pool`/`ctx` владеет APR module. |
| `dso`, `res_handle`, `ressym`, `symname`, `aprdso`, `thedso` | Выходы получают module/symbol; get/put преобразует APR `dso` `handle` в native `handle` и обратно. |
| `buf`, `bufsize` | `dso_error` записывает текст ошибки в буфер указанной ёмкость в байтах. |

- [`os\LoadFunction`](../../docs/core_catalog/bindings/os.lm2#L7540)

  Найдите адрес именованной function в общем object.

  **Результат:** pointer на function или NULL при сбое; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_LoadFunction`](../../docs/core_catalog/bindings/os.lm2#L7540):**

  ```lm2
  os\sdl\LoadFunction(input_handle input_name)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Этот pointer function больше не действителен после вызова SDL_UnloadObject().

  Эта function может искать только имена function C. Другие языки могут иметь искажение имен и внутреннюю языковую поддержку, которая варьируется от compiler к compiler.

  Убедитесь, что вы объявляете function pointer с тем же calling convention, что и фактическая библиотечная function. Если вы этого не сделаете, ваш код загадочным образом выйдет из строя.

  Если запрошенная function не существует, возвращается NULL.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_LoadObject

  </details>

  **Реализация C — варианты исходников:** [dlopen/SDL_sysloadso.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Floadso%2Fdlopen%2FSDL_sysloadso.c&lang=ru#line-55) · [dummy/SDL_sysloadso.c:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Floadso%2Fdummy%2FSDL_sysloadso.c&lang=ru#line-34) · [windows/SDL_sysloadso.c:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Floadso%2Fwindows%2FSDL_sysloadso.c&lang=ru#line-50)

  Источник: [SDL_loadso.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_loadso.h&lang=ru#line-95) · [Адаптер LMX: os.lm2:7531](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-7531) · [SDL_loadso.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_loadso.h&lang=ru#line-121) · [Адаптер LMX: os.lm2:7531](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-7531)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_aee954a28fa03a60).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_LoadFunction](https://wiki.libsdl.org/SDL3/SDL_LoadFunction) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`os\LoadObject`](../../docs/core_catalog/bindings/os.lm2#L7111)

  Динамическая загрузка общего object.

  **Результат:** непрозрачный pointer на handle object или NULL в случае сбоя; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_LoadObject`](../../docs/core_catalog/bindings/os.lm2#L7111):**

  ```lm2
  os\sdl\LoadObject(input_sofile)
  ```

  <a id="worked-capi_ab0e88c4c9760931"></a>
  **Пример на LMX · `SDL_LoadObject`**

  Сохраним адрес, возвращённый `LoadObject`, и проверим его перед обращением к данным.

  ```lm2
  @os\sdl\SDL_SharedObject: address := os\sdl\LoadObject(sofile)
  int: hasAddress := address != 0
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Системно-зависимые процедуры загрузки библиотеки

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_LoadFunction
  са: SDL_UnloadObject

  </details>

  **Реализация C — варианты исходников:** [dlopen/SDL_sysloadso.c:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Floadso%2Fdlopen%2FSDL_sysloadso.c&lang=ru#line-35) · [dummy/SDL_sysloadso.c:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Floadso%2Fdummy%2FSDL_sysloadso.c&lang=ru#line-28) · [windows/SDL_sysloadso.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Floadso%2Fwindows%2FSDL_sysloadso.c&lang=ru#line-30)

  Источник: [SDL_sysloadso.c:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Floadso%2Fdlopen%2FSDL_sysloadso.c&lang=ru#line-26) · [SDL_loadso.h:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_loadso.h&lang=ru#line-79) · [Адаптер LMX: os.lm2:7104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-7104)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ab0e88c4c9760931).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_LoadObject](https://wiki.libsdl.org/SDL3/SDL_LoadObject) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`os\UnloadObject`](../../docs/core_catalog/bindings/os.lm2#L8007)

  Выгрузить общий object из memory.

  **Форма вызова [`SDL_UnloadObject`](../../docs/core_catalog/bindings/os.lm2#L8007):**

  ```lm2
  os\sdl\UnloadObject(input_handle)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Обратите внимание, что любые pointer этого object, просмотренные с помощью SDL_LoadFunction(), больше не будут действительными.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_LoadObject

  </details>

  **Реализация C — варианты исходников:** [dlopen/SDL_sysloadso.c:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Floadso%2Fdlopen%2FSDL_sysloadso.c&lang=ru#line-75) · [dummy/SDL_sysloadso.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Floadso%2Fdummy%2FSDL_sysloadso.c&lang=ru#line-40) · [windows/SDL_sysloadso.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Floadso%2Fwindows%2FSDL_sysloadso.c&lang=ru#line-61)

  Источник: [SDL_loadso.h:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_loadso.h&lang=ru#line-123) · [Адаптер LMX: os.lm2:8002](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-8002) · [SDL_loadso.h:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_loadso.h&lang=ru#line-137) · [Адаптер LMX: os.lm2:8002](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-8002)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_fb453615a28982ad).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_UnloadObject](https://wiki.libsdl.org/SDL3/SDL_UnloadObject) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`os\dso_error`](../../docs/core_catalog/bindings/os.lm2#L531)

  Сообщайте дополнительную информацию в случае сбоя function DSO.

  **Форма вызова [`apr_dso_error`](../../docs/core_catalog/bindings/os.lm2#L531):**

  ```lm2
  os\apr\dso_error(input_dso input_buf input_bufsize)
  ```

  <details>
  <summary>Реализация C — варианты исходников (7)</summary>

  - [aix/dso.c:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fdso%2Faix%2Fdso.c&lang=ru#line-169)
  - [beos/dso.c:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fdso%2Fbeos%2Fdso.c&lang=ru#line-75)
  - [netware/dso.c:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fdso%2Fnetware%2Fdso.c&lang=ru#line-128)
  - [os2/dso.c:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fdso%2Fos2%2Fdso.c&lang=ru#line-94)
  - [os390/dso.c:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fdso%2Fos390%2Fdso.c&lang=ru#line-102)
  - [unix/dso.c:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fdso%2Funix%2Fdso.c&lang=ru#line-241)
  - [win32/dso.c:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fdso%2Fwin32%2Fdso.c&lang=ru#line-162)

  </details>

  Источник: [apr_dso.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_dso.h&lang=ru#line-78) · [Адаптер LMX: os.lm2:521](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-521) · [apr_dso.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_dso.h&lang=ru#line-84) · [Адаптер LMX: os.lm2:521](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-521)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_67188f2b45dcc57e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\dso_load`](../../docs/core_catalog/bindings/os.lm2#L1088)

  Загрузите библиотеку DSO. Нам необходимо предоставить альтернативу RTLD_GLOBAL, которая на сегодняшний день является единственным поддерживаемым method загрузки DSO.

  **Форма вызова [`apr_dso_load`](../../docs/core_catalog/bindings/os.lm2#L1088):**

  ```lm2
  os\apr\dso_load(input_res_handle input_path input_ctx)
  ```

  <details>
  <summary>Реализация C — варианты исходников (7)</summary>

  - [aix/dso.c:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fdso%2Faix%2Fdso.c&lang=ru#line-128)
  - [beos/dso.c:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fdso%2Fbeos%2Fdso.c&lang=ru#line-33)
  - [netware/dso.c:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fdso%2Fnetware%2Fdso.c&lang=ru#line-68)
  - [os2/dso.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fdso%2Fos2%2Fdso.c&lang=ru#line-42)
  - [os390/dso.c:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fdso%2Fos390%2Fdso.c&lang=ru#line-60)
  - [unix/dso.c:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fdso%2Funix%2Fdso.c&lang=ru#line-80)
  - [win32/dso.c:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fdso%2Fwin32%2Fdso.c&lang=ru#line-54)

  </details>

  Источник: [apr_dso.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_dso.h&lang=ru#line-51) · [Адаптер LMX: os.lm2:1077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-1077) · [apr_dso.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_dso.h&lang=ru#line-59) · [Адаптер LMX: os.lm2:1077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-1077)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_ff55f1bc0152a70c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\dso_sym`](../../docs/core_catalog/bindings/os.lm2#L516)

  Загрузите символ из handle DSO.

  **Форма вызова [`apr_dso_sym`](../../docs/core_catalog/bindings/os.lm2#L516):**

  ```lm2
  os\apr\dso_sym(input_ressym input_handle input_symname)
  ```

  <details>
  <summary>Реализация C — варианты исходников (7)</summary>

  - [aix/dso.c:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fdso%2Faix%2Fdso.c&lang=ru#line-154)
  - [beos/dso.c:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fdso%2Fbeos%2Fdso.c&lang=ru#line-58)
  - [netware/dso.c:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fdso%2Fnetware%2Fdso.c&lang=ru#line-106)
  - [os2/dso.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fdso%2Fos2%2Fdso.c&lang=ru#line-73)
  - [os390/dso.c:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fdso%2Fos390%2Fdso.c&lang=ru#line-83)
  - [unix/dso.c:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fdso%2Funix%2Fdso.c&lang=ru#line-172)
  - [win32/dso.c:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fdso%2Fwin32%2Fdso.c&lang=ru#line-134)

  </details>

  Источник: [apr_dso.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_dso.h&lang=ru#line-68) · [Адаптер LMX: os.lm2:506](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-506) · [apr_dso.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_dso.h&lang=ru#line-74) · [Адаптер LMX: os.lm2:506](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-506)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_536eed7b2f3a1871).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\dso_unload`](../../docs/core_catalog/bindings/os.lm2#L1457)

  Закройте библиотеку DSO.

  **Форма вызова [`apr_dso_unload`](../../docs/core_catalog/bindings/os.lm2#L1457):**

  ```lm2
  os\apr\dso_unload(input_handle)
  ```

  <details>
  <summary>Реализация C — варианты исходников (7)</summary>

  - [aix/dso.c:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fdso%2Faix%2Fdso.c&lang=ru#line-149)
  - [beos/dso.c:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fdso%2Fbeos%2Fdso.c&lang=ru#line-53)
  - [netware/dso.c:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fdso%2Fnetware%2Fdso.c&lang=ru#line-101)
  - [os2/dso.c:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fdso%2Fos2%2Fdso.c&lang=ru#line-66)
  - [os390/dso.c:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fdso%2Fos390%2Fdso.c&lang=ru#line-78)
  - [unix/dso.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fdso%2Funix%2Fdso.c&lang=ru#line-167)
  - [win32/dso.c:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fdso%2Fwin32%2Fdso.c&lang=ru#line-129)

  </details>

  Источник: [apr_dso.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_dso.h&lang=ru#line-62) · [Адаптер LMX: os.lm2:1451](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-1451) · [apr_dso.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_dso.h&lang=ru#line-66) · [Адаптер LMX: os.lm2:1451](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-1451)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_6bb665cf0f04d669).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\os_dso_handle_get`](../../docs/core_catalog/bindings/os.lm2#L559)

  преобразовать handle apr dso в специфичный для ОС

  **Форма вызова [`apr_os_dso_handle_get`](../../docs/core_catalog/bindings/os.lm2#L559):**

  ```lm2
  os\apr\os_dso_handle_get(input_dso input_aprdso)
  ```

  <details>
  <summary>Реализация C — варианты исходников (7)</summary>

  - [aix/dso.c:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fdso%2Faix%2Fdso.c&lang=ru#line-110)
  - [beos/dso.c:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fdso%2Fbeos%2Fdso.c&lang=ru#line-91)
  - [netware/dso.c:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fdso%2Fnetware%2Fdso.c&lang=ru#line-34)
  - [os2/dso.c:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fdso%2Fos2%2Fdso.c&lang=ru#line-125)
  - [os390/dso.c:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fdso%2Fos390%2Fdso.c&lang=ru#line-35)
  - [unix/dso.c:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fdso%2Funix%2Fdso.c&lang=ru#line-51)
  - [win32/dso.c:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fdso%2Fwin32%2Fdso.c&lang=ru#line-35)

  </details>

  Источник: [apr_portable.h:508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_portable.h&lang=ru#line-508) · [Адаптер LMX: os.lm2:551](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-551) · [apr_portable.h:513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_portable.h&lang=ru#line-513) · [Адаптер LMX: os.lm2:551](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-551)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_a73adf254f0a530a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\os_dso_handle_put`](../../docs/core_catalog/bindings/os.lm2#L1072)

  преобразовать handle dso из ОС, специфичной для апреля

  **Форма вызова [`apr_os_dso_handle_put`](../../docs/core_catalog/bindings/os.lm2#L1072):**

  ```lm2
  os\apr\os_dso_handle_put(input_dso input_thedso input_pool)
  ```

  <details>
  <summary>Реализация C — варианты исходников (7)</summary>

  - [aix/dso.c:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fdso%2Faix%2Fdso.c&lang=ru#line-100)
  - [beos/dso.c:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fdso%2Fbeos%2Fdso.c&lang=ru#line-81)
  - [netware/dso.c:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fdso%2Fnetware%2Fdso.c&lang=ru#line-24)
  - [os2/dso.c:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fdso%2Fos2%2Fdso.c&lang=ru#line-111)
  - [os390/dso.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fdso%2Fos390%2Fdso.c&lang=ru#line-25)
  - [unix/dso.c:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fdso%2Funix%2Fdso.c&lang=ru#line-41)
  - [win32/dso.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fdso%2Fwin32%2Fdso.c&lang=ru#line-25)

  </details>

  Источник: [apr_portable.h:498](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_portable.h&lang=ru#line-498) · [Адаптер LMX: os.lm2:1062](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-1062) · [apr_portable.h:504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_portable.h&lang=ru#line-504) · [Адаптер LMX: os.lm2:1062](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-1062)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_e5f269d6ae4657e4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

<a id="purpose-platform"></a>
## Сведения о платформе

Запросы возвращают особенности текущей ОС, процессора и платформенных ресурсов.

### Платформа и возможности процессора

Запросы возвращают свойства текущей платформы, устройств и доступных наборов инструкций.

| Аргументы | Назначение и применение |
| --- | --- |
| `displayID`, `adapterIndex`, `outputIndex`, `outUserHandle`, `outTaskQueue` | Display ID выбирает монитор; выходные указатели получают native adapter/output `index` или GDK user/task queue. |
| `seconds`, `percent` | `SDL_GetPowerInfo` записывает оценку оставшегося времени в секундах и заряд в процентах; -1 означает неизвестную оценку. |
| `permission`, `cb`, `userdata`, `command`, `param` | Android `permission` request получает имя разрешения и callback с пользовательскими данными; SendAndroidMessage передаёт `command` и `param` платформенному обработчику. |
| `message`, `duration`, `gravity`, `xoffset`, `yoffset` | Android toast получает текст, длительность показа, `gravity` и pixel offsets. |
| `p`, `a`, `window_title`, `width`, `height`, `window_flags`, `major`, `minor`, `core`, `compatible` | GB platform `p` создаётся с allocator `a`, размером окна и flags; OpenGL-форма дополнительно задаёт версию и profile. |
| `str`, `index`, `left_motor`, `right_motor`, `x`, `y` | Clipboard/`title` получает строку; controller vibration выбирает `index` и силы моторов, позиционирование — координаты. |
| `fullscreen_desktop`, `show`, `varargs` | `fullscreen_desktop` выбирает полноэкранный режим рабочего стола; `show` управляет видимостью курсора. `varargs` передаёт значения для строки формата заголовка окна. |

- [`os\GetAndroidActivity`](../../docs/core_catalog/bindings/os.lm2#L7859)

  Получите instance Java class активности Android.

  **Результат:** проект задания, представляющий instance class Activity приложения Android, или NULL в случае сбоя; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_GetAndroidActivity`](../../docs/core_catalog/bindings/os.lm2#L7859):**

  ```lm2
  os\sdl\GetAndroidActivity()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Прототип function в коде SDL фактически объявляет возвращаемый type void*, даже если реализация возвращает объект задания. Причина в том, что заголовки SDL позволяют избежать включения jni.h.

  Объект задания, возвращаемый function, является локальной ссылкой и должен быть освобожден вызывающей стороной. См. function PushLocalFrame() и PopLocalFrame() или DeleteLocalRef() собственного интерфейса Java:

  https://docs.oracle.com/javase/1.5.0/docs/guide/jni/spec/functions.html

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetAndroidJNIEnv

  </details>

  **Реализация C — варианты исходников:** [SDL_core_unsupported.c:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fcore%2FSDL_core_unsupported.c&lang=ru#line-105) · [SDL_android.c:2827](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fcore%2Fandroid%2FSDL_android.c&lang=ru#line-2827)

  Источник: [SDL_system.h:328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_system.h&lang=ru#line-328) · [Адаптер LMX: os.lm2:7851](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-7851) · [SDL_system.h:351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_system.h&lang=ru#line-351) · [Адаптер LMX: os.lm2:7851](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-7851)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_61c08d1b0022821a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetAndroidActivity](https://wiki.libsdl.org/SDL3/SDL_GetAndroidActivity) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`os\GetAndroidCachePath`](../../docs/core_catalog/bindings/os.lm2#L7622)

  Получите путь, используемый для кэширования данных для этого приложения Android.

  **Результат:** путь, используемый для cache этого приложения в случае успеха, или NULL в случае сбоя; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_GetAndroidCachePath`](../../docs/core_catalog/bindings/os.lm2#L7622):**

  ```lm2
  os\sdl\GetAndroidCachePath()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Этот путь уникален для вашего приложения, но является общедоступным и может быть записан другими приложениями.

  Обычно ваш путь к cache: `/data/data/your.app.package/cache/`.

  Это оболочка C над `android.content.Context.getCacheDir()`:

  https://developer.android.com/reference/android/content/Context#getCacheDir().

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetAndroidInternalStoragePath
  са: SDL_GetAndroidExternalStoragePath

  </details>

  **Реализация C — варианты исходников:** [SDL_core_unsupported.c:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fcore%2FSDL_core_unsupported.c&lang=ru#line-111) · [SDL_android.c:3058](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fcore%2Fandroid%2FSDL_android.c&lang=ru#line-3058)

  Источник: [SDL_system.h:502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_system.h&lang=ru#line-502) · [Адаптер LMX: os.lm2:7614](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-7614) · [SDL_system.h:522](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_system.h&lang=ru#line-522) · [Адаптер LMX: os.lm2:7614](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-7614)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_16df6890f201f682).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetAndroidCachePath](https://wiki.libsdl.org/SDL3/SDL_GetAndroidCachePath) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`os\GetAndroidExternalStoragePath`](../../docs/core_catalog/bindings/os.lm2#L7630)

  Получите путь, используемый для внешнего storage для этого приложения Android.

  **Результат:** путь, используемый для внешнего storage этого приложения в случае успеха, или NULL в случае сбоя; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_GetAndroidExternalStoragePath`](../../docs/core_catalog/bindings/os.lm2#L7630):**

  ```lm2
  os\sdl\GetAndroidExternalStoragePath()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Этот путь уникален для вашего приложения, но является общедоступным и может быть записан другими приложениями.

  Путь к внешнему storage обычно следующий:
  `/storage/sdcard0/Android/data/your.app.package/files`.

  Это оболочка C над `android.content.Context.getExternalFilesDir()`:

  https://developer.android.com/reference/android/content/Context#getExternalFilesDir().

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetAndroidExternalStorageState
  са: SDL_GetAndroidInternalStoragePath
  са: SDL_GetAndroidCachePath

  </details>

  **Реализация C — варианты исходников:** [SDL_core_unsupported.c:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fcore%2FSDL_core_unsupported.c&lang=ru#line-118) · [SDL_android.c:3013](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fcore%2Fandroid%2FSDL_android.c&lang=ru#line-3013)

  Источник: [SDL_system.h:478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_system.h&lang=ru#line-478) · [Адаптер LMX: os.lm2:7614](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-7614) · [SDL_system.h:500](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_system.h&lang=ru#line-500) · [Адаптер LMX: os.lm2:7614](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-7614)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_56a1ce6be78b67ac).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetAndroidExternalStoragePath](https://wiki.libsdl.org/SDL3/SDL_GetAndroidExternalStoragePath) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`os\GetAndroidExternalStorageState`](../../docs/core_catalog/bindings/os.lm2#L7611)

  Получите текущее состояние внешнего storage для этого приложения Android.

  **Результат:** текущее состояние внешнего storage или 0, если внешнее storage в данный момент недоступно.

  **Форма вызова [`SDL_GetAndroidExternalStorageState`](../../docs/core_catalog/bindings/os.lm2#L7611):**

  ```lm2
  os\sdl\GetAndroidExternalStorageState()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Текущее состояние внешнего storage, bitmask этих значений:
  `SDL_ANDROID_EXTERNAL_STORAGE_READ`, `SDL_ANDROID_EXTERNAL_STORAGE_WRITE`.

  Если внешнее storage в данный момент недоступно, будет возвращен 0.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetAndroidExternalStoragePath

  </details>

  **Реализация C — варианты исходников:** [SDL_core_unsupported.c:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fcore%2FSDL_core_unsupported.c&lang=ru#line-124) · [SDL_android.c:2973](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fcore%2Fandroid%2FSDL_android.c&lang=ru#line-2973)

  Источник: [SDL_system.h:461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_system.h&lang=ru#line-461) · [Адаптер LMX: os.lm2:7604](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-7604) · [SDL_system.h:476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_system.h&lang=ru#line-476) · [Адаптер LMX: os.lm2:7604](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-7604)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f94d0851df334f41).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetAndroidExternalStorageState](https://wiki.libsdl.org/SDL3/SDL_GetAndroidExternalStorageState) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`os\GetAndroidInternalStoragePath`](../../docs/core_catalog/bindings/os.lm2#L7637)

  Получите путь, используемый для внутренней памяти этого приложения Android.

  **Результат:** путь, используемый для внутреннего storage, или NULL в случае сбоя; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_GetAndroidInternalStoragePath`](../../docs/core_catalog/bindings/os.lm2#L7637):**

  ```lm2
  os\sdl\GetAndroidInternalStoragePath()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Этот путь уникален для вашего приложения и не может быть записан другими приложениями.

  Путь к внутреннему storage обычно следующий:
  `/data/data/your.app.package/files`.

  Это оболочка C над `android.content.Context.getFilesDir()`:

  https://developer.android.com/reference/android/content/Context#getFilesDir().

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetAndroidExternalStoragePath
  са: SDL_GetAndroidCachePath

  </details>

  **Реализация C — варианты исходников:** [SDL_core_unsupported.c:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fcore%2FSDL_core_unsupported.c&lang=ru#line-129) · [SDL_android.c:2919](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fcore%2Fandroid%2FSDL_android.c&lang=ru#line-2919)

  Источник: [SDL_system.h:438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_system.h&lang=ru#line-438) · [Адаптер LMX: os.lm2:7614](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-7614) · [SDL_system.h:459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_system.h&lang=ru#line-459) · [Адаптер LMX: os.lm2:7614](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-7614)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d605b5595ddb91a5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetAndroidInternalStoragePath](https://wiki.libsdl.org/SDL3/SDL_GetAndroidInternalStoragePath) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`os\GetAndroidSDKVersion`](../../docs/core_catalog/bindings/os.lm2#L7662)

  Запросить уровень Android API текущего устройства.

  **Результат:** уровень Android API.

  **Форма вызова [`SDL_GetAndroidSDKVersion`](../../docs/core_catalog/bindings/os.lm2#L7662):**

  ```lm2
  os\sdl\GetAndroidSDKVersion()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  - Уровень API 35: Android 15 (VANILLA_ICE_CREAM)
  - API уровень 34: Android 14 (UPSIDE_DOWN_CAKE)
  - API уровень 33: Android 13 (TIRAMISU)
  - API уровень 32: Android 12L (S_V2)
  - API уровень 31: Android 12 (S)
  - Уровень API 30: Android 11 (R)
  - Уровень API 29: Android 10 (Q)
  - Уровень API 28: Android 9 (P)
  - Уровень API 27: Android 8.1 (O_MR1)
  - API  Уровень 26: Android 8.0 (O)
  - Уровень API 25: Android 7.1 (N_MR1)
  - API  Уровень 24: Android 7.0 (N)
  - Уровень API 23: Android 6.0 (M)
  - Уровень API 22: Android 5.1 (LOLLIPOP_MR1)
  - API уровень 21: Android 5.0 (LOLLIPOP, L)
  - Уровень API 20: Android 4.4W (KITKAT_WATCH)
  - API уровень 19: Android 4.4 (KITKAT)
  - API уровень 18: Android 4.3 (JELLY_BEAN_MR2)
  - API уровень 17: Android 4.2 (JELLY_BEAN_MR1)
  - API уровень 16: Android 4.1 (JELLY_BEAN)
  - API уровень 15: Android 4.0.3 (ICE_CREAM_SANDWICH_MR1)
  - API уровень 14: Android 4.0 (ICE_CREAM_SANDWICH)
  - API уровень 13: Android 3.2 (HONEYCOMB_MR2)
  - API уровень 12: Android 3.1 (HONEYCOMB_MR1)
  - API уровень 11: Android 3.0 (HONEYCOMB)
  - API уровень 10: Android 2.3.3 (GINGERBREAD_MR1)

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C — варианты исходников:** [SDL_core_unsupported.c:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fcore%2FSDL_core_unsupported.c&lang=ru#line-166) · [SDL_android.c:2840](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fcore%2Fandroid%2FSDL_android.c&lang=ru#line-2840)

  Источник: [SDL_system.h:353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_system.h&lang=ru#line-353) · [Адаптер LMX: os.lm2:7655](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-7655) · [SDL_system.h:389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_system.h&lang=ru#line-389) · [Адаптер LMX: os.lm2:7655](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-7655)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e21c7bd64425c08b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetAndroidSDKVersion](https://wiki.libsdl.org/SDL3/SDL_GetAndroidSDKVersion) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`os\GetCPUCacheLineSize`](../../docs/core_catalog/bindings/os.lm2#L7669)

  Определите размер строки cache L1 для CPU.

  **Результат:** размер строки cache L1 для CPU в byte.

  **Форма вызова [`SDL_GetCPUCacheLineSize`](../../docs/core_catalog/bindings/os.lm2#L7669):**

  ```lm2
  os\sdl\GetCPUCacheLineSize()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это полезно для определения заполнения многопоточной structure или размеров предварительной выборки SIMD.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_cpuinfo.c:862](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fcpuinfo%2FSDL_cpuinfo.c&lang=ru#line-862)

  Источник: [SDL_cpuinfo.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_cpuinfo.h&lang=ru#line-75) · [Адаптер LMX: os.lm2:7655](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-7655) · [SDL_cpuinfo.h:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_cpuinfo.h&lang=ru#line-87) · [Адаптер LMX: os.lm2:7655](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-7655)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_13df3323a48f3c3b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetCPUCacheLineSize](https://wiki.libsdl.org/SDL3/SDL_GetCPUCacheLineSize) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`os\GetDXGIOutputInfo`](../../docs/core_catalog/bindings/os.lm2#L7139)

  Получите index адаптера и выхода DXGI для указанного дисплея.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_GetDXGIOutputInfo`](../../docs/core_catalog/bindings/os.lm2#L7139):**

  ```lm2
  os\sdl\GetDXGIOutputInfo(input_displayID input_adapterIndex input_outputIndex)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  index адаптера и вывода DXGI можно передать в `EnumAdapters` и `EnumOutputs` соответственно, чтобы получить object, необходимые для создания устройства DX10 или DX11 и цепочки обмена.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C — варианты исходников:** [SDL_video_unsupported.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video_unsupported.c&lang=ru#line-47) · [SDL_windowsvideo.c:806](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2Fwindows%2FSDL_windowsvideo.c&lang=ru#line-806)

  Источник: [SDL_system.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_system.h&lang=ru#line-116) · [Адаптер LMX: os.lm2:7128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-7128) · [SDL_system.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_system.h&lang=ru#line-131) · [Адаптер LMX: os.lm2:7128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-7128)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_766ba448b566e769).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetDXGIOutputInfo](https://wiki.libsdl.org/SDL3/SDL_GetDXGIOutputInfo) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`os\GetDirect3D9AdapterIndex`](../../docs/core_catalog/bindings/os.lm2#L6728)

  Получите index адаптера D3D9, соответствующий указанному дисплею.

  **Результат:** index адаптера D3D9 в случае успеха или -1 в случае неудачи; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_GetDirect3D9AdapterIndex`](../../docs/core_catalog/bindings/os.lm2#L6728):**

  ```lm2
  os\sdl\GetDirect3D9AdapterIndex(input_displayID)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Возвращенный index адаптера можно передать в `IDirect3D9::CreateDevice` и указать, на каком мониторе появится полноэкранное приложение.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C — варианты исходников:** [SDL_video_unsupported.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video_unsupported.c&lang=ru#line-55) · [SDL_video_unsupported.c:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video_unsupported.c&lang=ru#line-64) · [SDL_windowsvideo.c:767](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2Fwindows%2FSDL_windowsvideo.c&lang=ru#line-767)

  Источник: [SDL_system.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_system.h&lang=ru#line-102) · [Адаптер LMX: os.lm2:6721](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6721) · [SDL_system.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_system.h&lang=ru#line-114) · [Адаптер LMX: os.lm2:6721](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6721)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7fee4d8f55ef52d7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetDirect3D9AdapterIndex](https://wiki.libsdl.org/SDL3/SDL_GetDirect3D9AdapterIndex) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`os\GetGDKDefaultUser`](../../docs/core_catalog/bindings/os.lm2#L8031)

  Получает ссылку на handle пользователя по умолчанию для GDK.

  **Результат:** true в случае успеха или false в случае неудачи; вызовите SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_GetGDKDefaultUser`](../../docs/core_catalog/bindings/os.lm2#L8031):**

  ```lm2
  os\sdl\GetGDKDefaultUser(input_outUserHandle)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  По сути, это синхронная версия XUserAddAsync, которая всегда отдает предпочтение пользователю по умолчанию и позволяет войти в систему UI.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_core_unsupported.c:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fcore%2FSDL_core_unsupported.c&lang=ru#line-59)

  Источник: [SDL_system.h:817](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_system.h&lang=ru#line-817) · [Адаптер LMX: os.lm2:8024](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-8024) · [SDL_system.h:830](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_system.h&lang=ru#line-830) · [Адаптер LMX: os.lm2:8024](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-8024)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6b3390127801f7d6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetGDKDefaultUser](https://wiki.libsdl.org/SDL3/SDL_GetGDKDefaultUser) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`os\GetGDKTaskQueue`](../../docs/core_catalog/bindings/os.lm2#L8019)

  Получает ссылку на глобальный handle queue асинхронных задач для GDK, инициализируя при необходимости.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_GetGDKTaskQueue`](../../docs/core_catalog/bindings/os.lm2#L8019):**

  ```lm2
  os\sdl\GetGDKTaskQueue(input_outTaskQueue)
  ```

  <a id="worked-capi_872e7e2f3583dcaf"></a>
  **Пример на LMX · `SDL_GetGDKTaskQueue`**

  Сохраним ответ `GetGDKTaskQueue` и отметим его в счётчике истинных ответов.

  ```lm2
  int: matches := 0
  native_bool: flag := os\sdl\GetGDKTaskQueue(outTaskQueue)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Как только вы закончите работу с queue задач, вам следует вызвать XTaskQueueCloseHandle, чтобы уменьшить количество ссылок и избежать утечки ресурсов.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_video_unsupported.c:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video_unsupported.c&lang=ru#line-75)

  Источник: [SDL_system.h:801](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_system.h&lang=ru#line-801) · [Адаптер LMX: os.lm2:8012](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-8012) · [SDL_system.h:815](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_system.h&lang=ru#line-815) · [Адаптер LMX: os.lm2:8012](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-8012)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_872e7e2f3583dcaf).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetGDKTaskQueue](https://wiki.libsdl.org/SDL3/SDL_GetGDKTaskQueue) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`os\GetPowerInfo`](../../docs/core_catalog/bindings/os.lm2#L8048)

  Получите текущие сведения об источнике питания.

  **Результат:** текущее состояние батареи или `SDL_POWERSTATE_ERROR` в случае неисправности; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_GetPowerInfo`](../../docs/core_catalog/bindings/os.lm2#L8048):**

  ```lm2
  os\sdl\GetPowerInfo(input_seconds input_percent)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Никогда не следует воспринимать состояние батареи как абсолютную истину. Аккумуляторы (особенно неисправные) представляют собой хрупкое оборудование, и приведенные здесь значения являются наилучшими оценками, основанными на том, что сообщает это оборудование. Нередко старые батареи теряют запасенную мощность намного быстрее, чем сообщается, или полностью разряжаются, когда сообщается, что у них осталось 20 процентов и т. д.

  Состояние батареи может измениться в любой момент; если вас беспокоит состояние питания, вам следует часто вызывать эту function и, возможно, игнорировать изменения, пока они не станут стабильными в течение нескольких секунд.

  Возможно, платформа может сообщать только о проценте заряда батареи или оставшемся времени, но не о том и другом.

  На некоторых платформах получение сведений об источнике питания может оказаться дорогостоящим. Если вы хотите отображать постоянный статус, вы можете вызывать эту function примерно каждую минуту.

  thread-safe: эта function не является thread-safe.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_power.c:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fpower%2FSDL_power.c&lang=ru#line-84)

  Источник: [SDL_power.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_power.h&lang=ru#line-66) · [Адаптер LMX: os.lm2:8036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-8036) · [SDL_power.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_power.h&lang=ru#line-100) · [Адаптер LMX: os.lm2:8036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-8036)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4664260aa60f8771).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetPowerInfo](https://wiki.libsdl.org/SDL3/SDL_GetPowerInfo) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`os\GetRevision`](../../docs/core_catalog/bindings/os.lm2#L7652)

  Получите версию кода библиотеки SDL, связанной с вашей программой.

  **Результат:** произвольная string, однозначно определяющая точную версию используемой библиотеки SDL.

  **Форма вызова [`SDL_GetRevision`](../../docs/core_catalog/bindings/os.lm2#L7652):**

  ```lm2
  os\sdl\GetRevision()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это значение представляет собой версию кода, с которым вы связываетесь, и может отличаться от кода, который вы компилируете, который находится в константе SDL_REVISION, если вы явно включаете SDL_revision.h.

  Версия представляет собой произвольную string (значение хеш-function), однозначно определяющую точную версию используемой библиотеки SDL и полезна только при сравнении с другими версиями. Это не увеличивающееся число.

  Если SDL не был собран из репозитория git с помощью соответствующих инструментов, будет возвращена пустая string.

  Вы не должны использовать эту function ни для чего, кроме ее регистрации в целях отладки. string ни в коем случае не должна быть надежной.

  Получить версию исходного кода библиотеки

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetVersion

  </details>

  **Реализация C:** [SDL.c:755](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2FSDL.c&lang=ru#line-755)

  Источник: [SDL.c:754](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2FSDL.c&lang=ru#line-754) · [SDL_version.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_version.h&lang=ru#line-162) · [Адаптер LMX: os.lm2:7614](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-7614)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f6a0b123543054c1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetRevision](https://wiki.libsdl.org/SDL3/SDL_GetRevision) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`os\GetSIMDAlignment`](../../docs/core_catalog/bindings/os.lm2#L7888)

  Сообщите о согласовании, которое необходимо этой системе для распределений SIMD.

  **Результат:** alignment в byte, необходимое для доступных, известных инструкций SIMD.

  **Форма вызова [`SDL_GetSIMDAlignment`](../../docs/core_catalog/bindings/os.lm2#L7888):**

  ```lm2
  os\sdl\GetSIMDAlignment()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это вернет минимальное количество byte, по которому должен быть выровнен pointer, чтобы быть совместимым с инструкциями SIMD на текущей машине. Например, если машина поддерживает только SSE, она вернет 16, но если она поддерживает AVX-512F, , она вернет 64 (и т. д.). Это сообщает только значения для наборов команд, о которых знает SDL, поэтому, если ваша сборка SDL не имеет SDL_HasAVX512F(), то она может вернуть 16 для поддержки SSE, которую он видит, а не 64 для инструкций AVX-512 , которые существуют, но SDL об этом не знает.
  Планируйте соответственно.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_aligned_alloc
  са: SDL_aligned_free

  </details>

  **Реализация C:** [SDL_cpuinfo.c:1268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fcpuinfo%2FSDL_cpuinfo.c&lang=ru#line-1268)

  Источник: [SDL_cpuinfo.h:323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_cpuinfo.h&lang=ru#line-323) · [Адаптер LMX: os.lm2:7881](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-7881) · [SDL_cpuinfo.h:345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_cpuinfo.h&lang=ru#line-345) · [Адаптер LMX: os.lm2:7881](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-7881)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_748e7ae9415dcbdb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetSIMDAlignment](https://wiki.libsdl.org/SDL3/SDL_GetSIMDAlignment) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`os\GetSystemPageSize`](../../docs/core_catalog/bindings/os.lm2#L7684)

  Сообщите размер страницы memory.

  **Результат:** размер одной страницы memory в byte или 0, если SDL не может определить эту информацию.

  **Форма вызова [`SDL_GetSystemPageSize`](../../docs/core_catalog/bindings/os.lm2#L7684):**

  ```lm2
  os\sdl\GetSystemPageSize()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Разные платформы могут иметь разные размеры страниц memory. В настоящее время килобайты 4 не являются чем-то необычным, но новые системы переходят на более крупные размеры страниц, а экзотические платформы могут иметь любой неожиданный размер.

  Обратите внимание, что эта function может возвращать 0, что означает, что SDL не может определить размер страницы на этой платформе. В этом случае _not_ установит string ошибки, которая будет получена с помощью SDL_GetError()! В этом случае разумным вариантом часто является использование по умолчанию 4096.

  Функцию можно вызывать из любого потока.

  с: Эта function доступна с SDL 3.4.0..

  </details>

  **Реализация C:** [SDL_cpuinfo.c:1212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fcpuinfo%2FSDL_cpuinfo.c&lang=ru#line-1212)

  Источник: [SDL_cpuinfo.h:347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_cpuinfo.h&lang=ru#line-347) · [Адаптер LMX: os.lm2:7655](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-7655) · [SDL_cpuinfo.h:366](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_cpuinfo.h&lang=ru#line-366) · [Адаптер LMX: os.lm2:7655](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-7655)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_da41d10165d3f622).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetSystemPageSize](https://wiki.libsdl.org/SDL3/SDL_GetSystemPageSize) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`os\GetSystemRAM`](../../docs/core_catalog/bindings/os.lm2#L7691)

  Получите сумму RAM, настроенную в системе.

  **Результат:** Объём RAM, установленной в системе, в MiB.

  **Форма вызова [`SDL_GetSystemRAM`](../../docs/core_catalog/bindings/os.lm2#L7691):**

  ```lm2
  os\sdl\GetSystemRAM()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_cpuinfo.c:1127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fcpuinfo%2FSDL_cpuinfo.c&lang=ru#line-1127)

  Источник: [SDL_cpuinfo.h:312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_cpuinfo.h&lang=ru#line-312) · [Адаптер LMX: os.lm2:7655](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-7655) · [SDL_cpuinfo.h:321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_cpuinfo.h&lang=ru#line-321) · [Адаптер LMX: os.lm2:7655](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-7655)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_622efd5d67b10966).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetSystemRAM](https://wiki.libsdl.org/SDL3/SDL_GetSystemRAM) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`os\GetVersion`](../../docs/core_catalog/bindings/os.lm2#L7698)

  Получите версию SDL, связанную с вашей программой.

  **Результат:** версия связанной библиотеки.

  **Форма вызова [`SDL_GetVersion`](../../docs/core_catalog/bindings/os.lm2#L7698):**

  ```lm2
  os\sdl\GetVersion()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если вы динамически ссылаетесь на SDL, возможно, текущая версия будет отличаться от версии, с которой вы скомпилировали. Эта function возвращает текущую версию, а SDL_VERSION — версию, с которой вы скомпилировали.

  Эту function можно безопасно вызвать в любое время, даже до SDL_Init().

  Получить номер версии библиотеки

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetRevision

  </details>

  **Реализация C:** [SDL.c:749](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2FSDL.c&lang=ru#line-749)

  Источник: [SDL.c:748](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2FSDL.c&lang=ru#line-748) · [SDL_version.h:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_version.h&lang=ru#line-142) · [Адаптер LMX: os.lm2:7655](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-7655)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a394e04aaf5c17f8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetVersion](https://wiki.libsdl.org/SDL3/SDL_GetVersion) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`os\HasARMSIMD`](../../docs/core_catalog/bindings/os.lm2#L7715)

  Определите, поддерживает ли CPU функции ARM SIMD (ARMv6).

  **Результат:** true, если CPU имеет функции ARM SIMD , или false, если нет.

  **Форма вызова [`SDL_HasARMSIMD`](../../docs/core_catalog/bindings/os.lm2#L7715):**

  ```lm2
  os\sdl\HasARMSIMD()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это отличается от ARM NEON, , который представляет собой другой набор команд.

  Это всегда возвращает false на процессорах, которые не используют наборы инструкций ARM.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_HasNEON

  </details>

  **Реализация C:** [SDL_cpuinfo.c:1105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fcpuinfo%2FSDL_cpuinfo.c&lang=ru#line-1105)

  Источник: [SDL_cpuinfo.h:254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_cpuinfo.h&lang=ru#line-254) · [Адаптер LMX: os.lm2:7701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-7701) · [SDL_cpuinfo.h:269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_cpuinfo.h&lang=ru#line-269) · [Адаптер LMX: os.lm2:7701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-7701)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d8288bd332e40020).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_HasARMSIMD](https://wiki.libsdl.org/SDL3/SDL_HasARMSIMD) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`os\HasAVX`](../../docs/core_catalog/bindings/os.lm2#L7722)

  Определите, имеет ли CPU функции AVX.

  **Результат:** true, если CPU имеет функции AVX, или false, если нет.

  **Форма вызова [`SDL_HasAVX`](../../docs/core_catalog/bindings/os.lm2#L7722):**

  ```lm2
  os\sdl\HasAVX()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это всегда возвращает false на CPU, которые не используют наборы инструкций Intel.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_HasAVX2
  са: SDL_HasAVX512F

  </details>

  **Реализация C:** [SDL_cpuinfo.c:1090](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fcpuinfo%2FSDL_cpuinfo.c&lang=ru#line-1090)

  Источник: [SDL_cpuinfo.h:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_cpuinfo.h&lang=ru#line-206) · [Адаптер LMX: os.lm2:7701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-7701) · [SDL_cpuinfo.h:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_cpuinfo.h&lang=ru#line-220) · [Адаптер LMX: os.lm2:7701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-7701)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0ce97b6961d18ee4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_HasAVX](https://wiki.libsdl.org/SDL3/SDL_HasAVX) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`os\HasAVX2`](../../docs/core_catalog/bindings/os.lm2#L7729)

  Определите, имеет ли CPU функции AVX2.

  **Результат:** true, если CPU имеет функции AVX2, или false, если нет.

  **Форма вызова [`SDL_HasAVX2`](../../docs/core_catalog/bindings/os.lm2#L7729):**

  ```lm2
  os\sdl\HasAVX2()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это всегда возвращает false на CPU, которые не используют наборы инструкций Intel.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_HasAVX
  са: SDL_HasAVX512F

  </details>

  **Реализация C:** [SDL_cpuinfo.c:1095](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fcpuinfo%2FSDL_cpuinfo.c&lang=ru#line-1095)

  Источник: [SDL_cpuinfo.h:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_cpuinfo.h&lang=ru#line-222) · [Адаптер LMX: os.lm2:7701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-7701) · [SDL_cpuinfo.h:236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_cpuinfo.h&lang=ru#line-236) · [Адаптер LMX: os.lm2:7701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-7701)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c4cd3c9c99491684).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_HasAVX2](https://wiki.libsdl.org/SDL3/SDL_HasAVX2) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`os\HasAVX512F`](../../docs/core_catalog/bindings/os.lm2#L7736)

  Определите, имеет ли CPU функции AVX-512F (foundation).

  **Результат:** true, если CPU имеет функции AVX-512F , или false, если нет.

  **Форма вызова [`SDL_HasAVX512F`](../../docs/core_catalog/bindings/os.lm2#L7736):**

  ```lm2
  os\sdl\HasAVX512F()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это всегда возвращает false на CPU, которые не используют наборы инструкций Intel.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_HasAVX
  са: SDL_HasAVX2

  </details>

  **Реализация C:** [SDL_cpuinfo.c:1100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fcpuinfo%2FSDL_cpuinfo.c&lang=ru#line-1100)

  Источник: [SDL_cpuinfo.h:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_cpuinfo.h&lang=ru#line-238) · [Адаптер LMX: os.lm2:7701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-7701) · [SDL_cpuinfo.h:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_cpuinfo.h&lang=ru#line-252) · [Адаптер LMX: os.lm2:7701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-7701)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f31c629140eaff62).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_HasAVX512F](https://wiki.libsdl.org/SDL3/SDL_HasAVX512F) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`os\HasAltiVec`](../../docs/core_catalog/bindings/os.lm2#L7743)

  Определите, поддерживает ли CPU функции AltiVec.

  **Результат:** true, если CPU имеет функции AltiVec, или false, если нет.

  **Форма вызова [`SDL_HasAltiVec`](../../docs/core_catalog/bindings/os.lm2#L7743):**

  ```lm2
  os\sdl\HasAltiVec()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это всегда возвращает false на процессорах, которые не используют наборы инструкций PowerPC.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_cpuinfo.c:1055](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fcpuinfo%2FSDL_cpuinfo.c&lang=ru#line-1055)

  Источник: [SDL_cpuinfo.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_cpuinfo.h&lang=ru#line-89) · [Адаптер LMX: os.lm2:7701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-7701) · [SDL_cpuinfo.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_cpuinfo.h&lang=ru#line-101) · [Адаптер LMX: os.lm2:7701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-7701)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_06308db5aacdc075).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_HasAltiVec](https://wiki.libsdl.org/SDL3/SDL_HasAltiVec) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`os\HasLASX`](../../docs/core_catalog/bindings/os.lm2#L7750)

  Определите, имеет ли CPU функции LASX (LOONGARCH SIMD) .

  **Результат:** true, если CPU имеет функции LOONGARCH LASX , или false, если нет.

  **Форма вызова [`SDL_HasLASX`](../../docs/core_catalog/bindings/os.lm2#L7750):**

  ```lm2
  os\sdl\HasLASX()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это всегда возвращает false на CPUs, которые не используют наборы инструкций LOONGARCH.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_cpuinfo.c:1120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fcpuinfo%2FSDL_cpuinfo.c&lang=ru#line-1120)

  Источник: [SDL_cpuinfo.h:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_cpuinfo.h&lang=ru#line-298) · [Адаптер LMX: os.lm2:7701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-7701) · [SDL_cpuinfo.h:310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_cpuinfo.h&lang=ru#line-310) · [Адаптер LMX: os.lm2:7701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-7701)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_81b9c5c9f3911665).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_HasLASX](https://wiki.libsdl.org/SDL3/SDL_HasLASX) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`os\HasLSX`](../../docs/core_catalog/bindings/os.lm2#L7757)

  Определите, имеет ли CPU функции LSX (LOONGARCH SIMD) .

  **Результат:** true, если CPU имеет функции LOONGARCH LSX , или false, если нет.

  **Форма вызова [`SDL_HasLSX`](../../docs/core_catalog/bindings/os.lm2#L7757):**

  ```lm2
  os\sdl\HasLSX()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это всегда возвращает false на CPUs, которые не используют наборы инструкций LOONGARCH.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_cpuinfo.c:1115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fcpuinfo%2FSDL_cpuinfo.c&lang=ru#line-1115)

  Источник: [SDL_cpuinfo.h:284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_cpuinfo.h&lang=ru#line-284) · [Адаптер LMX: os.lm2:7701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-7701) · [SDL_cpuinfo.h:296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_cpuinfo.h&lang=ru#line-296) · [Адаптер LMX: os.lm2:7701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-7701)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2f52d67ce6ce55f2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_HasLSX](https://wiki.libsdl.org/SDL3/SDL_HasLSX) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`os\HasMMX`](../../docs/core_catalog/bindings/os.lm2#L7764)

  Определите, имеет ли CPU функции MMX.

  **Результат:** true, если CPU имеет функции MMX, или false, если нет.

  **Форма вызова [`SDL_HasMMX`](../../docs/core_catalog/bindings/os.lm2#L7764):**

  ```lm2
  os\sdl\HasMMX()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это всегда возвращает false на CPU, которые не используют наборы инструкций Intel.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_cpuinfo.c:1060](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fcpuinfo%2FSDL_cpuinfo.c&lang=ru#line-1060)

  Источник: [SDL_cpuinfo.h:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_cpuinfo.h&lang=ru#line-103) · [Адаптер LMX: os.lm2:7701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-7701) · [SDL_cpuinfo.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_cpuinfo.h&lang=ru#line-114) · [Адаптер LMX: os.lm2:7701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-7701)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_af61232b51f75aec).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_HasMMX](https://wiki.libsdl.org/SDL3/SDL_HasMMX) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`os\HasNEON`](../../docs/core_catalog/bindings/os.lm2#L7771)

  Определите, имеет ли CPU функции NEON (ARM SIMD) .

  **Результат:** true, если CPU имеет функции ARM NEON , или false, если нет.

  **Форма вызова [`SDL_HasNEON`](../../docs/core_catalog/bindings/os.lm2#L7771):**

  ```lm2
  os\sdl\HasNEON()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это всегда возвращает false на CPU, которые не используют наборы инструкций ARM.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_cpuinfo.c:1110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fcpuinfo%2FSDL_cpuinfo.c&lang=ru#line-1110)

  Источник: [SDL_cpuinfo.h:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_cpuinfo.h&lang=ru#line-271) · [Адаптер LMX: os.lm2:7701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-7701) · [SDL_cpuinfo.h:282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_cpuinfo.h&lang=ru#line-282) · [Адаптер LMX: os.lm2:7701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-7701)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c7a434ef3ee9b3a7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_HasNEON](https://wiki.libsdl.org/SDL3/SDL_HasNEON) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`os\HasSSE`](../../docs/core_catalog/bindings/os.lm2#L7778)

  Определите, имеет ли CPU функции SSE.

  **Результат:** true, если CPU имеет функции SSE, или false, если нет.

  **Форма вызова [`SDL_HasSSE`](../../docs/core_catalog/bindings/os.lm2#L7778):**

  ```lm2
  os\sdl\HasSSE()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это всегда возвращает false на CPU, которые не используют наборы инструкций Intel.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_HasSSE2
  са: SDL_HasSSE3
  са: SDL_HasSSE41
  са: SDL_HasSSE42

  </details>

  **Реализация C:** [SDL_cpuinfo.c:1065](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fcpuinfo%2FSDL_cpuinfo.c&lang=ru#line-1065)

  Источник: [SDL_cpuinfo.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_cpuinfo.h&lang=ru#line-116) · [Адаптер LMX: os.lm2:7701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-7701) · [SDL_cpuinfo.h:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_cpuinfo.h&lang=ru#line-132) · [Адаптер LMX: os.lm2:7701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-7701)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_849460993c8712d6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_HasSSE](https://wiki.libsdl.org/SDL3/SDL_HasSSE) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`os\HasSSE2`](../../docs/core_catalog/bindings/os.lm2#L7785)

  Определите, имеет ли CPU функции SSE2.

  **Результат:** true, если CPU имеет функции SSE2, или false, если нет.

  **Форма вызова [`SDL_HasSSE2`](../../docs/core_catalog/bindings/os.lm2#L7785):**

  ```lm2
  os\sdl\HasSSE2()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это всегда возвращает false на CPU, которые не используют наборы инструкций Intel.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_HasSSE
  са: SDL_HasSSE3
  са: SDL_HasSSE41
  са: SDL_HasSSE42

  </details>

  **Реализация C:** [SDL_cpuinfo.c:1070](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fcpuinfo%2FSDL_cpuinfo.c&lang=ru#line-1070)

  Источник: [SDL_cpuinfo.h:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_cpuinfo.h&lang=ru#line-134) · [Адаптер LMX: os.lm2:7701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-7701) · [SDL_cpuinfo.h:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_cpuinfo.h&lang=ru#line-150) · [Адаптер LMX: os.lm2:7701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-7701)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8dd9654c9a5ba5c0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_HasSSE2](https://wiki.libsdl.org/SDL3/SDL_HasSSE2) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`os\HasSSE3`](../../docs/core_catalog/bindings/os.lm2#L7792)

  Определите, имеет ли CPU функции SSE3.

  **Результат:** true, если CPU имеет функции SSE3, или false, если нет.

  **Форма вызова [`SDL_HasSSE3`](../../docs/core_catalog/bindings/os.lm2#L7792):**

  ```lm2
  os\sdl\HasSSE3()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это всегда возвращает false на CPU, которые не используют наборы инструкций Intel.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_HasSSE
  са: SDL_HasSSE2
  са: SDL_HasSSE41
  са: SDL_HasSSE42

  </details>

  **Реализация C:** [SDL_cpuinfo.c:1075](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fcpuinfo%2FSDL_cpuinfo.c&lang=ru#line-1075)

  Источник: [SDL_cpuinfo.h:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_cpuinfo.h&lang=ru#line-152) · [Адаптер LMX: os.lm2:7701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-7701) · [SDL_cpuinfo.h:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_cpuinfo.h&lang=ru#line-168) · [Адаптер LMX: os.lm2:7701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-7701)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e210b56211613350).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_HasSSE3](https://wiki.libsdl.org/SDL3/SDL_HasSSE3) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`os\HasSSE41`](../../docs/core_catalog/bindings/os.lm2#L7799)

  Определите, имеет ли CPU функции SSE4.1 .

  **Результат:** true, если CPU имеет функции SSE4.1 , или false, если нет.

  **Форма вызова [`SDL_HasSSE41`](../../docs/core_catalog/bindings/os.lm2#L7799):**

  ```lm2
  os\sdl\HasSSE41()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это всегда возвращает false на CPU, которые не используют наборы инструкций Intel.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_HasSSE
  са: SDL_HasSSE2
  са: SDL_HasSSE3
  са: SDL_HasSSE42

  </details>

  **Реализация C:** [SDL_cpuinfo.c:1080](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fcpuinfo%2FSDL_cpuinfo.c&lang=ru#line-1080)

  Источник: [SDL_cpuinfo.h:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_cpuinfo.h&lang=ru#line-170) · [Адаптер LMX: os.lm2:7701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-7701) · [SDL_cpuinfo.h:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_cpuinfo.h&lang=ru#line-186) · [Адаптер LMX: os.lm2:7701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-7701)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b36cb2a1ebb24604).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_HasSSE41](https://wiki.libsdl.org/SDL3/SDL_HasSSE41) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`os\HasSSE42`](../../docs/core_catalog/bindings/os.lm2#L7806)

  Определите, имеет ли CPU функции SSE4.2 .

  **Результат:** true, если CPU имеет функции SSE4.2 , или false, если нет.

  **Форма вызова [`SDL_HasSSE42`](../../docs/core_catalog/bindings/os.lm2#L7806):**

  ```lm2
  os\sdl\HasSSE42()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это всегда возвращает false на CPU, которые не используют наборы инструкций Intel.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_HasSSE
  са: SDL_HasSSE2
  са: SDL_HasSSE3
  са: SDL_HasSSE41

  </details>

  **Реализация C:** [SDL_cpuinfo.c:1085](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fcpuinfo%2FSDL_cpuinfo.c&lang=ru#line-1085)

  Источник: [SDL_cpuinfo.h:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_cpuinfo.h&lang=ru#line-188) · [Адаптер LMX: os.lm2:7701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-7701) · [SDL_cpuinfo.h:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_cpuinfo.h&lang=ru#line-204) · [Адаптер LMX: os.lm2:7701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-7701)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b1c9112d034f75dc).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_HasSSE42](https://wiki.libsdl.org/SDL3/SDL_HasSSE42) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`os\RequestAndroidPermission`](../../docs/core_catalog/bindings/os.lm2#L7295)

  Запрашивайте разрешения во время выполнения асинхронно.

  **Результат:** true, если запрос был отправлен, false, если при отправке произошла ошибка. Результат запроса сообщается только через callback, а не через return value.

  **Форма вызова [`SDL_RequestAndroidPermission`](../../docs/core_catalog/bindings/os.lm2#L7295):**

  ```lm2
  os\sdl\RequestAndroidPermission(input_permission input_cb input_userdata)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вам не нужно вызывать это для встроенной функциональности SDL; запись с микрофона или чтение изображений с камеры с использованием стандартных API-интерфейсов SDL будет управлять запросами разрешений за вас.

  Эта function никогда не блокируется. Вместо этого, когда решение будет принято, будет вызван callback, предоставляемый приложением. Этот callback может произойти в другом thread и, возможно, намного позже, поскольку он может ожидать ответа пользователя на системный диалог. Если разрешение уже получено
  конкретное право, callback все равно сработает, возможно, в текущем thread и до того, как эта function вернет свой результат.

  Если отправка запроса не удалась, эта function возвращает -1, и callback не будет вызываться, но это должно происходить только в катастрофических условиях, например, при нехватке memory. Обычно на запрос через callback будет дано или нет.

  Для parameter `permission` выберите значение отсюда:

  https://developer.android.com/reference/android/Manifest.permission

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C — варианты исходников:** [SDL_core_unsupported.c:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fcore%2FSDL_core_unsupported.c&lang=ru#line-141) · [SDL_android.c:3203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fcore%2Fandroid%2FSDL_android.c&lang=ru#line-3203)

  Источник: [SDL_system.h:537](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_system.h&lang=ru#line-537) · [Адаптер LMX: os.lm2:7283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-7283) · [SDL_system.h:571](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_system.h&lang=ru#line-571) · [Адаптер LMX: os.lm2:7283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-7283)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e1f257b8e07dad10).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_RequestAndroidPermission](https://wiki.libsdl.org/SDL3/SDL_RequestAndroidPermission) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`os\SendAndroidBackButton`](../../docs/core_catalog/bindings/os.lm2#L7962)

  Запустите поведение кнопки «Назад» в системе Android.

  **Форма вызова [`SDL_SendAndroidBackButton`](../../docs/core_catalog/bindings/os.lm2#L7962):**

  ```lm2
  os\sdl\SendAndroidBackButton()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C — варианты исходников:** [SDL_core_unsupported.c:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fcore%2FSDL_core_unsupported.c&lang=ru#line-100) · [SDL_android.c:2913](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fcore%2Fandroid%2FSDL_android.c&lang=ru#line-2913)

  Источник: [SDL_system.h:413](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_system.h&lang=ru#line-413) · [Адаптер LMX: os.lm2:7891](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-7891) · [SDL_system.h:420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_system.h&lang=ru#line-420) · [Адаптер LMX: os.lm2:7891](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-7891)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3cf603e2f92d3ea1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_SendAndroidBackButton](https://wiki.libsdl.org/SDL3/SDL_SendAndroidBackButton) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`os\SendAndroidMessage`](../../docs/core_catalog/bindings/os.lm2#L7249)

  Отправьте пользовательскую команду в SDLActivity.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_SendAndroidMessage`](../../docs/core_catalog/bindings/os.lm2#L7249):**

  ```lm2
  os\sdl\SendAndroidMessage(input_command input_param)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Переопределите "boolean onUnhandledMessage(Message msg)" для обработки сообщения.

  См. константы в SDLActivity.java.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C — варианты исходников:** [SDL_core_unsupported.c:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fcore%2FSDL_core_unsupported.c&lang=ru#line-149) · [SDL_android.c:2684](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fcore%2Fandroid%2FSDL_android.c&lang=ru#line-2684)

  Источник: [SDL_android.c:2681](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fcore%2Fandroid%2FSDL_android.c&lang=ru#line-2681) · [SDL_system.h:601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_system.h&lang=ru#line-601) · [Адаптер LMX: os.lm2:7240](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-7240)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_415bdc74e890f9a8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_SendAndroidMessage](https://wiki.libsdl.org/SDL3/SDL_SendAndroidMessage) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`os\ShowAndroidToast`](../../docs/core_catalog/bindings/os.lm2#L7366)

  Показывает всплывающее уведомление Android.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_ShowAndroidToast`](../../docs/core_catalog/bindings/os.lm2#L7366):**

  ```lm2
  os\sdl\ShowAndroidToast(input_message input_duration input_gravity input_xoffset input_yoffset)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Тосты — это своего рода легкие уведомления, уникальные для Android.

  https://developer.android.com/guide/topics/ui/notifiers/toasts

  Показывает тост в теме UI.

  Для parameter `gravity` выберите значение отсюда или -1, если у вас нет предпочтений:

  https://developer.android.com/reference/android/view/Gravity

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C — варианты исходников:** [SDL_core_unsupported.c:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fcore%2FSDL_core_unsupported.c&lang=ru#line-156) · [SDL_android.c:3104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fcore%2Fandroid%2FSDL_android.c&lang=ru#line-3104)

  Источник: [SDL_system.h:573](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_system.h&lang=ru#line-573) · [Адаптер LMX: os.lm2:7351](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-7351) · [SDL_system.h:599](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_system.h&lang=ru#line-599) · [Адаптер LMX: os.lm2:7351](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-7351)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7fa76b7e944582bf).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_ShowAndroidToast](https://wiki.libsdl.org/SDL3/SDL_ShowAndroidToast) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`os\platform_destroy`](../../docs/core_catalog/bindings/os.lm2#L2881)

  **Форма вызова [`gb_platform_destroy`](../../docs/core_catalog/bindings/os.lm2#L2881):**

  ```lm2
  os\gb\platform_destroy(input_p)
  ```

  **Реализация в заголовке — варианты исходников:** [gb.h:9805](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-9805) · [Адаптер LMX: os.lm2:2877](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2877) · [gb.h:10624](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-10624) · [Адаптер LMX: os.lm2:2877](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2877)

  Источник: [gb.h:2509](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2509) · [Адаптер LMX: os.lm2:2877](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2877)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_0d4a2f4786c8cdf0).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:2509 (gb: gb_platform_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2509) · [Адаптер LMX: os.lm2:2877](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2877)

- [`os\platform_display`](../../docs/core_catalog/bindings/os.lm2#L2886)

  **Форма вызова [`gb_platform_display`](../../docs/core_catalog/bindings/os.lm2#L2886):**

  ```lm2
  os\gb\platform_display(input_p)
  ```

  **Реализация в заголовке — варианты исходников:** [gb.h:9782](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-9782) · [Адаптер LMX: os.lm2:2877](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2877) · [gb.h:10605](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-10605) · [Адаптер LMX: os.lm2:2877](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2877)

  Источник: [gb.h:2508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2508) · [Адаптер LMX: os.lm2:2877](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2877)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_5adbdc155d45539d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:2508 (gb: gb_platform_display)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2508) · [Адаптер LMX: os.lm2:2877](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2877)

- [`os\platform_get_clipboard_text`](../../docs/core_catalog/bindings/os.lm2#L2685)

  Ручка UTF-8

  **Форма вызова [`gb_platform_get_clipboard_text`](../../docs/core_catalog/bindings/os.lm2#L2685):**

  ```lm2
  os\gb\platform_get_clipboard_text(input_p input_a)
  ```

  **Реализация в заголовке — варианты исходников:** [gb.h:10015](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-10015) · [Адаптер LMX: os.lm2:2677](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2677) · [gb.h:10665](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-10665) · [Адаптер LMX: os.lm2:2677](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2677)

  Источник: [gb.h:10014](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-10014) · [Адаптер LMX: os.lm2:2677](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2677) · [gb.h:2515](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2515) · [Адаптер LMX: os.lm2:2677](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2677)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_0dcd4905f95fa95e).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:2515 (gb: gb_platform_get_clipboard_text)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2515) · [Адаптер LMX: os.lm2:2677](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2677)

- [`os\platform_has_clipboard_text`](../../docs/core_catalog/bindings/os.lm2#L2873)

  **Форма вызова [`gb_platform_has_clipboard_text`](../../docs/core_catalog/bindings/os.lm2#L2873):**

  ```lm2
  os\gb\platform_has_clipboard_text(input_p)
  ```

  **Реализация в заголовке — варианты исходников:** [gb.h:9962](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-9962) · [Адаптер LMX: os.lm2:2868](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2868) · [gb.h:10656](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-10656) · [Адаптер LMX: os.lm2:2868](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2868)

  Источник: [gb.h:2513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2513) · [Адаптер LMX: os.lm2:2868](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2868)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_ecee9bcf31fe155c).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:2513 (gb: gb_platform_has_clipboard_text)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2513) · [Адаптер LMX: os.lm2:2868](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2868)

- [`os\platform_hide_window`](../../docs/core_catalog/bindings/os.lm2#L2891)

  **Форма вызова [`gb_platform_hide_window`](../../docs/core_catalog/bindings/os.lm2#L2891):**

  ```lm2
  os\gb\platform_hide_window(input_p)
  ```

  **Реализация в заголовке — варианты исходников:** [gb.h:9936](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-9936) · [Адаптер LMX: os.lm2:2877](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2877) · [gb.h:10702](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-10702) · [Адаптер LMX: os.lm2:2877](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2877)

  Источник: [gb.h:2522](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2522) · [Адаптер LMX: os.lm2:2877](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2877)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_05c319c8dcc5b1b0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:2522 (gb: gb_platform_hide_window)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2522) · [Адаптер LMX: os.lm2:2877](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2877)

- [`os\platform_init_with_opengl`](../../docs/core_catalog/bindings/os.lm2#L2672)

  OpenGL-рендеринг

  **Форма вызова [`gb_platform_init_with_opengl`](../../docs/core_catalog/bindings/os.lm2#L2672):**

  ```lm2
  os\gb\platform_init_with_opengl(input_p input_window_title input_width input_height input_window_flags input_major input_minor input_core input_compatible)
  ```

  **Реализация в заголовке — варианты исходников:** [gb.h:9547](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-9547) · [Адаптер LMX: os.lm2:2650](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2650) · [gb.h:10283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-10283) · [Адаптер LMX: os.lm2:2650](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2650)

  Источник: [gb.h:2505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2505) · [Адаптер LMX: os.lm2:2650](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2650) · [gb.h:2506](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2506) · [Адаптер LMX: os.lm2:2650](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2650)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_e1e5e145624e3aff).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:2506 (gb: gb_platform_init_with_opengl)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2506) · [Адаптер LMX: os.lm2:2650](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2650)

- [`os\platform_init_with_software`](../../docs/core_catalog/bindings/os.lm2#L2645)

  Программный рендеринг

  **Форма вызова [`gb_platform_init_with_software`](../../docs/core_catalog/bindings/os.lm2#L2645):**

  ```lm2
  os\gb\platform_init_with_software(input_p input_window_title input_width input_height input_window_flags)
  ```

  **Реализация в заголовке — варианты исходников:** [gb.h:9538](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-9538) · [Адаптер LMX: os.lm2:2631](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2631) · [gb.h:10278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-10278) · [Адаптер LMX: os.lm2:2631](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2631)

  Источник: [gb.h:10277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-10277) · [Адаптер LMX: os.lm2:2631](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2631) · [gb.h:2504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2504) · [Адаптер LMX: os.lm2:2631](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2631)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_299576d7081d5a85).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:2504 (gb: gb_platform_init_with_software)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2504) · [Адаптер LMX: os.lm2:2631](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2631)

- [`os\platform_make_opengl_context_current`](../../docs/core_catalog/bindings/os.lm2#L2896)

  **Форма вызова [`gb_platform_make_opengl_context_current`](../../docs/core_catalog/bindings/os.lm2#L2896):**

  ```lm2
  os\gb\platform_make_opengl_context_current(input_p)
  ```

  **Реализация в заголовке — варианты исходников:** [gb.h:9925](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-9925) · [Адаптер LMX: os.lm2:2877](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2877) · [gb.h:10694](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-10694) · [Адаптер LMX: os.lm2:2877](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2877)

  Источник: [gb.h:2520](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2520) · [Адаптер LMX: os.lm2:2877](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2877)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_3b97dd718d6d266b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:2520 (gb: gb_platform_make_opengl_context_current)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2520) · [Адаптер LMX: os.lm2:2877](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2877)

- [`os\platform_set_clipboard_text`](../../docs/core_catalog/bindings/os.lm2#L2626)

  Ручка UTF-8

  **Форма вызова [`gb_platform_set_clipboard_text`](../../docs/core_catalog/bindings/os.lm2#L2626):**

  ```lm2
  os\gb\platform_set_clipboard_text(input_p input_str)
  ```

  **Реализация в заголовке — варианты исходников:** [gb.h:9985](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-9985) · [Адаптер LMX: os.lm2:2619](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2619) · [gb.h:10661](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-10661) · [Адаптер LMX: os.lm2:2619](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2619)

  Источник: [gb.h:9984](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-9984) · [Адаптер LMX: os.lm2:2619](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2619) · [gb.h:2514](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2514) · [Адаптер LMX: os.lm2:2619](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2619)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_7b3588b522889912).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:2514 (gb: gb_platform_set_clipboard_text)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2514) · [Адаптер LMX: os.lm2:2619](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2619)

- [`os\platform_set_controller_vibration`](../../docs/core_catalog/bindings/os.lm2#L2720)

  **Форма вызова [`gb_platform_set_controller_vibration`](../../docs/core_catalog/bindings/os.lm2#L2720):**

  ```lm2
  os\gb\platform_set_controller_vibration(input_p input_index input_left_motor input_right_motor)
  ```

  **Реализация в заголовке — варианты исходников:** [gb.h:9833](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-9833) · [Адаптер LMX: os.lm2:2710](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2710) · [gb.h:10652](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-10652) · [Адаптер LMX: os.lm2:2710](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2710)

  Источник: [gb.h:2512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2512) · [Адаптер LMX: os.lm2:2710](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2710)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_833929bf47192154).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:2512 (gb: gb_platform_set_controller_vibration)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2512) · [Адаптер LMX: os.lm2:2710](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2710)

- [`os\platform_set_mouse_position`](../../docs/core_catalog/bindings/os.lm2#L2698)

  **Форма вызова [`gb_platform_set_mouse_position`](../../docs/core_catalog/bindings/os.lm2#L2698):**

  ```lm2
  os\gb\platform_set_mouse_position(input_p input_x input_y)
  ```

  **Реализация в заголовке — варианты исходников:** [gb.h:9820](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-9820) · [Адаптер LMX: os.lm2:2690](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2690) · [gb.h:10644](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-10644) · [Адаптер LMX: os.lm2:2690](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2690)

  Источник: [gb.h:2511](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2511) · [Адаптер LMX: os.lm2:2690](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2690)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_13336cf50bb88b40).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:2511 (gb: gb_platform_set_mouse_position)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2511) · [Адаптер LMX: os.lm2:2690](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2690)

- [`os\platform_set_window_position`](../../docs/core_catalog/bindings/os.lm2#L2705)

  **Форма вызова [`gb_platform_set_window_position`](../../docs/core_catalog/bindings/os.lm2#L2705):**

  ```lm2
  os\gb\platform_set_window_position(input_p input_x input_y)
  ```

  **Реализация в заголовке — варианты исходников:** [gb.h:9846](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-9846) · [Адаптер LMX: os.lm2:2690](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2690) · [gb.h:10670](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-10670) · [Адаптер LMX: os.lm2:2690](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2690)

  Источник: [gb.h:2516](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2516) · [Адаптер LMX: os.lm2:2690](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2690)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_007076a433fbd023).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:2516 (gb: gb_platform_set_window_position)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2516) · [Адаптер LMX: os.lm2:2690](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2690)

- [`os\platform_set_window_title`](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_29a693d83677efb4)

  **Форма вызова `gb_platform_set_window_title`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация в заголовке — варианты исходников:** [gb.h:9856](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-9856) · [Описание LMX: bundles_extra_gb.lmx:562](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_gb.lmx&lang=ru#line-562) · [gb.h:10674](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-10674) · [Описание LMX: bundles_extra_gb.lmx:562](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_gb.lmx&lang=ru#line-562)

  Источник: [gb.h:2517](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2517) · [Описание LMX: bundles_extra_gb.lmx:562](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_gb.lmx&lang=ru#line-562)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_29a693d83677efb4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:2517 (gb: gb_platform_set_window_title)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2517) · [Описание LMX: bundles_extra_gb.lmx:562](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_gb.lmx&lang=ru#line-562)

- [`os\platform_show_cursor`](../../docs/core_catalog/bindings/os.lm2#L2614)

  **Форма вызова [`gb_platform_show_cursor`](../../docs/core_catalog/bindings/os.lm2#L2614):**

  ```lm2
  os\gb\platform_show_cursor(input_p input_show)
  ```

  **Реализация в заголовке — варианты исходников:** [gb.h:9815](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-9815) · [Адаптер LMX: os.lm2:2608](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2608) · [gb.h:10636](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-10636) · [Адаптер LMX: os.lm2:2608](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2608)

  Источник: [gb.h:2510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2510) · [Адаптер LMX: os.lm2:2608](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2608)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_b67185914bb0e4df).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:2510 (gb: gb_platform_show_cursor)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2510) · [Адаптер LMX: os.lm2:2608](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2608)

- [`os\platform_show_window`](../../docs/core_catalog/bindings/os.lm2#L2901)

  **Форма вызова [`gb_platform_show_window`](../../docs/core_catalog/bindings/os.lm2#L2901):**

  ```lm2
  os\gb\platform_show_window(input_p)
  ```

  **Реализация в заголовке — варианты исходников:** [gb.h:9931](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-9931) · [Адаптер LMX: os.lm2:2877](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2877) · [gb.h:10698](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-10698) · [Адаптер LMX: os.lm2:2877](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2877)

  Источник: [gb.h:2521](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2521) · [Адаптер LMX: os.lm2:2877](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2877)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_fc741f192c32e0be).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:2521 (gb: gb_platform_show_window)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2521) · [Адаптер LMX: os.lm2:2877](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2877)

- [`os\platform_toggle_borderless`](../../docs/core_catalog/bindings/os.lm2#L2906)

  **Форма вызова [`gb_platform_toggle_borderless`](../../docs/core_catalog/bindings/os.lm2#L2906):**

  ```lm2
  os\gb\platform_toggle_borderless(input_p)
  ```

  **Реализация в заголовке — варианты исходников:** [gb.h:9910](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-9910) · [Адаптер LMX: os.lm2:2877](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2877) · [gb.h:10690](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-10690) · [Адаптер LMX: os.lm2:2877](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2877)

  Источник: [gb.h:2519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2519) · [Адаптер LMX: os.lm2:2877](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2877)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_bfb2f70c631f4e8f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:2519 (gb: gb_platform_toggle_borderless)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2519) · [Адаптер LMX: os.lm2:2877](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2877)

- [`os\platform_toggle_fullscreen`](../../docs/core_catalog/bindings/os.lm2#L2604)

  **Форма вызова [`gb_platform_toggle_fullscreen`](../../docs/core_catalog/bindings/os.lm2#L2604):**

  ```lm2
  os\gb\platform_toggle_fullscreen(input_p input_fullscreen_desktop)
  ```

  **Реализация в заголовке — варианты исходников:** [gb.h:9869](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-9869) · [Адаптер LMX: os.lm2:2598](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2598) · [gb.h:10686](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-10686) · [Адаптер LMX: os.lm2:2598](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2598)

  Источник: [gb.h:2518](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2518) · [Адаптер LMX: os.lm2:2598](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2598)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_de498578b9c924c3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:2518 (gb: gb_platform_toggle_fullscreen)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2518) · [Адаптер LMX: os.lm2:2598](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2598)

- [`os\platform_update`](../../docs/core_catalog/bindings/os.lm2#L2911)

  **Форма вызова [`gb_platform_update`](../../docs/core_catalog/bindings/os.lm2#L2911):**

  ```lm2
  os\gb\platform_update(input_p)
  ```

  **Реализация в заголовке — варианты исходников:** [gb.h:9604](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-9604) · [Адаптер LMX: os.lm2:2877](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2877) · [gb.h:10488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-10488) · [Адаптер LMX: os.lm2:2877](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2877)

  Источник: [gb.h:2507](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2507) · [Адаптер LMX: os.lm2:2877](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2877)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_9c77a3832a86e40d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:2507 (gb: gb_platform_update)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2507) · [Адаптер LMX: os.lm2:2877](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2877)

### Побайтовые и низкоуровневые операции

Методы преобразуют значения, адреса и диапазоны памяти, используемые системными службами.

| Аргументы | Назначение и применение |
| --- | --- |
| `threadID`, `priority`, `sdlPriority`, `schedPolicy` | Linux thread ID выбирает поток; `priority`/policy задаёт native scheduler, `sdlPriority` — приоритет SDL для соответствующей функции. |
| `callback`, `userdata`, `window`, `interval`, `callbackParam`, `enabled` | Платформенные hooks получают `callback` и пользовательскими данными; iOS animation `callback` связан с `window` и интервалом кадров. `enabled` управляет iOS event pump. |
| `pvsn`, `x` | APR version записывает версию в `pvsn`; `gb_is_power_of_two` проверяет целое `x`. |

- [`os\GetSandbox`](../../docs/core_catalog/bindings/os.lm2#L7601)

  Получите изолированную среду приложения, если таковая имеется.

  **Результат:** изолированная среда приложения или SDL_SANDBOX_NONE, если приложение не работает в изолированной среде.

  **Форма вызова [`SDL_GetSandbox`](../../docs/core_catalog/bindings/os.lm2#L7601):**

  ```lm2
  os\sdl\GetSandbox()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL.c:884](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2FSDL.c&lang=ru#line-884)

  Источник: [SDL_system.h:659](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_system.h&lang=ru#line-659) · [Адаптер LMX: os.lm2:7593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-7593) · [SDL_system.h:667](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_system.h&lang=ru#line-667) · [Адаптер LMX: os.lm2:7593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-7593)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b9bbc068ab7ab25c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetSandbox](https://wiki.libsdl.org/SDL3/SDL_GetSandbox) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`os\IsChromebook`](../../docs/core_catalog/bindings/os.lm2#L7813)

  Запросите, работает ли приложение на Chromebook.

  **Результат:** true, если это Chromebook, и false в противном случае.

  **Форма вызова [`SDL_IsChromebook`](../../docs/core_catalog/bindings/os.lm2#L7813):**

  ```lm2
  os\sdl\IsChromebook()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C — варианты исходников:** [SDL_core_unsupported.c:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fcore%2FSDL_core_unsupported.c&lang=ru#line-171) · [SDL_android.c:2901](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fcore%2Fandroid%2FSDL_android.c&lang=ru#line-2901)

  Источник: [SDL_system.h:391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_system.h&lang=ru#line-391) · [Адаптер LMX: os.lm2:7701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-7701) · [SDL_system.h:400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_system.h&lang=ru#line-400) · [Адаптер LMX: os.lm2:7701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-7701)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1f058ab29f4766e2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_IsChromebook](https://wiki.libsdl.org/SDL3/SDL_IsChromebook) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`os\IsDeXMode`](../../docs/core_catalog/bindings/os.lm2#L7820)

  Запросите, работает ли приложение на док-станции Samsung DeX.

  **Результат:** true, если это док-станция DeX, в противном случае — false.

  **Форма вызова [`SDL_IsDeXMode`](../../docs/core_catalog/bindings/os.lm2#L7820):**

  ```lm2
  os\sdl\IsDeXMode()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C — варианты исходников:** [SDL_core_unsupported.c:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fcore%2FSDL_core_unsupported.c&lang=ru#line-177) · [SDL_android.c:2907](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fcore%2Fandroid%2FSDL_android.c&lang=ru#line-2907)

  Источник: [SDL_system.h:402](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_system.h&lang=ru#line-402) · [Адаптер LMX: os.lm2:7701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-7701) · [SDL_system.h:411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_system.h&lang=ru#line-411) · [Адаптер LMX: os.lm2:7701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-7701)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_76784b9def00f934).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_IsDeXMode](https://wiki.libsdl.org/SDL3/SDL_IsDeXMode) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`os\IsTV`](../../docs/core_catalog/bindings/os.lm2#L7834)

  Запросите, является ли текущее устройство TV.

  **Результат:** true, если устройство является TV, в противном случае — false.

  **Форма вызова [`SDL_IsTV`](../../docs/core_catalog/bindings/os.lm2#L7834):**

  ```lm2
  os\sdl\IsTV()
  ```

  <a id="worked-capi_c68521cf3f51f5a1"></a>
  **Пример на LMX · `SDL_IsTV`**

  Сохраним ответ `IsTV` и отметим его в счётчике истинных ответов.

  ```lm2
  int: matches := 0
  native_bool: flag := os\sdl\IsTV()
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если SDL не сможет это определить, он вернет false.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL.c:846](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2FSDL.c&lang=ru#line-846)

  Источник: [SDL_system.h:632](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_system.h&lang=ru#line-632) · [Адаптер LMX: os.lm2:7701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-7701) · [SDL_system.h:643](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_system.h&lang=ru#line-643) · [Адаптер LMX: os.lm2:7701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-7701)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c68521cf3f51f5a1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_IsTV](https://wiki.libsdl.org/SDL3/SDL_IsTV) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`os\IsTablet`](../../docs/core_catalog/bindings/os.lm2#L7841)

  Запросить, является ли текущее устройство планшетом.

  **Результат:** true, если устройство является планшетом, в противном случае — false.

  **Форма вызова [`SDL_IsTablet`](../../docs/core_catalog/bindings/os.lm2#L7841):**

  ```lm2
  os\sdl\IsTablet()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если SDL не сможет это определить, он вернет false.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL.c:834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2FSDL.c&lang=ru#line-834)

  Источник: [SDL_system.h:619](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_system.h&lang=ru#line-619) · [Адаптер LMX: os.lm2:7701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-7701) · [SDL_system.h:630](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_system.h&lang=ru#line-630) · [Адаптер LMX: os.lm2:7701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-7701)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_dcee8ef3fee32b93).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_IsTablet](https://wiki.libsdl.org/SDL3/SDL_IsTablet) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`os\SetLinuxThreadPriority`](../../docs/core_catalog/bindings/os.lm2#L7219)

  Устанавливает красивое значение UNIX для thread.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_SetLinuxThreadPriority`](../../docs/core_catalog/bindings/os.lm2#L7219):**

  ```lm2
  os\sdl\SetLinuxThreadPriority(input_threadID input_priority)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  При этом используется setpriority(), если это возможно, и RealtimeKit, если он доступен.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C — варианты исходников:** [SDL_core_unsupported.c:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fcore%2FSDL_core_unsupported.c&lang=ru#line-35) · [SDL_threadprio.c:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fcore%2Flinux%2FSDL_threadprio.c&lang=ru#line-252)

  Источник: [SDL_system.h:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_system.h&lang=ru#line-183) · [Адаптер LMX: os.lm2:7210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-7210) · [SDL_system.h:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_system.h&lang=ru#line-197) · [Адаптер LMX: os.lm2:7210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-7210)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9938693bf1dfef49).

  **По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Параллельные вычисления](https://ru.wikipedia.org/wiki/%D0%9F%D0%B0%D1%80%D0%B0%D0%BB%D0%BB%D0%B5%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D0%B2%D1%8B%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_SetLinuxThreadPriority](https://wiki.libsdl.org/SDL3/SDL_SetLinuxThreadPriority) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`os\SetLinuxThreadPriorityAndPolicy`](../../docs/core_catalog/bindings/os.lm2#L7235)

  Устанавливает приоритет (не хороший уровень) и политику планирования для thread.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_SetLinuxThreadPriorityAndPolicy`](../../docs/core_catalog/bindings/os.lm2#L7235):**

  ```lm2
  os\sdl\SetLinuxThreadPriorityAndPolicy(input_threadID input_sdlPriority input_schedPolicy)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  При этом используется setpriority(), если это возможно, и RealtimeKit, если он доступен.

  это общедоступный символ, поэтому он должен существовать, даже если thread отключены.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C — варианты исходников:** [SDL_core_unsupported.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fcore%2FSDL_core_unsupported.c&lang=ru#line-42) · [SDL_threadprio.c:284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fcore%2Flinux%2FSDL_threadprio.c&lang=ru#line-284)

  Источник: [SDL_threadprio.c:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fcore%2Flinux%2FSDL_threadprio.c&lang=ru#line-283) · [SDL_system.h:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_system.h&lang=ru#line-199) · [Адаптер LMX: os.lm2:7224](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-7224)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1cbfd36e1d121c19).

  **По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Параллельные вычисления](https://ru.wikipedia.org/wiki/%D0%9F%D0%B0%D1%80%D0%B0%D0%BB%D0%BB%D0%B5%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D0%B2%D1%8B%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_SetLinuxThreadPriorityAndPolicy](https://wiki.libsdl.org/SDL3/SDL_SetLinuxThreadPriorityAndPolicy) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`os\SetWindowsMessageHook`](../../docs/core_catalog/bindings/os.lm2#L7193)

  Установите callback для каждого сообщения Windows, запускайте его перед TranslateMessage().

  **Форма вызова [`SDL_SetWindowsMessageHook`](../../docs/core_catalog/bindings/os.lm2#L7193):**

  ```lm2
  os\sdl\SetWindowsMessageHook(input_callback input_userdata)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  callback может изменить сообщение и должен возвращать true, если сообщение должно продолжать обрабатываться, или false, чтобы предотвратить дальнейшую обработку.

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_WindowsMessageHook
  са: SDL_HINT_WINDOWS_ENABLE_MESSAGELOOP

  </details>

  **Реализация C — варианты исходников:** [SDL_core_unsupported.c:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fcore%2FSDL_core_unsupported.c&lang=ru#line-84) · [SDL_video_unsupported.c:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video_unsupported.c&lang=ru#line-41) · [SDL_windowsevents.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2Fwindows%2FSDL_windowsevents.c&lang=ru#line-193)

  Источник: [SDL_system.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_system.h&lang=ru#line-80) · [Адаптер LMX: os.lm2:7186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-7186) · [SDL_system.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_system.h&lang=ru#line-96) · [Адаптер LMX: os.lm2:7186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-7186)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_83f66e1603a9542d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Окно (интерфейс пользователя)](https://ru.wikipedia.org/wiki/%D0%9E%D0%BA%D0%BD%D0%BE_%28%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F%29) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_SetWindowsMessageHook](https://wiki.libsdl.org/SDL3/SDL_SetWindowsMessageHook) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`os\SetX11EventHook`](../../docs/core_catalog/bindings/os.lm2#L7205)

  Установите callback для каждого события X11.

  **Форма вызова [`SDL_SetX11EventHook`](../../docs/core_catalog/bindings/os.lm2#L7205):**

  ```lm2
  os\sdl\SetX11EventHook(input_callback input_userdata)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  callback может изменить событие и должен возвращать true, если событие должно продолжать обрабатываться, или false, чтобы предотвратить дальнейшую обработку.

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C — варианты исходников:** [SDL_core_unsupported.c:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fcore%2FSDL_core_unsupported.c&lang=ru#line-27) · [SDL_x11events.c:236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2Fx11%2FSDL_x11events.c&lang=ru#line-236)

  Источник: [SDL_system.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_system.h&lang=ru#line-165) · [Адаптер LMX: os.lm2:7198](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-7198) · [SDL_system.h:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_system.h&lang=ru#line-178) · [Адаптер LMX: os.lm2:7198](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-7198)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_65fc7bb5ef3d0535).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_SetX11EventHook](https://wiki.libsdl.org/SDL3/SDL_SetX11EventHook) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`os\SetiOSAnimationCallback`](../../docs/core_catalog/bindings/os.lm2#L7558)

  Используйте эту function, чтобы установить callback анимации на Apple iOS.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_SetiOSAnimationCallback`](../../docs/core_catalog/bindings/os.lm2#L7558):**

  ```lm2
  os\sdl\SetiOSAnimationCallback(input_window input_interval input_callback input_callbackParam)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Прототип function для `callback`:

  ```c
  void callback(void *callbackParam);
  ```

  Где его parameter `callbackParam` — это то, что было передано как `callbackParam` в SDL_SetiOSAnimationCallback().

  Эта function доступна только на Apple iOS.

  Для получения дополнительной информации см.:

  https://wiki.libsdl.org/SDL3/README-ios

  Обратите внимание: если вы используете "main callbacks" вместо стандартной function C `main`, вам не обязательно использовать API, поскольку SDL сделает это за вас.

  Подробности об основных callback здесь:

  https://wiki.libsdl.org/SDL3/README-main-functions

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_SetiOSEventPump

  </details>

  **Реализация C:** [SDL_video_unsupported.c:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video_unsupported.c&lang=ru#line-94)

  Источник: [SDL_system.h:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_system.h&lang=ru#line-242) · [Адаптер LMX: os.lm2:7545](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-7545) · [SDL_system.h:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_system.h&lang=ru#line-281) · [Адаптер LMX: os.lm2:7545](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-7545)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a1cc519a8f1a1150).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_SetiOSAnimationCallback](https://wiki.libsdl.org/SDL3/SDL_SetiOSAnimationCallback) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`os\SetiOSEventPump`](../../docs/core_catalog/bindings/os.lm2#L7568)

  Используйте эту function, чтобы включить или отключить насос событий SDL на Apple iOS.

  **Форма вызова [`SDL_SetiOSEventPump`](../../docs/core_catalog/bindings/os.lm2#L7568):**

  ```lm2
  os\sdl\SetiOSEventPump(input_enabled)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function доступна только на Apple iOS.

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_SetiOSAnimationCallback

  </details>

  **Реализация C:** [SDL_video_unsupported.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video_unsupported.c&lang=ru#line-103)

  Источник: [SDL_system.h:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_system.h&lang=ru#line-283) · [Адаптер LMX: os.lm2:7563](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-7563) · [SDL_system.h:296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_system.h&lang=ru#line-296) · [Адаптер LMX: os.lm2:7563](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-7563)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3fc968127ce5882a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_SetiOSEventPump](https://wiki.libsdl.org/SDL3/SDL_SetiOSEventPump) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`os\version`](../../docs/core_catalog/bindings/os.lm2#L1530)

  Возвращает информацию о версии APR в числовой форме.

  **Форма вызова [`apr_version`](../../docs/core_catalog/bindings/os.lm2#L1530):**

  ```lm2
  os\apr\version(input_pvsn)
  ```

  **Реализация C:** [version.c:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmisc%2Funix%2Fversion.c&lang=ru#line-20)

  Источник: [apr_version.h:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_version.h&lang=ru#line-146) · [Адаптер LMX: os.lm2:1525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-1525) · [apr_version.h:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_version.h&lang=ru#line-152) · [Адаптер LMX: os.lm2:1525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-1525)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_4bfc5ebc665dab20).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\apu_version`](../../docs/core_catalog/bindings/os.lm2#L1976)

  Возвращает информацию о версии APR-util в числовой форме.

  **Форма вызова [`apu_version`](../../docs/core_catalog/bindings/os.lm2#L1976):**

  ```lm2
  os\apr_util\apu_version(input_pvsn)
  ```

  **Реализация C:** [apu_version.c:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapu_version.c&lang=ru#line-22)

  Источник: [apu_version.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapu_version.h&lang=ru#line-121) · [Адаптер LMX: os.lm2:1971](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-1971) · [apu_version.h:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapu_version.h&lang=ru#line-127) · [Адаптер LMX: os.lm2:1971](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-1971)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_e32c57226c3109ba).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`os\is_power_of_two`](../../docs/core_catalog/bindings/os.lm2#L2351)

  /////////////////////////////////////////////////////////////

  **Форма вызова [`gb_is_power_of_two`](../../docs/core_catalog/bindings/os.lm2#L2351):**

  ```lm2
  os\gb\is_power_of_two(input_x)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  memory

  </details>

  **Реализация в заголовке:** [gb.h:3632](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-3632) · [Адаптер LMX: os.lm2:2345](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2345)

  Источник: [gb.h:792](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-792) · [Адаптер LMX: os.lm2:2345](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2345) · [gb.h:799](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-799) · [Адаптер LMX: os.lm2:2345](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2345)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_9969bf89bc7a0aef).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:799 (gb: gb_is_power_of_two)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-799) · [Адаптер LMX: os.lm2:2345](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2345)

### Подготовка и сброс состояния

Создание и инициализация подготавливают рабочее состояние; reset возвращает его к исходной точке выбранного протокола.

`flags` — битовая маска SDL_INIT_*; выбранные подсистемы инициализируются или завершаются.

- [`os\InitSubSystem`](../../docs/core_catalog/bindings/os.lm2#L6819)

  function совместимости для инициализации библиотеки SDL.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_InitSubSystem`](../../docs/core_catalog/bindings/os.lm2#L6819):**

  ```lm2
  os\sdl\InitSubSystem(input_flags)
  ```

  <a id="worked-capi_409294002a7c55de"></a>
  **Пример на LMX · `SDL_InitSubSystem`**

  Сохраним ответ `InitSubSystem` и отметим его в счётчике истинных ответов.

  ```lm2
  int: matches := 0
  native_bool: flag := os\sdl\InitSubSystem(flags)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function и SDL_Init() взаимозаменяемы.

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_Init
  са: SDL_Quit
  са: SDL_QuitSubSystem

  </details>

  **Реализация C:** [SDL.c:329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2FSDL.c&lang=ru#line-329)

  Источник: [SDL_init.h:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_init.h&lang=ru#line-240) · [Адаптер LMX: os.lm2:6805](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6805) · [SDL_init.h:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_init.h&lang=ru#line-257) · [Адаптер LMX: os.lm2:6805](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6805)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_409294002a7c55de).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_InitSubSystem](https://wiki.libsdl.org/SDL3/SDL_InitSubSystem) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`os\QuitSubSystem`](../../docs/core_catalog/bindings/os.lm2#L6828)

  Завершите работу определенных подсистем SDL.

  **Форма вызова [`SDL_QuitSubSystem`](../../docs/core_catalog/bindings/os.lm2#L6828):**

  ```lm2
  os\sdl\QuitSubSystem(input_flags)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вам все равно придется вызывать SDL_Quit(), даже если вы закроете все открытые подсистемы с помощью SDL_QuitSubSystem().

  thread-safe: эта function не является thread-safe.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_InitSubSystem
  са: SDL_Quit

  </details>

  **Реализация C:** [SDL.c:589](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2FSDL.c&lang=ru#line-589)

  Источник: [SDL_init.h:259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_init.h&lang=ru#line-259) · [Адаптер LMX: os.lm2:6823](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6823) · [SDL_init.h:274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_init.h&lang=ru#line-274) · [Адаптер LMX: os.lm2:6823](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6823)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a6031578eaa41546).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_QuitSubSystem](https://wiki.libsdl.org/SDL3/SDL_QuitSubSystem) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

### Цикл жизни приложения

Точки входа и уведомления связывают запуск приложения, обработку событий и завершение.

Аргументов нет: каждая функция сообщает SDL о названном в её имени событии жизненного цикла приложения.

- [`os\OnApplicationDidChangeStatusBarOrientation`](../../docs/core_catalog/bindings/os.lm2#L7902)

  Пусть приложения iOS с внешней обработкой событий сообщают onApplicationDidChangeStatusBarOrientation.

  **Форма вызова [`SDL_OnApplicationDidChangeStatusBarOrientation`](../../docs/core_catalog/bindings/os.lm2#L7902):**

  ```lm2
  os\sdl\OnApplicationDidChangeStatusBarOrientation()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эти function позволяют приложениям iOS, имеющим собственную обработку событий, подключаться к SDL для генерации событий SDL. Это напрямую связано с событием, специфичным для iOS, но поскольку оно не делает ничего, специфичного для iOS, оно доступно на всех платформах на случай, если оно может быть полезно для какой-то конкретной парадигмы. Большинству приложений не требуется использовать это напрямую; Внутренний код событий SDL будет обрабатывать все это для окон, созданных SDL_CreateWindow!

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_video_unsupported.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video_unsupported.c&lang=ru#line-85)

  Источник: [SDL_system.h:776](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_system.h&lang=ru#line-776) · [Адаптер LMX: os.lm2:7891](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-7891) · [SDL_system.h:791](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_system.h&lang=ru#line-791) · [Адаптер LMX: os.lm2:7891](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-7891)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_487aa4fa878cacea).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_OnApplicationDidChangeStatusBarOrientation](https://wiki.libsdl.org/SDL3/SDL_OnApplicationDidChangeStatusBarOrientation) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`os\OnApplicationDidEnterBackground`](../../docs/core_catalog/bindings/os.lm2#L7908)

  Пусть приложения iOS с внешней обработкой событий сообщают onApplicationDidEnterBackground.

  **Форма вызова [`SDL_OnApplicationDidEnterBackground`](../../docs/core_catalog/bindings/os.lm2#L7908):**

  ```lm2
  os\sdl\OnApplicationDidEnterBackground()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эти function позволяют приложениям iOS, имеющим собственную обработку событий, подключаться к SDL для генерации событий SDL. Это напрямую связано с событием, специфичным для iOS, но поскольку оно не делает ничего, специфичного для iOS, оно доступно на всех платформах на случай, если оно может быть полезно для какой-то конкретной парадигмы. Большинству приложений не требуется использовать это напрямую; Внутренний код событий SDL будет обрабатывать все это для окон, созданных SDL_CreateWindow!

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_video.c:6241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=ru#line-6241)

  Источник: [SDL_system.h:723](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_system.h&lang=ru#line-723) · [Адаптер LMX: os.lm2:7891](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-7891) · [SDL_system.h:738](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_system.h&lang=ru#line-738) · [Адаптер LMX: os.lm2:7891](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-7891)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b05faf77ff165a92).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_OnApplicationDidEnterBackground](https://wiki.libsdl.org/SDL3/SDL_OnApplicationDidEnterBackground) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`os\OnApplicationDidEnterForeground`](../../docs/core_catalog/bindings/os.lm2#L7914)

  Пусть приложения iOS с внешней обработкой событий сообщают onApplicationDidBecomeActive.

  **Форма вызова [`SDL_OnApplicationDidEnterForeground`](../../docs/core_catalog/bindings/os.lm2#L7914):**

  ```lm2
  os\sdl\OnApplicationDidEnterForeground()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эти function позволяют приложениям iOS, имеющим собственную обработку событий, подключаться к SDL для генерации событий SDL. Это напрямую связано с событием, специфичным для iOS, но поскольку оно не делает ничего, специфичного для iOS, оно доступно на всех платформах на случай, если оно может быть полезно для какой-то конкретной парадигмы. Большинству приложений не требуется использовать это напрямую; Внутренний код событий SDL будет обрабатывать все это для окон, созданных SDL_CreateWindow!

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_video.c:6251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=ru#line-6251)

  Источник: [SDL_system.h:757](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_system.h&lang=ru#line-757) · [Адаптер LMX: os.lm2:7891](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-7891) · [SDL_system.h:772](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_system.h&lang=ru#line-772) · [Адаптер LMX: os.lm2:7891](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-7891)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_57ce2af1b08dd481).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_OnApplicationDidEnterForeground](https://wiki.libsdl.org/SDL3/SDL_OnApplicationDidEnterForeground) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`os\OnApplicationDidReceiveMemoryWarning`](../../docs/core_catalog/bindings/os.lm2#L7920)

  Пусть приложения iOS с внешней обработкой событий сообщают onApplicationDidReceiveMemoryWarning.

  **Форма вызова [`SDL_OnApplicationDidReceiveMemoryWarning`](../../docs/core_catalog/bindings/os.lm2#L7920):**

  ```lm2
  os\sdl\OnApplicationDidReceiveMemoryWarning()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эти function позволяют приложениям iOS, имеющим собственную обработку событий, подключаться к SDL для генерации событий SDL. Это напрямую связано с событием, специфичным для iOS, но поскольку оно не делает ничего, специфичного для iOS, оно доступно на всех платформах на случай, если оно может быть полезно для какой-то конкретной парадигмы. Большинству приложений не требуется использовать это напрямую; Внутренний код событий SDL будет обрабатывать все это для окон, созданных SDL_CreateWindow!

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_video.c:6218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=ru#line-6218)

  Источник: [SDL_system.h:689](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_system.h&lang=ru#line-689) · [Адаптер LMX: os.lm2:7891](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-7891) · [SDL_system.h:704](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_system.h&lang=ru#line-704) · [Адаптер LMX: os.lm2:7891](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-7891)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7d4df74aee44a6ae).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_OnApplicationDidReceiveMemoryWarning](https://wiki.libsdl.org/SDL3/SDL_OnApplicationDidReceiveMemoryWarning) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`os\OnApplicationWillEnterBackground`](../../docs/core_catalog/bindings/os.lm2#L7926)

  Пусть приложения iOS с внешней обработкой событий сообщают onApplicationWillResignActive.

  **Форма вызова [`SDL_OnApplicationWillEnterBackground`](../../docs/core_catalog/bindings/os.lm2#L7926):**

  ```lm2
  os\sdl\OnApplicationWillEnterBackground()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эти function позволяют приложениям iOS, имеющим собственную обработку событий, подключаться к SDL для генерации событий SDL. Это напрямую связано с событием, специфичным для iOS, но поскольку оно не делает ничего, специфичного для iOS, оно доступно на всех платформах на случай, если оно может быть полезно для какой-то конкретной парадигмы. Большинству приложений не требуется использовать это напрямую; Внутренний код событий SDL будет обрабатывать все это для окон, созданных SDL_CreateWindow!

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_video.c:6223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=ru#line-6223)

  Источник: [SDL_system.h:706](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_system.h&lang=ru#line-706) · [Адаптер LMX: os.lm2:7891](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-7891) · [SDL_system.h:721](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_system.h&lang=ru#line-721) · [Адаптер LMX: os.lm2:7891](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-7891)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ff0e31513d1acad6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_OnApplicationWillEnterBackground](https://wiki.libsdl.org/SDL3/SDL_OnApplicationWillEnterBackground) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`os\OnApplicationWillEnterForeground`](../../docs/core_catalog/bindings/os.lm2#L7932)

  Пусть приложения iOS с внешней обработкой событий сообщают onApplicationWillEnterForeground.

  **Форма вызова [`SDL_OnApplicationWillEnterForeground`](../../docs/core_catalog/bindings/os.lm2#L7932):**

  ```lm2
  os\sdl\OnApplicationWillEnterForeground()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эти function позволяют приложениям iOS, имеющим собственную обработку событий, подключаться к SDL для генерации событий SDL. Это напрямую связано с событием, специфичным для iOS, но поскольку оно не делает ничего, специфичного для iOS, оно доступно на всех платформах на случай, если оно может быть полезно для какой-то конкретной парадигмы. Большинству приложений не требуется использовать это напрямую; Внутренний код событий SDL будет обрабатывать все это для окон, созданных SDL_CreateWindow!

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_video.c:6246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=ru#line-6246)

  Источник: [SDL_system.h:740](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_system.h&lang=ru#line-740) · [Адаптер LMX: os.lm2:7891](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-7891) · [SDL_system.h:755](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_system.h&lang=ru#line-755) · [Адаптер LMX: os.lm2:7891](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-7891)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3c2415525a8f0f03).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_OnApplicationWillEnterForeground](https://wiki.libsdl.org/SDL3/SDL_OnApplicationWillEnterForeground) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`os\OnApplicationWillTerminate`](../../docs/core_catalog/bindings/os.lm2#L7938)

  Пусть приложения iOS с внешней обработкой событий сообщают onApplicationWillTerminate.

  **Форма вызова [`SDL_OnApplicationWillTerminate`](../../docs/core_catalog/bindings/os.lm2#L7938):**

  ```lm2
  os\sdl\OnApplicationWillTerminate()
  ```

  <a id="worked-capi_a167feae4a3dd4e2"></a>
  **Пример на LMX · `SDL_OnApplicationWillTerminate`**

  Завершим работу с ресурсом один раз, даже если до этого места можно дойти повторно.

  ```lm2
  if: releasePending
      os\sdl\OnApplicationWillTerminate()
      releasePending := 0
  ```

  Владелец устанавливает `releasePending` после получения ресурса. Повторный проход с нулевым флагом пропустит вызов `OnApplicationWillTerminate`.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эти function позволяют приложениям iOS, имеющим собственную обработку событий, подключаться к SDL для генерации событий SDL. Это напрямую связано с событием, специфичным для iOS, но поскольку оно не делает ничего, специфичного для iOS, оно доступно на всех платформах на случай, если оно может быть полезно для какой-то конкретной парадигмы. Большинству приложений не требуется использовать это напрямую; Внутренний код событий SDL будет обрабатывать все это для окон, созданных SDL_CreateWindow!

  function, используемые делегатами приложения iOS

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_video.c:6213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=ru#line-6213)

  Источник: [SDL_video.c:6210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=ru#line-6210) · [SDL_system.h:672](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_system.h&lang=ru#line-672) · [Адаптер LMX: os.lm2:7891](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-7891)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a167feae4a3dd4e2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_OnApplicationWillTerminate](https://wiki.libsdl.org/SDL3/SDL_OnApplicationWillTerminate) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

### Символы, строки и преобразования

Вспомогательные функции сравнивают и преобразуют текстовые значения.

Аргументов нет: результат — строка версии APR или APR-util.

- [`os\version_string`](../../docs/core_catalog/bindings/os.lm2#L1426)

  Верните информацию о версии APR в виде string.

  **Форма вызова [`apr_version_string`](../../docs/core_catalog/bindings/os.lm2#L1426):**

  ```lm2
  os\apr\version_string()
  ```

  <a id="worked-capi_593dc0c95709b738"></a>
  **Пример на LMX · `apr_version_string`**

  Сохраним адрес, возвращённый `version_string`, и проверим его перед обращением к данным.

  ```lm2
  const: @char: address := os\apr\version_string()
  int: hasAddress := address != 0
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  **Реализация C:** [version.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmisc%2Funix%2Fversion.c&lang=ru#line-32)

  Источник: [apr_version.h:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_version.h&lang=ru#line-154) · [Адаптер LMX: os.lm2:1420](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-1420) · [apr_version.h:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_version.h&lang=ru#line-155) · [Адаптер LMX: os.lm2:1420](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-1420)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_593dc0c95709b738).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\apu_version_string`](../../docs/core_catalog/bindings/os.lm2#L1952)

  Верните информацию о версии APU в виде string.

  **Форма вызова [`apu_version_string`](../../docs/core_catalog/bindings/os.lm2#L1952):**

  ```lm2
  os\apr_util\apu_version_string()
  ```

  **Реализация C:** [apu_version.c:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapu_version.c&lang=ru#line-34)

  Источник: [apu_version.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapu_version.h&lang=ru#line-129) · [Адаптер LMX: os.lm2:1946](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-1946) · [apu_version.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapu_version.h&lang=ru#line-130) · [Адаптер LMX: os.lm2:1946](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-1946)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_ba740464e3b6fd1d).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

<a id="purpose-timing"></a>
## Время, задержки и планирование

Эти функции работают со временем и ожиданием; единицы и вид часов задаются контрактом конкретного метода.

| Аргументы | Назначение и применение |
| --- | --- |
| `name`, `value`, `priority` | SDL hint получает имя, значение и приоритет замены. |
| `ostime`, `aprtime`, `cont` | APR native-time get/put преобразует системное время и время APR; `cont` владеет созданным представлением. |
| `ms` | `gb_sleep_ms` задаёт задержку в миллисекундах; yield и utc_time_now вызываются без аргументов. |

- [`os\SetHintWithPriority`](../../docs/core_catalog/bindings/os.lm2#L7329)

  Установите подсказку с определенным приоритетом.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_SetHintWithPriority`](../../docs/core_catalog/bindings/os.lm2#L7329):**

  ```lm2
  os\sdl\SetHintWithPriority(input_name input_value input_priority)
  ```

  <a id="worked-capi_c56436fd822f9f31"></a>
  **Пример на LMX · `SDL_SetHintWithPriority`**

  Сохраним ответ `SetHintWithPriority` и отметим его в счётчике истинных ответов.

  ```lm2
  int: matches := 0
  native_bool: flag := os\sdl\SetHintWithPriority(name givenValue priority)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Приоритет управляет поведением при установке подсказки, которая уже имеет значение. Подсказки заменят существующие подсказки с их приоритетом и ниже.
  Считается, что переменные среды имеют переопределяющий приоритет.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetHint
  са: SDL_ResetHint
  са: SDL_SetHint

  </details>

  **Реализация C:** [SDL_hints.c:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2FSDL_hints.c&lang=ru#line-105)

  Источник: [SDL_hints.h:4862](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_hints.h&lang=ru#line-4862) · [Адаптер LMX: os.lm2:7318](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-7318) · [SDL_hints.h:4883](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_hints.h&lang=ru#line-4883) · [Адаптер LMX: os.lm2:7318](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-7318)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c56436fd822f9f31).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_SetHintWithPriority](https://wiki.libsdl.org/SDL3/SDL_SetHintWithPriority) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`os\os_exp_time_get`](../../docs/core_catalog/bindings/os.lm2#L1166)

  Получите развернутое время в собственном format платформы.

  **Форма вызова [`apr_os_exp_time_get`](../../docs/core_catalog/bindings/os.lm2#L1166):**

  ```lm2
  os\apr\os_exp_time_get(input_ostime input_aprtime)
  ```

  **Реализация C — варианты исходников:** [unix/time.c:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftime%2Funix%2Ftime.c&lang=ru#line-184) · [win32/time.c:274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftime%2Fwin32%2Ftime.c&lang=ru#line-274)

  Источник: [apr_portable.h:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_portable.h&lang=ru#line-271) · [Адаптер LMX: os.lm2:1158](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-1158) · [apr_portable.h:276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_portable.h&lang=ru#line-276) · [Адаптер LMX: os.lm2:1158](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-1158)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_2e1c40dc84105770).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\os_exp_time_put`](../../docs/core_catalog/bindings/os.lm2#L977)

  Поместите время в разобранном виде в format APR.

  **Форма вызова [`apr_os_exp_time_put`](../../docs/core_catalog/bindings/os.lm2#L977):**

  ```lm2
  os\apr\os_exp_time_put(input_aprtime input_ostime input_cont)
  ```

  **Реализация C — варианты исходников:** [unix/time.c:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftime%2Funix%2Ftime.c&lang=ru#line-214) · [win32/time.c:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftime%2Fwin32%2Ftime.c&lang=ru#line-298)

  Источник: [apr_portable.h:469](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_portable.h&lang=ru#line-469) · [Адаптер LMX: os.lm2:967](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-967) · [apr_portable.h:475](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_portable.h&lang=ru#line-475) · [Адаптер LMX: os.lm2:967](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-967)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_2646947f72102820).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\os_imp_time_get`](../../docs/core_catalog/bindings/os.lm2#L1179)

  Получите сжатое время в собственном format платформы.

  **Форма вызова [`apr_os_imp_time_get`](../../docs/core_catalog/bindings/os.lm2#L1179):**

  ```lm2
  os\apr\os_imp_time_get(input_ostime input_aprtime)
  ```

  **Реализация C — варианты исходников:** [unix/time.c:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftime%2Funix%2Ftime.c&lang=ru#line-176) · [win32/time.c:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftime%2Fwin32%2Ftime.c&lang=ru#line-266)

  Источник: [apr_portable.h:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_portable.h&lang=ru#line-279) · [Адаптер LMX: os.lm2:1171](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-1171) · [apr_portable.h:284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_portable.h&lang=ru#line-284) · [Адаптер LMX: os.lm2:1171](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-1171)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_a016da5902164ea8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\os_imp_time_put`](../../docs/core_catalog/bindings/os.lm2#L992)

  Поместите сжатое время в format APR.

  **Форма вызова [`apr_os_imp_time_put`](../../docs/core_catalog/bindings/os.lm2#L992):**

  ```lm2
  os\apr\os_imp_time_put(input_aprtime input_ostime input_cont)
  ```

  **Реализация C — варианты исходников:** [unix/time.c:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftime%2Funix%2Ftime.c&lang=ru#line-206) · [win32/time.c:288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftime%2Fwin32%2Ftime.c&lang=ru#line-288)

  Источник: [apr_portable.h:459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_portable.h&lang=ru#line-459) · [Адаптер LMX: os.lm2:982](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-982) · [apr_portable.h:465](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_portable.h&lang=ru#line-465) · [Адаптер LMX: os.lm2:982](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-982)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_1069d2a0e99e7c16).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\sleep_ms`](../../docs/core_catalog/bindings/os.lm2#L2989)

  **Форма вызова [`gb_sleep_ms`](../../docs/core_catalog/bindings/os.lm2#L2989):**

  ```lm2
  os\gb\sleep_ms(input_ms)
  ```

  **Реализация в заголовке — варианты исходников:** [gb.h:8745](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-8745) · [Адаптер LMX: os.lm2:2985](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2985) · [gb.h:8795](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-8795) · [Адаптер LMX: os.lm2:2985](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2985)

  Источник: [gb.h:2121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2121) · [Адаптер LMX: os.lm2:2985](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2985)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_8e3e40488a5ab0b2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:2121 (gb: gb_sleep_ms)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2121) · [Адаптер LMX: os.lm2:2985](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2985)

- [`os\utc_time_now`](../../docs/core_catalog/bindings/os.lm2#L2809)

  **Форма вызова [`gb_utc_time_now`](../../docs/core_catalog/bindings/os.lm2#L2809):**

  ```lm2
  os\gb\utc_time_now()
  ```

  **Реализация в заголовке — варианты исходников:** [gb.h:8734](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-8734) · [Адаптер LMX: os.lm2:2798](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2798) · [gb.h:8778](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-8778) · [Адаптер LMX: os.lm2:2798](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2798)

  Источник: [gb.h:2120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2120) · [Адаптер LMX: os.lm2:2798](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2798)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_21eb697661654123).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:2120 (gb: gb_utc_time_now)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2120) · [Адаптер LMX: os.lm2:2798](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2798)

- [`os\yield`](../../docs/core_catalog/bindings/os.lm2#L2831)

  **Форма вызова [`gb_yield`](../../docs/core_catalog/bindings/os.lm2#L2831):**

  ```lm2
  os\gb\yield()
  ```

  **Реализация в заголовке:** [gb.h:8976](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-8976) · [Адаптер LMX: os.lm2:2812](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2812)

  Источник: [gb.h:2149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2149) · [Адаптер LMX: os.lm2:2812](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2812)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_477df23ada38cdb7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:2149 (gb: gb_yield)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2149) · [Адаптер LMX: os.lm2:2812](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2812)

- [`os\yield_thread`](../../docs/core_catalog/bindings/os.lm2#L2837)

  Заборы

  **Форма вызова [`gb_yield_thread`](../../docs/core_catalog/bindings/os.lm2#L2837):**

  ```lm2
  os\gb\yield_thread()
  ```

  **Реализация в заголовке:** [gb.h:4539](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4539) · [Адаптер LMX: os.lm2:2812](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2812)

  Источник: [gb.h:913](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-913) · [Адаптер LMX: os.lm2:2812](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2812) · [gb.h:914](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-914) · [Адаптер LMX: os.lm2:2812](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2812)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_b8d5d5bcb3d52dc2).

  **По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Поток выполнения](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%82%D0%BE%D0%BA_%D0%B2%D1%8B%D0%BF%D0%BE%D0%BB%D0%BD%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:914 (gb: gb_yield_thread)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-914) · [Адаптер LMX: os.lm2:2812](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2812)

<a id="purpose-hooks"></a>
## Сигналы, события и callback

Обработчик связывают с событием или изменением параметра и снимают регистрацию, когда его данные больше не доступны.

| Аргументы | Назначение и применение |
| --- | --- |
| `name`, `value`, `default_value`, `callback`, `userdata` | SDL hint выбирается по имени; `callback` получает изменения с пользовательскими данными, `default_value` используется при boolean lookup. |
| `fmt`, `varargs`, `ap`, `statcode`, `buf`, `bufsize` | SetError форматирует текст ошибки; `apr_strerror` преобразует `statcode` в строку с заданной ёмкость в байтах. |
| `szName`, `szHookName`, `pfn`, `nOrder`, `aszPre`, `aszSucc`, `aHooks` | APR hooks регистрируются по имени с функцией, порядком и зависимостями before/after; `aHooks` задаёт сортируемый набор. |

- [`os\AddHintCallback`](../../docs/core_catalog/bindings/os.lm2#L7265)

  Добавьте function для просмотра конкретной подсказки.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_AddHintCallback`](../../docs/core_catalog/bindings/os.lm2#L7265):**

  ```lm2
  os\sdl\AddHintCallback(input_name input_callback input_userdata)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  callback называется _during_. Эта function передает ей начальное значение и повторяется каждый раз при изменении значения подсказки.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_RemoveHintCallback

  </details>

  **Реализация C:** [SDL_hints.c:317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2FSDL_hints.c&lang=ru#line-317)

  Источник: [SDL_hints.h:4996](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_hints.h&lang=ru#line-4996) · [Адаптер LMX: os.lm2:7254](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-7254) · [SDL_hints.h:5015](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_hints.h&lang=ru#line-5015) · [Адаптер LMX: os.lm2:7254](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-7254)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_22cae20e06e2905e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_AddHintCallback](https://wiki.libsdl.org/SDL3/SDL_AddHintCallback) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`os\GetHint`](../../docs/core_catalog/bindings/os.lm2#L7045)

  Получите значение подсказки.

  **Результат:** строковое значение подсказки или NULL, если подсказка не установлена.

  **Форма вызова [`SDL_GetHint`](../../docs/core_catalog/bindings/os.lm2#L7045):**

  ```lm2
  os\sdl\GetHint(input_name)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_SetHint
  са: SDL_SetHintWithPriority

  </details>

  **Реализация C:** [SDL_hints.c:258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2FSDL_hints.c&lang=ru#line-258)

  Источник: [SDL_hints.h:4942](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_hints.h&lang=ru#line-4942) · [Адаптер LMX: os.lm2:7030](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-7030) · [SDL_hints.h:4955](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_hints.h&lang=ru#line-4955) · [Адаптер LMX: os.lm2:7030](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-7030)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_94be8a349b936058).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetHint](https://wiki.libsdl.org/SDL3/SDL_GetHint) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`os\GetHintBoolean`](../../docs/core_catalog/bindings/os.lm2#L7380)

  Получите boolean значение переменной подсказки.

  **Результат:** boolean значение подсказки или предоставленное значение по умолчанию, если подсказка не существует.

  **Форма вызова [`SDL_GetHintBoolean`](../../docs/core_catalog/bindings/os.lm2#L7380):**

  ```lm2
  os\sdl\GetHintBoolean(input_name input_default_value)
  ```

  <a id="worked-capi_a023738841552e12"></a>
  **Пример на LMX · `SDL_GetHintBoolean`**

  Сохраним ответ `GetHintBoolean` и отметим его в счётчике истинных ответов.

  ```lm2
  int: matches := 0
  native_bool: flag := os\sdl\GetHintBoolean(name default_value)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetHint
  са: SDL_SetHint

  </details>

  **Реализация C:** [SDL_hints.c:311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2FSDL_hints.c&lang=ru#line-311)

  Источник: [SDL_hints.h:4957](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_hints.h&lang=ru#line-4957) · [Адаптер LMX: os.lm2:7371](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-7371) · [SDL_hints.h:4972](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_hints.h&lang=ru#line-4972) · [Адаптер LMX: os.lm2:7371](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-7371)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a023738841552e12).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetHintBoolean](https://wiki.libsdl.org/SDL3/SDL_GetHintBoolean) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`os\RemoveHintCallback`](../../docs/core_catalog/bindings/os.lm2#L7278)

  Удалить function, наблюдающую за конкретной подсказкой.

  **Форма вызова [`SDL_RemoveHintCallback`](../../docs/core_catalog/bindings/os.lm2#L7278):**

  ```lm2
  os\sdl\RemoveHintCallback(input_name input_callback input_userdata)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_AddHintCallback

  </details>

  **Реализация C:** [SDL_hints.c:374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2FSDL_hints.c&lang=ru#line-374)

  Источник: [SDL_hints.h:5017](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_hints.h&lang=ru#line-5017) · [Адаптер LMX: os.lm2:7269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-7269) · [SDL_hints.h:5031](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_hints.h&lang=ru#line-5031) · [Адаптер LMX: os.lm2:7269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-7269)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_10db4ea264fc1277).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_RemoveHintCallback](https://wiki.libsdl.org/SDL3/SDL_RemoveHintCallback) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`os\ResetHint`](../../docs/core_catalog/bindings/os.lm2#L7081)

  Сбросьте подсказку к значению по умолчанию.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_ResetHint`](../../docs/core_catalog/bindings/os.lm2#L7081):**

  ```lm2
  os\sdl\ResetHint(input_name)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это сбросит подсказку на значение переменной среды или NULL, если среда не установлена. После этого изменения callback будут вызываться как обычно.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_SetHint
  са: SDL_ResetHints

  </details>

  **Реализация C:** [SDL_hints.c:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2FSDL_hints.c&lang=ru#line-166)

  Источник: [SDL_hints.h:4907](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_hints.h&lang=ru#line-4907) · [Адаптер LMX: os.lm2:7074](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-7074) · [SDL_hints.h:4925](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_hints.h&lang=ru#line-4925) · [Адаптер LMX: os.lm2:7074](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-7074)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_32657fa205e68ea7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_ResetHint](https://wiki.libsdl.org/SDL3/SDL_ResetHint) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`os\ResetHints`](../../docs/core_catalog/bindings/os.lm2#L7950)

  Сбросьте все подсказки к значениям по умолчанию.

  **Форма вызова [`SDL_ResetHints`](../../docs/core_catalog/bindings/os.lm2#L7950):**

  ```lm2
  os\sdl\ResetHints()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это приведет к сбросу всех подсказок к значению связанной переменной среды или NULL, если среда не установлена. После этого изменения callback будут вызываться как обычно.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_ResetHint

  </details>

  **Реализация C:** [SDL_hints.c:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2FSDL_hints.c&lang=ru#line-248)

  Источник: [SDL_hints.h:4927](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_hints.h&lang=ru#line-4927) · [Адаптер LMX: os.lm2:7891](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-7891) · [SDL_hints.h:4940](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_hints.h&lang=ru#line-4940) · [Адаптер LMX: os.lm2:7891](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-7891)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6d02cc445f8f2bc4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_ResetHints](https://wiki.libsdl.org/SDL3/SDL_ResetHints) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`os\SetError`](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4eb1dada236a9155)

  Установите сообщение об ошибке SDL для текущего thread.

  **Результат:** ложь.

  **Форма вызова `SDL_SetError`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вызов этой function заменит любое предыдущее сообщение об ошибке.

  Эта function всегда возвращает false, поскольку SDL часто использует false для обозначения неудачного результата, что приводит к такой идиоме:

  ```c
  if (error_code) {
  return SDL_SetError("This operation has failed: %d", error_code);
  }
  ```

  ... дополнительные parameter, соответствующие token % в string `fmt`, если таковые имеются.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_ClearError
  са: SDL_GetError
  са: SDL_SetErrorV

  </details>

  **Реализация C:** [SDL_error.c:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2FSDL_error.c&lang=ru#line-29)

  Источник: [SDL_error.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_error.h&lang=ru#line-62) · [Описание LMX: platform_extra_sdl3.lmx:5905](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_sdl3.lmx&lang=ru#line-5905) · [SDL_error.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_error.h&lang=ru#line-89) · [Описание LMX: platform_extra_sdl3.lmx:5905](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_sdl3.lmx&lang=ru#line-5905)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4eb1dada236a9155).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_SetError](https://wiki.libsdl.org/SDL3/SDL_SetError) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`os\SetErrorV`](../../docs/core_catalog/bindings/os.lm2#L7526)

  Установите сообщение об ошибке SDL для текущего thread.

  **Результат:** ложь.

  **Форма вызова [`SDL_SetErrorV`](../../docs/core_catalog/bindings/os.lm2#L7526):**

  ```lm2
  os\sdl\SetErrorV(input_fmt input_ap)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вызов этой function заменит любое предыдущее сообщение об ошибке.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_ClearError
  са: SDL_GetError
  са: SDL_SetError

  </details>

  **Реализация C:** [SDL_error.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2FSDL_error.c&lang=ru#line-40)

  Источник: [SDL_error.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_error.h&lang=ru#line-91) · [Адаптер LMX: os.lm2:7517](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-7517) · [SDL_error.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_error.h&lang=ru#line-108) · [Адаптер LMX: os.lm2:7517](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-7517)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1b7b6140197a0c24).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_SetErrorV](https://wiki.libsdl.org/SDL3/SDL_SetErrorV) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`os\SetHint`](../../docs/core_catalog/bindings/os.lm2#L7100)

  Установите подсказку с обычным приоритетом.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_SetHint`](../../docs/core_catalog/bindings/os.lm2#L7100):**

  ```lm2
  os\sdl\SetHint(input_name input_value)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Подсказки не будут установлены, если существует существующая подсказка переопределения или переменная среды, имеющая приоритет. Вместо этого вы можете использовать SDL_SetHintWithPriority(), чтобы установить подсказку с приоритетом переопределения.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetHint
  са: SDL_ResetHint
  са: SDL_SetHintWithPriority

  </details>

  **Реализация C:** [SDL_hints.c:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2FSDL_hints.c&lang=ru#line-253)

  Источник: [SDL_hints.h:4885](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_hints.h&lang=ru#line-4885) · [Адаптер LMX: os.lm2:7085](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-7085) · [SDL_hints.h:4905](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_hints.h&lang=ru#line-4905) · [Адаптер LMX: os.lm2:7085](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-7085)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_61d44efcce78c66a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_SetHint](https://wiki.libsdl.org/SDL3/SDL_SetHint) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`os\hook_debug_show`](../../docs/core_catalog/bindings/os.lm2#L1893)

  Выведите всю информацию о текущем хуке. Это используется в целях отладки.

  **Форма вызова [`apr_hook_debug_show`](../../docs/core_catalog/bindings/os.lm2#L1893):**

  ```lm2
  os\apr_util\hook_debug_show(input_szName input_aszPre input_aszSucc)
  ```

  **Реализация C:** [apr_hooks.c:286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fhooks%2Fapr_hooks.c&lang=ru#line-286)

  Источник: [apr_hooks.h:337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_hooks.h&lang=ru#line-337) · [Адаптер LMX: os.lm2:1884](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-1884) · [apr_hooks.h:344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_hooks.h&lang=ru#line-344) · [Адаптер LMX: os.lm2:1884](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-1884)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_f2798b17fcef3bf4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`os\hook_deregister_all`](../../docs/core_catalog/bindings/os.lm2#L1960)

  Удалить все зарегистрированные на данный момент function.

  **Форма вызова [`apr_hook_deregister_all`](../../docs/core_catalog/bindings/os.lm2#L1960):**

  ```lm2
  os\apr_util\hook_deregister_all()
  ```

  **Реализация C:** [apr_hooks.c:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fhooks%2Fapr_hooks.c&lang=ru#line-266)

  Источник: [apr_hooks.h:348](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_hooks.h&lang=ru#line-348) · [Адаптер LMX: os.lm2:1955](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-1955) · [apr_hooks.h:351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_hooks.h&lang=ru#line-351) · [Адаптер LMX: os.lm2:1955](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-1955)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_bad3f18a02484903).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`os\hook_sort_all`](../../docs/core_catalog/bindings/os.lm2#L1966)

  Сортировка всех зарегистрированных function для данного хука.

  **Форма вызова [`apr_hook_sort_all`](../../docs/core_catalog/bindings/os.lm2#L1966):**

  ```lm2
  os\apr_util\hook_sort_all()
  ```

  **Реализация C:** [apr_hooks.c:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fhooks%2Fapr_hooks.c&lang=ru#line-244)

  Источник: [apr_hooks.h:332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_hooks.h&lang=ru#line-332) · [Адаптер LMX: os.lm2:1955](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-1955) · [apr_hooks.h:335](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_hooks.h&lang=ru#line-335) · [Адаптер LMX: os.lm2:1955](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-1955)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_3f57e94f41348b69).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`os\hook_sort_register`](../../docs/core_catalog/bindings/os.lm2#L1916)

  Зарегистрируйте function-перехватчик для сортировки.

  **Форма вызова [`apr_hook_sort_register`](../../docs/core_catalog/bindings/os.lm2#L1916):**

  ```lm2
  os\apr_util\hook_sort_register(input_szHookName input_aHooks)
  ```

  **Реализация C:** [apr_hooks.c:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fhooks%2Fapr_hooks.c&lang=ru#line-229)

  Источник: [apr_hooks.h:325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_hooks.h&lang=ru#line-325) · [Адаптер LMX: os.lm2:1909](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-1909) · [apr_hooks.h:330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_hooks.h&lang=ru#line-330) · [Адаптер LMX: os.lm2:1909](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-1909)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_140d5b89a8157590).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`os\optional_hook_add`](../../docs/core_catalog/bindings/os.lm2#L1879)

  function для реализации макроса APR_OPTIONAL_HOOK

  **Форма вызова [`apr_optional_hook_add`](../../docs/core_catalog/bindings/os.lm2#L1879):**

  ```lm2
  os\apr_util\optional_hook_add(input_szName input_pfn input_aszPre input_aszSucc input_nOrder)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  см.: APR_OPTIONAL_HOOK

  </details>

  **Реализация C:** [apr_hooks.c:339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fhooks%2Fapr_hooks.c&lang=ru#line-339)

  Источник: [apr_optional_hooks.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_optional_hooks.h&lang=ru#line-35) · [Адаптер LMX: os.lm2:1864](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-1864) · [apr_optional_hooks.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_optional_hooks.h&lang=ru#line-48) · [Адаптер LMX: os.lm2:1864](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-1864)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_9e37ab8e8043b221).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`os\optional_hook_get`](../../docs/core_catalog/bindings/os.lm2#L1827)

  **Результат:** structure хука для данного хука

  **Форма вызова [`apr_optional_hook_get`](../../docs/core_catalog/bindings/os.lm2#L1827):**

  ```lm2
  os\apr_util\optional_hook_get(input_szName)
  ```

  **Реализация C:** [apr_hooks.c:324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fhooks%2Fapr_hooks.c&lang=ru#line-324)

  Источник: [apr_optional_hooks.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_optional_hooks.h&lang=ru#line-69) · [Адаптер LMX: os.lm2:1821](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-1821) · [apr_optional_hooks.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_optional_hooks.h&lang=ru#line-74) · [Адаптер LMX: os.lm2:1821](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-1821)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_46f0e26ed0b5aefd).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`os\strerror`](../../docs/core_catalog/bindings/os.lm2#L444)

  Возвращает удобочитаемую string, описывающую указанную ошибку.

  **Форма вызова [`apr_strerror`](../../docs/core_catalog/bindings/os.lm2#L444):**

  ```lm2
  os\apr\strerror(input_statcode input_buf input_bufsize)
  ```

  **Реализация C:** [errorcodes.c:416](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmisc%2Funix%2Ferrorcodes.c&lang=ru#line-416)

  Источник: [apr_errno.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_errno.h&lang=ru#line-46) · [Адаптер LMX: os.lm2:434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-434) · [apr_errno.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_errno.h&lang=ru#line-52) · [Адаптер LMX: os.lm2:434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-434)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_fcd46e3fceb303d0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

<a id="purpose-initialization"></a>
## Инициализация и завершение

Подготовка создаёт общие ресурсы приложения; завершение освобождает их после остановки использующих их операций.

### Окружение и свойства приложения

Именованные параметры хранят значения окружения, настройки и свойства приложения.

`appname`, `appversion`, `appidentifier` задают основные metadata приложения. Для отдельного свойства `name` выбирает ключ, `value` задаёт значение; операция чтения возвращает сохранённую строку.

- [`os\GetAppMetadataProperty`](../../docs/core_catalog/bindings/os.lm2#L7038)

  Получите метаданные о вашем приложении.

  **Результат:** текущее значение свойства метаданных или значение по умолчанию, если оно не установлено, NULL для свойств без значения по умолчанию.

  **Форма вызова [`SDL_GetAppMetadataProperty`](../../docs/core_catalog/bindings/os.lm2#L7038):**

  ```lm2
  os\sdl\GetAppMetadataProperty(input_name)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это возвращает метаданные, ранее установленные с помощью SDL_SetAppMetadata() или SDL_SetAppMetadataProperty(). См. SDL_SetAppMetadataProperty() для получения списка доступных свойств и их значений.

  безопасность thread: эту function можно безопасно вызывать из любого thread, хотя возвращаемая string не защищена и потенциально может быть освобождена, если вы вызовете SDL_SetAppMetadataProperty(), чтобы установить это свойство из другого thread.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_SetAppMetadata
  са: SDL_SetAppMetadataProperty

  </details>

  **Реализация C:** [SDL.c:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2FSDL.c&lang=ru#line-158)

  Источник: [SDL_init.h:479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_init.h&lang=ru#line-479) · [Адаптер LMX: os.lm2:7030](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-7030) · [SDL_init.h:500](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_init.h&lang=ru#line-500) · [Адаптер LMX: os.lm2:7030](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-7030)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7dd0ba0b89583c9f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetAppMetadataProperty](https://wiki.libsdl.org/SDL3/SDL_GetAppMetadataProperty) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`os\SetAppMetadata`](../../docs/core_catalog/bindings/os.lm2#L7026)

  Укажите основные метаданные о вашем приложении.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_SetAppMetadata`](../../docs/core_catalog/bindings/os.lm2#L7026):**

  ```lm2
  os\sdl\SetAppMetadata(input_appname input_appversion input_appidentifier)
  ```

  <a id="worked-capi_00cb291fde5be83f"></a>
  **Пример на LMX · `SDL_SetAppMetadata`**

  Сохраним ответ `SetAppMetadata` и отметим его в счётчике истинных ответов.

  ```lm2
  int: matches := 0
  native_bool: flag := os\sdl\SetAppMetadata(appname appversion appidentifier)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  При желании вы можете предоставить метаданные о своем приложении для SDL. Это не обязательно, но настоятельно рекомендуется.

  Существует несколько мест, где SDL может использовать метаданные (поле "About" в строке меню macOS, название приложения может отображаться на некоторых аудиомикшерах и т. д.). Любую часть метаданных можно оставить как NULL, если какая-то конкретная деталь не имеет смысла для приложения.

  Эту function следует вызывать как можно раньше, до SDL_Init.
  Разрешены множественные вызовы этой function, но различные состояния могут не измениться после того, как они были установлены при предыдущем вызове этой function.

  Передача NULL удаляет все предыдущие метаданные.

  Это упрощенный интерфейс для самой важной информации. Вы можете предоставить значительно более подробные метаданные с помощью SDL_SetAppMetadataProperty().

  Метаданные приложения

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_SetAppMetadataProperty

  </details>

  **Реализация C:** [SDL.c:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2FSDL.c&lang=ru#line-123)

  Источник: [SDL.c:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2FSDL.c&lang=ru#line-121) · [SDL_init.h:369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_init.h&lang=ru#line-369) · [Адаптер LMX: os.lm2:7013](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-7013)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_00cb291fde5be83f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_SetAppMetadata](https://wiki.libsdl.org/SDL3/SDL_SetAppMetadata) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`os\SetAppMetadataProperty`](../../docs/core_catalog/bindings/os.lm2#L7092)

  **Форма вызова [`SDL_SetAppMetadataProperty`](../../docs/core_catalog/bindings/os.lm2#L7092):**

  ```lm2
  os\sdl\SetAppMetadataProperty(input_name input_value)
  ```

  **Реализация C:** [SDL.c:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2FSDL.c&lang=ru#line-149)

  Источник: [SDL_init.h:469](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_init.h&lang=ru#line-469) · [Адаптер LMX: os.lm2:7085](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-7085) · [SDL_init.h:457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_init.h&lang=ru#line-457) · [Адаптер LMX: os.lm2:7085](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-7085)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_186b0da8a461c7ac).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_SetAppMetadataProperty](https://wiki.libsdl.org/SDL3/SDL_SetAppMetadataProperty) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

### Подготовка и сброс состояния

Создание и инициализация подготавливают рабочее состояние; reset возвращает его к исходной точке выбранного протокола.

| Аргументы | Назначение и применение |
| --- | --- |
| `flags`, `argc`, `argv`, `env` | SDL `flags` выбирает подсистемы; APR app init получает `argv`/environment и обновляет параметры согласно платформенному startup. |
| `a`, `core`, `thread` | GB affinity `a` хранит топологию CPU; `core`/`thread` выбирает доступный аппаратный поток для привязки. |

- [`os\Init`](../../docs/core_catalog/bindings/os.lm2#L6812)

  Инициализировать библиотеку SDL.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_Init`](../../docs/core_catalog/bindings/os.lm2#L6812):**

  ```lm2
  os\sdl\Init(input_flags)
  ```

  <a id="worked-capi_2aa61475695e0c60"></a>
  **Пример на LMX · `SDL_Init`**

  Сохраним ответ `Init` и отметим его в счётчике истинных ответов.

  ```lm2
  int: matches := 0
  native_bool: flag := os\sdl\Init(flags)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  SDL_Init() просто вызывает SDL_InitSubSystem(), поэтому эти функции взаимозаменяемы. Для большей ясности кода можно предпочесть SDL_InitSubSystem().

  Подсистемы файлового ввода-вывода (например, SDL_IOFromFile) и thread (SDL_CreateThread) инициализированы по умолчанию. Окна сообщений (SDL_ShowSimpleMessageBox) также пытаются работать без инициализации видеоподсистемы, чтобы можно было показать сообщение об ошибке при отказе SDL_Init. Остальные подсистемы, используемые приложением, необходимо инициализировать явно.

  Журналирование (например, SDL_Log) тоже работает без инициализации.

  В `flags` можно объединять следующие flag побитовой операцией ИЛИ:

  - `SDL_INIT_AUDIO`: аудиоподсистема; автоматически инициализирует подсистему событий.
  - `SDL_INIT_VIDEO`: видеоподсистема; автоматически инициализирует подсистему событий; её следует инициализировать в main thread.
  - `SDL_INIT_JOYSTICK`: подсистема джойстиков; автоматически инициализирует подсистему событий.
  - `SDL_INIT_HAPTIC`: подсистема тактильной обратной связи (силовой отдачи).
  - `SDL_INIT_GAMEPAD`: подсистема геймпадов; автоматически инициализирует подсистему джойстиков.
  - `SDL_INIT_EVENTS`: подсистема событий.
  - `SDL_INIT_SENSOR`: подсистема датчиков; автоматически инициализирует подсистему событий.
  - `SDL_INIT_CAMERA`: подсистема камер; автоматически инициализирует подсистему событий.

  Инициализация подсистем учитывается reference count. Для корректного завершения подсистемы вручную каждому вызову SDL_InitSubSystem() должен соответствовать вызов SDL_QuitSubSystem(); для принудительного завершения можно вызвать SDL_Quit(). Если подсистема уже загружена, вызов увеличивает reference count и возвращается.

  Перед вызовом SDL_Init можно сообщить основные сведения о приложении с помощью SDL_SetAppMetadata() или SDL_SetAppMetadataProperty().

  thread: function следует вызывать только в main thread.

  Функция доступна с версии SDL 3.2.0.

  См. также: SDL_SetAppMetadata
  См. также: SDL_SetAppMetadataProperty
  См. также: SDL_InitSubSystem
  См. также: SDL_Quit
  См. также: SDL_SetMainReady
  См. также: SDL_WasInit

  </details>

  **Реализация C:** [SDL.c:584](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2FSDL.c&lang=ru#line-584)

  Источник: [SDL_init.h:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_init.h&lang=ru#line-181) · [Адаптер LMX: os.lm2:6805](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6805) · [SDL_init.h:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_init.h&lang=ru#line-238) · [Адаптер LMX: os.lm2:6805](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6805)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2aa61475695e0c60).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_Init](https://wiki.libsdl.org/SDL3/SDL_Init) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`os\Quit`](../../docs/core_catalog/bindings/os.lm2#L7944)

  Завершить работу всех инициализированных подсистем и освободить их ресурсы.

  **Форма вызова [`SDL_Quit`](../../docs/core_catalog/bindings/os.lm2#L7944):**

  ```lm2
  os\sdl\Quit()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эту function следует вызвать, даже если вы уже завершили каждую инициализированную подсистему с помощью SDL_QuitSubSystem(). Её безопасно вызывать и после ошибок инициализации.

  function можно зарегистрировать через atexit(), чтобы она выполнилась при завершении приложения. Однако делать это из библиотеки или другого динамически загружаемого кода не рекомендуется.

  thread: function следует вызывать только в main thread.

  Функция доступна с версии SDL 3.2.0.

  См. также: SDL_Init
  См. также: SDL_QuitSubSystem

  </details>

  **Реализация C:** [SDL.c:705](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2FSDL.c&lang=ru#line-705)

  Источник: [SDL_init.h:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_init.h&lang=ru#line-292) · [Адаптер LMX: os.lm2:7891](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-7891) · [SDL_init.h:310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_init.h&lang=ru#line-310) · [Адаптер LMX: os.lm2:7891](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-7891)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_67dc2ab451e17925).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_Quit](https://wiki.libsdl.org/SDL3/SDL_Quit) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`os\WasInit`](../../docs/core_catalog/bindings/os.lm2#L6801)

  Получите mask указанных подсистем, которые в данный момент инициализированы.

  **Результат:** mask всех инициализированных подсистем, если `flags` равна 0, в противном случае возвращается статус инициализации указанных подсистем.

  **Форма вызова [`SDL_WasInit`](../../docs/core_catalog/bindings/os.lm2#L6801):**

  ```lm2
  os\sdl\WasInit(input_flags)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  thread-safe: эта function не является thread-safe.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_Init
  са: SDL_InitSubSystem

  </details>

  **Реализация C:** [SDL.c:675](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2FSDL.c&lang=ru#line-675)

  Источник: [SDL_init.h:276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_init.h&lang=ru#line-276) · [Адаптер LMX: os.lm2:6793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6793) · [SDL_init.h:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_init.h&lang=ru#line-290) · [Адаптер LMX: os.lm2:6793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6793)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2714e745a6ad9e07).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_WasInit](https://wiki.libsdl.org/SDL3/SDL_WasInit) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`os\app_initialize`](../../docs/core_catalog/bindings/os.lm2#L1042)

  Настройте приложение с нормализованными argc, argv (и, возможно, env), чтобы справиться со странностями, специфичными для платформы, такими как службы Win32, кодовые страницы и сигналы. Это должна быть первая function, вызываемая для любой программы APR. См. apr_initialize(), если это потребитель библиотеки апреля. В противном случае этот вызов идентичен apr_initialize() и должен быть закрыт вызовом apr_terminate() в конце выполнения программы.

  **Форма вызова [`apr_app_initialize`](../../docs/core_catalog/bindings/os.lm2#L1042):**

  ```lm2
  os\apr\app_initialize(input_argc input_argv input_env)
  ```

  Источник: [apr_general.h:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_general.h&lang=ru#line-186) · [Адаптер LMX: os.lm2:1030](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-1030) · [apr_general.h:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_general.h&lang=ru#line-198) · [Адаптер LMX: os.lm2:1030](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-1030)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_fce9271aefbeb732).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\initialize`](../../docs/core_catalog/bindings/os.lm2#L1417)

  Настройте любые внутренние structure данных APR. Это должна быть первая function, вызываемая для любой библиотеки APR. Безопасно вызывать apr_initialize несколько раз, пока apr_terminate() вызывается одинаковое количество раз. См. apr_app_initialize(), если это приложение, а не потребитель библиотеки апреля.

  **Форма вызова [`apr_initialize`](../../docs/core_catalog/bindings/os.lm2#L1417):**

  ```lm2
  os\apr\initialize()
  ```

  **Реализация C — варианты исходников:** [netware/start.c:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmisc%2Fnetware%2Fstart.c&lang=ru#line-135) · [unix/start.c:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmisc%2Funix%2Fstart.c&lang=ru#line-41) · [win32/start.c:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmisc%2Fwin32%2Fstart.c&lang=ru#line-170)

  Источник: [apr_general.h:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_general.h&lang=ru#line-177) · [Адаптер LMX: os.lm2:1409](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-1409) · [apr_general.h:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_general.h&lang=ru#line-184) · [Адаптер LMX: os.lm2:1409](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-1409)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_ec6699cedc87f849).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

  <a id="scenario-more_systems_apr_hash_pool"></a>
  **Хранить настройки в хеш-таблице пула APR**

  Создадим пул APR и хеш-таблицу с настройками host и port. Пул объединяет время жизни служебных выделений таблицы.

  ```lm3
  include: "../bindings/os.lm2"
  include: "../bindings/seq.lm2"
  include: "../bindings/standard.lm2"
  include: "../bindings/extensions/platform_extra_apr.lm2"

  MoreSystemsAprHashPool:
      return: int
      run:
          Standard\assert(os\apr\initialize() = AprNative\APR_SUCCESS())
          @os\memory\apr\apr_pool_t: pool := 0
          Standard\assert(os\memory\apr\pool_create_ex(@pool 0 0 0) = AprNative\APR_SUCCESS())
          @seq\apr\apr_hash_t: settings := seq\apr\hash_make(pool)
          Standard\assert(settings != 0)
          seq\apr\hash_set(settings "host" AprNative\APR_HASH_KEY_STRING() "localhost")
          seq\apr\hash_set(settings "port" AprNative\APR_HASH_KEY_STRING() "8080")
          Standard\assert(seq\apr\hash_count(settings) = 2)
          @char: port := seq\apr\hash_get(settings "port" AprNative\APR_HASH_KEY_STRING())
          Standard\assert(port != 0 && Standard\strcmp(port "8080") = 0)
          seq\apr\hash_set(settings "host" AprNative\APR_HASH_KEY_STRING() 0)
          Standard\assert(seq\apr\hash_count(settings) = 1 && seq\apr\hash_get(settings "host" AprNative\APR_HASH_KEY_STRING()) = 0)
          os\memory\apr\pool_destroy(pool)
          os\apr\terminate()
          Standard\puts("APR settings: port=8080; host removed")
          return: 0
  ```

  Поиск возвращает port=8080; запись NULL удаляет ключ host. Уничтожение пула освобождает саму таблицу и связанные с ней выделения.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_apr_hash_pool.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_apr_hash_pool.lm3&lang=ru&ref=main#line-1)

- [`os\terminate`](../../docs/core_catalog/bindings/os.lm2#L1437)

  Уничтожьте все внутренние structure данных APR, которые не были удалены автоматически. apr_terminate необходимо вызывать один раз для каждого вызова apr_initialize() или apr_app_initialize(). Программа APR должна вызвать эту function при завершении работы после прекращения использования служб APR. Разработчики APR предлагают использовать atexit(apr_terminate) для обеспечения этого вызова. При использовании APR из языка, отличного от C, который имеет проблемы с calling convention, вместо этого используйте apr_terminate2().

  **Форма вызова [`apr_terminate`](../../docs/core_catalog/bindings/os.lm2#L1437):**

  ```lm2
  os\apr\terminate()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  см.: apr_terminate2

  </details>

  **Реализация C — варианты исходников:** [netware/start.c:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmisc%2Fnetware%2Fstart.c&lang=ru#line-173) · [unix/start.c:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmisc%2Funix%2Fstart.c&lang=ru#line-76) · [win32/start.c:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmisc%2Fwin32%2Fstart.c&lang=ru#line-216)

  Источник: [apr_general.h:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_general.h&lang=ru#line-202) · [Адаптер LMX: os.lm2:1429](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-1429) · [apr_general.h:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_general.h&lang=ru#line-213) · [Адаптер LMX: os.lm2:1429](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-1429)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_e088ee009e819d70).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\terminate2`](../../docs/core_catalog/bindings/os.lm2#L1446)

  Уничтожьте все внутренние structure данных APR, которые не были удалены автоматически, аналогично apr_terminate(). Программа APR должна вызвать function apr_terminate() или apr_terminate2 после завершения использования сервисов APR. Разработчики APR предлагают использовать `atexit`(apr_terminate) , чтобы убедиться в этом. apr_terminate2 существует для того, чтобы разрешить приложениям на языке, отличном от C, удалять apr, а apr_terminate() рекомендуется для приложений на языке C.

  **Форма вызова [`apr_terminate2`](../../docs/core_catalog/bindings/os.lm2#L1446):**

  ```lm2
  os\apr\terminate2()
  ```

  **Реализация C — варианты исходников:** [netware/start.c:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmisc%2Fnetware%2Fstart.c&lang=ru#line-200) · [unix/start.c:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmisc%2Funix%2Fstart.c&lang=ru#line-86) · [win32/start.c:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmisc%2Fwin32%2Fstart.c&lang=ru#line-229)

  Источник: [apr_general.h:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_general.h&lang=ru#line-215) · [Адаптер LMX: os.lm2:1429](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-1429) · [apr_general.h:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_general.h&lang=ru#line-224) · [Адаптер LMX: os.lm2:1429](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-1429)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_0e010497c34f7c33).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\affinity_init`](../../docs/core_catalog/bindings/os.lm2#L2853)

  важный TODO(счет): Этот gbAffinity для Linux нуждается в значительном улучшении! примечание (zangent): мне нужно прочитать /proc/cpuinfo, чтобы узнать количество thread на ядро.

  **Форма вызова [`gb_affinity_init`](../../docs/core_catalog/bindings/os.lm2#L2853):**

  ```lm2
  os\gb\affinity_init(input_a)
  ```

  **Реализация в заголовке — варианты исходников:** [gb.h:4951](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4951) · [Адаптер LMX: os.lm2:2842](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2842) · [gb.h:5027](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-5027) · [Адаптер LMX: os.lm2:2842](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2842) · [gb.h:5085](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-5085) · [Адаптер LMX: os.lm2:2842](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2842)

  Источник: [gb.h:5081](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-5081) · [Адаптер LMX: os.lm2:2842](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2842) · [gb.h:1049](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1049) · [Адаптер LMX: os.lm2:2842](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2842)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_1322e1ba75833e44).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1049 (gb: gb_affinity_init)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1049) · [Адаптер LMX: os.lm2:2842](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2842)

- [`os\affinity_set`](../../docs/core_catalog/bindings/os.lm2#L2582)

  **Форма вызова [`gb_affinity_set`](../../docs/core_catalog/bindings/os.lm2#L2582):**

  ```lm2
  os\gb\affinity_set(input_a input_core input_thread)
  ```

  **Реализация в заголовке — варианты исходников:** [gb.h:5005](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-5005) · [Адаптер LMX: os.lm2:2573](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2573) · [gb.h:5059](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-5059) · [Адаптер LMX: os.lm2:2573](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2573) · [gb.h:5155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-5155) · [Адаптер LMX: os.lm2:2573](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2573)

  Источник: [gb.h:1051](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1051) · [Адаптер LMX: os.lm2:2573](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2573)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_d5eef3bb6c109d34).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1051 (gb: gb_affinity_set)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1051) · [Адаптер LMX: os.lm2:2573](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2573)

- [`os\affinity_thread_count_for_core`](../../docs/core_catalog/bindings/os.lm2#L2568)

  **Форма вызова [`gb_affinity_thread_count_for_core`](../../docs/core_catalog/bindings/os.lm2#L2568):**

  ```lm2
  os\gb\affinity_thread_count_for_core(input_a input_core)
  ```

  **Реализация в заголовке — варианты исходников:** [gb.h:5021](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-5021) · [Адаптер LMX: os.lm2:2561](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2561) · [gb.h:5075](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-5075) · [Адаптер LMX: os.lm2:2561](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2561) · [gb.h:5159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-5159) · [Адаптер LMX: os.lm2:2561](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2561)

  Источник: [gb.h:1052](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1052) · [Адаптер LMX: os.lm2:2561](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2561)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_3fc1e303bcbf1768).

  **По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Поток выполнения](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%82%D0%BE%D0%BA_%D0%B2%D1%8B%D0%BF%D0%BE%D0%BB%D0%BD%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1052 (gb: gb_affinity_thread_count_for_core)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1052) · [Адаптер LMX: os.lm2:2561](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2561)

### Каталоги LDAP

LDAP — протокол доступа к каталогу, например к адресной книге организации. Подготовьте пул памяти APR, укажите имя сервера `hostname`, порт `portno` и режим защиты `secure`. Метод `ldap_init` запишет адрес объекта соединения по адресу, переданному в `ldap`.

После этого можно читать и менять параметры соединения. Номер `option` определяет тип значения. При записи `invalue` указывает на новое значение, при чтении `outvalue` — на место для результата. Подробности об ошибке доступны через `result_err`, пока существует пул `pool`.

- [`os\apr_util\ldap_get_option`](../../docs/core_catalog/bindings/typed/os.lm2#L68)

  Читает параметр сеанса LDAP и записывает его значение по переданному адресу.

  **Форма вызова [`ldap_get_option`](../../docs/core_catalog/bindings/typed/os.lm2#L68):**

  ```lm2
  os\apr_util\ldap_get_option(input_pool input_ldap input_option input_outvalue input_result_err)
  ```

  <a id="worked-capi_4aaa1548f62a4f22"></a>
  **Пример на LMX · `ldap_get_option`**

  Прочитаем версию протокола действующего сеанса OpenLDAP. Коду 0x0011 соответствует параметр LDAP_OPT_PROTOCOL_VERSION.

  ```lm2
  int: version := 0
  @os\apr_util\apr_ldap_err_t: detail
  int: status := os\apr_util\ldap_get_option(pool ldap 0x0011, @version, @detail)
  int: usesV3 := status = 0 && version = 3
  ```

  Для сеанса LDAP версии 3 при успешном чтении получим единицу. При ошибке подробности доступны через detail.

  **Реализация C** [apr_ldap_option.c:51 (apr_ldap_get_option)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fldap%2Fapr_ldap_option.c&lang=ru#line-51)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_4aaa1548f62a4f22).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`os\apr_util\ldap_info`](../../docs/core_catalog/bindings/typed/os.lm2#L103)

  Записывает название используемой реализации LDAP в поле reason возвращаемой структуры.

  **Форма вызова [`ldap_info`](../../docs/core_catalog/bindings/typed/os.lm2#L103):**

  ```lm2
  os\apr_util\ldap_info(input_pool input_result_err)
  ```

  <a id="worked-capi_4b413b6d75915493"></a>
  **Пример на LMX · `ldap_info`**

  Узнаем, с какой реализацией LDAP собрана библиотека. Передадим действующий пул памяти APR и адрес переменной для ответа.

  ```lm2
  @os\apr_util\apr_ldap_err_t: info
  int: status := os\apr_util\ldap_info(pool, @info)
  int: ready := status = 0 && info != 0
  ```

  При успехе поле reason содержит название реализации. Прочитайте его до очистки пула.

  **Реализация C** [apr_ldap_init.c:203 (apr_ldap_info)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fldap%2Fapr_ldap_init.c&lang=ru#line-203)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_4b413b6d75915493).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`os\apr_util\ldap_init`](../../docs/core_catalog/bindings/typed/os.lm2#L56)

  Создаёт объект подключения к каталогу LDAP с заданными именем сервера, портом и режимом защиты.

  **Форма вызова [`ldap_init`](../../docs/core_catalog/bindings/typed/os.lm2#L56):**

  ```lm2
  os\apr_util\ldap_init(input_pool input_ldap input_hostname input_portno input_secure input_result_err)
  ```

  <a id="worked-capi_48c47bb17372a2ab"></a>
  **Пример на LMX · `ldap_init`**

  Подготовим подключение к серверу из строки C host. Для LDAP поверх TLS выберем порт 636 и режим APR_LDAP_SSL с кодом 1.

  ```lm2
  @os\apr_util\LDAP: connection
  @os\apr_util\apr_ldap_err_t: detail
  int: status := os\apr_util\ldap_init(pool, @connection, host 636 1, @detail)
  ```

  Код 0 означает, что дескриптор подготовлен. Аутентификация в каталоге остаётся отдельным шагом.

  **Реализация C** [apr_ldap_init.c:147 (apr_ldap_init)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fldap%2Fapr_ldap_init.c&lang=ru#line-147)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_48c47bb17372a2ab).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`os\apr_util\ldap_rebind_init`](../../docs/core_catalog/bindings/typed/os.lm2#L76)

  Подготавливает блокировку для таблицы повторной аутентификации при перенаправлении LDAP.

  **Форма вызова [`ldap_rebind_init`](../../docs/core_catalog/bindings/typed/os.lm2#L76):**

  ```lm2
  os\apr_util\ldap_rebind_init(input_pool)
  ```

  <a id="worked-capi_4d00e96a31030c5e"></a>
  **Пример на LMX · `ldap_rebind_init`**

  Сервер каталога может перенаправить клиента на другой сервер. До запуска рабочих потоков подготовим таблицу для повторной аутентификации.

  ```lm2
  os\apr_util\apr_status_t: status := os\apr_util\ldap_rebind_init(servicePool)
  int: ready := status = 0
  ```

  Нулевой код означает успех. Пул servicePool должен оставаться действительным, пока потоки пользуются таблицей.

  **Реализация C** [apr_ldap_rebind.c:76 (apr_ldap_rebind_init)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fldap%2Fapr_ldap_rebind.c&lang=ru#line-76)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_4d00e96a31030c5e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`os\apr_util\ldap_set_option`](../../docs/core_catalog/bindings/typed/os.lm2#L115)

  Меняет значение выбранного параметра сеанса LDAP.

  **Форма вызова [`ldap_set_option`](../../docs/core_catalog/bindings/typed/os.lm2#L115):**

  ```lm2
  os\apr_util\ldap_set_option(input_pool input_ldap input_option input_invalue input_result_err)
  ```

  <a id="worked-capi_2d6016c025484b8a"></a>
  **Пример на LMX · `ldap_set_option`**

  Выберем версию 3 протокола в созданном сеансе OpenLDAP. Передадим адрес числа 3 для параметра LDAP_OPT_PROTOCOL_VERSION.

  ```lm2
  int: version := 3
  @os\apr_util\apr_ldap_err_t: detail
  int: status := os\apr_util\ldap_set_option(pool ldap 0x0011, @version, @detail)
  ```

  При коде 0 сеанс использует выбранную версию. При ошибке проверьте описание причины через detail.

  **Реализация C** [apr_ldap_option.c:89 (apr_ldap_set_option)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fldap%2Fapr_ldap_option.c&lang=ru#line-89)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_2d6016c025484b8a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`os\apr_util\ldap_ssl_deinit`](../../docs/core_catalog/bindings/typed/os.lm2#L83)

  Освобождает ресурсы, выделенные при инициализации защищённых соединений LDAP.

  **Форма вызова [`ldap_ssl_deinit`](../../docs/core_catalog/bindings/typed/os.lm2#L83):**

  ```lm2
  os\apr_util\ldap_ssl_deinit()
  ```

  <a id="worked-capi_91fcfa5753909a00"></a>
  **Пример на LMX · `ldap_ssl_deinit`**

  Перед перезапуском службы закроем все соединения LDAP и завершим работу подсистемы TLS.

  ```lm2
  int: status := os\apr_util\ldap_ssl_deinit()
  int: finished := status = 0
  ```

  При успехе получим 1. На платформах, где отдельная очистка не нужна, функция тоже возвращает код 0.

  **Реализация C** [apr_ldap_init.c:116 (apr_ldap_ssl_deinit)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fldap%2Fapr_ldap_init.c&lang=ru#line-116)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_91fcfa5753909a00).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`os\apr_util\ldap_ssl_init`](../../docs/core_catalog/bindings/typed/os.lm2#L94)

  Подготавливает поддержку защищённых соединений LDAP с учётом выбранного сертификата.

  **Форма вызова [`ldap_ssl_init`](../../docs/core_catalog/bindings/typed/os.lm2#L94):**

  ```lm2
  os\apr_util\ldap_ssl_init(input_pool input_cert_auth_file input_cert_file_type input_result_err)
  ```

  <a id="worked-capi_7a3cacdf1c29c9b0"></a>
  **Пример на LMX · `ldap_ssl_init`**

  Подготовим подсистему TLS библиотеки LDAP без передачи файла сертификата на этом шаге. Тип файла 0 означает, что формат не задан.

  ```lm2
  @os\apr_util\apr_ldap_err_t: detail
  int: status := os\apr_util\ldap_ssl_init(pool 0 0, @detail)
  int: initialized := status = 0
  ```

  Код 0 подтверждает завершение инициализации. Для проверки сертификата сервера потребуются настройки доверенных центров сертификации.

  **Реализация C** [apr_ldap_init.c:59 (apr_ldap_ssl_init)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fldap%2Fapr_ldap_init.c&lang=ru#line-59)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_7a3cacdf1c29c9b0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

### Упорядоченное хранение и поиск

Skip list хранит элементы в заданном порядке сравнения и поддерживает поиск, вставку и удаление.

| Аргументы | Назначение и применение |
| --- | --- |
| `sl`, `p`, `to` | `sl` — skiplist; init создаёт её в pool `p`, preheight задаётся целым `to`. |
| `XXX1`, `XXX2`, `myfree` | `XXX1`/`XXX2` — comparator-функции APR для порядка элементов и поиска; `myfree` вызывается для освобождаемого элемента. |

- [`os\skiplist_destroy`](../../docs/core_catalog/bindings/os.lm2#L703)

  Удалите каждый элемент из списка пропуска.

  **Форма вызова [`apr_skiplist_destroy`](../../docs/core_catalog/bindings/os.lm2#L703):**

  ```lm2
  os\apr\skiplist_destroy(input_sl input_myfree)
  ```

  **Реализация C:** [apr_skiplist.c:825](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftables%2Fapr_skiplist.c&lang=ru#line-825)

  Источник: [apr_skiplist.h:312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_skiplist.h&lang=ru#line-312) · [Адаптер LMX: os.lm2:696](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-696) · [apr_skiplist.h:317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_skiplist.h&lang=ru#line-317) · [Адаптер LMX: os.lm2:696](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-696)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_a05e3436021b76ad).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\skiplist_init`](../../docs/core_catalog/bindings/os.lm2#L1259)

  Выделение нового списка пропуска. В отличие от большинства function APR, пул не является обязательным. Если пул не указан, вместо него будут использоваться function heap стандартной библиотеки C.

  **Форма вызова [`apr_skiplist_init`](../../docs/core_catalog/bindings/os.lm2#L1259):**

  ```lm2
  os\apr\skiplist_init(input_sl input_p)
  ```

  **Реализация C:** [apr_skiplist.c:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftables%2Fapr_skiplist.c&lang=ru#line-239)

  Источник: [apr_skiplist.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_skiplist.h&lang=ru#line-90) · [Адаптер LMX: os.lm2:1250](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-1250) · [apr_skiplist.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_skiplist.h&lang=ru#line-97) · [Адаптер LMX: os.lm2:1250](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-1250)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_21ca28a32df250ae).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\skiplist_set_compare`](../../docs/core_catalog/bindings/os.lm2#L678)

  Установите function сравнения, которые будут использоваться для поиска в списке пропуска. Если заменяются существующие function сравнения, index будет заменен во время этого вызова. Это потенциально дорогостоящая операция.

  **Форма вызова [`apr_skiplist_set_compare`](../../docs/core_catalog/bindings/os.lm2#L678):**

  ```lm2
  os\apr\skiplist_set_compare(input_sl input_XXX1 input_XXX2)
  ```

  **Реализация C:** [apr_skiplist.c:258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftables%2Fapr_skiplist.c&lang=ru#line-258)

  Источник: [apr_skiplist.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_skiplist.h&lang=ru#line-99) · [Адаптер LMX: os.lm2:659](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-659) · [apr_skiplist.h:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_skiplist.h&lang=ru#line-109) · [Адаптер LMX: os.lm2:659](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-659)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_d4d62e9ce62635d9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\skiplist_set_preheight`](../../docs/core_catalog/bindings/os.lm2#L724)

  Установите предопределенную максимальную высоту для списка пропуска. Когда используется предварительная высота, высота каждого вставленного элемента вычисляется случайным образом до этой предварительной высоты вместо высоты текущего списка пропуска плюс высоты, используемой реализацией по умолчанию. Использование предварительной высоты, вероятно, может обеспечить большую справедливость с долгоживущими элементами (поскольку при адаптивной высоте предыдущие элементы могли быть созданы с низкой высотой, следовательно, самый длинный путь для достижения их, пока список пропуска растет).

  **Форма вызова [`apr_skiplist_set_preheight`](../../docs/core_catalog/bindings/os.lm2#L724):**

  ```lm2
  os\apr\skiplist_set_preheight(input_sl input_to)
  ```

  <a id="worked-capi_b22f932a198d4d51"></a>
  **Пример на LMX · `apr_skiplist_set_preheight`**

  Вызовем `skiplist_set_preheight` только при изменении настроек.

  ```lm2
  if: settingsChanged
      os\apr\skiplist_set_preheight(sl to)
      settingsChanged := 0
  ```

  При следующем проходе вызов будет пропущен. После новой правки нужно снова установить флаг.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Установите предопределенную максимальную высоту для списка пропуска. Когда используется предварительная высота, высота каждого вставленного элемента вычисляется случайным образом до этой предварительной высоты вместо высоты текущего списка пропуска плюс высоты, используемой реализацией по умолчанию. Использование предварительной высоты, вероятно, может обеспечить большую справедливость с долгоживущими элементами (поскольку при адаптивной высоте предыдущие элементы могли быть созданы с низкой высотой, следовательно, самый длинный путь для достижения их, пока список пропуска растет).

  С другой стороны, поведение по умолчанию (предварительная высота <= 0) с увеличением и уменьшением максимальной высоты более адаптивно/подходит для значений с коротким сроком службы.

  Примечание. Должен вызываться перед любой вставкой/добавлением.

  </details>

  **Реализация C:** [apr_skiplist.c:815](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftables%2Fapr_skiplist.c&lang=ru#line-815)

  Источник: [apr_skiplist.h:352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_skiplist.h&lang=ru#line-352) · [Адаптер LMX: os.lm2:715](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-715) · [apr_skiplist.h:366](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_skiplist.h&lang=ru#line-366) · [Адаптер LMX: os.lm2:715](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-715)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_b22f932a198d4d51).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

### Символы, строки и преобразования

Вспомогательные функции сравнивают и преобразуют текстовые значения.

`a` — gbAffinity, ресурсы которого освобождает `gb_affinity_destroy`.

- [`os\affinity_destroy`](../../docs/core_catalog/bindings/os.lm2#L2846)

  **Форма вызова [`gb_affinity_destroy`](../../docs/core_catalog/bindings/os.lm2#L2846):**

  ```lm2
  os\gb\affinity_destroy(input_a)
  ```

  <a id="worked-capi_2f9649307cb2c4d9"></a>
  **Пример на LMX · `gb_affinity_destroy`**

  Завершим работу с ресурсом один раз, даже если до этого места можно дойти повторно.

  ```lm2
  if: releasePending
      os\gb\affinity_destroy(a)
      releasePending := 0
  ```

  Владелец устанавливает `releasePending` после получения ресурса. Повторный проход с нулевым флагом пропустит вызов `affinity_destroy`.

  **Реализация в заголовке — варианты исходников:** [gb.h:5000](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-5000) · [Адаптер LMX: os.lm2:2842](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2842) · [gb.h:5055](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-5055) · [Адаптер LMX: os.lm2:2842](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2842) · [gb.h:5151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-5151) · [Адаптер LMX: os.lm2:2842](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2842)

  Источник: [gb.h:1050](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1050) · [Адаптер LMX: os.lm2:2842](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2842)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_2f9649307cb2c4d9).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1050 (gb: gb_affinity_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1050) · [Адаптер LMX: os.lm2:2842](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2842)

### Побайтовые и низкоуровневые операции

Методы преобразуют значения, адреса и диапазоны памяти, используемые системными службами.

`mask` — 64-битное целое; результат — количество единичных битов.

- [`os\count_set_bits`](../../docs/core_catalog/bindings/os.lm2#L3018)

  **Форма вызова [`gb_count_set_bits`](../../docs/core_catalog/bindings/os.lm2#L3018):**

  ```lm2
  os\gb\count_set_bits(input_mask)
  ```

  <a id="worked-capi_4d253ce1e719ffe9"></a>
  **Пример на LMX · `gb_count_set_bits`**

  Соберём входные данные для `count_set_bits` в одном описании метода.

  ```lm2
  ReadCountSetBits:
      os\gb\u64: mask
      return: os\gb\isize
      run:
          return: os\gb\count_set_bits(mask)
  ```

  При вызове `run` получим значение типа `isize`. Его можно передать следующему методу с таким же типом входа.

  **Реализация в заголовке:** [gb.h:9020](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-9020) · [Адаптер LMX: os.lm2:3013](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3013)

  Источник: [gb.h:2157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2157) · [Адаптер LMX: os.lm2:3013](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3013)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_4d253ce1e719ffe9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:2157 (gb: gb_count_set_bits)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2157) · [Адаптер LMX: os.lm2:3013](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3013)

### Выделение и изменение размера

Выделение задаёт размер блока; изменение размера учитывает допустимый способ сохранения его содержимого.

`s` — gbScratchMemory; `start` и `size` задают внешнюю область памяти и её длину в байтах для scratch allocator.

- [`os\scratch_memory_init`](../../docs/core_catalog/bindings/os.lm2#L2747)

  **Форма вызова [`gb_scratch_memory_init`](../../docs/core_catalog/bindings/os.lm2#L2747):**

  ```lm2
  os\gb\scratch_memory_init(input_s input_start input_size)
  ```

  <a id="worked-capi_383a53f98977704b"></a>
  **Пример на LMX · `gb_scratch_memory_init`**

  Вызовем `scratch_memory_init` только при изменении настроек.

  ```lm2
  if: settingsChanged
      os\gb\scratch_memory_init(s start size)
      settingsChanged := 0
  ```

  При следующем проходе вызов будет пропущен. После новой правки нужно снова установить флаг.

  **Реализация в заголовке:** [gb.h:5699](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-5699) · [Адаптер LMX: os.lm2:2738](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2738)

  Источник: [gb.h:1283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1283) · [Адаптер LMX: os.lm2:2738](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2738)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_383a53f98977704b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1283 (gb: gb_scratch_memory_init)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1283) · [Адаптер LMX: os.lm2:2738](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2738)

### Платформа и возможности процессора

Запросы возвращают свойства текущей платформы, устройств и доступных наборов инструкций.

`modes` — выходной массив gbVideoMode, `max_mode_count` — его ёмкость в элементах. `get_fullscreen_modes` возвращает число записанных режимов; get_desktop вызывается без аргументов и возвращает текущий режим.

- [`os\video_mode_get_desktop`](../../docs/core_catalog/bindings/os.lm2#L2795)

  **Форма вызова [`gb_video_mode_get_desktop`](../../docs/core_catalog/bindings/os.lm2#L2795):**

  ```lm2
  os\gb\video_mode_get_desktop()
  ```

  <a id="worked-capi_8279e7a9a52a15c4"></a>
  **Пример на LMX · `gb_video_mode_get_desktop`**

  Соберём входные данные для `video_mode_get_desktop` в одном описании метода.

  ```lm2
  ReadVideoModeGetDesktop:
      return: os\gb\gbVideoMode
      run:
          return: os\gb\video_mode_get_desktop()
  ```

  При вызове `run` получим значение типа `gbVideoMode`. Его можно передать следующему методу с таким же типом входа.

  **Реализация в заголовке — варианты исходников:** [gb.h:9941](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-9941) · [Адаптер LMX: os.lm2:2790](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2790) · [gb.h:10728](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-10728) · [Адаптер LMX: os.lm2:2790](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2790)

  Источник: [gb.h:2497](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2497) · [Адаптер LMX: os.lm2:2790](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2790)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_8279e7a9a52a15c4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:2497 (gb: gb_video_mode_get_desktop)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2497) · [Адаптер LMX: os.lm2:2790](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2790)

- [`os\video_mode_get_fullscreen_modes`](../../docs/core_catalog/bindings/os.lm2#L2759)

  **Форма вызова [`gb_video_mode_get_fullscreen_modes`](../../docs/core_catalog/bindings/os.lm2#L2759):**

  ```lm2
  os\gb\video_mode_get_fullscreen_modes(input_modes input_max_mode_count)
  ```

  **Реализация в заголовке — варианты исходников:** [gb.h:9947](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-9947) · [Адаптер LMX: os.lm2:2752](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2752) · [gb.h:10736](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-10736) · [Адаптер LMX: os.lm2:2752](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2752)

  Источник: [gb.h:2498](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2498) · [Адаптер LMX: os.lm2:2752](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2752)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_977c0a6eaee9a684).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:2498 (gb: gb_video_mode_get_fullscreen_modes)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2498) · [Адаптер LMX: os.lm2:2752](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2752)

<a id="purpose-support"></a>
## Системные вспомогательные операции

Дополнительные семейства обслуживают журнал, окружение и преобразования значений.

### Журнал и сообщения об ошибках

Категория и приоритет определяют запись журнала; сообщение об ошибке описывает последний отказ операции.

| Аргументы | Назначение и применение |
| --- | --- |
| `category`, `priority`, `fmt`, `varargs`, `ap` | Log получает категорию, уровень и строку формата с аргументами; SetLogPriority задаёт фильтр сообщений категории. |
| `prefix`, `callback`, `userdata` | `prefix` задаёт строку уровня; `callback`/`userdata` устанавливает либо получает функцию вывода журнала. |

- [`os\Log`](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_03319629d92a113e)

  Зарегистрируйте сообщение с помощью SDL_LOG_CATEGORY_APPLICATION и SDL_LOG_PRIORITY_INFO.

  **Форма вызова `SDL_Log`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ... дополнительные parameter, соответствующие token % в string `fmt`, если таковые имеются.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_LogCritical
  са: SDL_LogDebug
  са: SDL_LogError
  са: SDL_LogInfo
  са: SDL_LogMessage
  са: SDL_LogMessageV
  са: SDL_LogTrace
  са: SDL_LogVerbose
  са: SDL_LogWarn

  </details>

  **Реализация C:** [SDL_log.c:493](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2FSDL_log.c&lang=ru#line-493)

  Источник: [SDL_log.h:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_log.h&lang=ru#line-227) · [Описание LMX: platform_extra_sdl3.lmx:5585](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_sdl3.lmx&lang=ru#line-5585) · [SDL_log.h:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_log.h&lang=ru#line-248) · [Описание LMX: platform_extra_sdl3.lmx:5585](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_sdl3.lmx&lang=ru#line-5585)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_03319629d92a113e).

  **По теме:** [DevDocs: Форматированный вывод C: по теме](https://devdocs.io/c/io/fprintf) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_Log](https://wiki.libsdl.org/SDL3/SDL_Log) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`os\LogCritical`](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_dbe0efbfd7bde1a3)

  Зарегистрируйте сообщение с помощью SDL_LOG_PRIORITY_CRITICAL.

  **Форма вызова `SDL_LogCritical`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ... дополнительные parameter, соответствующие token % в string **fmt**, если таковые имеются.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_Log
  са: SDL_LogDebug
  са: SDL_LogError
  са: SDL_LogInfo
  са: SDL_LogMessage
  са: SDL_LogMessageV
  са: SDL_LogTrace
  са: SDL_LogVerbose
  са: SDL_LogWarn

  </details>

  **Реализация C:** [SDL_log.c:556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2FSDL_log.c&lang=ru#line-556)

  Источник: [SDL_log.h:393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_log.h&lang=ru#line-393) · [Описание LMX: platform_extra_sdl3.lmx:5586](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_sdl3.lmx&lang=ru#line-5586) · [SDL_log.h:415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_log.h&lang=ru#line-415) · [Описание LMX: platform_extra_sdl3.lmx:5586](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_sdl3.lmx&lang=ru#line-5586)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_dbe0efbfd7bde1a3).

  **По теме:** [DevDocs: Форматированный вывод C: по теме](https://devdocs.io/c/io/fprintf) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_LogCritical](https://wiki.libsdl.org/SDL3/SDL_LogCritical) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`os\LogDebug`](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a7c83708eee6fea1)

  Зарегистрируйте сообщение с помощью SDL_LOG_PRIORITY_DEBUG.

  **Форма вызова `SDL_LogDebug`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ... дополнительные parameter, соответствующие token % в string **fmt**, если таковые имеются.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_Log
  са: SDL_LogCritical
  са: SDL_LogError
  са: SDL_LogInfo
  са: SDL_LogMessage
  са: SDL_LogMessageV
  са: SDL_LogTrace
  са: SDL_LogVerbose
  са: SDL_LogWarn

  </details>

  **Реализация C:** [SDL_log.c:520](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2FSDL_log.c&lang=ru#line-520)

  Источник: [SDL_log.h:297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_log.h&lang=ru#line-297) · [Описание LMX: platform_extra_sdl3.lmx:5587](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_sdl3.lmx&lang=ru#line-5587) · [SDL_log.h:319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_log.h&lang=ru#line-319) · [Описание LMX: platform_extra_sdl3.lmx:5587](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_sdl3.lmx&lang=ru#line-5587)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a7c83708eee6fea1).

  **По теме:** [DevDocs: Форматированный вывод C: по теме](https://devdocs.io/c/io/fprintf) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_LogDebug](https://wiki.libsdl.org/SDL3/SDL_LogDebug) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`os\LogInfo`](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b17672d9fdc60ce9)

  Зарегистрируйте сообщение с помощью SDL_LOG_PRIORITY_INFO.

  **Форма вызова `SDL_LogInfo`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ... дополнительные parameter, соответствующие token % в string **fmt**, если таковые имеются.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_Log
  са: SDL_LogCritical
  са: SDL_LogDebug
  са: SDL_LogError
  са: SDL_LogMessage
  са: SDL_LogMessageV
  са: SDL_LogTrace
  са: SDL_LogVerbose
  са: SDL_LogWarn

  </details>

  **Реализация C:** [SDL_log.c:529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2FSDL_log.c&lang=ru#line-529)

  Источник: [SDL_log.h:321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_log.h&lang=ru#line-321) · [Описание LMX: platform_extra_sdl3.lmx:5591](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_sdl3.lmx&lang=ru#line-5591) · [SDL_log.h:343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_log.h&lang=ru#line-343) · [Описание LMX: platform_extra_sdl3.lmx:5591](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_sdl3.lmx&lang=ru#line-5591)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b17672d9fdc60ce9).

  **По теме:** [DevDocs: Форматированный вывод C: по теме](https://devdocs.io/c/io/fprintf) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_LogInfo](https://wiki.libsdl.org/SDL3/SDL_LogInfo) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`os\LogMessage`](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2a2aaec18f6532e8)

  Зарегистрируйте сообщение с указанной категорией и приоритетом.

  **Форма вызова `SDL_LogMessage`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ... дополнительные parameter, соответствующие token % в string **fmt**, если таковые имеются.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_Log
  са: SDL_LogCritical
  са: SDL_LogDebug
  са: SDL_LogError
  са: SDL_LogInfo
  са: SDL_LogMessageV
  са: SDL_LogTrace
  са: SDL_LogVerbose
  са: SDL_LogWarn

  </details>

  **Реализация C:** [SDL_log.c:565](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2FSDL_log.c&lang=ru#line-565)

  Источник: [SDL_log.h:417](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_log.h&lang=ru#line-417) · [Описание LMX: platform_extra_sdl3.lmx:5592](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_sdl3.lmx&lang=ru#line-5592) · [SDL_log.h:440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_log.h&lang=ru#line-440) · [Описание LMX: platform_extra_sdl3.lmx:5592](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_sdl3.lmx&lang=ru#line-5592)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2a2aaec18f6532e8).

  **По теме:** [DevDocs: Форматированный вывод C: по теме](https://devdocs.io/c/io/fprintf) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_LogMessage](https://wiki.libsdl.org/SDL3/SDL_LogMessage) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`os\LogMessageV`](../../docs/core_catalog/bindings/os.lm2#L7408)

  Зарегистрируйте сообщение с указанной категорией и приоритетом.

  **Форма вызова [`SDL_LogMessageV`](../../docs/core_catalog/bindings/os.lm2#L7408):**

  ```lm2
  os\sdl\LogMessageV(input_category input_priority input_fmt input_ap)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_Log
  са: SDL_LogCritical
  са: SDL_LogDebug
  са: SDL_LogError
  са: SDL_LogInfo
  са: SDL_LogMessage
  са: SDL_LogTrace
  са: SDL_LogVerbose
  са: SDL_LogWarn

  </details>

  **Реализация C:** [SDL_log.c:587](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2FSDL_log.c&lang=ru#line-587)

  Источник: [SDL_log.h:444](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_log.h&lang=ru#line-444) · [Адаптер LMX: os.lm2:7397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-7397) · [SDL_log.h:466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_log.h&lang=ru#line-466) · [Адаптер LMX: os.lm2:7397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-7397)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_07e152253befec32).

  **По теме:** [DevDocs: Форматированный вывод C: по теме](https://devdocs.io/c/io/fprintf) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_LogMessageV](https://wiki.libsdl.org/SDL3/SDL_LogMessageV) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`os\LogTrace`](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_acd777fbb0962b24)

  Зарегистрируйте сообщение с помощью SDL_LOG_PRIORITY_TRACE.

  **Форма вызова `SDL_LogTrace`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ... дополнительные parameter, соответствующие token % в string **fmt**, если таковые имеются.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_Log
  са: SDL_LogCritical
  са: SDL_LogDebug
  са: SDL_LogError
  са: SDL_LogInfo
  са: SDL_LogMessage
  са: SDL_LogMessageV
  са: SDL_LogVerbose
  са: SDL_LogWarn

  </details>

  **Реализация C:** [SDL_log.c:502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2FSDL_log.c&lang=ru#line-502)

  Источник: [SDL_log.h:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_log.h&lang=ru#line-250) · [Описание LMX: platform_extra_sdl3.lmx:5599](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_sdl3.lmx&lang=ru#line-5599) · [SDL_log.h:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_log.h&lang=ru#line-272) · [Описание LMX: platform_extra_sdl3.lmx:5599](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_sdl3.lmx&lang=ru#line-5599)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_acd777fbb0962b24).

  **По теме:** [DevDocs: Форматированный вывод C: по теме](https://devdocs.io/c/io/fprintf) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_LogTrace](https://wiki.libsdl.org/SDL3/SDL_LogTrace) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`os\LogVerbose`](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_93c5a19e10c5e37e)

  Зарегистрируйте сообщение с помощью SDL_LOG_PRIORITY_VERBOSE.

  **Форма вызова `SDL_LogVerbose`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ... дополнительные parameter, соответствующие token % в string **fmt**, если таковые имеются.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_Log
  са: SDL_LogCritical
  са: SDL_LogDebug
  са: SDL_LogError
  са: SDL_LogInfo
  са: SDL_LogMessage
  са: SDL_LogMessageV
  са: SDL_LogWarn

  </details>

  **Реализация C:** [SDL_log.c:511](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2FSDL_log.c&lang=ru#line-511)

  Источник: [SDL_log.h:274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_log.h&lang=ru#line-274) · [Описание LMX: platform_extra_sdl3.lmx:5600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_sdl3.lmx&lang=ru#line-5600) · [SDL_log.h:295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_log.h&lang=ru#line-295) · [Описание LMX: platform_extra_sdl3.lmx:5600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_sdl3.lmx&lang=ru#line-5600)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_93c5a19e10c5e37e).

  **По теме:** [DevDocs: Форматированный вывод C: по теме](https://devdocs.io/c/io/fprintf) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_LogVerbose](https://wiki.libsdl.org/SDL3/SDL_LogVerbose) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`os\LogWarn`](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_79b174b0ec5c4b5b)

  Зарегистрируйте сообщение с помощью SDL_LOG_PRIORITY_WARN.

  **Форма вызова `SDL_LogWarn`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ... дополнительные parameter, соответствующие token % в string **fmt**, если таковые имеются.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_Log
  са: SDL_LogCritical
  са: SDL_LogDebug
  са: SDL_LogError
  са: SDL_LogInfo
  са: SDL_LogMessage
  са: SDL_LogMessageV
  са: SDL_LogTrace
  са: SDL_LogVerbose

  </details>

  **Реализация C:** [SDL_log.c:538](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2FSDL_log.c&lang=ru#line-538)

  Источник: [SDL_log.h:345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_log.h&lang=ru#line-345) · [Описание LMX: platform_extra_sdl3.lmx:5601](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_sdl3.lmx&lang=ru#line-5601) · [SDL_log.h:367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_log.h&lang=ru#line-367) · [Описание LMX: platform_extra_sdl3.lmx:5601](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_sdl3.lmx&lang=ru#line-5601)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_79b174b0ec5c4b5b).

  **По теме:** [DevDocs: Форматированный вывод C: по теме](https://devdocs.io/c/io/fprintf) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_LogWarn](https://wiki.libsdl.org/SDL3/SDL_LogWarn) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`os\GetNumLogicalCPUCores`](../../docs/core_catalog/bindings/os.lm2#L7677)

  Получите количество доступных логических ядер CPU.

  **Результат:** общее количество логических ядер CPU. В процессорах, в которых используются такие технологии, как гиперпоточность, количество логических ядер может превышать количество физических ядер.

  **Форма вызова [`SDL_GetNumLogicalCPUCores`](../../docs/core_catalog/bindings/os.lm2#L7677):**

  ```lm2
  os\sdl\GetNumLogicalCPUCores()
  ```

  <a id="worked-capi_9d9cdddf02e8d36c"></a>
  **Пример на LMX · `SDL_GetNumLogicalCPUCores`**

  Сравним результат `GetNumLogicalCPUCores` с порогом 16, включая саму границу.

  ```lm2
  int: measured := os\sdl\GetNumLogicalCPUCores()
  int: atLeast16 := measured >= 16
  ```

  При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_cpuinfo.c:633](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fcpuinfo%2FSDL_cpuinfo.c&lang=ru#line-633)

  Источник: [SDL_cpuinfo.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_cpuinfo.h&lang=ru#line-62) · [Адаптер LMX: os.lm2:7655](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-7655) · [SDL_cpuinfo.h:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_cpuinfo.h&lang=ru#line-73) · [Адаптер LMX: os.lm2:7655](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-7655)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9d9cdddf02e8d36c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetNumLogicalCPUCores](https://wiki.libsdl.org/SDL3/SDL_GetNumLogicalCPUCores) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`os\GetLogPriority`](../../docs/core_catalog/bindings/os.lm2#L7123)

  Получите приоритет определенной категории журнала.

  **Результат:** SDL_LogPriority для запрошенной категории.

  **Форма вызова [`SDL_GetLogPriority`](../../docs/core_catalog/bindings/os.lm2#L7123):**

  ```lm2
  os\sdl\GetLogPriority(input_category)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_SetLogPriority

  </details>

  **Реализация C:** [SDL_log.c:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2FSDL_log.c&lang=ru#line-238)

  Источник: [SDL_log.h:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_log.h&lang=ru#line-174) · [Адаптер LMX: os.lm2:7116](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-7116) · [SDL_log.h:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_log.h&lang=ru#line-186) · [Адаптер LMX: os.lm2:7116](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-7116)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8ab35f1945c1cf10).

  **По теме:** [DevDocs: Форматированный вывод C: по теме](https://devdocs.io/c/io/fprintf) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetLogPriority](https://wiki.libsdl.org/SDL3/SDL_GetLogPriority) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`os\SetLogPriority`](../../docs/core_catalog/bindings/os.lm2#L7392)

  Установите приоритет определенной категории журнала.

  **Форма вызова [`SDL_SetLogPriority`](../../docs/core_catalog/bindings/os.lm2#L7392):**

  ```lm2
  os\sdl\SetLogPriority(input_category input_priority)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetLogPriority
  са: SDL_ResetLogPriorities
  са: SDL_SetLogPriorities

  </details>

  **Реализация C:** [SDL_log.c:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2FSDL_log.c&lang=ru#line-206)

  Источник: [SDL_log.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_log.h&lang=ru#line-158) · [Адаптер LMX: os.lm2:7385](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-7385) · [SDL_log.h:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_log.h&lang=ru#line-172) · [Адаптер LMX: os.lm2:7385](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-7385)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5c9a339abddbdc0d).

  **По теме:** [DevDocs: Форматированный вывод C: по теме](https://devdocs.io/c/io/fprintf) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_SetLogPriority](https://wiki.libsdl.org/SDL3/SDL_SetLogPriority) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`os\SetLogPriorityPrefix`](../../docs/core_catalog/bindings/os.lm2#L7165)

  Установите текст, добавляемый в начало, для регистрации сообщений с заданным приоритетом.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_SetLogPriorityPrefix`](../../docs/core_catalog/bindings/os.lm2#L7165):**

  ```lm2
  os\sdl\SetLogPriorityPrefix(input_priority input_prefix)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  По умолчанию SDL_LOG_PRIORITY_INFO и ниже не имеют префикса, а SDL_LOG_PRIORITY_WARN и выше имеют префикс, показывающий их приоритет, например.
  "WARNING: ".

  Эта function создает копию своего строкового argument **prefix**, поэтому нет необходимости сохранять значение **prefix** живым после возврата вызова.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_SetLogPriorities
  са: SDL_SetLogPriority

  </details>

  **Реализация C:** [SDL_log.c:464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2FSDL_log.c&lang=ru#line-464)

  Источник: [SDL_log.h:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_log.h&lang=ru#line-202) · [Адаптер LMX: os.lm2:7156](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-7156) · [SDL_log.h:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_log.h&lang=ru#line-225) · [Адаптер LMX: os.lm2:7156](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-7156)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ae4227a432913277).

  **По теме:** [DevDocs: Форматированный вывод C: по теме](https://devdocs.io/c/io/fprintf) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_SetLogPriorityPrefix](https://wiki.libsdl.org/SDL3/SDL_SetLogPriorityPrefix) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`os\ClearError`](../../docs/core_catalog/bindings/os.lm2#L7708)

  Удалите все предыдущие сообщения об ошибках для этого thread.

  **Результат:** правда.

  **Форма вызова [`SDL_ClearError`](../../docs/core_catalog/bindings/os.lm2#L7708):**

  ```lm2
  os\sdl\ClearError()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetError
  са: SDL_SetError

  </details>

  **Реализация C:** [SDL_error.c:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2FSDL_error.c&lang=ru#line-102)

  Источник: [SDL_error.h:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_error.h&lang=ru#line-160) · [Адаптер LMX: os.lm2:7701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-7701) · [SDL_error.h:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_error.h&lang=ru#line-172) · [Адаптер LMX: os.lm2:7701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-7701)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ee181ac0f24ca426).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_ClearError](https://wiki.libsdl.org/SDL3/SDL_ClearError) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`os\GetError`](../../docs/core_catalog/bindings/os.lm2#L7645)

  Получить сообщение о последней ошибке, произошедшей в текущем thread.

  **Результат:** сообщение с информацией о конкретной произошедшей ошибке или пустая string, если сообщение об ошибке не было установлено с момента последнего вызова SDL_ClearError().

  **Форма вызова [`SDL_GetError`](../../docs/core_catalog/bindings/os.lm2#L7645):**

  ```lm2
  os\sdl\GetError()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Перед вызовом SDL_GetError() может возникнуть несколько ошибок.
  Возвращается только последняя ошибка.

  Сообщение применимо только в том случае, если function SDL сообщила об ошибке.
  Вы должны проверить return value вызовов function SDL, чтобы определить, когда правильно вызывать SDL_GetError(). Вам *не* следует использовать результаты SDL_GetError(), чтобы определить, произошла ли ошибка! Иногда SDL устанавливает string ошибки даже при сообщении об успехе.

  SDL *не* очищает string ошибки для успешных вызовов API. Вы *должны* проверить return value на предмет сбоев, прежде чем предположить, что string ошибки применима.

  string ошибок задаются для каждого thread, поэтому ошибка, установленная в другом thread, не будет мешать работе текущего thread.

  return value представляет собой локальную string thread, которая будет оставаться допустимой до тех пор, пока не будет изменена string ошибки текущего thread. Вызывающий должен сделать копию, если значение потребуется после следующего вызова SDL API .

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_ClearError
  са: SDL_SetError

  </details>

  **Реализация C:** [SDL_error.c:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2FSDL_error.c&lang=ru#line-83)

  Источник: [SDL_error.h:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_error.h&lang=ru#line-123) · [Адаптер LMX: os.lm2:7614](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-7614) · [SDL_error.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_error.h&lang=ru#line-158) · [Адаптер LMX: os.lm2:7614](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-7614)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_58a362bedd3f6501).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetError](https://wiki.libsdl.org/SDL3/SDL_GetError) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`os\LogError`](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e03aba7bf5e45f79)

  Зарегистрируйте сообщение с помощью SDL_LOG_PRIORITY_ERROR.

  **Форма вызова `SDL_LogError`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ... дополнительные parameter, соответствующие token % в string **fmt**, если таковые имеются.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_Log
  са: SDL_LogCritical
  са: SDL_LogDebug
  са: SDL_LogInfo
  са: SDL_LogMessage
  са: SDL_LogMessageV
  са: SDL_LogTrace
  са: SDL_LogVerbose
  са: SDL_LogWarn

  </details>

  **Реализация C:** [SDL_log.c:547](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2FSDL_log.c&lang=ru#line-547)

  Источник: [SDL_log.h:369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_log.h&lang=ru#line-369) · [Описание LMX: platform_extra_sdl3.lmx:5588](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_sdl3.lmx&lang=ru#line-5588) · [SDL_log.h:391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_log.h&lang=ru#line-391) · [Описание LMX: platform_extra_sdl3.lmx:5588](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_sdl3.lmx&lang=ru#line-5588)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e03aba7bf5e45f79).

  **По теме:** [DevDocs: Форматированный вывод C: по теме](https://devdocs.io/c/io/fprintf) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_LogError](https://wiki.libsdl.org/SDL3/SDL_LogError) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`os\OutOfMemory`](../../docs/core_catalog/bindings/os.lm2#L7848)

  Установите ошибку, указывающую, что memory allocation не удалось.

  **Результат:** ложь.

  **Форма вызова [`SDL_OutOfMemory`](../../docs/core_catalog/bindings/os.lm2#L7848):**

  ```lm2
  os\sdl\OutOfMemory()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function не распределяет memory.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_error.c:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2FSDL_error.c&lang=ru#line-113)

  Источник: [SDL_error.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_error.h&lang=ru#line-110) · [Адаптер LMX: os.lm2:7701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-7701) · [SDL_error.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_error.h&lang=ru#line-121) · [Адаптер LMX: os.lm2:7701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-7701)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0751845f66631d7a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_OutOfMemory](https://wiki.libsdl.org/SDL3/SDL_OutOfMemory) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`os\GetDefaultLogOutputFunction`](../../docs/core_catalog/bindings/os.lm2#L7590)

  Получите function вывода журнала по умолчанию.

  **Результат:** callback вывода журнала по умолчанию. Его следует вызывать с NULL в качестве argument пользовательских данных.

  **Форма вызова [`SDL_GetDefaultLogOutputFunction`](../../docs/core_catalog/bindings/os.lm2#L7590):**

  ```lm2
  os\sdl\GetDefaultLogOutputFunction()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_SetLogOutputFunction
  са: SDL_GetLogOutputFunction

  </details>

  **Реализация C:** [SDL_log.c:812](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2FSDL_log.c&lang=ru#line-812)

  Источник: [SDL_log.h:487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_log.h&lang=ru#line-487) · [Адаптер LMX: os.lm2:7583](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-7583) · [SDL_log.h:500](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_log.h&lang=ru#line-500) · [Адаптер LMX: os.lm2:7583](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-7583)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_98b82d2ba78262eb).

  **По теме:** [DevDocs: Форматированный вывод C: по теме](https://devdocs.io/c/io/fprintf) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetDefaultLogOutputFunction](https://wiki.libsdl.org/SDL3/SDL_GetDefaultLogOutputFunction) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`os\GetLogOutputFunction`](../../docs/core_catalog/bindings/os.lm2#L7512)

  Получите текущую function вывода журнала.

  **Форма вызова [`SDL_GetLogOutputFunction`](../../docs/core_catalog/bindings/os.lm2#L7512):**

  ```lm2
  os\sdl\GetLogOutputFunction(input_callback input_userdata)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetDefaultLogOutputFunction
  са: SDL_SetLogOutputFunction

  </details>

  **Реализация C:** [SDL_log.c:817](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2FSDL_log.c&lang=ru#line-817)

  Источник: [SDL_log.h:502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_log.h&lang=ru#line-502) · [Адаптер LMX: os.lm2:7505](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-7505) · [SDL_log.h:517](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_log.h&lang=ru#line-517) · [Адаптер LMX: os.lm2:7505](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-7505)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c49dc98dcd21b67e).

  **По теме:** [DevDocs: Форматированный вывод C: по теме](https://devdocs.io/c/io/fprintf) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetLogOutputFunction](https://wiki.libsdl.org/SDL3/SDL_GetLogOutputFunction) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`os\ResetLogPriorities`](../../docs/core_catalog/bindings/os.lm2#L7956)

  Сбросьте все приоритеты по умолчанию.

  **Форма вызова [`SDL_ResetLogPriorities`](../../docs/core_catalog/bindings/os.lm2#L7956):**

  ```lm2
  os\sdl\ResetLogPriorities()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это вызывается SDL_Quit().

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_SetLogPriorities
  са: SDL_SetLogPriority

  </details>

  **Реализация C:** [SDL_log.c:376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2FSDL_log.c&lang=ru#line-376)

  Источник: [SDL_log.h:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_log.h&lang=ru#line-188) · [Адаптер LMX: os.lm2:7891](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-7891) · [SDL_log.h:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_log.h&lang=ru#line-200) · [Адаптер LMX: os.lm2:7891](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-7891)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9d24cc31ddcd3450).

  **По теме:** [DevDocs: Форматированный вывод C: по теме](https://devdocs.io/c/io/fprintf) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_ResetLogPriorities](https://wiki.libsdl.org/SDL3/SDL_ResetLogPriorities) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`os\SetLogOutputFunction`](../../docs/core_catalog/bindings/os.lm2#L7151)

  Замените function вывода журнала по умолчанию на свою собственную.

  **Форма вызова [`SDL_SetLogOutputFunction`](../../docs/core_catalog/bindings/os.lm2#L7151):**

  ```lm2
  os\sdl\SetLogOutputFunction(input_callback input_userdata)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetDefaultLogOutputFunction
  са: SDL_GetLogOutputFunction

  </details>

  **Реализация C:** [SDL_log.c:831](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2FSDL_log.c&lang=ru#line-831)

  Источник: [SDL_log.h:519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_log.h&lang=ru#line-519) · [Адаптер LMX: os.lm2:7144](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-7144) · [SDL_log.h:532](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_log.h&lang=ru#line-532) · [Адаптер LMX: os.lm2:7144](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-7144)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4b05f6f68c14bc14).

  **По теме:** [DevDocs: Форматированный вывод C: по теме](https://devdocs.io/c/io/fprintf) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_SetLogOutputFunction](https://wiki.libsdl.org/SDL3/SDL_SetLogOutputFunction) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`os\SetLogPriorities`](../../docs/core_catalog/bindings/os.lm2#L6858)

  Установите приоритет всех категорий журналов.

  **Форма вызова [`SDL_SetLogPriorities`](../../docs/core_catalog/bindings/os.lm2#L6858):**

  ```lm2
  os\sdl\SetLogPriorities(input_priority)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_ResetLogPriorities
  са: SDL_SetLogPriority

  </details>

  **Реализация C:** [SDL_log.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2FSDL_log.c&lang=ru#line-190)

  Источник: [SDL_log.h:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_log.h&lang=ru#line-144) · [Адаптер LMX: os.lm2:6853](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6853) · [SDL_log.h:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_log.h&lang=ru#line-156) · [Адаптер LMX: os.lm2:6853](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6853)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1e94b0f8a8ae2ac9).

  **По теме:** [DevDocs: Форматированный вывод C: по теме](https://devdocs.io/c/io/fprintf) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_SetLogPriorities](https://wiki.libsdl.org/SDL3/SDL_SetLogPriorities) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

### Побайтовые и низкоуровневые операции

Методы преобразуют значения, адреса и диапазоны памяти, используемые системными службами.

| Аргументы | Назначение и применение |
| --- | --- |
| `szName`, `pfn`, `dll`, `filepath` | Имя выбирает зарегистрированную динамическую функцию; `dll` load/unload получает путь или handle. |
| `ptr`, `alignment`, `bytes`, `begin`, `end`, `lead_size`, `size` | Адресная арифметика и выравнивание используют смещения в байтах; операции с памятью/`vm` получают адрес и длину участка. |
| `base`, `count`, `key`, `compare_proc` | Binary search/reverse/shuffle получает массив, число элементов и размер элемента; search дополнительно получает ключ и comparator. |
| `a`, `old_size`, `new_size`, `buf`, `length`, `s`, `c`, `n` | Resize использует allocator `a` и старый/новый размер в байтах; random заполняет `buf`, `memchr` ищет байт `c` в `n` байтах `s`. |
| `i`, `is_down`, `prefix`, `condition`, `file`, `line`, `msg`, `varargs` | Endian swap получает целое `i`; key_state_update — новый признак нажатия. Assert handler получает условие, место и сообщение. |
| `vm` | Описание области виртуальной памяти gb для очистки или сокращения. `lead_size` и `size` задают отступ сохраняемой области и её размер в байтах. |

- [`os\dynamic_fn_register`](../../docs/core_catalog/bindings/os.lm2#L1904)

  **Форма вызова [`apr_dynamic_fn_register`](../../docs/core_catalog/bindings/os.lm2#L1904):**

  ```lm2
  os\apr_util\dynamic_fn_register(input_szName input_pfn)
  ```

  **Реализация C:** [apr_hooks.c:384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fhooks%2Fapr_hooks.c&lang=ru#line-384)

  Источник: [apr_optional.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_optional.h&lang=ru#line-60) · [Адаптер LMX: os.lm2:1898](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-1898) · [apr_optional.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_optional.h&lang=ru#line-61) · [Адаптер LMX: os.lm2:1898](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-1898)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_f8d951be2bf15aaa).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`os\dynamic_fn_retrieve`](../../docs/core_catalog/bindings/os.lm2#L1837)

  Частная function! не используйте!

  **Форма вызова [`apr_dynamic_fn_retrieve`](../../docs/core_catalog/bindings/os.lm2#L1837):**

  ```lm2
  os\apr_util\dynamic_fn_retrieve(input_szName)
  ```

  **Реализация C:** [apr_hooks.c:373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fhooks%2Fapr_hooks.c&lang=ru#line-373)

  Источник: [apr_optional.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_optional.h&lang=ru#line-75) · [Адаптер LMX: os.lm2:1831](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-1831) · [apr_optional.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_optional.h&lang=ru#line-78) · [Адаптер LMX: os.lm2:1831](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-1831)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_574657af30eabda2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`os\generate_random_bytes`](../../docs/core_catalog/bindings/os.lm2#L1396)

  Генерировать случайные byte.

  **Форма вызова [`apr_generate_random_bytes`](../../docs/core_catalog/bindings/os.lm2#L1396):**

  ```lm2
  os\apr\generate_random_bytes(input_buf input_length)
  ```

  <a id="worked-capi_83f41cb3509e3af4"></a>
  **Пример на LMX · `apr_generate_random_bytes`**

  Вызовем `generate_random_bytes` один раз и сравним код с ожидаемым для этого случая.

  ```lm2
  os\apr\apr_status_t: observed := os\apr\generate_random_bytes(buf length)
  int: matched := observed = expectedStatus
  ```

  Пусть `expectedStatus` содержит ожидаемый код того же типа. Тогда 1 означает совпадение, в том числе при проверке ожидаемой ошибки.

  **Реализация C — варианты исходников:** [netware/rand.c:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmisc%2Fnetware%2Frand.c&lang=ru#line-59) · [unix/rand.c:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmisc%2Funix%2Frand.c&lang=ru#line-112) · [win32/rand.c:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmisc%2Fwin32%2Frand.c&lang=ru#line-26)

  Источник: [apr_general.h:236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_general.h&lang=ru#line-236) · [Адаптер LMX: os.lm2:1388](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-1388) · [apr_general.h:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_general.h&lang=ru#line-241) · [Адаптер LMX: os.lm2:1388](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-1388)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_83f41cb3509e3af4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\align_forward`](../../docs/core_catalog/bindings/os.lm2#L2509)

  **Форма вызова [`gb_align_forward`](../../docs/core_catalog/bindings/os.lm2#L2509):**

  ```lm2
  os\gb\align_forward(input_ptr input_alignment)
  ```

  **Реализация в заголовке:** [gb.h:3638](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-3638) · [Адаптер LMX: os.lm2:2502](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2502)

  Источник: [gb.h:801](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-801) · [Адаптер LMX: os.lm2:2502](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2502)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_8d481e00ef323b37).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:801 (gb: gb_align_forward)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-801) · [Адаптер LMX: os.lm2:2502](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2502)

- [`os\assert_handler`](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_a1413e0e84d174cd)

  **Форма вызова `gb_assert_handler`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация в заголовке:** [gb.h:3619](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-3619) · [Описание LMX: bundles_extra_gb.lmx:391](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_gb.lmx&lang=ru#line-391)

  Источник: [gb.h:788](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-788) · [Описание LMX: bundles_extra_gb.lmx:391](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_gb.lmx&lang=ru#line-391)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_a1413e0e84d174cd).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:788 (gb: gb_assert_handler)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-788) · [Описание LMX: bundles_extra_gb.lmx:391](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_gb.lmx&lang=ru#line-391)

- [`os\binary_search`](../../docs/core_catalog/bindings/os.lm2#L2406)

  Возвращает index или -1, если не найден.

  **Форма вызова [`gb_binary_search`](../../docs/core_catalog/bindings/os.lm2#L2406):**

  ```lm2
  os\gb\binary_search(input_base input_count input_size input_key input_compare_proc)
  ```

  **Реализация в заголовке:** [gb.h:5954](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-5954) · [Адаптер LMX: os.lm2:2392](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2392)

  Источник: [gb.h:1336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1336) · [Адаптер LMX: os.lm2:2392](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2392) · [gb.h:1338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1338) · [Адаптер LMX: os.lm2:2392](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2392)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_b1663dc2275477d1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1338 (gb: gb_binary_search)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1338) · [Адаптер LMX: os.lm2:2392](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2392)

- [`os\default_resize_align`](../../docs/core_catalog/bindings/os.lm2#L2425)

  Используйте это, если вам не нужно выделение размера "fancy".

  **Форма вызова [`gb_default_resize_align`](../../docs/core_catalog/bindings/os.lm2#L2425):**

  ```lm2
  os\gb\default_resize_align(input_a input_ptr input_old_size input_new_size input_alignment)
  ```

  **Реализация в заголовке:** [gb.h:4057](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4057) · [Адаптер LMX: os.lm2:2411](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2411)

  Источник: [gb.h:1137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1137) · [Адаптер LMX: os.lm2:2411](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2411) · [gb.h:1138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1138) · [Адаптер LMX: os.lm2:2411](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2411)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_2c2bc6dfc6efea98).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1138 (gb: gb_default_resize_align)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1138) · [Адаптер LMX: os.lm2:2411](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2411)

- [`os\dll_load`](../../docs/core_catalog/bindings/os.lm2#L2083)

  /////////////////////////////////////////////////////////////

  **Форма вызова [`gb_dll_load`](../../docs/core_catalog/bindings/os.lm2#L2083):**

  ```lm2
  os\gb\dll_load(input_filepath)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  DLL Обработка

  </details>

  **Реализация в заголовке — варианты исходников:** [gb.h:8657](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-8657) · [Адаптер LMX: os.lm2:2077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2077) · [gb.h:8665](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-8665) · [Адаптер LMX: os.lm2:2077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2077)

  Источник: [gb.h:8649](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-8649) · [Адаптер LMX: os.lm2:2077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2077) · [gb.h:2107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2107) · [Адаптер LMX: os.lm2:2077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2077)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_d88fd549525bfec7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:2107 (gb: gb_dll_load)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2107) · [Адаптер LMX: os.lm2:2077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2077)

- [`os\dll_unload`](../../docs/core_catalog/bindings/os.lm2#L2192)

  **Форма вызова [`gb_dll_unload`](../../docs/core_catalog/bindings/os.lm2#L2192):**

  ```lm2
  os\gb\dll_unload(input_dll)
  ```

  **Реализация в заголовке — варианты исходников:** [gb.h:8660](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-8660) · [Адаптер LMX: os.lm2:2188](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2188) · [gb.h:8670](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-8670) · [Адаптер LMX: os.lm2:2188](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2188)

  Источник: [gb.h:2108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2108) · [Адаптер LMX: os.lm2:2188](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2188)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_12a355d78bdb9ef9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:2108 (gb: gb_dll_unload)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2108) · [Адаптер LMX: os.lm2:2188](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2188)

- [`os\endian_swap16`](../../docs/core_catalog/bindings/os.lm2#L2953)

  **Форма вызова [`gb_endian_swap16`](../../docs/core_catalog/bindings/os.lm2#L2953):**

  ```lm2
  os\gb\endian_swap16(input_i)
  ```

  **Реализация в заголовке:** [gb.h:9003](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-9003) · [Адаптер LMX: os.lm2:2948](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2948)

  Источник: [gb.h:2153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2153) · [Адаптер LMX: os.lm2:2948](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2948)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_8d61f29f29effb59).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:2153 (gb: gb_endian_swap16)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2153) · [Адаптер LMX: os.lm2:2948](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2948)

- [`os\endian_swap32`](../../docs/core_catalog/bindings/os.lm2#L2981)

  **Форма вызова [`gb_endian_swap32`](../../docs/core_catalog/bindings/os.lm2#L2981):**

  ```lm2
  os\gb\endian_swap32(input_i)
  ```

  **Реализация в заголовке:** [gb.h:9007](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-9007) · [Адаптер LMX: os.lm2:2976](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2976)

  Источник: [gb.h:2154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2154) · [Адаптер LMX: os.lm2:2976](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2976)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_d8fdf168ab829d34).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:2154 (gb: gb_endian_swap32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2154) · [Адаптер LMX: os.lm2:2976](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2976)

- [`os\endian_swap64`](../../docs/core_catalog/bindings/os.lm2#L3009)

  **Форма вызова [`gb_endian_swap64`](../../docs/core_catalog/bindings/os.lm2#L3009):**

  ```lm2
  os\gb\endian_swap64(input_i)
  ```

  **Реализация в заголовке:** [gb.h:9012](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-9012) · [Адаптер LMX: os.lm2:3004](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3004)

  Источник: [gb.h:2155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2155) · [Адаптер LMX: os.lm2:3004](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3004)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_a8093d770ed9a73c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:2155 (gb: gb_endian_swap64)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2155) · [Адаптер LMX: os.lm2:3004](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3004)

- [`os\key_state_update`](../../docs/core_catalog/bindings/os.lm2#L2593)

  **Форма вызова [`gb_key_state_update`](../../docs/core_catalog/bindings/os.lm2#L2593):**

  ```lm2
  os\gb\key_state_update(input_s input_is_down)
  ```

  **Реализация в заголовке:** [gb.h:9042](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-9042) · [Адаптер LMX: os.lm2:2587](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2587)

  Источник: [gb.h:2314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2314) · [Адаптер LMX: os.lm2:2587](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2587)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_9b5564f03bb198ed).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:2314 (gb: gb_key_state_update)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2314) · [Адаптер LMX: os.lm2:2587](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2587)

- [`os\lfence`](../../docs/core_catalog/bindings/os.lm2#L2816)

  **Форма вызова [`gb_lfence`](../../docs/core_catalog/bindings/os.lm2#L2816):**

  ```lm2
  os\gb\lfence()
  ```

  **Реализация в заголовке:** [gb.h:4575](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4575) · [Адаптер LMX: os.lm2:2812](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2812)

  Источник: [gb.h:917](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-917) · [Адаптер LMX: os.lm2:2812](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2812)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_acc12f29d47aa774).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:917 (gb: gb_lfence)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-917) · [Адаптер LMX: os.lm2:2812](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2812)

- [`os\mfence`](../../docs/core_catalog/bindings/os.lm2#L2821)

  **Форма вызова [`gb_mfence`](../../docs/core_catalog/bindings/os.lm2#L2821):**

  ```lm2
  os\gb\mfence()
  ```

  **Реализация в заголовке:** [gb.h:4551](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4551) · [Адаптер LMX: os.lm2:2812](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2812)

  Источник: [gb.h:915](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-915) · [Адаптер LMX: os.lm2:2812](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2812)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_5efe38b7599bceb1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:915 (gb: gb_mfence)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-915) · [Адаптер LMX: os.lm2:2812](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2812)

- [`os\pointer_add`](../../docs/core_catalog/bindings/os.lm2#L2520)

  **Форма вызова [`gb_pointer_add`](../../docs/core_catalog/bindings/os.lm2#L2520):**

  ```lm2
  os\gb\pointer_add(input_ptr input_bytes)
  ```

  **Реализация в заголовке:** [gb.h:3649](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-3649) · [Адаптер LMX: os.lm2:2513](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2513)

  Источник: [gb.h:803](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-803) · [Адаптер LMX: os.lm2:2513](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2513)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_7563bd2cbe8228e9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:803 (gb: gb_pointer_add)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-803) · [Адаптер LMX: os.lm2:2513](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2513)

- [`os\pointer_add_const`](../../docs/core_catalog/bindings/os.lm2#L2381)

  **Форма вызова [`gb_pointer_add_const`](../../docs/core_catalog/bindings/os.lm2#L2381):**

  ```lm2
  os\gb\pointer_add_const(input_ptr input_bytes)
  ```

  **Реализация в заголовке:** [gb.h:3651](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-3651) · [Адаптер LMX: os.lm2:2374](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2374)

  Источник: [gb.h:805](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-805) · [Адаптер LMX: os.lm2:2374](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2374)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_b47bbfd09d3e424e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:805 (gb: gb_pointer_add_const)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-805) · [Адаптер LMX: os.lm2:2374](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2374)

- [`os\pointer_diff`](../../docs/core_catalog/bindings/os.lm2#L2113)

  **Форма вызова [`gb_pointer_diff`](../../docs/core_catalog/bindings/os.lm2#L2113):**

  ```lm2
  os\gb\pointer_diff(input_begin input_end)
  ```

  **Реализация в заголовке:** [gb.h:3653](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-3653) · [Адаптер LMX: os.lm2:2106](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2106)

  Источник: [gb.h:807](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-807) · [Адаптер LMX: os.lm2:2106](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2106)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_af22a50486b74cda).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:807 (gb: gb_pointer_diff)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-807) · [Адаптер LMX: os.lm2:2106](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2106)

- [`os\pointer_sub`](../../docs/core_catalog/bindings/os.lm2#L2526)

  **Форма вызова [`gb_pointer_sub`](../../docs/core_catalog/bindings/os.lm2#L2526):**

  ```lm2
  os\gb\pointer_sub(input_ptr input_bytes)
  ```

  **Реализация в заголовке:** [gb.h:3650](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-3650) · [Адаптер LMX: os.lm2:2513](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2513)

  Источник: [gb.h:804](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-804) · [Адаптер LMX: os.lm2:2513](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2513)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_ea1650053f0e0ef6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:804 (gb: gb_pointer_sub)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-804) · [Адаптер LMX: os.lm2:2513](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2513)

- [`os\pointer_sub_const`](../../docs/core_catalog/bindings/os.lm2#L2387)

  **Форма вызова [`gb_pointer_sub_const`](../../docs/core_catalog/bindings/os.lm2#L2387):**

  ```lm2
  os\gb\pointer_sub_const(input_ptr input_bytes)
  ```

  **Реализация в заголовке:** [gb.h:3652](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-3652) · [Адаптер LMX: os.lm2:2374](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2374)

  Источник: [gb.h:806](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-806) · [Адаптер LMX: os.lm2:2374](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2374)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_4fdb629e8e8feb63).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:806 (gb: gb_pointer_sub_const)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-806) · [Адаптер LMX: os.lm2:2374](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2374)

- [`os\rdtsc`](../../docs/core_catalog/bindings/os.lm2#L2804)

  /////////////////////////////////////////////////////////////

  **Форма вызова [`gb_rdtsc`](../../docs/core_catalog/bindings/os.lm2#L2804):**

  ```lm2
  os\gb\rdtsc()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Время

  </details>

  **Реализация в заголовке — варианты исходников:** [gb.h:8683](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-8683) · [Адаптер LMX: os.lm2:2798](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2798) · [gb.h:8685](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-8685) · [Адаптер LMX: os.lm2:2798](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2798) · [gb.h:8691](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-8691) · [Адаптер LMX: os.lm2:2798](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2798) · [gb.h:8697](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-8697) · [Адаптер LMX: os.lm2:2798](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2798)

  Источник: [gb.h:2112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2112) · [Адаптер LMX: os.lm2:2798](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2798) · [gb.h:2118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2118) · [Адаптер LMX: os.lm2:2798](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2798)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_7dd6c36530deb284).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:2118 (gb: gb_rdtsc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2118) · [Адаптер LMX: os.lm2:2798](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2798)

- [`os\reverse`](../../docs/core_catalog/bindings/os.lm2#L2549)

  **Форма вызова [`gb_reverse`](../../docs/core_catalog/bindings/os.lm2#L2549):**

  ```lm2
  os\gb\reverse(input_base input_count input_size)
  ```

  **Реализация в заголовке:** [gb.h:5985](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-5985) · [Адаптер LMX: os.lm2:2541](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2541)

  Источник: [gb.h:1344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1344) · [Адаптер LMX: os.lm2:2541](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2541)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_9b13fd7ff7d20219).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1344 (gb: gb_reverse)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1344) · [Адаптер LMX: os.lm2:2541](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2541)

- [`os\sfence`](../../docs/core_catalog/bindings/os.lm2#L2826)

  **Форма вызова [`gb_sfence`](../../docs/core_catalog/bindings/os.lm2#L2826):**

  ```lm2
  os\gb\sfence()
  ```

  **Реализация в заголовке:** [gb.h:4563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4563) · [Адаптер LMX: os.lm2:2812](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2812)

  Источник: [gb.h:916](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-916) · [Адаптер LMX: os.lm2:2812](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2812)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_127fa273d07a6247).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:916 (gb: gb_sfence)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-916) · [Адаптер LMX: os.lm2:2812](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2812)

- [`os\shuffle`](../../docs/core_catalog/bindings/os.lm2#L2556)

  **Форма вызова [`gb_shuffle`](../../docs/core_catalog/bindings/os.lm2#L2556):**

  ```lm2
  os\gb\shuffle(input_base input_count input_size)
  ```

  **Реализация в заголовке:** [gb.h:5972](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-5972) · [Адаптер LMX: os.lm2:2541](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2541)

  Источник: [gb.h:1341](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1341) · [Адаптер LMX: os.lm2:2541](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2541)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_faa3772da35ebc34).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1341 (gb: gb_shuffle)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1341) · [Адаптер LMX: os.lm2:2541](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2541)

- [`os\vm_purge`](../../docs/core_catalog/bindings/os.lm2#L2296)

  **Форма вызова [`gb_vm_purge`](../../docs/core_catalog/bindings/os.lm2#L2296):**

  ```lm2
  os\gb\vm_purge(input_vm)
  ```

  **Реализация в заголовке — варианты исходников:** [gb.h:5232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-5232) · [Адаптер LMX: os.lm2:2286](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2286) · [gb.h:5280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-5280) · [Адаптер LMX: os.lm2:2286](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2286)

  Источник: [gb.h:1072](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1072) · [Адаптер LMX: os.lm2:2286](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2286)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_0fcf26c63f7e15d9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1072 (gb: gb_vm_purge)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1072) · [Адаптер LMX: os.lm2:2286](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2286)

- [`os\vm_trim`](../../docs/core_catalog/bindings/os.lm2#L2451)

  **Форма вызова [`gb_vm_trim`](../../docs/core_catalog/bindings/os.lm2#L2451):**

  ```lm2
  os\gb\vm_trim(input_vm input_lead_size input_size)
  ```

  **Реализация в заголовке — варианты исходников:** [gb.h:5216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-5216) · [Адаптер LMX: os.lm2:2442](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2442) · [gb.h:5264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-5264) · [Адаптер LMX: os.lm2:2442](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2442)

  Источник: [gb.h:1071](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1071) · [Адаптер LMX: os.lm2:2442](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2442)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_ac87d128fbbf118d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1071 (gb: gb_vm_trim)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1071) · [Адаптер LMX: os.lm2:2442](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2442)

- [`os\zero_size`](../../docs/core_catalog/bindings/os.lm2#L2536)

  **Форма вызова [`gb_zero_size`](../../docs/core_catalog/bindings/os.lm2#L2536):**

  ```lm2
  os\gb\zero_size(input_ptr input_size)
  ```

  **Реализация в заголовке:** [gb.h:3655](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-3655) · [Адаптер LMX: os.lm2:2530](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2530)

  Источник: [gb.h:810](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-810) · [Адаптер LMX: os.lm2:2530](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2530)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_6fdf7cd6b4b47109).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:810 (gb: gb_zero_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-810) · [Адаптер LMX: os.lm2:2530](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2530)

- [`os\memchr`](../../docs/core_catalog/bindings/os.lm2#L501)

  Вспомогательный макрос для APR_STRINGIFY

  **Форма вызова [`memchr`](../../docs/core_catalog/bindings/os.lm2#L501):**

  ```lm2
  os\apr\memchr(input_s input_c input_n)
  ```

  **Реализация C:** [apr_strings.c:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fstrings%2Fapr_strings.c&lang=ru#line-216)

  Источник: [apr_general.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_general.h&lang=ru#line-158) · [Адаптер LMX: os.lm2:491](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-491) · [apr_general.h:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_general.h&lang=ru#line-167) · [Адаптер LMX: os.lm2:491](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-491)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_2d197b9d1cdc1d36).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

### Пользователи и группы

Идентификаторы и имена пользователя или группы преобразуются через сведения операционной системы.

| Аргументы | Назначение и применение |
| --- | --- |
| `userid`, `groupid`, `username`, `groupname` | Идентификаторы и имена пользователя/группы. `*_get` ищет ID по имени, `*_name_get` возвращает имя по ID; `uid_current` выдаёт текущие user ID и group ID. |
| `dirname`, `p` | `dirname` получает домашний каталог указанного пользователя; выходные строки выделяются из APR pool `p`. |
| `left`, `right` | Два идентификатора одного вида для сравнения. |

- [`os\gid_compare`](../../docs/core_catalog/bindings/os.lm2#L77)

  Сравните два идентификатора группы на предмет равенства. Эта function доступна только в том случае, если определен APR_HAS_USER.

  **Результат:** APR_SUCCESS, если structure apr_gid_t идентифицируют одну и ту же группу, APR_EMISMATCH, если нет, APR_BADARG, если apr_gid_t недействителен.

  **Форма вызова [`apr_gid_compare`](../../docs/core_catalog/bindings/os.lm2#L77):**

  ```lm2
  os\apr\gid_compare(input_left input_right)
  ```

  <a id="worked-capi_af828884b3263df4"></a>
  **Пример на LMX · `apr_gid_compare`**

  Вызовем `gid_compare` один раз и сравним код с ожидаемым для этого случая.

  ```lm2
  os\apr\apr_status_t: observed := os\apr\gid_compare(left right)
  int: matched := observed = expectedStatus
  ```

  Пусть `expectedStatus` содержит ожидаемый код того же типа. Тогда 1 означает совпадение, в том числе при проверке ожидаемой ошибки.

  **Реализация C:** [groupinfo.c:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fuser%2Fwin32%2Fgroupinfo.c&lang=ru#line-89)

  Источник: [apr_user.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_user.h&lang=ru#line-136) · [Адаптер LMX: os.lm2:67](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-67) · [apr_user.h:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_user.h&lang=ru#line-145) · [Адаптер LMX: os.lm2:67](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-67)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_af828884b3263df4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\gid_get`](../../docs/core_catalog/bindings/os.lm2#L546)

  Получить идентификатор группы для указанного имени группы. Эта function доступна только в том случае, если определен APR_HAS_USER.

  **Форма вызова [`apr_gid_get`](../../docs/core_catalog/bindings/os.lm2#L546):**

  ```lm2
  os\apr\gid_get(input_groupid input_groupname input_p)
  ```

  **Реализация C — варианты исходников:** [netware/groupinfo.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fuser%2Fnetware%2Fgroupinfo.c&lang=ru#line-37) · [unix/groupinfo.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fuser%2Funix%2Fgroupinfo.c&lang=ru#line-61) · [win32/groupinfo.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fuser%2Fwin32%2Fgroupinfo.c&lang=ru#line-25)

  Источник: [apr_user.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_user.h&lang=ru#line-126) · [Адаптер LMX: os.lm2:536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-536) · [apr_user.h:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_user.h&lang=ru#line-133) · [Адаптер LMX: os.lm2:536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-536)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_4bed8b3e6db7ab4d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\gid_name_get`](../../docs/core_catalog/bindings/os.lm2#L1339)

  Получить имя группы для указанного идентификатора группы. Эта function доступна, только если определен APR_HAS_USER.

  **Форма вызова [`apr_gid_name_get`](../../docs/core_catalog/bindings/os.lm2#L1339):**

  ```lm2
  os\apr\gid_name_get(input_groupname input_groupid input_p)
  ```

  **Реализация C — варианты исходников:** [netware/groupinfo.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fuser%2Fnetware%2Fgroupinfo.c&lang=ru#line-31) · [unix/groupinfo.c:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fuser%2Funix%2Fgroupinfo.c&lang=ru#line-33) · [win32/groupinfo.c:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fuser%2Fwin32%2Fgroupinfo.c&lang=ru#line-69)

  Источник: [apr_user.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_user.h&lang=ru#line-116) · [Адаптер LMX: os.lm2:1329](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-1329) · [apr_user.h:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_user.h&lang=ru#line-123) · [Адаптер LMX: os.lm2:1329](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-1329)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_dac79a01a564236f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\uid_compare`](../../docs/core_catalog/bindings/os.lm2#L406)

  Сравните два идентификатора пользователя на предмет равенства. Эта function доступна только в том случае, если определен APR_HAS_USER.

  **Результат:** APR_SUCCESS, если structure apr_uid_t идентифицируют одного и того же пользователя, APR_EMISMATCH, если нет, APR_BADARG, если apr_uid_t недействителен.

  **Форма вызова [`apr_uid_compare`](../../docs/core_catalog/bindings/os.lm2#L406):**

  ```lm2
  os\apr\uid_compare(input_left input_right)
  ```

  **Реализация C:** [userinfo.c:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fuser%2Fwin32%2Fuserinfo.c&lang=ru#line-279)

  Источник: [apr_user.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_user.h&lang=ru#line-102) · [Адаптер LMX: os.lm2:396](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-396) · [apr_user.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_user.h&lang=ru#line-111) · [Адаптер LMX: os.lm2:396](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-396)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_54bf12fa39f833ac).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\uid_current`](../../docs/core_catalog/bindings/os.lm2#L1025)

  Получить идентификатор пользователя (и идентификатор группы) вызывающего процесса. Эта function доступна только в том случае, если определен APR_HAS_USER.

  **Форма вызова [`apr_uid_current`](../../docs/core_catalog/bindings/os.lm2#L1025):**

  ```lm2
  os\apr\uid_current(input_userid input_groupid input_p)
  ```

  **Реализация C — варианты исходников:** [netware/userinfo.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fuser%2Fnetware%2Fuserinfo.c&lang=ru#line-49) · [unix/userinfo.c:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fuser%2Funix%2Fuserinfo.c&lang=ru#line-91) · [win32/userinfo.c:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fuser%2Fwin32%2Fuserinfo.c&lang=ru#line-163)

  Источник: [apr_user.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_user.h&lang=ru#line-59) · [Адаптер LMX: os.lm2:1015](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-1015) · [apr_user.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_user.h&lang=ru#line-66) · [Адаптер LMX: os.lm2:1015](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-1015)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_9c32122c6786e730).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\uid_get`](../../docs/core_catalog/bindings/os.lm2#L1010)

  Получить идентификатор пользователя (и идентификатор группы) для указанного имени пользователя. Эта function доступна только в том случае, если определен APR_HAS_USER.

  **Форма вызова [`apr_uid_get`](../../docs/core_catalog/bindings/os.lm2#L1010):**

  ```lm2
  os\apr\uid_get(input_userid input_groupid input_username input_p)
  ```

  **Реализация C — варианты исходников:** [netware/userinfo.c:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fuser%2Fnetware%2Fuserinfo.c&lang=ru#line-59) · [unix/userinfo.c:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fuser%2Funix%2Fuserinfo.c&lang=ru#line-104) · [win32/userinfo.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fuser%2Fwin32%2Fuserinfo.c&lang=ru#line-211)

  Источник: [apr_user.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_user.h&lang=ru#line-80) · [Адаптер LMX: os.lm2:997](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-997) · [apr_user.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_user.h&lang=ru#line-88) · [Адаптер LMX: os.lm2:997](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-997)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_16bfe2587ea0333e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\uid_homepath_get`](../../docs/core_catalog/bindings/os.lm2#L1369)

  Получить домашний каталог указанного пользователя. Эта function доступна только в том случае, если определен APR_HAS_USER.

  **Форма вызова [`apr_uid_homepath_get`](../../docs/core_catalog/bindings/os.lm2#L1369):**

  ```lm2
  os\apr\uid_homepath_get(input_dirname input_username input_p)
  ```

  **Реализация C — варианты исходников:** [netware/userinfo.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fuser%2Fnetware%2Fuserinfo.c&lang=ru#line-40) · [unix/userinfo.c:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fuser%2Funix%2Fuserinfo.c&lang=ru#line-69) · [win32/userinfo.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fuser%2Fwin32%2Fuserinfo.c&lang=ru#line-67)

  Источник: [apr_user.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_user.h&lang=ru#line-91) · [Адаптер LMX: os.lm2:1359](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-1359) · [apr_user.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_user.h&lang=ru#line-98) · [Адаптер LMX: os.lm2:1359](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-1359)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_66f78dd68d01cb06).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Путь к файлу](https://ru.wikipedia.org/wiki/%D0%9F%D1%83%D1%82%D1%8C_%D0%BA_%D1%84%D0%B0%D0%B9%D0%BB%D1%83) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\uid_name_get`](../../docs/core_catalog/bindings/os.lm2#L1354)

  Получить имя пользователя для указанного идентификатора пользователя. Эта function доступна только в том случае, если определен APR_HAS_USER.

  **Форма вызова [`apr_uid_name_get`](../../docs/core_catalog/bindings/os.lm2#L1354):**

  ```lm2
  os\apr\uid_name_get(input_username input_userid input_p)
  ```

  **Реализация C — варианты исходников:** [netware/userinfo.c:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fuser%2Fnetware%2Fuserinfo.c&lang=ru#line-65) · [unix/userinfo.c:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fuser%2Funix%2Fuserinfo.c&lang=ru#line-120) · [win32/userinfo.c:258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fuser%2Fwin32%2Fuserinfo.c&lang=ru#line-258)

  Источник: [apr_user.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_user.h&lang=ru#line-70) · [Адаптер LMX: os.lm2:1344](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-1344) · [apr_user.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_user.h&lang=ru#line-77) · [Адаптер LMX: os.lm2:1344](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-1344)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_3dca7d36c50bc847).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

### Каталоги LDAP

Контекст и параметры LDAP подготавливают соединение и разбор адреса службы каталогов.

| Аргументы | Назначение и применение |
| --- | --- |
| `url`, `url_in`, `ludpp` | Входной LDAP `url`; функции parse записывают разобранное описание через `ludpp`. |
| `ld`, `bindDN`, `bindPW` | Соединение LDAP и имя/пароль для повторного подключения при переходе по referral. |
| `pool`, `result_err` | APR `pool` для создаваемых данных и выходное описание результата/ошибки. |

- [`os\ldap_is_ldap_url`](../../docs/core_catalog/bindings/os.lm2#L1847)

  Это URL URL-адрес ldap? ldap://

  **Форма вызова [`apr_ldap_is_ldap_url`](../../docs/core_catalog/bindings/os.lm2#L1847):**

  ```lm2
  os\apr_util\ldap_is_ldap_url(input_url)
  ```

  <a id="worked-capi_efbec99ade192405"></a>
  **Пример на LMX · `apr_ldap_is_ldap_url`**

  Сохраним ответ `ldap_is_ldap_url` и отметим его в счётчике истинных ответов.

  ```lm2
  int: matches := 0
  int: flag := os\apr_util\ldap_is_ldap_url(url)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  **Реализация C:** [apr_ldap_url.c:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fldap%2Fapr_ldap_url.c&lang=ru#line-117)

  Источник: [apr_ldap_url.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_ldap_url.h&lang=ru#line-70) · [Адаптер LMX: os.lm2:1841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-1841) · [apr_ldap_url.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_ldap_url.h&lang=ru#line-74) · [Адаптер LMX: os.lm2:1841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-1841)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_efbec99ade192405).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`os\ldap_is_ldapi_url`](../../docs/core_catalog/bindings/os.lm2#L1853)

  Это URL URL-адрес socket ldap? лдапи://

  **Форма вызова [`apr_ldap_is_ldapi_url`](../../docs/core_catalog/bindings/os.lm2#L1853):**

  ```lm2
  os\apr_util\ldap_is_ldapi_url(input_url)
  ```

  **Реализация C:** [apr_ldap_url.c:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fldap%2Fapr_ldap_url.c&lang=ru#line-157)

  Источник: [apr_ldap_url.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_ldap_url.h&lang=ru#line-82) · [Адаптер LMX: os.lm2:1841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-1841) · [apr_ldap_url.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_ldap_url.h&lang=ru#line-86) · [Адаптер LMX: os.lm2:1841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-1841)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_3ed1f46050fa5750).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`os\ldap_is_ldaps_url`](../../docs/core_catalog/bindings/os.lm2#L1859)

  Это URL URL-адрес SSL ldap? ldaps://

  **Форма вызова [`apr_ldap_is_ldaps_url`](../../docs/core_catalog/bindings/os.lm2#L1859):**

  ```lm2
  os\apr_util\ldap_is_ldaps_url(input_url)
  ```

  **Реализация C:** [apr_ldap_url.c:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fldap%2Fapr_ldap_url.c&lang=ru#line-137)

  Источник: [apr_ldap_url.h:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_ldap_url.h&lang=ru#line-76) · [Адаптер LMX: os.lm2:1841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-1841) · [apr_ldap_url.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_ldap_url.h&lang=ru#line-80) · [Адаптер LMX: os.lm2:1841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-1841)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_02b19af014b32af1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`os\ldap_rebind_add`](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_2024a8a47aa497c8)

  APR LDAP rebind_add function

  **Форма вызова `apr_ldap_rebind_add`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function создает запись перекрестной ссылки для указанного соединения ldap. callback повторной привязки будет искать это соединение ldap, чтобы получить bindDN и bindPW для использования в любых привязках во время отслеживания рефералов.

  Эта function добавит callback к переданному handle LDAP.

  В пуле регистрируется очистка, позволяющая удалить эту запись при удалении пула. В качестве альтернативы можно вызвать apr_ldap_rebind_remove() для явного удаления записи по желанию.

  </details>

  **Реализация C — варианты исходников:** [apr_ldap_rebind.c:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fldap%2Fapr_ldap_rebind.c&lang=ru#line-98) · [apr_ldap_stub.c:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fldap%2Fapr_ldap_stub.c&lang=ru#line-126)

  Источник: [apr_ldap_rebind.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_ldap_rebind.h&lang=ru#line-54) · [Описание LMX: platform_extra_apr_util.lmx:299](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_apr_util.lmx&lang=ru#line-299) · [apr_ldap_rebind.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_ldap_rebind.h&lang=ru#line-75) · [Описание LMX: platform_extra_apr_util.lmx:299](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_apr_util.lmx&lang=ru#line-299)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_2024a8a47aa497c8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`os\ldap_rebind_remove`](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_e1f4fa297c19e7b4)

  APR LDAP rebind_remove function

  **Форма вызова `apr_ldap_rebind_remove`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function удаляет запись перекрестной ссылки повторной привязки для указанного соединения ldap.

  Если эта function не удалена явно, она будет вызываться автоматически при очистке пула.

  </details>

  **Реализация C — варианты исходников:** [apr_ldap_rebind.c:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fldap%2Fapr_ldap_rebind.c&lang=ru#line-156) · [apr_ldap_stub.c:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fldap%2Fapr_ldap_stub.c&lang=ru#line-135)

  Источник: [apr_ldap_rebind.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_ldap_rebind.h&lang=ru#line-80) · [Описание LMX: platform_extra_apr_util.lmx:301](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_apr_util.lmx&lang=ru#line-301) · [apr_ldap_rebind.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_ldap_rebind.h&lang=ru#line-91) · [Описание LMX: platform_extra_apr_util.lmx:301](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_apr_util.lmx&lang=ru#line-301)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_e1f4fa297c19e7b4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`os\ldap_url_parse`](../../docs/core_catalog/bindings/os.lm2#L1933)

  Разобрать LDAP URL.

  **Форма вызова [`apr_ldap_url_parse`](../../docs/core_catalog/bindings/os.lm2#L1933):**

  ```lm2
  os\apr_util\ldap_url_parse(input_pool input_url_in input_ludpp input_result_err)
  ```

  **Реализация C:** [apr_ldap_url.c:582](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fldap%2Fapr_ldap_url.c&lang=ru#line-582)

  Источник: [apr_ldap_url.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_ldap_url.h&lang=ru#line-100) · [Адаптер LMX: os.lm2:1921](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-1921) · [apr_ldap_url.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_ldap_url.h&lang=ru#line-107) · [Адаптер LMX: os.lm2:1921](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-1921)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_f9a39d891d8398ac).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`os\ldap_url_parse_ext`](../../docs/core_catalog/bindings/os.lm2#L1942)

  Разобрать LDAP URL.

  **Форма вызова [`apr_ldap_url_parse_ext`](../../docs/core_catalog/bindings/os.lm2#L1942):**

  ```lm2
  os\apr_util\ldap_url_parse_ext(input_pool input_url_in input_ludpp input_result_err)
  ```

  **Реализация C:** [apr_ldap_url.c:259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fldap%2Fapr_ldap_url.c&lang=ru#line-259)

  Источник: [apr_ldap_url.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_ldap_url.h&lang=ru#line-88) · [Адаптер LMX: os.lm2:1921](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-1921) · [apr_ldap_url.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_ldap_url.h&lang=ru#line-95) · [Адаптер LMX: os.lm2:1921](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-1921)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_bec7663d376d29b6).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

### Платформенные дескрипторы

Преобразования связывают переносимое представление ресурса с его платформенным дескриптором.

| Аргументы | Назначение и применение |
| --- | --- |
| `thedir`, `dir`, `thefile`, `file`, `thesock`, `sock`, `apr_sock`, `os_sock_info` | APR get/put преобразует `file`/directory/socket handles между APR и операционной системы. Make получает описание native socket. |
| `ospmutex`, `pmutex`, `osshm`, `shm`, `thethd`, `thd`, `thekey`, `key` | Аналогичные пары представляют process mutex, shared memory, thread и thread-local `key`. |
| `pool`, `cont`, `flags`, `register_cleanup` | `pool` владеет обёрткой; `flags` задаёт `file` режим, `register_cleanup` — очистку при завершении `pool`. |
| `tid1`, `tid2`, `uuid_data` | `thread_equal` сравнивает два системных ID потока; `uuid_data` принимает 16-байтовый UUID. |

- [`os\os_default_encoding`](../../docs/core_catalog/bindings/os.lm2#L1468)

  Получите имя системного набора символов по умолчанию.

  **Форма вызова [`apr_os_default_encoding`](../../docs/core_catalog/bindings/os.lm2#L1468):**

  ```lm2
  os\apr\os_default_encoding(input_pool)
  ```

  **Реализация C — варианты исходников:** [netware/charset.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmisc%2Fnetware%2Fcharset.c&lang=ru#line-25) · [unix/charset.c:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmisc%2Funix%2Fcharset.c&lang=ru#line-36) · [win32/charset.c:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmisc%2Fwin32%2Fcharset.c&lang=ru#line-22)

  Источник: [apr_portable.h:528](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_portable.h&lang=ru#line-528) · [Адаптер LMX: os.lm2:1462](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-1462) · [apr_portable.h:532](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_portable.h&lang=ru#line-532) · [Адаптер LMX: os.lm2:1462](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-1462)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_4bcb529e3576d5b1).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\os_dir_get`](../../docs/core_catalog/bindings/os.lm2#L1153)

  преобразовать каталог из type apr в type, специфичный для ОС.

  **Форма вызова [`apr_os_dir_get`](../../docs/core_catalog/bindings/os.lm2#L1153):**

  ```lm2
  os\apr\os_dir_get(input_thedir input_dir)
  ```

  **Реализация C — варианты исходников:** [os2/dir.c:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Fdir.c&lang=ru#line-147) · [unix/dir.c:353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Fdir.c&lang=ru#line-353) · [win32/dir.c:407](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Fdir.c&lang=ru#line-407)

  Источник: [apr_portable.h:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_portable.h&lang=ru#line-234) · [Адаптер LMX: os.lm2:1145](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-1145) · [apr_portable.h:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_portable.h&lang=ru#line-239) · [Адаптер LMX: os.lm2:1145](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-1145)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_da2abbbe615049f4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Каталог (файловая система)](https://ru.wikipedia.org/wiki/%D0%9A%D0%B0%D1%82%D0%B0%D0%BB%D0%BE%D0%B3_%28%D1%84%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0%29) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\os_dir_put`](../../docs/core_catalog/bindings/os.lm2#L1057)

  преобразовать каталог из type, специфичного для ОС, в type APR.

  **Форма вызова [`apr_os_dir_put`](../../docs/core_catalog/bindings/os.lm2#L1057):**

  ```lm2
  os\apr\os_dir_put(input_dir input_thedir input_cont)
  ```

  **Реализация C — варианты исходников:** [os2/dir.c:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Fdir.c&lang=ru#line-158) · [unix/dir.c:362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Fdir.c&lang=ru#line-362) · [win32/dir.c:417](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Fdir.c&lang=ru#line-417)

  Источник: [apr_portable.h:392](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_portable.h&lang=ru#line-392) · [Адаптер LMX: os.lm2:1047](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-1047) · [apr_portable.h:398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_portable.h&lang=ru#line-398) · [Адаптер LMX: os.lm2:1047](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-1047)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_21b2a10c25aad6b2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Каталог (файловая система)](https://ru.wikipedia.org/wiki/%D0%9A%D0%B0%D1%82%D0%B0%D0%BB%D0%BE%D0%B3_%28%D1%84%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0%29) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\os_file_get`](../../docs/core_catalog/bindings/os.lm2#L573)

  преобразовать файл из type APR в type, специфичный для ОС. В Unix можно получить file descriptor только из type файла apr.

  **Форма вызова [`apr_os_file_get`](../../docs/core_catalog/bindings/os.lm2#L573):**

  ```lm2
  os\apr\os_file_get(input_thefile input_file)
  ```

  **Реализация C — варианты исходников:** [os2/open.c:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Fopen.c&lang=ru#line-180) · [unix/open.c:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Fopen.c&lang=ru#line-278) · [win32/open.c:621](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Fopen.c&lang=ru#line-621)

  Источник: [apr_portable.h:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_portable.h&lang=ru#line-224) · [Адаптер LMX: os.lm2:564](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-564) · [apr_portable.h:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_portable.h&lang=ru#line-231) · [Адаптер LMX: os.lm2:564](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-564)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_63495d02455c9e5a).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\os_file_put`](../../docs/core_catalog/bindings/os.lm2#L1106)

  преобразовать файл из type, специфичного для ОС, в type APR. В Unix можно поместить file descriptor только в type файла apr.

  **Форма вызова [`apr_os_file_put`](../../docs/core_catalog/bindings/os.lm2#L1106):**

  ```lm2
  os\apr\os_file_put(input_file input_thefile input_flags input_cont)
  ```

  **Реализация C — варианты исходников:** [os2/open.c:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Fopen.c&lang=ru#line-188) · [unix/open.c:285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Fopen.c&lang=ru#line-285) · [win32/open.c:628](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Fopen.c&lang=ru#line-628)

  Источник: [apr_portable.h:352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_portable.h&lang=ru#line-352) · [Адаптер LMX: os.lm2:1093](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-1093) · [apr_portable.h:361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_portable.h&lang=ru#line-361) · [Адаптер LMX: os.lm2:1093](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-1093)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_7dc2d0b9efe37212).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\os_global_mutex_get`](../../docs/core_catalog/bindings/os.lm2#L586)

  **Форма вызова [`apr_os_global_mutex_get`](../../docs/core_catalog/bindings/os.lm2#L586):**

  ```lm2
  os\apr\os_global_mutex_get(input_ospmutex input_pmutex)
  ```

  **Реализация C:** [global_mutex.c:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Funix%2Fglobal_mutex.c&lang=ru#line-204)

  Источник: [apr_portable.h:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_portable.h&lang=ru#line-219) · [Адаптер LMX: os.lm2:578](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-578)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_ca489cd225ebd756).

  **По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Мьютекс](https://ru.wikipedia.org/wiki/%D0%9C%D1%8C%D1%8E%D1%82%D0%B5%D0%BA%D1%81) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\os_locale_encoding`](../../docs/core_catalog/bindings/os.lm2#L1475)

  Получите имя текущего набора символов локали. Отправляется к apr_os_default_encoding(), если данные текущей локали не могут быть получены в этой системе.

  **Форма вызова [`apr_os_locale_encoding`](../../docs/core_catalog/bindings/os.lm2#L1475):**

  ```lm2
  os\apr\os_locale_encoding(input_pool)
  ```

  **Реализация C — варианты исходников:** [netware/charset.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmisc%2Fnetware%2Fcharset.c&lang=ru#line-31) · [unix/charset.c:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmisc%2Funix%2Fcharset.c&lang=ru#line-66) · [win32/charset.c:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmisc%2Fwin32%2Fcharset.c&lang=ru#line-28)

  Источник: [apr_portable.h:535](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_portable.h&lang=ru#line-535) · [Адаптер LMX: os.lm2:1462](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-1462) · [apr_portable.h:541](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_portable.h&lang=ru#line-541) · [Адаптер LMX: os.lm2:1462](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-1462)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_a3844acb91487cb2).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\os_pipe_put`](../../docs/core_catalog/bindings/os.lm2#L1140)

  преобразовать файл из type, специфичного для ОС, в type APR. В Unix можно поместить file descriptor только в type файла apr.

  **Форма вызова [`apr_os_pipe_put`](../../docs/core_catalog/bindings/os.lm2#L1140):**

  ```lm2
  os\apr\os_pipe_put(input_file input_thefile input_cont)
  ```

  **Реализация C — варианты исходников:** [netware/pipe.c:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fnetware%2Fpipe.c&lang=ru#line-129) · [os2/pipe.c:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Fpipe.c&lang=ru#line-231) · [unix/pipe.c:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Fpipe.c&lang=ru#line-172) · [win32/pipe.c:269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Fpipe.c&lang=ru#line-269)

  Источник: [apr_portable.h:365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_portable.h&lang=ru#line-365) · [Адаптер LMX: os.lm2:1129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-1129) · [apr_portable.h:373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_portable.h&lang=ru#line-373) · [Адаптер LMX: os.lm2:1129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-1129)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_70414c2b6a6f2fd4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\os_pipe_put_ex`](../../docs/core_catalog/bindings/os.lm2#L1124)

  преобразовать файл из type, специфичного для ОС, в type APR. В Unix можно поместить file descriptor только в type файла apr.

  **Форма вызова [`apr_os_pipe_put_ex`](../../docs/core_catalog/bindings/os.lm2#L1124):**

  ```lm2
  os\apr\os_pipe_put_ex(input_file input_thefile input_register_cleanup input_cont)
  ```

  **Реализация C — варианты исходников:** [netware/pipe.c:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fnetware%2Fpipe.c&lang=ru#line-99) · [os2/pipe.c:208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Fpipe.c&lang=ru#line-208) · [unix/pipe.c:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Fpipe.c&lang=ru#line-136) · [win32/pipe.c:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Fpipe.c&lang=ru#line-246)

  Источник: [apr_portable.h:377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_portable.h&lang=ru#line-377) · [Адаптер LMX: os.lm2:1111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-1111) · [apr_portable.h:387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_portable.h&lang=ru#line-387) · [Адаптер LMX: os.lm2:1111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-1111)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_1ce656e6b232e2fc).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\os_shm_get`](../../docs/core_catalog/bindings/os.lm2#L628)

  преобразовать shm из type apr в type, специфичный для ОС.

  **Форма вызова [`apr_os_shm_get`](../../docs/core_catalog/bindings/os.lm2#L628):**

  ```lm2
  os\apr\os_shm_get(input_osshm input_shm)
  ```

  **Реализация C — варианты исходников:** [beos/shm.c:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fshmem%2Fbeos%2Fshm.c&lang=ru#line-183) · [os2/shm.c:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fshmem%2Fos2%2Fshm.c&lang=ru#line-142) · [unix/shm.c:758](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fshmem%2Funix%2Fshm.c&lang=ru#line-758) · [win32/shm.c:421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fshmem%2Fwin32%2Fshm.c&lang=ru#line-421)

  Источник: [apr_portable.h:287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_portable.h&lang=ru#line-287) · [Адаптер LMX: os.lm2:620](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-620) · [apr_portable.h:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_portable.h&lang=ru#line-292) · [Адаптер LMX: os.lm2:620](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-620)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_79b6ac03ba25b738).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\os_shm_put`](../../docs/core_catalog/bindings/os.lm2#L1245)

  преобразовать общую memory из type, специфичного для ОС, в type APR. В архитектурах с разветвлением () это обычно не что иное, как сопоставленный блок memory. В архитектурах без разветвлений это обычно некий внутренний handle для передачи сопоставления от процесса к процессу.

  **Форма вызова [`apr_os_shm_put`](../../docs/core_catalog/bindings/os.lm2#L1245):**

  ```lm2
  os\apr\os_shm_put(input_shm input_osshm input_cont)
  ```

  **Реализация C — варианты исходников:** [beos/shm.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fshmem%2Fbeos%2Fshm.c&lang=ru#line-189) · [os2/shm.c:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fshmem%2Fos2%2Fshm.c&lang=ru#line-149) · [unix/shm.c:764](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fshmem%2Funix%2Fshm.c&lang=ru#line-764) · [win32/shm.c:428](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fshmem%2Fwin32%2Fshm.c&lang=ru#line-428)

  Источник: [apr_portable.h:479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_portable.h&lang=ru#line-479) · [Адаптер LMX: os.lm2:1233](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-1233) · [apr_portable.h:488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_portable.h&lang=ru#line-488) · [Адаптер LMX: os.lm2:1233](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-1233)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_b3088b1c0338e653).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\os_sock_get`](../../docs/core_catalog/bindings/os.lm2#L641)

  Преобразование socket из type apr в специальный socket OS.

  **Форма вызова [`apr_os_sock_get`](../../docs/core_catalog/bindings/os.lm2#L641):**

  ```lm2
  os\apr\os_sock_get(input_thesock input_sock)
  ```

  **Реализация C — варианты исходников:** [os2/sockets.c:254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Fos2%2Fsockets.c&lang=ru#line-254) · [unix/sockets.c:506](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Funix%2Fsockets.c&lang=ru#line-506) · [win32/sockets.c:485](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Fwin32%2Fsockets.c&lang=ru#line-485)

  Источник: [apr_portable.h:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_portable.h&lang=ru#line-242) · [Адаптер LMX: os.lm2:633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-633) · [apr_portable.h:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_portable.h&lang=ru#line-247) · [Адаптер LMX: os.lm2:633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-633)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_2d6b9c56693173de).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\os_sock_make`](../../docs/core_catalog/bindings/os.lm2#L1276)

  Создайте socket из существующего дескриптора, а также локальных и удаленных address socket. Если вы знаете только дескриптор/дескриптор или если это не настоящий socket, используйте вместо него apr_os_sock_put().

  **Форма вызова [`apr_os_sock_make`](../../docs/core_catalog/bindings/os.lm2#L1276):**

  ```lm2
  os\apr\os_sock_make(input_apr_sock input_os_sock_info input_cont)
  ```

  **Реализация C — варианты исходников:** [os2/sockets.c:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Fos2%2Fsockets.c&lang=ru#line-260) · [unix/sockets.c:512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Funix%2Fsockets.c&lang=ru#line-512) · [win32/sockets.c:492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Fwin32%2Fsockets.c&lang=ru#line-492)

  Источник: [apr_portable.h:417](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_portable.h&lang=ru#line-417) · [Адаптер LMX: os.lm2:1264](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-1264) · [apr_portable.h:427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_portable.h&lang=ru#line-427) · [Адаптер LMX: os.lm2:1264](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-1264)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_0f878120e3651d19).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\os_sock_put`](../../docs/core_catalog/bindings/os.lm2#L1294)

  Преобразуйте socket из type, специфичного для конкретной ОС, в type APR. Если sock указывает на NULL, socket будет создан из предоставленного пула. Если **sock не указывает на NULL, structure, на которую указывает sock, будет повторно использоваться и обновляться с использованием данного socket. Если это настоящий socket, лучше всего вызвать apr_os_sock_make() и предоставить APR дополнительную информацию о socket.

  **Форма вызова [`apr_os_sock_put`](../../docs/core_catalog/bindings/os.lm2#L1294):**

  ```lm2
  os\apr\os_sock_put(input_sock input_thesock input_cont)
  ```

  **Реализация C — варианты исходников:** [os2/sockets.c:295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Fos2%2Fsockets.c&lang=ru#line-295) · [unix/sockets.c:550](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Funix%2Fsockets.c&lang=ru#line-550) · [win32/sockets.c:528](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Fwin32%2Fsockets.c&lang=ru#line-528)

  Источник: [apr_portable.h:402](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_portable.h&lang=ru#line-402) · [Адаптер LMX: os.lm2:1281](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-1281) · [apr_portable.h:413](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_portable.h&lang=ru#line-413) · [Адаптер LMX: os.lm2:1281](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-1281)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_addce4698f2509eb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\os_thread_current`](../../docs/core_catalog/bindings/os.lm2#L1406)

  Получить тему ID

  **Форма вызова [`apr_os_thread_current`](../../docs/core_catalog/bindings/os.lm2#L1406):**

  ```lm2
  os\apr\os_thread_current()
  ```

  <details>
  <summary>Реализация C — варианты исходников (5)</summary>

  - [beos/thread.c:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fbeos%2Fthread.c&lang=ru#line-112)
  - [netware/thread.c:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fnetware%2Fthread.c&lang=ru#line-142)
  - [os2/thread.c:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fos2%2Fthread.c&lang=ru#line-122)
  - [unix/thread.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Funix%2Fthread.c&lang=ru#line-191)
  - [win32/thread.c:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fwin32%2Fthread.c&lang=ru#line-210)

  </details>

  Источник: [apr_portable.h:335](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_portable.h&lang=ru#line-335) · [Адаптер LMX: os.lm2:1400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-1400) · [apr_portable.h:338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_portable.h&lang=ru#line-338) · [Адаптер LMX: os.lm2:1400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-1400)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_c986fd177943dca4).

  **По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Поток выполнения](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%82%D0%BE%D0%BA_%D0%B2%D1%8B%D0%BF%D0%BE%D0%BB%D0%BD%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\os_thread_equal`](../../docs/core_catalog/bindings/os.lm2#L231)

  Сравните два идентификатора thread

  **Результат:** ненулевое значение, если два thread равны, ноль в противном случае

  **Форма вызова [`apr_os_thread_equal`](../../docs/core_catalog/bindings/os.lm2#L231):**

  ```lm2
  os\apr\os_thread_equal(input_tid1 input_tid2)
  ```

  <a id="worked-capi_fe3003a3f58e26b1"></a>
  **Пример на LMX · `apr_os_thread_equal`**

  Сверим ответ `os_thread_equal` с контрольным значением `expected` того же типа.

  ```lm2
  int: observed := os\apr\os_thread_equal(tid1 tid2)
  int: matches := observed = expected
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  <details>
  <summary>Реализация C — варианты исходников (5)</summary>

  - [beos/thread.c:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fbeos%2Fthread.c&lang=ru#line-117)
  - [netware/thread.c:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fnetware%2Fthread.c&lang=ru#line-147)
  - [os2/thread.c:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fos2%2Fthread.c&lang=ru#line-196)
  - [unix/thread.c:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Funix%2Fthread.c&lang=ru#line-196)
  - [win32/thread.c:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fwin32%2Fthread.c&lang=ru#line-271)

  </details>

  Источник: [apr_portable.h:340](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_portable.h&lang=ru#line-340) · [Адаптер LMX: os.lm2:222](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-222) · [apr_portable.h:346](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_portable.h&lang=ru#line-346) · [Адаптер LMX: os.lm2:222](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-222)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_fe3003a3f58e26b1).

  **По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Поток выполнения](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%82%D0%BE%D0%BA_%D0%B2%D1%8B%D0%BF%D0%BE%D0%BB%D0%BD%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\os_thread_get`](../../docs/core_catalog/bindings/os.lm2#L1192)

  преобразовать thread в type ОС из type APR.

  **Форма вызова [`apr_os_thread_get`](../../docs/core_catalog/bindings/os.lm2#L1192):**

  ```lm2
  os\apr\os_thread_get(input_thethd input_thd)
  ```

  <details>
  <summary>Реализация C — варианты исходников (5)</summary>

  - [beos/thread.c:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fbeos%2Fthread.c&lang=ru#line-177)
  - [netware/thread.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fnetware%2Fthread.c&lang=ru#line-211)
  - [os2/thread.c:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fos2%2Fthread.c&lang=ru#line-175)
  - [unix/thread.c:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Funix%2Fthread.c&lang=ru#line-279)
  - [win32/thread.c:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fwin32%2Fthread.c&lang=ru#line-230)

  </details>

  Источник: [apr_portable.h:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_portable.h&lang=ru#line-300) · [Адаптер LMX: os.lm2:1184](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-1184) · [apr_portable.h:305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_portable.h&lang=ru#line-305) · [Адаптер LMX: os.lm2:1184](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-1184)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_56457c4e03d0c586).

  **По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Поток выполнения](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%82%D0%BE%D0%BA_%D0%B2%D1%8B%D0%BF%D0%BE%D0%BB%D0%BD%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\os_thread_put`](../../docs/core_catalog/bindings/os.lm2#L1309)

  преобразовать thread из type, специфичного для ОС, в type APR.

  **Форма вызова [`apr_os_thread_put`](../../docs/core_catalog/bindings/os.lm2#L1309):**

  ```lm2
  os\apr\os_thread_put(input_thd input_thethd input_cont)
  ```

  <details>
  <summary>Реализация C — варианты исходников (5)</summary>

  - [beos/thread.c:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fbeos%2Fthread.c&lang=ru#line-183)
  - [netware/thread.c:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fnetware%2Fthread.c&lang=ru#line-221)
  - [os2/thread.c:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fos2%2Fthread.c&lang=ru#line-183)
  - [unix/thread.c:286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Funix%2Fthread.c&lang=ru#line-286)
  - [win32/thread.c:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fwin32%2Fthread.c&lang=ru#line-240)

  </details>

  Источник: [apr_portable.h:316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_portable.h&lang=ru#line-316) · [Адаптер LMX: os.lm2:1299](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-1299) · [apr_portable.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_portable.h&lang=ru#line-322) · [Адаптер LMX: os.lm2:1299](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-1299)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_7e833a27ba316837).

  **По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Поток выполнения](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%82%D0%BE%D0%BA_%D0%B2%D1%8B%D0%BF%D0%BE%D0%BB%D0%BD%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\os_threadkey_get`](../../docs/core_catalog/bindings/os.lm2#L654)

  преобразовать ключ частной memory thread в type, специфичный для ОС, из type APR.

  **Форма вызова [`apr_os_threadkey_get`](../../docs/core_catalog/bindings/os.lm2#L654):**

  ```lm2
  os\apr\os_threadkey_get(input_thekey input_key)
  ```

  <details>
  <summary>Реализация C — варианты исходников (5)</summary>

  - [beos/threadpriv.c:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fbeos%2Fthreadpriv.c&lang=ru#line-162)
  - [netware/threadpriv.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fnetware%2Fthreadpriv.c&lang=ru#line-82)
  - [os2/threadpriv.c:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fos2%2Fthreadpriv.c&lang=ru#line-69)
  - [unix/threadpriv.c:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Funix%2Fthreadpriv.c&lang=ru#line-93)
  - [win32/threadpriv.c:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fwin32%2Fthreadpriv.c&lang=ru#line-80)

  </details>

  Источник: [apr_portable.h:308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_portable.h&lang=ru#line-308) · [Адаптер LMX: os.lm2:646](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-646) · [apr_portable.h:313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_portable.h&lang=ru#line-313) · [Адаптер LMX: os.lm2:646](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-646)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_3aebe013c1f5ae7c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Поток выполнения](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%82%D0%BE%D0%BA_%D0%B2%D1%8B%D0%BF%D0%BE%D0%BB%D0%BD%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\os_threadkey_put`](../../docs/core_catalog/bindings/os.lm2#L1324)

  преобразовать ключ частной memory thread из type, специфичного для ОС, в type APR.

  **Форма вызова [`apr_os_threadkey_put`](../../docs/core_catalog/bindings/os.lm2#L1324):**

  ```lm2
  os\apr\os_threadkey_put(input_key input_thekey input_cont)
  ```

  <details>
  <summary>Реализация C — варианты исходников (5)</summary>

  - [beos/threadpriv.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fbeos%2Fthreadpriv.c&lang=ru#line-168)
  - [netware/threadpriv.c:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fnetware%2Fthreadpriv.c&lang=ru#line-89)
  - [os2/threadpriv.c:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fos2%2Fthreadpriv.c&lang=ru#line-75)
  - [unix/threadpriv.c:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Funix%2Fthreadpriv.c&lang=ru#line-100)
  - [win32/threadpriv.c:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fwin32%2Fthreadpriv.c&lang=ru#line-87)

  </details>

  Источник: [apr_portable.h:326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_portable.h&lang=ru#line-326) · [Адаптер LMX: os.lm2:1314](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-1314) · [apr_portable.h:332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_portable.h&lang=ru#line-332) · [Адаптер LMX: os.lm2:1314](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-1314)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_49cdbfa2a44f2147).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Поток выполнения](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%82%D0%BE%D0%BA_%D0%B2%D1%8B%D0%BF%D0%BE%D0%BB%D0%BD%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\os_uuid_get`](../../docs/core_catalog/bindings/os.lm2#L1568)

  Частное: модуль apr_uuid от apr-util, если он поддерживается платформой.

  **Форма вызова [`apr_os_uuid_get`](../../docs/core_catalog/bindings/os.lm2#L1568):**

  ```lm2
  os\apr\os_uuid_get(input_uuid_data)
  ```

  **Реализация C — варианты исходников:** [unix/rand.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmisc%2Funix%2Frand.c&lang=ru#line-79) · [unix/rand.c:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmisc%2Funix%2Frand.c&lang=ru#line-96) · [win32/rand.c:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmisc%2Fwin32%2Frand.c&lang=ru#line-53)

  Источник: [apr_portable.h:521](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_portable.h&lang=ru#line-521) · [Адаптер LMX: os.lm2:1562](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-1562) · [apr_portable.h:524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_portable.h&lang=ru#line-524) · [Адаптер LMX: os.lm2:1562](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-1562)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_07485b534ce4c6c1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

### Упорядоченное хранение и поиск

Skip list хранит элементы в заданном порядке сравнения и поддерживает поиск, вставку и удаление.

| Аргументы | Назначение и применение |
| --- | --- |
| `sl`, `data` | Skip list и добавляемый элемент либо ключ поиска/удаления. Сравнение элементов задаётся функциями списка. |
| `comp`, `func`, `XXX1`, `XXX2` | Функции сравнения. `XXX1/XXX2` задают дополнительный индекс; `func` в `find_compare` выбирает сравнение для поиска. |
| `iter` | Узел списка; поиск записывает найденный узел через `iter`, next/previous изменяют текущую позицию. `element/remove_node` получают сам узел. |
| `myfree` | Callback освобождения данных удаляемого элемента. |
| `mem`, `size` | Блок памяти и размер в байтах для выделения/освобождения через skip list. |
| `sl1`, `sl2` | Два списка для merge: элементы переходят в `sl1`, `sl2` становится пустым. |

- [`os\skiplist_add`](../../docs/core_catalog/bindings/os.lm2#L738)

  Добавьте элемент в список пропуска, используя существующую function сравнения, допускающую дубликаты. Если для списка пропуска не задана function сравнения, элемент не будет вставлен и будет возвращен NULL.

  **Форма вызова [`apr_skiplist_add`](../../docs/core_catalog/bindings/os.lm2#L738):**

  ```lm2
  os\apr\skiplist_add(input_sl input_data)
  ```

  **Реализация C:** [apr_skiplist.c:615](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftables%2Fapr_skiplist.c&lang=ru#line-615)

  Источник: [apr_skiplist.h:233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_skiplist.h&lang=ru#line-233) · [Адаптер LMX: os.lm2:729](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-729) · [apr_skiplist.h:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_skiplist.h&lang=ru#line-241) · [Адаптер LMX: os.lm2:729](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-729)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_fc2536677cfcbb5d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\skiplist_add_compare`](../../docs/core_catalog/bindings/os.lm2#L775)

  Добавьте элемент в список пропуска, используя указанную function сравнения, допускающую дубликаты.

  **Форма вызова [`apr_skiplist_add_compare`](../../docs/core_catalog/bindings/os.lm2#L775):**

  ```lm2
  os\apr\skiplist_add_compare(input_sl input_data input_comp)
  ```

  **Реализация C:** [apr_skiplist.c:606](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftables%2Fapr_skiplist.c&lang=ru#line-606)

  Источник: [apr_skiplist.h:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_skiplist.h&lang=ru#line-223) · [Адаптер LMX: os.lm2:765](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-765) · [apr_skiplist.h:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_skiplist.h&lang=ru#line-230) · [Адаптер LMX: os.lm2:765](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-765)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_df2b4e2888d2fcb5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\skiplist_add_index`](../../docs/core_catalog/bindings/os.lm2#L669)

  Установите в качестве function индексирования указанные function сравнения и перестройте index. Если index уже существует, он не будет заменен и function сравнения не будут изменены.

  **Форма вызова [`apr_skiplist_add_index`](../../docs/core_catalog/bindings/os.lm2#L669):**

  ```lm2
  os\apr\skiplist_add_index(input_sl input_XXX1 input_XXX2)
  ```

  **Реализация C:** [apr_skiplist.c:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftables%2Fapr_skiplist.c&lang=ru#line-271)

  Источник: [apr_skiplist.h:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_skiplist.h&lang=ru#line-112) · [Адаптер LMX: os.lm2:659](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-659) · [apr_skiplist.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_skiplist.h&lang=ru#line-122) · [Адаптер LMX: os.lm2:659](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-659)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_0bac282c926a8a72).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\skiplist_alloc`](../../docs/core_catalog/bindings/os.lm2#L962)

  Выделите memory, используя тот же механизм, что и для списка пропуска. Если для apr_skiplist_init() был предоставлен пул, memory будет выделена из пула или из списка свободных ресурсов, поддерживаемого списком пропуска. В противном случае memory будет выделена с использованием function heap стандартной библиотеки C.

  **Форма вызова [`apr_skiplist_alloc`](../../docs/core_catalog/bindings/os.lm2#L962):**

  ```lm2
  os\apr\skiplist_alloc(input_sl input_size)
  ```

  **Реализация C:** [apr_skiplist.c:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftables%2Fapr_skiplist.c&lang=ru#line-84)

  Источник: [apr_skiplist.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_skiplist.h&lang=ru#line-67) · [Адаптер LMX: os.lm2:952](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-952) · [apr_skiplist.h:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_skiplist.h&lang=ru#line-76) · [Адаптер LMX: os.lm2:952](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-952)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_24e99b44c16298b5).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\skiplist_element`](../../docs/core_catalog/bindings/os.lm2#L1520)

  Вернуть элемент узла списка пропуска

  **Форма вызова [`apr_skiplist_element`](../../docs/core_catalog/bindings/os.lm2#L1520):**

  ```lm2
  os\apr\skiplist_element(input_iter)
  ```

  **Реализация C:** [apr_skiplist.c:433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftables%2Fapr_skiplist.c&lang=ru#line-433)

  Источник: [apr_skiplist.h:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_skiplist.h&lang=ru#line-197) · [Адаптер LMX: os.lm2:1514](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-1514) · [apr_skiplist.h:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_skiplist.h&lang=ru#line-201) · [Адаптер LMX: os.lm2:1514](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-1514)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_ee80e28f8c4b5c15).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\skiplist_find`](../../docs/core_catalog/bindings/os.lm2#L869)

  Верните следующий соответствующий элемент в списке пропуска, используя текущую function сравнения.

  **Форма вызова [`apr_skiplist_find`](../../docs/core_catalog/bindings/os.lm2#L869):**

  ```lm2
  os\apr\skiplist_find(input_sl input_data input_iter)
  ```

  **Реализация C:** [apr_skiplist.c:388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftables%2Fapr_skiplist.c&lang=ru#line-388)

  Источник: [apr_skiplist.h:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_skiplist.h&lang=ru#line-145) · [Адаптер LMX: os.lm2:859](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-859) · [apr_skiplist.h:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_skiplist.h&lang=ru#line-153) · [Адаптер LMX: os.lm2:859](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-859)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_f869fdb583a2d3b1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\skiplist_find_compare`](../../docs/core_catalog/bindings/os.lm2#L910)

  Верните следующий соответствующий элемент в списке пропуска, используя указанную function сравнения.

  **Форма вызова [`apr_skiplist_find_compare`](../../docs/core_catalog/bindings/os.lm2#L910):**

  ```lm2
  os\apr\skiplist_find_compare(input_sl input_data input_iter input_func)
  ```

  **Реализация C:** [apr_skiplist.c:381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftables%2Fapr_skiplist.c&lang=ru#line-381)

  Источник: [apr_skiplist.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_skiplist.h&lang=ru#line-131) · [Адаптер LMX: os.lm2:898](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-898) · [apr_skiplist.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_skiplist.h&lang=ru#line-140) · [Адаптер LMX: os.lm2:898](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-898)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_817768bcb84df6eb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\skiplist_free`](../../docs/core_catalog/bindings/os.lm2#L760)

  Освободите memory, используя тот же механизм, что и список пропуска. Если для apr_skiplist_init() был предоставлен пул, memory будет добавлена ​​в свободный список, поддерживаемый списком пропуска, и будет доступна для операций в списке пропуска или для других вызовов apr_skiplist_alloc(). В противном случае memory будет освобождена с помощью function heap стандартной библиотеки C.

  **Форма вызова [`apr_skiplist_free`](../../docs/core_catalog/bindings/os.lm2#L760):**

  ```lm2
  os\apr\skiplist_free(input_sl input_mem)
  ```

  **Реализация C:** [apr_skiplist.c:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftables%2Fapr_skiplist.c&lang=ru#line-132)

  Источник: [apr_skiplist.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_skiplist.h&lang=ru#line-78) · [Адаптер LMX: os.lm2:750](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-750) · [apr_skiplist.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_skiplist.h&lang=ru#line-88) · [Адаптер LMX: os.lm2:750](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-750)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_cb8814c0e4c1d123).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\skiplist_getlist`](../../docs/core_catalog/bindings/os.lm2#L1509)

  Возвращает список, поддерживаемый абстракцией списка пропуска.

  **Форма вызова [`apr_skiplist_getlist`](../../docs/core_catalog/bindings/os.lm2#L1509):**

  ```lm2
  os\apr\skiplist_getlist(input_sl)
  ```

  **Реализация C:** [apr_skiplist.c:407](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftables%2Fapr_skiplist.c&lang=ru#line-407)

  Источник: [apr_skiplist.h:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_skiplist.h&lang=ru#line-125) · [Адаптер LMX: os.lm2:1503](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-1503) · [apr_skiplist.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_skiplist.h&lang=ru#line-129) · [Адаптер LMX: os.lm2:1503](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-1503)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_5e3d2b0d4304015e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\skiplist_height`](../../docs/core_catalog/bindings/os.lm2#L1541)

  Возвращает высоту списка (количество путей пропуска) в O(1).

  **Форма вызова [`apr_skiplist_height`](../../docs/core_catalog/bindings/os.lm2#L1541):**

  ```lm2
  os\apr\skiplist_height(input_sl)
  ```

  **Реализация C:** [apr_skiplist.c:805](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftables%2Fapr_skiplist.c&lang=ru#line-805)

  Источник: [apr_skiplist.h:340](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_skiplist.h&lang=ru#line-340) · [Адаптер LMX: os.lm2:1535](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-1535) · [apr_skiplist.h:344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_skiplist.h&lang=ru#line-344) · [Адаптер LMX: os.lm2:1535](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-1535)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_5c8b710c41614701).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\skiplist_insert`](../../docs/core_catalog/bindings/os.lm2#L746)

  Вставить элемент в skip list, если такого элемента в нём ещё нет, используя существующую function сравнения. Если function сравнения для списка не задана, элемент не вставляется и возвращается NULL.

  **Форма вызова [`apr_skiplist_insert`](../../docs/core_catalog/bindings/os.lm2#L746):**

  ```lm2
  os\apr\skiplist_insert(input_sl input_data)
  ```

  **Реализация C:** [apr_skiplist.c:601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftables%2Fapr_skiplist.c&lang=ru#line-601)

  Источник: [apr_skiplist.h:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_skiplist.h&lang=ru#line-213) · [Адаптер LMX: os.lm2:729](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-729) · [apr_skiplist.h:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_skiplist.h&lang=ru#line-221) · [Адаптер LMX: os.lm2:729](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-729)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_6a9b950114caf5c0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\skiplist_insert_compare`](../../docs/core_catalog/bindings/os.lm2#L783)

  Вставьте элемент в список пропуска, используя указанную function сравнения, если он еще не существует.

  **Форма вызова [`apr_skiplist_insert_compare`](../../docs/core_catalog/bindings/os.lm2#L783):**

  ```lm2
  os\apr\skiplist_insert_compare(input_sl input_data input_comp)
  ```

  **Реализация C:** [apr_skiplist.c:592](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftables%2Fapr_skiplist.c&lang=ru#line-592)

  Источник: [apr_skiplist.h:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_skiplist.h&lang=ru#line-203) · [Адаптер LMX: os.lm2:765](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-765) · [apr_skiplist.h:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_skiplist.h&lang=ru#line-210) · [Адаптер LMX: os.lm2:765](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-765)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_620e1ef06441c747).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\skiplist_last`](../../docs/core_catalog/bindings/os.lm2#L877)

  Верните последний соответствующий элемент в списке пропуска, используя текущую function сравнения.

  **Форма вызова [`apr_skiplist_last`](../../docs/core_catalog/bindings/os.lm2#L877):**

  ```lm2
  os\apr\skiplist_last(input_sl input_data input_iter)
  ```

  **Реализация C:** [apr_skiplist.c:400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftables%2Fapr_skiplist.c&lang=ru#line-400)

  Источник: [apr_skiplist.h:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_skiplist.h&lang=ru#line-168) · [Адаптер LMX: os.lm2:859](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-859) · [apr_skiplist.h:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_skiplist.h&lang=ru#line-176) · [Адаптер LMX: os.lm2:859](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-859)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_92d72ea72b5439b8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\skiplist_last_compare`](../../docs/core_catalog/bindings/os.lm2#L894)

  Верните последний соответствующий элемент в списке пропуска, используя указанную function сравнения.

  **Форма вызова [`apr_skiplist_last_compare`](../../docs/core_catalog/bindings/os.lm2#L894):**

  ```lm2
  os\apr\skiplist_last_compare(input_sl input_data input_iter input_comp)
  ```

  **Реализация C:** [apr_skiplist.c:393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftables%2Fapr_skiplist.c&lang=ru#line-393)

  Источник: [apr_skiplist.h:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_skiplist.h&lang=ru#line-155) · [Адаптер LMX: os.lm2:882](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-882) · [apr_skiplist.h:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_skiplist.h&lang=ru#line-164) · [Адаптер LMX: os.lm2:882](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-882)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_80a7b3bf158061a3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\skiplist_merge`](../../docs/core_catalog/bindings/os.lm2#L1488)

  Объедините два списка пропуска. XXX SEMANTICS

  **Форма вызова [`apr_skiplist_merge`](../../docs/core_catalog/bindings/os.lm2#L1488):**

  ```lm2
  os\apr\skiplist_merge(input_sl1 input_sl2)
  ```

  **Реализация C:** [apr_skiplist.c:839](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftables%2Fapr_skiplist.c&lang=ru#line-839)

  Источник: [apr_skiplist.h:368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_skiplist.h&lang=ru#line-368) · [Адаптер LMX: os.lm2:1480](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-1480) · [apr_skiplist.h:373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_skiplist.h&lang=ru#line-373) · [Адаптер LMX: os.lm2:1480](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-1480)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_64102e55fd811d81).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\skiplist_next`](../../docs/core_catalog/bindings/os.lm2#L939)

  Возвращает следующий элемент в списке пропуска. Если iter указывает на значение NULL при записи, будет возвращен NULL.

  **Форма вызова [`apr_skiplist_next`](../../docs/core_catalog/bindings/os.lm2#L939):**

  ```lm2
  os\apr\skiplist_next(input_sl input_iter)
  ```

  **Реализация C:** [apr_skiplist.c:415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftables%2Fapr_skiplist.c&lang=ru#line-415)

  Источник: [apr_skiplist.h:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_skiplist.h&lang=ru#line-179) · [Адаптер LMX: os.lm2:930](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-930) · [apr_skiplist.h:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_skiplist.h&lang=ru#line-186) · [Адаптер LMX: os.lm2:930](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-930)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_f648c139ab3a4f71).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\skiplist_peek`](../../docs/core_catalog/bindings/os.lm2#L1499)

  Верните первый элемент в списке пропуска, оставив элемент в списке пропуска. NULL будет возвращен, если элементов нет.

  **Форма вызова [`apr_skiplist_peek`](../../docs/core_catalog/bindings/os.lm2#L1499):**

  ```lm2
  os\apr\skiplist_peek(input_sl)
  ```

  **Реализация C:** [apr_skiplist.c:790](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftables%2Fapr_skiplist.c&lang=ru#line-790)

  Источник: [apr_skiplist.h:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_skiplist.h&lang=ru#line-327) · [Адаптер LMX: os.lm2:1492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-1492) · [apr_skiplist.h:332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_skiplist.h&lang=ru#line-332) · [Адаптер LMX: os.lm2:1492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-1492)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_51fba7ba690bfc8a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\skiplist_pop`](../../docs/core_catalog/bindings/os.lm2#L692)

  Возвращает первый элемент в списке пропуска, удаляя элемент из списка пропуска. NULL будет возвращен, если элементов нет.

  **Форма вызова [`apr_skiplist_pop`](../../docs/core_catalog/bindings/os.lm2#L692):**

  ```lm2
  os\apr\skiplist_pop(input_sl input_myfree)
  ```

  **Реализация C:** [apr_skiplist.c:778](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftables%2Fapr_skiplist.c&lang=ru#line-778)

  Источник: [apr_skiplist.h:319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_skiplist.h&lang=ru#line-319) · [Адаптер LMX: os.lm2:683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-683) · [apr_skiplist.h:325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_skiplist.h&lang=ru#line-325) · [Адаптер LMX: os.lm2:683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-683)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_043797c40684c978).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\skiplist_preheight`](../../docs/core_catalog/bindings/os.lm2#L1547)

  Возвращает предопределенную максимальную высоту списка пропуска.

  **Форма вызова [`apr_skiplist_preheight`](../../docs/core_catalog/bindings/os.lm2#L1547):**

  ```lm2
  os\apr\skiplist_preheight(input_sl)
  ```

  **Реализация C:** [apr_skiplist.c:810](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftables%2Fapr_skiplist.c&lang=ru#line-810)

  Источник: [apr_skiplist.h:346](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_skiplist.h&lang=ru#line-346) · [Адаптер LMX: os.lm2:1535](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-1535) · [apr_skiplist.h:350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_skiplist.h&lang=ru#line-350) · [Адаптер LMX: os.lm2:1535](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-1535)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_2c93d4ebb5b045b7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\skiplist_previous`](../../docs/core_catalog/bindings/os.lm2#L947)

  Вернуть предыдущий элемент в списке пропуска. Если iter указывает на значение NULL при записи, будет возвращен NULL.

  **Форма вызова [`apr_skiplist_previous`](../../docs/core_catalog/bindings/os.lm2#L947):**

  ```lm2
  os\apr\skiplist_previous(input_sl input_iter)
  ```

  **Реализация C:** [apr_skiplist.c:424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftables%2Fapr_skiplist.c&lang=ru#line-424)

  Источник: [apr_skiplist.h:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_skiplist.h&lang=ru#line-188) · [Адаптер LMX: os.lm2:930](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-930) · [apr_skiplist.h:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_skiplist.h&lang=ru#line-195) · [Адаптер LMX: os.lm2:930](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-930)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_fe42934ba09fcd6c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\skiplist_remove`](../../docs/core_catalog/bindings/os.lm2#L801)

  Удалите элемент из списка пропуска, используя существующую function сравнения для поиска элемента. В случае дубликатов первая запись будет удалена. Если элемент не найден, будет возвращен 0. В противном случае будет возвращен heightXXX. Если для списка пропуска не задана function сравнения, элемент не будет удален и будет возвращен 0.

  **Форма вызова [`apr_skiplist_remove`](../../docs/core_catalog/bindings/os.lm2#L801):**

  ```lm2
  os\apr\skiplist_remove(input_sl input_data input_myfree)
  ```

  **Реализация C:** [apr_skiplist.c:746](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftables%2Fapr_skiplist.c&lang=ru#line-746)

  Источник: [apr_skiplist.h:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_skiplist.h&lang=ru#line-292) · [Адаптер LMX: os.lm2:788](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-788) · [apr_skiplist.h:303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_skiplist.h&lang=ru#line-303) · [Адаптер LMX: os.lm2:788](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-788)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_2c834201de754cbc).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\skiplist_remove_all`](../../docs/core_catalog/bindings/os.lm2#L710)

  Удалите все элементы из списка пропуска.

  **Форма вызова [`apr_skiplist_remove_all`](../../docs/core_catalog/bindings/os.lm2#L710):**

  ```lm2
  os\apr\skiplist_remove_all(input_sl input_myfree)
  ```

  **Реализация C:** [apr_skiplist.c:751](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftables%2Fapr_skiplist.c&lang=ru#line-751)

  Источник: [apr_skiplist.h:305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_skiplist.h&lang=ru#line-305) · [Адаптер LMX: os.lm2:696](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-696) · [apr_skiplist.h:310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_skiplist.h&lang=ru#line-310) · [Адаптер LMX: os.lm2:696](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-696)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_c00c04170f05d87a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\skiplist_remove_compare`](../../docs/core_catalog/bindings/os.lm2#L836)

  Удалите элемент из списка пропуска, используя указанную function сравнения для поиска элемента. В случае дубликатов первая запись будет удалена. Если элемент не найден, будет возвращен 0. В противном случае будет возвращен heightXXX.

  **Форма вызова [`apr_skiplist_remove_compare`](../../docs/core_catalog/bindings/os.lm2#L836):**

  ```lm2
  os\apr\skiplist_remove_compare(input_sl input_data input_myfree input_comp)
  ```

  **Реализация C:** [apr_skiplist.c:717](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftables%2Fapr_skiplist.c&lang=ru#line-717)

  Источник: [apr_skiplist.h:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_skiplist.h&lang=ru#line-279) · [Адаптер LMX: os.lm2:822](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-822) · [apr_skiplist.h:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_skiplist.h&lang=ru#line-289) · [Адаптер LMX: os.lm2:822](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-822)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_50c47cb3e95e2f9a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\skiplist_remove_node`](../../docs/core_catalog/bindings/os.lm2#L925)

  Удалить узел из списка пропуска.

  **Форма вызова [`apr_skiplist_remove_node`](../../docs/core_catalog/bindings/os.lm2#L925):**

  ```lm2
  os\apr\skiplist_remove_node(input_sl input_iter input_myfree)
  ```

  **Реализация C:** [apr_skiplist.c:700](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftables%2Fapr_skiplist.c&lang=ru#line-700)

  Источник: [apr_skiplist.h:269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_skiplist.h&lang=ru#line-269) · [Адаптер LMX: os.lm2:915](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-915) · [apr_skiplist.h:275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_skiplist.h&lang=ru#line-275) · [Адаптер LMX: os.lm2:915](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-915)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_801e2b4b717d26fa).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\skiplist_replace`](../../docs/core_catalog/bindings/os.lm2#L817)

  Добавьте элемент в список пропуска, используя существующую function сравнения, удалив существующие дубликаты. Если для списка пропуска не задана function сравнения, элемент не будет вставлен, не будет заменен и будет возвращен NULL.

  **Форма вызова [`apr_skiplist_replace`](../../docs/core_catalog/bindings/os.lm2#L817):**

  ```lm2
  os\apr\skiplist_replace(input_sl input_data input_myfree)
  ```

  **Реализация C:** [apr_skiplist.c:630](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftables%2Fapr_skiplist.c&lang=ru#line-630)

  Источник: [apr_skiplist.h:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_skiplist.h&lang=ru#line-257) · [Адаптер LMX: os.lm2:805](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-805) · [apr_skiplist.h:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_skiplist.h&lang=ru#line-266) · [Адаптер LMX: os.lm2:805](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-805)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_7ffec6ccde8ab614).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\skiplist_replace_compare`](../../docs/core_catalog/bindings/os.lm2#L854)

  Добавьте элемент в список пропуска, используя указанную function сравнения, удалив существующие дубликаты. Если для списка пропуска не задана function сравнения, элемент не будет вставлен, не будет заменен и будет возвращен NULL.

  **Форма вызова [`apr_skiplist_replace_compare`](../../docs/core_catalog/bindings/os.lm2#L854):**

  ```lm2
  os\apr\skiplist_replace_compare(input_sl input_data input_myfree input_comp)
  ```

  **Реализация C:** [apr_skiplist.c:620](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftables%2Fapr_skiplist.c&lang=ru#line-620)

  Источник: [apr_skiplist.h:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_skiplist.h&lang=ru#line-243) · [Адаптер LMX: os.lm2:840](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-840) · [apr_skiplist.h:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_skiplist.h&lang=ru#line-253) · [Адаптер LMX: os.lm2:840](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-840)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_b18dff08a1e78bca).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\skiplist_size`](../../docs/core_catalog/bindings/os.lm2#L1557)

  Возвращает размер списка (количество элементов) в O(1).

  **Форма вызова [`apr_skiplist_size`](../../docs/core_catalog/bindings/os.lm2#L1557):**

  ```lm2
  os\apr\skiplist_size(input_sl)
  ```

  <a id="worked-capi_22aaadfb0d4800eb"></a>
  **Пример на LMX · `apr_skiplist_size`**

  Сравним результат `skiplist_size` с порогом 16, включая саму границу.

  ```lm2
  size_t: measured := os\apr\skiplist_size(sl)
  int: atLeast16 := measured >= 16
  ```

  При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

  **Реализация C:** [apr_skiplist.c:800](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftables%2Fapr_skiplist.c&lang=ru#line-800)

  Источник: [apr_skiplist.h:334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_skiplist.h&lang=ru#line-334) · [Адаптер LMX: os.lm2:1551](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-1551) · [apr_skiplist.h:338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_skiplist.h&lang=ru#line-338) · [Адаптер LMX: os.lm2:1551](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-1551)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_22aaadfb0d4800eb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

### Символы, строки и преобразования

Вспомогательные функции сравнивают и преобразуют текстовые значения.

| Аргументы | Назначение и применение |
| --- | --- |
| `str`, `string`, `c`, `value`, `base` | Character helpers получают код символа; first/last occurrence ищет `c` в `str`. Integer-to-`string` получает число и систему счисления `base`. |
| `buffer`, `len` | UCS-2 → UTF-8 пишет `buffer` с заданной ёмкость в байтах `len`. |
| `a`, `b`, `n` | Case-insensitive compare получает две строки; `n` ограничивает сравнение первыми `n` байтами. |

- [`os\char_first_occurence`](../../docs/core_catalog/bindings/os.lm2#L2363)

  **Форма вызова [`gb_char_first_occurence`](../../docs/core_catalog/bindings/os.lm2#L2363):**

  ```lm2
  os\gb\char_first_occurence(input_str input_c)
  ```

  **Реализация в заголовке:** [gb.h:6260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6260) · [Адаптер LMX: os.lm2:2356](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2356)

  Источник: [gb.h:1381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1381) · [Адаптер LMX: os.lm2:2356](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2356)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_0a3ec27a5f0de4c9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1381 (gb: gb_char_first_occurence)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1381) · [Адаптер LMX: os.lm2:2356](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2356)

- [`os\char_is_alpha`](../../docs/core_catalog/bindings/os.lm2#L2038)

  **Форма вызова [`gb_char_is_alpha`](../../docs/core_catalog/bindings/os.lm2#L2038):**

  ```lm2
  os\gb\char_is_alpha(input_c)
  ```

  **Реализация в заголовке:** [gb.h:6040](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6040) · [Адаптер LMX: os.lm2:2033](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2033)

  Источник: [gb.h:1357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1357) · [Адаптер LMX: os.lm2:2033](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2033)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_79d4dc89deacd6e8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1357 (gb: gb_char_is_alpha)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1357) · [Адаптер LMX: os.lm2:2033](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2033)

- [`os\char_is_alphanumeric`](../../docs/core_catalog/bindings/os.lm2#L2043)

  **Форма вызова [`gb_char_is_alphanumeric`](../../docs/core_catalog/bindings/os.lm2#L2043):**

  ```lm2
  os\gb\char_is_alphanumeric(input_c)
  ```

  <a id="worked-capi_b9545684c2539ab4"></a>
  **Пример на LMX · `gb_char_is_alphanumeric`**

  Соберём входные данные для `char_is_alphanumeric` в одном описании метода.

  ```lm2
  ReadCharIsAlphanumeric:
      char: c
      return: os\gb\b32
      run:
          return: os\gb\char_is_alphanumeric(c)
  ```

  При вызове `run` получим значение типа `b32`. Его можно передать следующему методу с таким же типом входа.

  **Реализация в заголовке:** [gb.h:6047](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6047) · [Адаптер LMX: os.lm2:2033](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2033)

  Источник: [gb.h:1358](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1358) · [Адаптер LMX: os.lm2:2033](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2033)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_b9545684c2539ab4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1358 (gb: gb_char_is_alphanumeric)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1358) · [Адаптер LMX: os.lm2:2033](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2033)

- [`os\char_is_digit`](../../docs/core_catalog/bindings/os.lm2#L2048)

  **Форма вызова [`gb_char_is_digit`](../../docs/core_catalog/bindings/os.lm2#L2048):**

  ```lm2
  os\gb\char_is_digit(input_c)
  ```

  **Реализация в заголовке:** [gb.h:6026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6026) · [Адаптер LMX: os.lm2:2033](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2033)

  Источник: [gb.h:1355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1355) · [Адаптер LMX: os.lm2:2033](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2033)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_90e1c678f2d290b2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1355 (gb: gb_char_is_digit)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1355) · [Адаптер LMX: os.lm2:2033](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2033)

- [`os\char_is_hex_digit`](../../docs/core_catalog/bindings/os.lm2#L2053)

  **Форма вызова [`gb_char_is_hex_digit`](../../docs/core_catalog/bindings/os.lm2#L2053):**

  ```lm2
  os\gb\char_is_hex_digit(input_c)
  ```

  **Реализация в заголовке:** [gb.h:6032](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6032) · [Адаптер LMX: os.lm2:2033](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2033)

  Источник: [gb.h:1356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1356) · [Адаптер LMX: os.lm2:2033](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2033)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_8d0622a2860cb52c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1356 (gb: gb_char_is_hex_digit)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1356) · [Адаптер LMX: os.lm2:2033](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2033)

- [`os\char_is_space`](../../docs/core_catalog/bindings/os.lm2#L2058)

  **Форма вызова [`gb_char_is_space`](../../docs/core_catalog/bindings/os.lm2#L2058):**

  ```lm2
  os\gb\char_is_space(input_c)
  ```

  **Реализация в заголовке:** [gb.h:6015](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6015) · [Адаптер LMX: os.lm2:2033](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2033)

  Источник: [gb.h:1354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1354) · [Адаптер LMX: os.lm2:2033](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2033)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_753a3e0d92b56f2c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1354 (gb: gb_char_is_space)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1354) · [Адаптер LMX: os.lm2:2033](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2033)

- [`os\char_last_occurence`](../../docs/core_catalog/bindings/os.lm2#L2369)

  **Форма вызова [`gb_char_last_occurence`](../../docs/core_catalog/bindings/os.lm2#L2369):**

  ```lm2
  os\gb\char_last_occurence(input_str input_c)
  ```

  **Реализация в заголовке:** [gb.h:6271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6271) · [Адаптер LMX: os.lm2:2356](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2356)

  Источник: [gb.h:1382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1382) · [Адаптер LMX: os.lm2:2356](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2356)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_fe1614ca8209e761).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1382 (gb: gb_char_last_occurence)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1382) · [Адаптер LMX: os.lm2:2356](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2356)

- [`os\char_to_lower`](../../docs/core_catalog/bindings/os.lm2#L2024)

  /////////////////////////////////////////////////////////////

  **Форма вызова [`gb_char_to_lower`](../../docs/core_catalog/bindings/os.lm2#L2024):**

  ```lm2
  os\gb\char_to_lower(input_c)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Символьные function

  </details>

  **Реализация в заголовке:** [gb.h:6003](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6003) · [Адаптер LMX: os.lm2:2018](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2018)

  Источник: [gb.h:1346](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1346) · [Адаптер LMX: os.lm2:2018](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2018) · [gb.h:1352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1352) · [Адаптер LMX: os.lm2:2018](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2018)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_c74dca6e262e96e0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1352 (gb: gb_char_to_lower)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1352) · [Адаптер LMX: os.lm2:2018](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2018)

- [`os\char_to_upper`](../../docs/core_catalog/bindings/os.lm2#L2029)

  **Форма вызова [`gb_char_to_upper`](../../docs/core_catalog/bindings/os.lm2#L2029):**

  ```lm2
  os\gb\char_to_upper(input_c)
  ```

  **Реализация в заголовке:** [gb.h:6009](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6009) · [Адаптер LMX: os.lm2:2018](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2018)

  Источник: [gb.h:1353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1353) · [Адаптер LMX: os.lm2:2018](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2018)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_44b76cc98929ab3d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1353 (gb: gb_char_to_upper)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1353) · [Адаптер LMX: os.lm2:2018](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2018)

- [`os\digit_to_int`](../../docs/core_catalog/bindings/os.lm2#L2067)

  **Форма вызова [`gb_digit_to_int`](../../docs/core_catalog/bindings/os.lm2#L2067):**

  ```lm2
  os\gb\digit_to_int(input_c)
  ```

  **Реализация в заголовке:** [gb.h:6051](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6051) · [Адаптер LMX: os.lm2:2062](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2062)

  Источник: [gb.h:1359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1359) · [Адаптер LMX: os.lm2:2062](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2062)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_897f8836c285c580).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1359 (gb: gb_digit_to_int)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1359) · [Адаптер LMX: os.lm2:2062](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2062)

- [`os\hex_digit_to_int`](../../docs/core_catalog/bindings/os.lm2#L2072)

  **Форма вызова [`gb_hex_digit_to_int`](../../docs/core_catalog/bindings/os.lm2#L2072):**

  ```lm2
  os\gb\hex_digit_to_int(input_c)
  ```

  **Реализация в заголовке:** [gb.h:6055](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6055) · [Адаптер LMX: os.lm2:2062](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2062)

  Источник: [gb.h:1360](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1360) · [Адаптер LMX: os.lm2:2062](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2062)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_be538fc6bd3a4758).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1360 (gb: gb_hex_digit_to_int)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1360) · [Адаптер LMX: os.lm2:2062](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2062)

- [`os\i64_to_str`](../../docs/core_catalog/bindings/os.lm2#L2464)

  **Форма вызова [`gb_i64_to_str`](../../docs/core_catalog/bindings/os.lm2#L2464):**

  ```lm2
  os\gb\i64_to_str(input_value input_string input_base)
  ```

  **Реализация в заголовке:** [gb.h:6403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6403) · [Адаптер LMX: os.lm2:2456](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2456)

  Источник: [gb.h:1392](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1392) · [Адаптер LMX: os.lm2:2456](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2456)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_390abbf68a7bc06a).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1392 (gb: gb_i64_to_str)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1392) · [Адаптер LMX: os.lm2:2456](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2456)

- [`os\u64_to_str`](../../docs/core_catalog/bindings/os.lm2#L2786)

  **Форма вызова [`gb_u64_to_str`](../../docs/core_catalog/bindings/os.lm2#L2786):**

  ```lm2
  os\gb\u64_to_str(input_value input_string input_base)
  ```

  **Реализация в заголовке:** [gb.h:6429](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6429) · [Адаптер LMX: os.lm2:2778](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2778)

  Источник: [gb.h:1393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1393) · [Адаптер LMX: os.lm2:2778](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2778)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_fd31bd3085212627).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1393 (gb: gb_u64_to_str)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1393) · [Адаптер LMX: os.lm2:2778](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2778)

- [`os\ucs2_to_utf8`](../../docs/core_catalog/bindings/os.lm2#L2773)

  **Форма вызова [`gb_ucs2_to_utf8`](../../docs/core_catalog/bindings/os.lm2#L2773):**

  ```lm2
  os\gb\ucs2_to_utf8(input_buffer input_len input_str)
  ```

  **Реализация в заголовке:** [gb.h:6810](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6810) · [Адаптер LMX: os.lm2:2764](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2764)

  Источник: [gb.h:1408](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1408) · [Адаптер LMX: os.lm2:2764](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2764)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_e830254c2dc3628b).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1408 (gb: gb_ucs2_to_utf8)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1408) · [Адаптер LMX: os.lm2:2764](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2764)

- [`os\ucs2_to_utf8_buf`](../../docs/core_catalog/bindings/os.lm2#L2933)

  **Форма вызова [`gb_ucs2_to_utf8_buf`](../../docs/core_catalog/bindings/os.lm2#L2933):**

  ```lm2
  os\gb\ucs2_to_utf8_buf(input_str)
  ```

  **Реализация в заголовке:** [gb.h:6854](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6854) · [Адаптер LMX: os.lm2:2928](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2928)

  Источник: [gb.h:1410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1410) · [Адаптер LMX: os.lm2:2928](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2928)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_17c6a93c9c3793df).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1410 (gb: gb_ucs2_to_utf8_buf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1410) · [Адаптер LMX: os.lm2:2928](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2928)

- [`os\strcasecmp`](../../docs/core_catalog/bindings/os.lm2#L429)

  Пара прототипов function на случай, если на какой-то платформе их нет.

  **Форма вызова [`strcasecmp`](../../docs/core_catalog/bindings/os.lm2#L429):**

  ```lm2
  os\apr\strcasecmp(input_a input_b)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Следующие две процедуры были пожертвованы Андреасом Фогелем для SVR4.

  </details>

  **Реализация C:** [apr_cpystrn.c:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fstrings%2Fapr_cpystrn.c&lang=ru#line-248)

  Источник: [apr_cpystrn.c:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fstrings%2Fapr_cpystrn.c&lang=ru#line-246) · [apr_general.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_general.h&lang=ru#line-121) · [Адаптер LMX: os.lm2:421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-421)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_bb9748c98bd1db26).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\strncasecmp`](../../docs/core_catalog/bindings/os.lm2#L473)

  **Форма вызова [`strncasecmp`](../../docs/core_catalog/bindings/os.lm2#L473):**

  ```lm2
  os\apr\strncasecmp(input_a input_b input_n)
  ```

  **Реализация C:** [apr_cpystrn.c:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fstrings%2Fapr_cpystrn.c&lang=ru#line-267)

  Источник: [apr_general.h:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_general.h&lang=ru#line-133) · [Адаптер LMX: os.lm2:464](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-464)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_2fdef6af28758033).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

<a id="example-capi_c74dca6e262e96e0"></a>
#### Пример на LMX · `gb_char_to_lower`

В кодировке ASCII прописная буква A имеет код 65. Переведём её в нижний регистр.

```lm2
LowercaseLetter:
    return: char
    run:
        char: code := 65
        return: os\gb\char_to_lower(code)
```

Получим код 97, то есть букву a. Этот приём подходит для одиночных букв ASCII.

[`gb_char_to_lower`](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_c74dca6e262e96e0) · [Исходные данные](../../docs/core_catalog/bindings/bundles_extra_gb.help.lm2#L48) · [Проверка вызова](../../docs/core_catalog/bindings/bundles_extra_gb.help.lm2#L61)

**Практические примеры**

- [Нарастить строку с принадлежащей ей памятью](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#scenario-more_systems_gb_string_growth)

### Выделение и изменение размера

Выделение задаёт размер блока; изменение размера учитывает допустимый способ сохранения его содержимого.

| Аргументы | Назначение и применение |
| --- | --- |
| `s`, `arena`, `tmp_mem` | Scratch memory или `arena` выбирает источник временной памяти; begin возвращает checkpoint `tmp_mem`, end освобождает созданное после него. |
| `allocator_data`, `type`, `size`, `alignment`, `old_memory`, `old_size`, `flags` | Allocator callback получает тип операции, размер и выравнивание в байтах и прежний участок для resize. |
| `addr`, `vm`, `ptr` | `vm` alloc/free получает желаемый адрес/описание отображения; scratch is_in_use проверяет принадлежность `ptr` активной scratch allocation. |

- [`os\scratch_allocator`](../../docs/core_catalog/bindings/os.lm2#L2923)

  type распределения: выделить, бесплатно, free_all, изменить размер.

  **Форма вызова [`gb_scratch_allocator`](../../docs/core_catalog/bindings/os.lm2#L2923):**

  ```lm2
  os\gb\scratch_allocator(input_s)
  ```

  <a id="worked-capi_9ae8f54c876bbf9a"></a>
  **Пример на LMX · `gb_scratch_allocator`**

  Соберём входные данные для `scratch_allocator` в одном описании метода.

  ```lm2
  ReadScratchAllocator:
      @os\gb\gbScratchMemory: s
      return: os\gb\gbAllocator
      run:
          return: os\gb\scratch_allocator(s)
  ```

  При вызове `run` получим значение типа `gbAllocator`. Его можно передать следующему методу с таким же типом входа.

  **Реализация в заголовке:** [gb.h:5715](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-5715) · [Адаптер LMX: os.lm2:2916](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2916)

  Источник: [gb.h:1287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1287) · [Адаптер LMX: os.lm2:2916](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2916) · [gb.h:1288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1288) · [Адаптер LMX: os.lm2:2916](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2916)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_9ae8f54c876bbf9a).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1288 (gb: gb_scratch_allocator)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1288) · [Адаптер LMX: os.lm2:2916](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2916)

- [`os\scratch_allocator_proc`](../../docs/core_catalog/bindings/os.lm2#L2486)

  **Форма вызова [`gb_scratch_allocator_proc`](../../docs/core_catalog/bindings/os.lm2#L2486):**

  ```lm2
  os\gb\scratch_allocator_proc(input_allocator_data input_type input_size input_alignment input_old_memory input_old_size input_flags)
  ```

  Источник: [gb.h:1289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1289) · [Адаптер LMX: os.lm2:2469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2469)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_816fd9b4a53d7376).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1289 (gb: gb_scratch_allocator_proc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1289) · [Адаптер LMX: os.lm2:2469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2469)

- [`os\scratch_memory_is_in_use`](../../docs/core_catalog/bindings/os.lm2#L2733)

  **Форма вызова [`gb_scratch_memory_is_in_use`](../../docs/core_catalog/bindings/os.lm2#L2733):**

  ```lm2
  os\gb\scratch_memory_is_in_use(input_s input_ptr)
  ```

  **Реализация в заголовке:** [gb.h:5707](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-5707) · [Адаптер LMX: os.lm2:2725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2725)

  Источник: [gb.h:1284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1284) · [Адаптер LMX: os.lm2:2725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2725)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_32dfc451a0b98b17).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1284 (gb: gb_scratch_memory_is_in_use)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1284) · [Адаптер LMX: os.lm2:2725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2725)

- [`os\temp_arena_memory_begin`](../../docs/core_catalog/bindings/os.lm2#L2863)

  **Форма вызова [`gb_temp_arena_memory_begin`](../../docs/core_catalog/bindings/os.lm2#L2863):**

  ```lm2
  os\gb\temp_arena_memory_begin(input_arena)
  ```

  **Реализация в заголовке:** [gb.h:5410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-5410) · [Адаптер LMX: os.lm2:2858](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2858)

  Источник: [gb.h:1187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1187) · [Адаптер LMX: os.lm2:2858](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2858)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_f14fc4a2feff298c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1187 (gb: gb_temp_arena_memory_begin)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1187) · [Адаптер LMX: os.lm2:2858](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2858)

- [`os\temp_arena_memory_end`](../../docs/core_catalog/bindings/os.lm2#L2251)

  **Форма вызова [`gb_temp_arena_memory_end`](../../docs/core_catalog/bindings/os.lm2#L2251):**

  ```lm2
  os\gb\temp_arena_memory_end(input_tmp_mem)
  ```

  **Реализация в заголовке:** [gb.h:5418](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-5418) · [Адаптер LMX: os.lm2:2247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2247)

  Источник: [gb.h:1188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1188) · [Адаптер LMX: os.lm2:2247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2247)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_10f36c3774c9eb99).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1188 (gb: gb_temp_arena_memory_end)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1188) · [Адаптер LMX: os.lm2:2247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2247)

- [`os\vm_alloc`](../../docs/core_catalog/bindings/os.lm2#L2498)

  **Форма вызова [`gb_vm_alloc`](../../docs/core_catalog/bindings/os.lm2#L2498):**

  ```lm2
  os\gb\vm_alloc(input_addr input_size)
  ```

  **Реализация в заголовке — варианты исходников:** [gb.h:5190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-5190) · [Адаптер LMX: os.lm2:2491](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2491) · [gb.h:5251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-5251) · [Адаптер LMX: os.lm2:2491](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2491)

  Источник: [gb.h:1069](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1069) · [Адаптер LMX: os.lm2:2491](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2491)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_afb4501447584fdf).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1069 (gb: gb_vm_alloc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1069) · [Адаптер LMX: os.lm2:2491](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2491)

- [`os\vm_free`](../../docs/core_catalog/bindings/os.lm2#L2291)

  **Форма вызова [`gb_vm_free`](../../docs/core_catalog/bindings/os.lm2#L2291):**

  ```lm2
  os\gb\vm_free(input_vm)
  ```

  **Реализация в заголовке — варианты исходников:** [gb.h:5198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-5198) · [Адаптер LMX: os.lm2:2286](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2286) · [gb.h:5259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-5259) · [Адаптер LMX: os.lm2:2286](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2286)

  Источник: [gb.h:1070](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1070) · [Адаптер LMX: os.lm2:2286](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2286)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_f2960eb1fea78028).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1070 (gb: gb_vm_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1070) · [Адаптер LMX: os.lm2:2286](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2286)

### Платформа и возможности процессора

Запросы возвращают свойства текущей платформы, устройств и доступных наборов инструкций.

| Аргументы | Назначение и применение |
| --- | --- |
| `width`, `height`, `bits_per_pixel` | Размеры в пикселях и число битов на пиксель формируют значение gbVideoMode. |
| `mode` | Готовое gbVideoMode передаётся проверке доступности выбранного режима. |

- [`os\video_mode`](../../docs/core_catalog/bindings/os.lm2#L2320)

  **Форма вызова [`gb_video_mode`](../../docs/core_catalog/bindings/os.lm2#L2320):**

  ```lm2
  os\gb\video_mode(input_width input_height input_bits_per_pixel)
  ```

  **Реализация в заголовке:** [gb.h:10763](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-10763) · [Адаптер LMX: os.lm2:2311](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2311)

  Источник: [gb.h:2495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2495) · [Адаптер LMX: os.lm2:2311](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2311)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_d43d557636583d92).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:2495 (gb: gb_video_mode)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2495) · [Адаптер LMX: os.lm2:2311](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2311)

- [`os\video_mode_is_valid`](../../docs/core_catalog/bindings/os.lm2#L2271)

  **Форма вызова [`gb_video_mode_is_valid`](../../docs/core_catalog/bindings/os.lm2#L2271):**

  ```lm2
  os\gb\video_mode_is_valid(input_mode)
  ```

  <a id="worked-capi_c9110a952cdb67a9"></a>
  **Пример на LMX · `gb_video_mode_is_valid`**

  Соберём входные данные для `video_mode_is_valid` в одном описании метода.

  ```lm2
  ReadVideoModeIsValid:
      os\gb\gbVideoMode: mode
      return: os\gb\b32
      run:
          return: os\gb\video_mode_is_valid(mode)
  ```

  При вызове `run` получим значение типа `b32`. Его можно передать следующему методу с таким же типом входа.

  **Реализация в заголовке:** [gb.h:10771](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-10771) · [Адаптер LMX: os.lm2:2266](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2266)

  Источник: [gb.h:2496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2496) · [Адаптер LMX: os.lm2:2266](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2266)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_c9110a952cdb67a9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:2496 (gb: gb_video_mode_is_valid)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2496) · [Адаптер LMX: os.lm2:2266](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2266)

[Все группы операторов](../operators.ru.md)
