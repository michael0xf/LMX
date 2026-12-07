# Окна

Окна — библиотека SDL 3.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `ui\window`.

Окно создают с размерами и свойствами, затем обслуживают его события и меняют состояние по запросам пользователя. Положение, видимость и режим отображения задаются отдельно; уничтожение окна завершает время жизни его ресурса.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/ui.lm2#L12196) | Платформенные службы, ввод, звук, графика и переносимые операции стандартной библиотеки. |

## Содержание

- [Создание и состояние окон](#purpose-lifecycle)
- [Размер, положение и отображение](#purpose-geometry)
- [Параметры, заголовок и оформление](#purpose-properties)
- [События и платформенное окружение](#purpose-events)

<a id="purpose-lifecycle"></a>
## Создание и состояние окон

Создание возвращает объект окна; его состояние определяет видимость и взаимодействие с окружением.

### Подготовка и сброс состояния

Создание и инициализация подготавливают рабочее состояние; reset возвращает его к исходной точке выбранного протокола.

| Аргументы | Назначение и применение |
| --- | --- |
| `w`, `h`, `flags`, `title` | Заголовок, ширина/высота в координатах окна и маска SDL_WindowFlags. |
| `parent`, `offset_x`, `offset_y` | Popup получает родительское окно и смещение относительно его начала координат. |
| `props` | Набор свойств для CreateWindowWithProperties. |
| `window` | Окно, для которого создаётся OpenGL context. |

- [`ui\window\CreatePopupWindow`](../../docs/core_catalog/bindings/ui.lm2#L12904)

  Создать дочернее всплывающее окно указанного родительского окна.

  **Результат:** Созданное окно или NULL при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_CreatePopupWindow`](../../docs/core_catalog/bindings/ui.lm2#L12904):**

  ```lm2
  ui\window\sdl\CreatePopupWindow(input_parent input_offset_x input_offset_y input_w input_h input_flags)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_video.h:1186](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L1186) · [SDL_video.h:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L1260)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b4a398f50981b274).

- [`ui\window\CreateWindow`](../../docs/core_catalog/bindings/ui.lm2#L12520)

  Создать окно с указанными размерами и flag.

  **Результат:** Созданное окно или NULL при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_CreateWindow`](../../docs/core_catalog/bindings/ui.lm2#L12520):**

  ```lm2
  ui\window\sdl\CreateWindow(input_title input_w input_h input_flags)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_video.h:1097](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L1097) · [SDL_video.h:1184](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L1184)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_023dfde9080721a9).

- [`ui\window\CreateWindowWithProperties`](../../docs/core_catalog/bindings/ui.lm2#L12290)

  Создайте окно с указанными свойствами.

  **Результат:** Созданное окно или NULL при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_CreateWindowWithProperties`](../../docs/core_catalog/bindings/ui.lm2#L12290):**

  ```lm2
  ui\window\sdl\CreateWindowWithProperties(input_props)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_video.h:1262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L1262) · [SDL_video.h:1409](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L1409)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_de01ce8c18a99101).

- [`ui\window\GL_CreateContext`](../../docs/core_catalog/bindings/ui.lm2#L13257)

  Создайте context OpenGL для окна OpenGL и сделайте его текущим.

  **Результат:** context OpenGL, связанный с `window` или NULL, в случае сбоя; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_GL_CreateContext`](../../docs/core_catalog/bindings/ui.lm2#L13257):**

  ```lm2
  ui\window\sdl\GL_CreateContext(input_window)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_video.h:3266](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L3266) · [SDL_video.h:3294](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L3294)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8d535af6b551188c).

### Завершение и освобождение

Завершающие операции закрывают обмен или освобождают принадлежащие объекту ресурсы.

| Аргументы | Назначение и применение |
| --- | --- |
| `window`, `context` | Окно, его surface либо OpenGL context, освобождаемые соответствующей Destroy-функцией. |
| `displayID`, `w`, `h`, `refresh_rate`, `include_high_density_modes`, `closest` | Запрос ближайшего fullscreen-режима: монитор, размеры и частота в герцах. Флаг включает режимы высокой плотности; closest — выходное описание найденного режима. |

- [`ui\window\DestroyWindow`](../../docs/core_catalog/bindings/ui.lm2#L13496)

  Уничтожить окно.

  **Форма вызова [`SDL_DestroyWindow`](../../docs/core_catalog/bindings/ui.lm2#L13496):**

  ```lm2
  ui\window\sdl\DestroyWindow(input_window)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_video.h:2998](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L2998) · [SDL_video.h:3018](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L3018)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ff413660a8ba1d71).

- [`ui\window\DestroyWindowSurface`](../../docs/core_catalog/bindings/ui.lm2#L13325)

  Уничтожьте поверхность, связанную с окном.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_DestroyWindowSurface`](../../docs/core_catalog/bindings/ui.lm2#L13325):**

  ```lm2
  ui\window\sdl\DestroyWindowSurface(input_window)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_video.h:2533](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L2533) · [SDL_video.h:2547](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L2547)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1e7403f779159b36).

- [`ui\window\GL_DestroyContext`](../../docs/core_catalog/bindings/ui.lm2#L12278)

  Удалить context OpenGL.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_GL_DestroyContext`](../../docs/core_catalog/bindings/ui.lm2#L12278):**

  ```lm2
  ui\window\sdl\GL_DestroyContext(input_context)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_video.h:3473](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L3473) · [SDL_video.h:3486](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L3486)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_841dc1780a6cd5c1).

- [`ui\window\GetClosestFullscreenDisplayMode`](../../docs/core_catalog/bindings/ui.lm2#L12418)

  Получите максимальное соответствие запрошенному режиму отображения.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_GetClosestFullscreenDisplayMode`](../../docs/core_catalog/bindings/ui.lm2#L12418):**

  ```lm2
  ui\window\sdl\GetClosestFullscreenDisplayMode(input_displayID input_w input_h input_refresh_rate input_include_high_density_modes input_closest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_video.h:835](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L835) · [SDL_video.h:864](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L864)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f060c7c63ad7d668).

### Чтение состояния и параметров

Запросы возвращают свойства существующего объекта, размеры и результаты предыдущей работы.

Window выбирает окно для запроса захвата клавиатуры/мыши или родителя. GetGrabbedWindow вызывается без аргументов и возвращает окно с захватом.

- [`ui\window\GetGrabbedWindow`](../../docs/core_catalog/bindings/ui.lm2#L13183)

  Получите окно, в котором в данный момент включен захват ввода.

  **Результат:** окно, если ввод захвачен, или NULL в противном случае.

  **Форма вызова [`SDL_GetGrabbedWindow`](../../docs/core_catalog/bindings/ui.lm2#L13183):**

  ```lm2
  ui\window\sdl\GetGrabbedWindow()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [SDL_video.h:2633](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L2633) · [SDL_video.h:2645](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L2645)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0b5eaa71ae5abe42).

- [`ui\window\GetWindowKeyboardGrab`](../../docs/core_catalog/bindings/ui.lm2#L13339)

  Получить режим захвата клавиатуры окна.

  **Результат:** true, если клавиатура схвачена, и false в противном случае.

  **Форма вызова [`SDL_GetWindowKeyboardGrab`](../../docs/core_catalog/bindings/ui.lm2#L13339):**

  ```lm2
  ui\window\sdl\GetWindowKeyboardGrab(input_window)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_video.h:2602](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L2602) · [SDL_video.h:2614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L2614)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3e246742a18fbcf4).

- [`ui\window\GetWindowMouseGrab`](../../docs/core_catalog/bindings/ui.lm2#L13346)

  Получить режим захвата окна мышью.

  **Результат:** true, если мышь схвачена, и false в противном случае.

  **Форма вызова [`SDL_GetWindowMouseGrab`](../../docs/core_catalog/bindings/ui.lm2#L13346):**

  ```lm2
  ui\window\sdl\GetWindowMouseGrab(input_window)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_video.h:2616](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L2616) · [SDL_video.h:2631](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L2631)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_337f2c18ea84971a).

- [`ui\window\GetWindowParent`](../../docs/core_catalog/bindings/ui.lm2#L13209)

  Получить родителя окна.

  **Результат:** родительский элемент окна в случае успеха или NULL, если у окна нет родительского элемента.

  **Форма вызова [`SDL_GetWindowParent`](../../docs/core_catalog/bindings/ui.lm2#L13209):**

  ```lm2
  ui\window\sdl\GetWindowParent(input_window)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_video.h:1486](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L1486) · [SDL_video.h:1499](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L1499)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8cca8153f89a9b5b).

### Операции над рабочим состоянием

Следующие методы выполняют действия над состоянием и данными выбранного семейства.

| Аргументы | Назначение и применение |
| --- | --- |
| `window` | Окно для показа, скрытия, сворачивания, разворачивания или поднятия. |
| `x`, `y` | Входное положение системного меню в координатах клиентской области окна. |

- [`ui\window\HideWindow`](../../docs/core_catalog/bindings/ui.lm2#L13353)

  Скрыть окно.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_HideWindow`](../../docs/core_catalog/bindings/ui.lm2#L13353):**

  ```lm2
  ui\window\sdl\HideWindow(input_window)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_video.h:2201](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L2201) · [SDL_video.h:2215](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L2215)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_42b9e9b998bc06d6).

- [`ui\window\MaximizeWindow`](../../docs/core_catalog/bindings/ui.lm2#L13360)

  Попросите сделать окно как можно больше.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_MaximizeWindow`](../../docs/core_catalog/bindings/ui.lm2#L13360):**

  ```lm2
  ui\window\sdl\MaximizeWindow(input_window)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_video.h:2237](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L2237) · [SDL_video.h:2269](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L2269)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1e9fe59da07f791d).

- [`ui\window\MinimizeWindow`](../../docs/core_catalog/bindings/ui.lm2#L13367)

  Попросите свернуть окно до пиктограммы.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_MinimizeWindow`](../../docs/core_catalog/bindings/ui.lm2#L13367):**

  ```lm2
  ui\window\sdl\MinimizeWindow(input_window)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_video.h:2271](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L2271) · [SDL_video.h:2298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L2298)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c9718a8ab7633345).

- [`ui\window\RaiseWindow`](../../docs/core_catalog/bindings/ui.lm2#L13374)

  Запросите, чтобы окно было поднято над другими окнами и получило фокус ввода.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_RaiseWindow`](../../docs/core_catalog/bindings/ui.lm2#L13374):**

  ```lm2
  ui\window\sdl\RaiseWindow(input_window)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_video.h:2217](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L2217) · [SDL_video.h:2235](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L2235)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e38566175c5660fc).

- [`ui\window\RestoreWindow`](../../docs/core_catalog/bindings/ui.lm2#L13381)

  Запросить восстановление размера и положения свернутого или развернутого окна.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_RestoreWindow`](../../docs/core_catalog/bindings/ui.lm2#L13381):**

  ```lm2
  ui\window\sdl\RestoreWindow(input_window)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_video.h:2300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L2300) · [SDL_video.h:2328](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L2328)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d09e807a252ac5c0).

- [`ui\window\ShowWindow`](../../docs/core_catalog/bindings/ui.lm2#L13388)

  Покажите окно.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_ShowWindow`](../../docs/core_catalog/bindings/ui.lm2#L13388):**

  ```lm2
  ui\window\sdl\ShowWindow(input_window)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_video.h:2185](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L2185) · [SDL_video.h:2199](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L2199)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f52ea02984bb1240).

- [`ui\window\ShowWindowSystemMenu`](../../docs/core_catalog/bindings/ui.lm2#L12881)

  Отображение меню окна системного уровня.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_ShowWindowSystemMenu`](../../docs/core_catalog/bindings/ui.lm2#L12881):**

  ```lm2
  ui\window\sdl\ShowWindowSystemMenu(input_window input_x input_y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_video.h:2794](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L2794) · [SDL_video.h:2817](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L2817)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4c67db06a54d9ca5).

### Настройки и обработчики

Настройки задают параметры дальнейшей работы; callback связывает событие с обработчиком приложения.

| Аргументы | Назначение и применение |
| --- | --- |
| `window` | Изменяемое окно. |
| `focusable`, `grabbed`, `modal` | Включение возможности фокуса, захвата ввода или модальности окна. |
| `parent` | Новое родительское окно. |

- [`ui\window\SetWindowFocusable`](../../docs/core_catalog/bindings/ui.lm2#L12618)

  Установите, может ли окно иметь фокус ввода.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_SetWindowFocusable`](../../docs/core_catalog/bindings/ui.lm2#L12618):**

  ```lm2
  ui\window\sdl\SetWindowFocusable(input_window input_focusable)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_video.h:2779](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L2779) · [SDL_video.h:2791](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L2791)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6e6043d29c43f9a9).

- [`ui\window\SetWindowKeyboardGrab`](../../docs/core_catalog/bindings/ui.lm2#L12644)

  Установите режим захвата клавиатуры окна.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_SetWindowKeyboardGrab`](../../docs/core_catalog/bindings/ui.lm2#L12644):**

  ```lm2
  ui\window\sdl\SetWindowKeyboardGrab(input_window input_grabbed)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_video.h:2549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L2549) · [SDL_video.h:2580](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L2580)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b7bc6ee5f30ebef7).

- [`ui\window\SetWindowModal`](../../docs/core_catalog/bindings/ui.lm2#L12665)

  Переключить состояние окна на модальное.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_SetWindowModal`](../../docs/core_catalog/bindings/ui.lm2#L12665):**

  ```lm2
  ui\window\sdl\SetWindowModal(input_window input_modal)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_video.h:2759](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L2759) · [SDL_video.h:2777](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L2777)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0d2e4dc0d4be9370).

- [`ui\window\SetWindowMouseGrab`](../../docs/core_catalog/bindings/ui.lm2#L12652)

  Установите режим захвата окна мышью.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_SetWindowMouseGrab`](../../docs/core_catalog/bindings/ui.lm2#L12652):**

  ```lm2
  ui\window\sdl\SetWindowMouseGrab(input_window input_grabbed)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_video.h:2582](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L2582) · [SDL_video.h:2600](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L2600)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_69342061965229f2).

- [`ui\window\SetWindowParent`](../../docs/core_catalog/bindings/ui.lm2#L13222)

  Установите окно как дочернее по отношению к родительскому окну.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_SetWindowParent`](../../docs/core_catalog/bindings/ui.lm2#L13222):**

  ```lm2
  ui\window\sdl\SetWindowParent(input_window input_parent)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_video.h:2725](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L2725) · [SDL_video.h:2757](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L2757)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7a6a7646195ac319).

<a id="purpose-geometry"></a>
## Размер, положение и отображение

Размер, положение и режим отображения меняются независимо и могут порождать события окна.

### Чтение состояния и параметров

Запросы возвращают свойства существующего объекта, размеры и результаты предыдущей работы.

| Аргументы | Назначение и применение |
| --- | --- |
| `displayID`, `window` | Монитор или окно, свойства которого запрашиваются. |
| `rect`, `point` | GetDisplayForPoint/Rect читает входную точку/прямоугольник; GetDisplayBounds/UsableBounds записывает границы монитора через rect. |
| `count` | Выходное число мониторов или режимов в возвращённом массиве. |
| `w`, `h`, `x`, `y` | Выходные позиция и размер окна. GetWindowSize использует координаты окна, GetWindowSizeInPixels — пиксели изображения. Minimum/MaximumSize возвращает ограничения размера. |
| `top`, `left`, `bottom`, `right` | Выходные размеры рамки окна по четырём сторонам. |
| `min_aspect`, `max_aspect` | Выходные минимальное/максимальное отношение ширины к высоте. |

- [`ui\window\EGL_GetCurrentDisplay`](../../docs/core_catalog/bindings/ui.lm2#L13101)

  Получите текущий активный дисплей EGL.

  **Результат:** текущий активный дисплей EGL или NULL в случае сбоя; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_EGL_GetCurrentDisplay`](../../docs/core_catalog/bindings/ui.lm2#L13101):**

  ```lm2
  ui\window\sdl\EGL_GetCurrentDisplay()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [SDL_video.h:3340](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L3340) · [SDL_video.h:3350](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L3350)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_72faf260f4486b90).

- [`ui\window\GetCurrentDisplayMode`](../../docs/core_catalog/bindings/ui.lm2#L12237)

  Получить информацию о текущем режиме отображения.

  **Результат:** pointer на режим отображения рабочего стола или NULL при сбое; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_GetCurrentDisplayMode`](../../docs/core_catalog/bindings/ui.lm2#L12237):**

  ```lm2
  ui\window\sdl\GetCurrentDisplayMode(input_displayID)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_video.h:887](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L887) · [SDL_video.h:906](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L906)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e8b9fbc9d4969798).

- [`ui\window\GetCurrentDisplayOrientation`](../../docs/core_catalog/bindings/ui.lm2#L12207)

  Получите ориентацию дисплея.

  **Результат:** значение перечисления SDL_DisplayOrientation для отображения или `SDL_ORIENTATION_UNKNOWN`, если оно недоступно.

  **Форма вызова [`SDL_GetCurrentDisplayOrientation`](../../docs/core_catalog/bindings/ui.lm2#L12207):**

  ```lm2
  ui\window\sdl\GetCurrentDisplayOrientation(input_displayID)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_video.h:765](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L765) · [SDL_video.h:778](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L778)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_06e9a7ceab845cc1).

- [`ui\window\GetDesktopDisplayMode`](../../docs/core_catalog/bindings/ui.lm2#L12244)

  Получите информацию о режиме отображения рабочего стола.

  **Результат:** pointer на режим отображения рабочего стола или NULL при сбое; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_GetDesktopDisplayMode`](../../docs/core_catalog/bindings/ui.lm2#L12244):**

  ```lm2
  ui\window\sdl\GetDesktopDisplayMode(input_displayID)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_video.h:866](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L866) · [SDL_video.h:885](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L885)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c700ef21b03addd8).

- [`ui\window\GetDisplayBounds`](../../docs/core_catalog/bindings/ui.lm2#L12432)

  Получите область рабочего стола, представленную дисплеем.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_GetDisplayBounds`](../../docs/core_catalog/bindings/ui.lm2#L12432):**

  ```lm2
  ui\window\sdl\GetDisplayBounds(input_displayID input_rect)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_video.h:704](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L704) · [SDL_video.h:722](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L722)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1b8672daaaf9e86b).

- [`ui\window\GetDisplayContentScale`](../../docs/core_catalog/bindings/ui.lm2#L12266)

  Получите масштаб содержимого дисплея.

  **Результат:** масштаб содержимого дисплея или 0.0f в случае неисправности; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_GetDisplayContentScale`](../../docs/core_catalog/bindings/ui.lm2#L12266):**

  ```lm2
  ui\window\sdl\GetDisplayContentScale(input_displayID)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_video.h:780](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L780) · [SDL_video.h:805](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L805)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_30355be41360f7d8).

- [`ui\window\GetDisplayForPoint`](../../docs/core_catalog/bindings/ui.lm2#L12315)

  Получите отображение, содержащее точку.

  **Результат:** instance ID отображения, содержащего точку, или 0 в случае сбоя; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_GetDisplayForPoint`](../../docs/core_catalog/bindings/ui.lm2#L12315):**

  ```lm2
  ui\window\sdl\GetDisplayForPoint(input_point)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_video.h:908](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L908) · [SDL_video.h:922](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L922)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8cdd8d01abcbd90c).

- [`ui\window\GetDisplayForRect`](../../docs/core_catalog/bindings/ui.lm2#L12328)

  Получите дисплей, в основном содержащий прямоугольник.

  **Результат:** instance ID отображения, полностью содержащий прямоугольник или ближайший к центру прямоугольника в случае успеха или 0 в случае неудачи; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_GetDisplayForRect`](../../docs/core_catalog/bindings/ui.lm2#L12328):**

  ```lm2
  ui\window\sdl\GetDisplayForRect(input_rect)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_video.h:924](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L924) · [SDL_video.h:939](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L939)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b97440953db9e8dd).

- [`ui\window\GetDisplayForWindow`](../../docs/core_catalog/bindings/ui.lm2#L13234)

  Получите отображение, связанное с окном.

  **Результат:** instance ID дисплея, содержащий центр окна в случае успеха или 0 в случае неудачи; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_GetDisplayForWindow`](../../docs/core_catalog/bindings/ui.lm2#L13234):**

  ```lm2
  ui\window\sdl\GetDisplayForWindow(input_window)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_video.h:941](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L941) · [SDL_video.h:956](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L956)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d616e9acb36dbb47).

- [`ui\window\GetDisplayName`](../../docs/core_catalog/bindings/ui.lm2#L12255)

  Получите имя дисплея в UTF-8 encoding.

  **Результат:** имя дисплея или NULL в случае неисправности; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_GetDisplayName`](../../docs/core_catalog/bindings/ui.lm2#L12255):**

  ```lm2
  ui\window\sdl\GetDisplayName(input_displayID)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_video.h:689](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L689) · [SDL_video.h:702](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L702)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2a51d626bfb83376).

- [`ui\window\GetDisplayProperties`](../../docs/core_catalog/bindings/ui.lm2#L12226)

  Получите свойства, связанные с отображением.

  **Результат:** допустимое свойство ID в случае успеха или 0 в случае неудачи; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_GetDisplayProperties`](../../docs/core_catalog/bindings/ui.lm2#L12226):**

  ```lm2
  ui\window\sdl\GetDisplayProperties(input_displayID)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_video.h:646](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L646) · [SDL_video.h:682](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L682)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8f6bd8ae3306c463).

- [`ui\window\GetDisplayUsableBounds`](../../docs/core_catalog/bindings/ui.lm2#L12440)

  Получите полезную область рабочего стола, представленную дисплеем, в координатах экрана.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_GetDisplayUsableBounds`](../../docs/core_catalog/bindings/ui.lm2#L12440):**

  ```lm2
  ui\window\sdl\GetDisplayUsableBounds(input_displayID input_rect)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_video.h:724](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L724) · [SDL_video.h:748](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L748)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f84fa401fe090958).

- [`ui\window\GetDisplays`](../../docs/core_catalog/bindings/ui.lm2#L13509)

  Получите список подключенных в данный момент дисплеев.

  **Результат:** array display instance IDs, завершающийся 0, либо NULL при ошибке; подробности даёт SDL_GetError(). Когда array больше не нужен, его следует освободить вызовом SDL_free().

  **Форма вызова [`SDL_GetDisplays`](../../docs/core_catalog/bindings/ui.lm2#L13509):**

  ```lm2
  ui\window\sdl\GetDisplays(input_count)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_video.h:617](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L617) · [SDL_video.h:630](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L630)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c2a5ec93014679e4).

- [`ui\window\GetFullscreenDisplayModes`](../../docs/core_catalog/bindings/ui.lm2#L12455)

  Получите список полноэкранных режимов отображения, доступных на дисплее.

  **Результат:** завершенный array pointer режима отображения NULL или NULL в случае сбоя; вызовите SDL_GetError() для получения дополнительной информации. Это единственное выделение, которое следует освободить с помощью SDL_free(), когда оно больше не нужно.

  **Форма вызова [`SDL_GetFullscreenDisplayModes`](../../docs/core_catalog/bindings/ui.lm2#L12455):**

  ```lm2
  ui\window\sdl\GetFullscreenDisplayModes(input_displayID input_count)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_video.h:807](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L807) · [SDL_video.h:833](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L833)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_491e4f3223c407fd).

- [`ui\window\GetNaturalDisplayOrientation`](../../docs/core_catalog/bindings/ui.lm2#L12215)

  Получите ориентацию дисплея, когда он не повернут.

  **Результат:** значение перечисления SDL_DisplayOrientation для отображения или `SDL_ORIENTATION_UNKNOWN`, если оно недоступно.

  **Форма вызова [`SDL_GetNaturalDisplayOrientation`](../../docs/core_catalog/bindings/ui.lm2#L12215):**

  ```lm2
  ui\window\sdl\GetNaturalDisplayOrientation(input_displayID)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_video.h:750](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L750) · [SDL_video.h:763](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L763)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a592e68b39b081f0).

- [`ui\window\GetPrimaryDisplay`](../../docs/core_catalog/bindings/ui.lm2#L13081)

  Верните основной дисплей.

  **Результат:** instance ID основного дисплея в случае успеха или 0 в случае сбоя; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_GetPrimaryDisplay`](../../docs/core_catalog/bindings/ui.lm2#L13081):**

  ```lm2
  ui\window\sdl\GetPrimaryDisplay()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [SDL_video.h:632](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L632) · [SDL_video.h:644](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L644)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a746365da23e44b7).

- [`ui\window\GetWindowAspectRatio`](../../docs/core_catalog/bindings/ui.lm2#L12961)

  Получите соотношение сторон клиентской области окна.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_GetWindowAspectRatio`](../../docs/core_catalog/bindings/ui.lm2#L12961):**

  ```lm2
  ui\window\sdl\GetWindowAspectRatio(input_window input_min_aspect input_max_aspect)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_video.h:1939](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L1939) · [SDL_video.h:1956](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L1956)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7db6c8d5bdb4fee9).

- [`ui\window\GetWindowBordersSize`](../../docs/core_catalog/bindings/ui.lm2#L13054)

  Получить размер границ окна (декораций) вокруг клиентской области.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_GetWindowBordersSize`](../../docs/core_catalog/bindings/ui.lm2#L13054):**

  ```lm2
  ui\window\sdl\GetWindowBordersSize(input_window input_top input_left input_bottom input_right)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_video.h:1958](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L1958) · [SDL_video.h:1993](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L1993)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_77717943efe3a5b3).

- [`ui\window\GetWindowDisplayScale`](../../docs/core_catalog/bindings/ui.lm2#L13453)

  Получите масштаб отображения контента относительно размера пикселя окна.

  **Результат:** масштаб дисплея или 0.0f в случае неисправности; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_GetWindowDisplayScale`](../../docs/core_catalog/bindings/ui.lm2#L13453):**

  ```lm2
  ui\window\sdl\GetWindowDisplayScale(input_window)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_video.h:977](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L977) · [SDL_video.h:999](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L999)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4ff2bc7f845bb541).

- [`ui\window\GetWindowFullscreenMode`](../../docs/core_catalog/bindings/ui.lm2#L13420)

  Запросите режим отображения, который будет использоваться, когда окно отображается в полноэкранном режиме.

  **Результат:** pointer на эксклюзивный полноэкранный режим для использования или NULL для полноэкранного режима рабочего стола без полей.

  **Форма вызова [`SDL_GetWindowFullscreenMode`](../../docs/core_catalog/bindings/ui.lm2#L13420):**

  ```lm2
  ui\window\sdl\GetWindowFullscreenMode(input_window)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_video.h:1036](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L1036) · [SDL_video.h:1050](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L1050)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b12e3e45816fdc97).

- [`ui\window\GetWindowMaximumSize`](../../docs/core_catalog/bindings/ui.lm2#L12992)

  Получите максимальный размер клиентской области окна.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_GetWindowMaximumSize`](../../docs/core_catalog/bindings/ui.lm2#L12992):**

  ```lm2
  ui\window\sdl\GetWindowMaximumSize(input_window input_w input_h)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_video.h:2071](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L2071) · [SDL_video.h:2089](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L2089)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ce42093aaeb7f826).

- [`ui\window\GetWindowMinimumSize`](../../docs/core_catalog/bindings/ui.lm2#L13001)

  Получите минимальный размер клиентской области окна.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_GetWindowMinimumSize`](../../docs/core_catalog/bindings/ui.lm2#L13001):**

  ```lm2
  ui\window\sdl\GetWindowMinimumSize(input_window input_w input_h)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_video.h:2033](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L2033) · [SDL_video.h:2051](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L2051)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6904f77eef42e31e).

- [`ui\window\GetWindowPixelDensity`](../../docs/core_catalog/bindings/ui.lm2#L13468)

  Получите плотность пикселей окна.

  **Результат:** плотность пикселей или 0.0f в случае сбоя; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_GetWindowPixelDensity`](../../docs/core_catalog/bindings/ui.lm2#L13468):**

  ```lm2
  ui\window\sdl\GetWindowPixelDensity(input_window)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_video.h:958](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L958) · [SDL_video.h:975](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L975)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_65e799da9737669e).

- [`ui\window\GetWindowPixelFormat`](../../docs/core_catalog/bindings/ui.lm2#L13269)

  Получите format пикселей, связанный с окном.

  **Результат:** format пикселей окна в случае успеха или SDL_PIXELFORMAT_UNKNOWN в случае неудачи; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_GetWindowPixelFormat`](../../docs/core_catalog/bindings/ui.lm2#L13269):**

  ```lm2
  ui\window\sdl\GetWindowPixelFormat(input_window)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_video.h:1067](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L1067) · [SDL_video.h:1079](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L1079)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_aba345eda646e2f8).

- [`ui\window\GetWindowPosition`](../../docs/core_catalog/bindings/ui.lm2#L13034)

  Получите положение окна.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_GetWindowPosition`](../../docs/core_catalog/bindings/ui.lm2#L13034):**

  ```lm2
  ui\window\sdl\GetWindowPosition(input_window input_x input_y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_video.h:1790](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L1790) · [SDL_video.h:1813](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L1813)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d821793db4a89fb9).

- [`ui\window\GetWindowSize`](../../docs/core_catalog/bindings/ui.lm2#L13010)

  Получите размер клиентской области окна.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_GetWindowSize`](../../docs/core_catalog/bindings/ui.lm2#L13010):**

  ```lm2
  ui\window\sdl\GetWindowSize(input_window input_w input_h)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_video.h:1852](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L1852) · [SDL_video.h:1874](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L1874)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e5fe9df4ba01957f).

- [`ui\window\GetWindowSizeInPixels`](../../docs/core_catalog/bindings/ui.lm2#L13019)

  Получите размер клиентской области окна в пикселях.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_GetWindowSizeInPixels`](../../docs/core_catalog/bindings/ui.lm2#L13019):**

  ```lm2
  ui\window\sdl\GetWindowSizeInPixels(input_window input_w input_h)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_video.h:1995](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L1995) · [SDL_video.h:2013](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L2013)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f70f579b027cddee).

### Настройки и обработчики

Настройки задают параметры дальнейшей работы; callback связывает событие с обработчиком приложения.

| Аргументы | Назначение и применение |
| --- | --- |
| `window` | Окно, для которого задаются положение и размеры. |
| `max_w`, `max_h`, `min_w`, `min_h`, `x`, `y`, `w`, `h` | Входные положение, размер и пределы размера в координатах окна. X/y также принимают SDL_WINDOWPOS_CENTERED и SDL_WINDOWPOS_UNDEFINED. |
| `min_aspect`, `max_aspect` | Границы отношения ширины к высоте; 0 снимает соответствующее ограничение. |
| `bordered`, `fullscreen`, `mode`, `resizable` | Флаги рамки, изменения размеров и fullscreen. Mode выбирает fullscreen-режим монитора, NULL — режим рабочего стола. |

- [`ui\window\SetWindowAspectRatio`](../../docs/core_catalog/bindings/ui.lm2#L12797)

  Запросите установку соотношения сторон клиентской области окна.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_SetWindowAspectRatio`](../../docs/core_catalog/bindings/ui.lm2#L12797):**

  ```lm2
  ui\window\sdl\SetWindowAspectRatio(input_window input_min_aspect input_max_aspect)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_video.h:1898](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L1898) · [SDL_video.h:1937](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L1937)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b05f5e9aa2251169).

- [`ui\window\SetWindowBordered`](../../docs/core_catalog/bindings/ui.lm2#L12592)

  Установите состояние границы окна.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_SetWindowBordered`](../../docs/core_catalog/bindings/ui.lm2#L12592):**

  ```lm2
  ui\window\sdl\SetWindowBordered(input_window input_bordered)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_video.h:2091](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L2091) · [SDL_video.h:2111](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L2111)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9ee2552cbd3a9129).

- [`ui\window\SetWindowFullscreen`](../../docs/core_catalog/bindings/ui.lm2#L12631)

  Запросите изменение полноэкранного состояния окна.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_SetWindowFullscreen`](../../docs/core_catalog/bindings/ui.lm2#L12631):**

  ```lm2
  ui\window\sdl\SetWindowFullscreen(input_window input_fullscreen)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_video.h:2330](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L2330) · [SDL_video.h:2360](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L2360)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c9eb72915c3d087f).

- [`ui\window\SetWindowFullscreenMode`](../../docs/core_catalog/bindings/ui.lm2#L12707)

  Установите режим отображения, который будет использоваться, когда окно видимо и в полноэкранном режиме.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_SetWindowFullscreenMode`](../../docs/core_catalog/bindings/ui.lm2#L12707):**

  ```lm2
  ui\window\sdl\SetWindowFullscreenMode(input_window input_mode)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_video.h:1001](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L1001) · [SDL_video.h:1034](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L1034)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_266fbb9e25c78513).

- [`ui\window\SetWindowMaximumSize`](../../docs/core_catalog/bindings/ui.lm2#L12827)

  Установите максимальный размер клиентской области окна.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_SetWindowMaximumSize`](../../docs/core_catalog/bindings/ui.lm2#L12827):**

  ```lm2
  ui\window\sdl\SetWindowMaximumSize(input_window input_max_w input_max_h)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_video.h:2053](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L2053) · [SDL_video.h:2069](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L2069)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8df228192c58f725).

- [`ui\window\SetWindowMinimumSize`](../../docs/core_catalog/bindings/ui.lm2#L12842)

  Установите минимальный размер клиентской области окна.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_SetWindowMinimumSize`](../../docs/core_catalog/bindings/ui.lm2#L12842):**

  ```lm2
  ui\window\sdl\SetWindowMinimumSize(input_window input_min_w input_min_h)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_video.h:2015](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L2015) · [SDL_video.h:2031](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L2031)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5fdd4c63733202b4).

- [`ui\window\SetWindowPosition`](../../docs/core_catalog/bindings/ui.lm2#L12872)

  Запросите установку положения окна.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_SetWindowPosition`](../../docs/core_catalog/bindings/ui.lm2#L12872):**

  ```lm2
  ui\window\sdl\SetWindowPosition(input_window input_x input_y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_video.h:1749](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L1749) · [SDL_video.h:1788](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L1788)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c898a040f733c627).

- [`ui\window\SetWindowResizable`](../../docs/core_catalog/bindings/ui.lm2#L12691)

  Установите состояние окна, размер которого может изменяться пользователем.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_SetWindowResizable`](../../docs/core_catalog/bindings/ui.lm2#L12691):**

  ```lm2
  ui\window\sdl\SetWindowResizable(input_window input_resizable)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_video.h:2113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L2113) · [SDL_video.h:2133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L2133)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_21ed464e78fa040d).

- [`ui\window\SetWindowSize`](../../docs/core_catalog/bindings/ui.lm2#L12857)

  Запросите установку размера клиентской области окна.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_SetWindowSize`](../../docs/core_catalog/bindings/ui.lm2#L12857):**

  ```lm2
  ui\window\sdl\SetWindowSize(input_window input_w input_h)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_video.h:1815](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L1815) · [SDL_video.h:1850](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L1850)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c9520de41834a2f3).

<a id="purpose-properties"></a>
## Параметры, заголовок и оформление

Свойства меняют подпись, ограничения и оформление существующего окна.

### Чтение состояния и параметров

Запросы возвращают свойства существующего объекта, размеры и результаты предыдущей работы.

| Аргументы | Назначение и применение |
| --- | --- |
| `window` | Окно для запроса флагов, заголовка, прозрачности, progress или surface. GetSystemTheme вызывается без аргументов. |
| `vsync` | Выходной интервал вертикальной синхронизации surface. |

- [`ui\window\EGL_GetWindowSurface`](../../docs/core_catalog/bindings/ui.lm2#L13245)

  Получите поверхность EGL, связанную с окном.

  **Результат:** pointer EGLSurface, связанный с окном, или NULL в случае сбоя.

  **Форма вызова [`SDL_EGL_GetWindowSurface`](../../docs/core_catalog/bindings/ui.lm2#L13245):**

  ```lm2
  ui\window\sdl\EGL_GetWindowSurface(input_window)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_video.h:3364](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L3364) · [SDL_video.h:3375](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L3375)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0a1b1b4ad2988a0b).

- [`ui\window\GetSystemTheme`](../../docs/core_catalog/bindings/ui.lm2#L13121)

  Получить текущую системную тему.

  **Результат:** текущая системная тема: светлая, темная или неизвестная.

  **Форма вызова [`SDL_GetSystemTheme`](../../docs/core_catalog/bindings/ui.lm2#L13121):**

  ```lm2
  ui\window\sdl\GetSystemTheme()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [SDL_video.h:606](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L606) · [SDL_video.h:615](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L615)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_90e5604348a9e346).

- [`ui\window\GetWindowFlags`](../../docs/core_catalog/bindings/ui.lm2#L13303)

  Получите flag окон.

  **Результат:** mask SDL_WindowFlags, связанная с `window`.

  **Форма вызова [`SDL_GetWindowFlags`](../../docs/core_catalog/bindings/ui.lm2#L13303):**

  ```lm2
  ui\window\sdl\GetWindowFlags(input_window)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_video.h:1668](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L1668) · [SDL_video.h:1687](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L1687)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8584ef9c2878d3fc).

- [`ui\window\GetWindowOpacity`](../../docs/core_catalog/bindings/ui.lm2#L13461)

  Получите непрозрачность окна.

  **Результат:** непрозрачность (0.0f — прозрачный, 1.0f — непрозрачный) или -1.0f в случае сбоя; вызовите SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_GetWindowOpacity`](../../docs/core_catalog/bindings/ui.lm2#L13461):**

  ```lm2
  ui\window\sdl\GetWindowOpacity(input_window)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_video.h:2707](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L2707) · [SDL_video.h:2723](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L2723)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6f8234fb42b6b755).

- [`ui\window\GetWindowProgressState`](../../docs/core_catalog/bindings/ui.lm2#L13281)

  Получите состояние индикатора выполнения для значка панели задач данного окна.

  **Результат:** состояние прогресса или `SDL_PROGRESS_STATE_INVALID` в случае сбоя; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_GetWindowProgressState`](../../docs/core_catalog/bindings/ui.lm2#L13281):**

  ```lm2
  ui\window\sdl\GetWindowProgressState(input_window)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_video.h:2957](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L2957) · [SDL_video.h:2968](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L2968)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_826320b2e9fe1c91).

- [`ui\window\GetWindowProgressValue`](../../docs/core_catalog/bindings/ui.lm2#L13476)

  Получите значение индикатора выполнения для значка панели задач данного окна.

  **Результат:** значение прогресса в диапазоне [0.0f - 1.0f], или -1.0f в случае сбоя; вызовите SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_GetWindowProgressValue`](../../docs/core_catalog/bindings/ui.lm2#L13476):**

  ```lm2
  ui\window\sdl\GetWindowProgressValue(input_window)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_video.h:2985](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L2985) · [SDL_video.h:2996](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L2996)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_dcb5a97fd6a402fa).

- [`ui\window\GetWindowProperties`](../../docs/core_catalog/bindings/ui.lm2#L13292)

  Получите свойства, связанные с окном.

  **Результат:** допустимое свойство ID в случае успеха или 0 в случае неудачи; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_GetWindowProperties`](../../docs/core_catalog/bindings/ui.lm2#L13292):**

  ```lm2
  ui\window\sdl\GetWindowProperties(input_window)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_video.h:1501](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L1501) · [SDL_video.h:1628](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L1628)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_bef16e475916e914).

- [`ui\window\GetWindowSurface`](../../docs/core_catalog/bindings/ui.lm2#L13487)

  Получите поверхность SDL, связанную с окном.

  **Результат:** поверхность, связанная с окном, или NULL в случае неисправности; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_GetWindowSurface`](../../docs/core_catalog/bindings/ui.lm2#L13487):**

  ```lm2
  ui\window\sdl\GetWindowSurface(input_window)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_video.h:2408](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L2408) · [SDL_video.h:2435](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L2435)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_27279b020fe1b8e5).

- [`ui\window\GetWindowSurfaceVSync`](../../docs/core_catalog/bindings/ui.lm2#L12976)

  Получите VSync для поверхности окна.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_GetWindowSurfaceVSync`](../../docs/core_catalog/bindings/ui.lm2#L12976):**

  ```lm2
  ui\window\sdl\GetWindowSurfaceVSync(input_window input_vsync)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_video.h:2466](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L2466) · [SDL_video.h:2481](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L2481)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8ebc3e4c6c462dd1).

- [`ui\window\GetWindowTitle`](../../docs/core_catalog/bindings/ui.lm2#L13442)

  Получите заголовок окна.

  **Результат:** заголовок окна в format UTF-8  или "", если заголовка нет.

  **Форма вызова [`SDL_GetWindowTitle`](../../docs/core_catalog/bindings/ui.lm2#L13442):**

  ```lm2
  ui\window\sdl\GetWindowTitle(input_window)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_video.h:1707](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L1707) · [SDL_video.h:1720](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L1720)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8ad7fc5d66b525a2).

### Настройки и обработчики

Настройки задают параметры дальнейшей работы; callback связывает событие с обработчиком приложения.

| Аргументы | Назначение и применение |
| --- | --- |
| `window`, `icon`, `shape`, `title` | Окно и новые заголовок, изображение значка или форма. Shape = NULL снимает заданную форму окна. |
| `opacity` | Непрозрачность от 0 — полностью прозрачного до 1 — непрозрачного окна. |
| `state`, `value` | SDL_ProgressState выбирает состояние системного индикатора задачи; value задаёт прогресс от 0 до 1. |
| `vsync` | Интервал вертикальной синхронизации surface: 0 отключает ожидание, 1 обновляет каждый цикл. |

- [`ui\window\SetWindowIcon`](../../docs/core_catalog/bindings/ui.lm2#L12932)

  Установите значок для окна.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_SetWindowIcon`](../../docs/core_catalog/bindings/ui.lm2#L12932):**

  ```lm2
  ui\window\sdl\SetWindowIcon(input_window input_icon)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_video.h:1722](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L1722) · [SDL_video.h:1747](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L1747)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_44eebe73bcbbbac0).

- [`ui\window\SetWindowOpacity`](../../docs/core_catalog/bindings/ui.lm2#L12767)

  Установите непрозрачность окна.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_SetWindowOpacity`](../../docs/core_catalog/bindings/ui.lm2#L12767):**

  ```lm2
  ui\window\sdl\SetWindowOpacity(input_window input_opacity)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_video.h:2686](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L2686) · [SDL_video.h:2705](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L2705)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_891b9ba628659153).

- [`ui\window\SetWindowProgressState`](../../docs/core_catalog/bindings/ui.lm2#L12578)

  Устанавливает состояние индикатора выполнения для значка панели задач данного окна.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_SetWindowProgressState`](../../docs/core_catalog/bindings/ui.lm2#L12578):**

  ```lm2
  ui\window\sdl\SetWindowProgressState(input_window input_state)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_video.h:2942](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L2942) · [SDL_video.h:2955](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L2955)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_dc31e7632f2bc450).

- [`ui\window\SetWindowProgressValue`](../../docs/core_catalog/bindings/ui.lm2#L12781)

  Устанавливает значение индикатора выполнения для значка панели задач данного окна.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_SetWindowProgressValue`](../../docs/core_catalog/bindings/ui.lm2#L12781):**

  ```lm2
  ui\window\sdl\SetWindowProgressValue(input_window input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_video.h:2970](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L2970) · [SDL_video.h:2983](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L2983)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9350cb957ccaf223).

- [`ui\window\SetWindowShape`](../../docs/core_catalog/bindings/ui.lm2#L12945)

  Установите форму прозрачного окна.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_SetWindowShape`](../../docs/core_catalog/bindings/ui.lm2#L12945):**

  ```lm2
  ui\window\sdl\SetWindowShape(input_window input_shape)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_video.h:2900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L2900) · [SDL_video.h:2926](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L2926)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_38c675e045efb8d0).

- [`ui\window\SetWindowSurfaceVSync`](../../docs/core_catalog/bindings/ui.lm2#L12811)

  Переключите VSync для поверхности окна.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_SetWindowSurfaceVSync`](../../docs/core_catalog/bindings/ui.lm2#L12811):**

  ```lm2
  ui\window\sdl\SetWindowSurfaceVSync(input_window input_vsync)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_video.h:2437](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L2437) · [SDL_video.h:2461](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L2461)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4b964f5595c0ea8a).

- [`ui\window\SetWindowTitle`](../../docs/core_catalog/bindings/ui.lm2#L12753)

  Установите заголовок окна.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_SetWindowTitle`](../../docs/core_catalog/bindings/ui.lm2#L12753):**

  ```lm2
  ui\window\sdl\SetWindowTitle(input_window input_title)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_video.h:1689](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L1689) · [SDL_video.h:1705](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L1705)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c88436d0a89c7f8c).

### Операции над рабочим состоянием

Следующие методы выполняют действия над состоянием и данными выбранного семейства.

| Аргументы | Назначение и применение |
| --- | --- |
| `window` | Окно с программным surface для обновления или проверки его наличия. |
| `rects`, `numrects` | Входной массив из numrects изменённых прямоугольников surface. |

- [`ui\window\UpdateWindowSurface`](../../docs/core_catalog/bindings/ui.lm2#L13402)

  Скопируйте поверхность окна на экран.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_UpdateWindowSurface`](../../docs/core_catalog/bindings/ui.lm2#L13402):**

  ```lm2
  ui\window\sdl\UpdateWindowSurface(input_window)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_video.h:2483](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L2483) · [SDL_video.h:2502](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L2502)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1a3a37802ea5bbb2).

- [`ui\window\UpdateWindowSurfaceRects`](../../docs/core_catalog/bindings/ui.lm2#L12739)

  Копирование участков поверхности окна на экран.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_UpdateWindowSurfaceRects`](../../docs/core_catalog/bindings/ui.lm2#L12739):**

  ```lm2
  ui\window\sdl\UpdateWindowSurfaceRects(input_window input_rects input_numrects)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_video.h:2504](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L2504) · [SDL_video.h:2531](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L2531)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_66b7a3606367d4e8).

- [`ui\window\WindowHasSurface`](../../docs/core_catalog/bindings/ui.lm2#L13409)

  Возвращает значение, имеет ли окно связанную с ним поверхность.

  **Результат:** true, если с окном связана поверхность, или false в противном случае.

  **Форма вызова [`SDL_WindowHasSurface`](../../docs/core_catalog/bindings/ui.lm2#L13409):**

  ```lm2
  ui\window\sdl\WindowHasSurface(input_window)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_video.h:2393](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L2393) · [SDL_video.h:2406](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L2406)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4b42b46f466d7ec0).

<a id="purpose-events"></a>
## События и платформенное окружение

События связывают окно с вводом и изменениями состояния платформы.

### Настройки и обработчики

Настройки задают параметры дальнейшей работы; callback связывает событие с обработчиком приложения.

| Аргументы | Назначение и применение |
| --- | --- |
| `platformAttribCallback`, `surfaceAttribCallback`, `contextAttribCallback`, `userdata` | Обработчики предоставляют дополнительные атрибуты EGL display/surface/context и получают userdata. |
| `attr`, `value`, `interval` | GL attr выбирает задаваемый атрибут, value — его значение. Interval задаёт интервал обмена OpenGL buffers: 0 без ожидания, 1 каждый цикл обновления. |
| `window`, `on_top`, `fill` | Window — изменяемое окно; on_top удерживает его сверху, fill разрешает заполнять документ в браузере. |
| `callback`, `callback_data` | Hit-test обработчик получает позицию в окне и callback_data и определяет действие в этой области. |
| `rect` | Входной прямоугольник ограничения мыши внутри окна; NULL снимает ограничение. |

EnableScreenSaver/DisableScreenSaver/ScreenSaverEnabled не принимают аргументов и управляют системной заставкой.

- [`ui\window\DisableScreenSaver`](../../docs/core_catalog/bindings/ui.lm2#L13131)

  Предотвратите погасание экрана с помощью заставки.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_DisableScreenSaver`](../../docs/core_catalog/bindings/ui.lm2#L13131):**

  ```lm2
  ui\window\sdl\DisableScreenSaver()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [SDL_video.h:3054](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L3054) · [SDL_video.h:3073](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L3073)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5f7e30298aff23c2).

- [`ui\window\EGL_SetAttributeCallbacks`](../../docs/core_catalog/bindings/ui.lm2#L12474)

  Устанавливает callback для определения пользовательских array EGLAttrib для инициализации EGL.

  **Форма вызова [`SDL_EGL_SetAttributeCallbacks`](../../docs/core_catalog/bindings/ui.lm2#L12474):**

  ```lm2
  ui\window\sdl\EGL_SetAttributeCallbacks(input_platformAttribCallback input_surfaceAttribCallback input_contextAttribCallback input_userdata)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_video.h:3377](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L3377) · [SDL_video.h:3397](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L3397)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_609bf7c5e3fe44b2).

- [`ui\window\EnableScreenSaver`](../../docs/core_catalog/bindings/ui.lm2#L13138)

  Разрешить закрытие экрана с помощью заставки.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_EnableScreenSaver`](../../docs/core_catalog/bindings/ui.lm2#L13138):**

  ```lm2
  ui\window\sdl\EnableScreenSaver()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [SDL_video.h:3039](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L3039) · [SDL_video.h:3052](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L3052)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_58bc677efcf4c2a1).

- [`ui\window\GL_SetAttribute`](../../docs/core_catalog/bindings/ui.lm2#L12488)

  Установите атрибут окна OpenGL перед созданием окна.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_GL_SetAttribute`](../../docs/core_catalog/bindings/ui.lm2#L12488):**

  ```lm2
  ui\window\sdl\GL_SetAttribute(input_attr input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_video.h:3225](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L3225) · [SDL_video.h:3246](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L3246)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ded2a9d2bd1e1228).

- [`ui\window\GL_SetSwapInterval`](../../docs/core_catalog/bindings/ui.lm2#L12395)

  Установите интервал замены для текущего context OpenGL.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_GL_SetSwapInterval`](../../docs/core_catalog/bindings/ui.lm2#L12395):**

  ```lm2
  ui\window\sdl\GL_SetSwapInterval(input_interval)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_video.h:3401](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L3401) · [SDL_video.h:3430](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L3430)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0b81c4a5c435e9ca).

- [`ui\window\ScreenSaverEnabled`](../../docs/core_catalog/bindings/ui.lm2#L13145)

  Проверьте, включена ли в данный момент заставка.

  **Результат:** true, если заставка включена, false, если она отключена.

  **Форма вызова [`SDL_ScreenSaverEnabled`](../../docs/core_catalog/bindings/ui.lm2#L13145):**

  ```lm2
  ui\window\sdl\ScreenSaverEnabled()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [SDL_video.h:3021](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L3021) · [SDL_video.h:3037](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L3037)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_11554770d5bea874).

- [`ui\window\SetWindowAlwaysOnTop`](../../docs/core_catalog/bindings/ui.lm2#L12678)

  Установите окно так, чтобы оно всегда было выше других.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_SetWindowAlwaysOnTop`](../../docs/core_catalog/bindings/ui.lm2#L12678):**

  ```lm2
  ui\window\sdl\SetWindowAlwaysOnTop(input_window input_on_top)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_video.h:2135](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L2135) · [SDL_video.h:2152](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L2152)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8002cd5e2b4fe0c8).

- [`ui\window\SetWindowFillDocument`](../../docs/core_catalog/bindings/ui.lm2#L12605)

  Установите окно для заполнения текущего пространства документа (только Emscripten).

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_SetWindowFillDocument`](../../docs/core_catalog/bindings/ui.lm2#L12605):**

  ```lm2
  ui\window\sdl\SetWindowFillDocument(input_window input_fill)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_video.h:2154](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L2154) · [SDL_video.h:2183](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L2183)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_104edc2e65daf1c1).

- [`ui\window\SetWindowHitTest`](../../docs/core_catalog/bindings/ui.lm2#L12564)

  Обеспечьте callback, который определяет, имеет ли область окна специальные свойства.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_SetWindowHitTest`](../../docs/core_catalog/bindings/ui.lm2#L12564):**

  ```lm2
  ui\window\sdl\SetWindowHitTest(input_window input_callback input_callback_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_video.h:2856](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L2856) · [SDL_video.h:2898](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L2898)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d1177b1ff1001b4c).

- [`ui\window\SetWindowMouseRect`](../../docs/core_catalog/bindings/ui.lm2#L12722)

  Ограничивает курсор указанной областью окна.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_SetWindowMouseRect`](../../docs/core_catalog/bindings/ui.lm2#L12722):**

  ```lm2
  ui\window\sdl\SetWindowMouseRect(input_window input_rect)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_video.h:2647](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L2647) · [SDL_video.h:2667](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L2667)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c4bb81d29e0a1ca4).

### Чтение состояния и параметров

Запросы возвращают свойства существующего объекта, размеры и результаты предыдущей работы.

| Аргументы | Назначение и применение |
| --- | --- |
| `proc` | Имя функции OpenGL/EGL, адрес которой запрашивается. |
| `attr`, `value`, `interval` | GetAttribute записывает значение выбранного attr через value; GetSwapInterval записывает интервал обмена через interval. |
| `index`, `id`, `window` | Index выбирает видеодрайвер; id — SDL_WindowID для поиска окна. Window выбирает окно для остальных запросов. |
| `size`, `rect`, `count` | ICCProfile записывает длину возвращённого профиля в байтах через size. SafeArea заполняет rect, GetWindows — число окон через count. |

- [`ui\window\EGL_GetCurrentConfig`](../../docs/core_catalog/bindings/ui.lm2#L13091)

  Получите текущую активную конфигурацию EGL.

  **Результат:** текущая активная конфигурация EGL или NULL в случае сбоя; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_EGL_GetCurrentConfig`](../../docs/core_catalog/bindings/ui.lm2#L13091):**

  ```lm2
  ui\window\sdl\EGL_GetCurrentConfig()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [SDL_video.h:3352](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L3352) · [SDL_video.h:3362](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L3362)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2c6d1553b07caaba).

- [`ui\window\EGL_GetProcAddress`](../../docs/core_catalog/bindings/ui.lm2#L12363)

  Получите библиотечную function EGL по имени.

  **Результат:** pointer на именованную function EGL. Возвращенный pointer должен быть приведен к соответствующей signature function.

  **Форма вызова [`SDL_EGL_GetProcAddress`](../../docs/core_catalog/bindings/ui.lm2#L12363):**

  ```lm2
  ui\window\sdl\EGL_GetProcAddress(input_proc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_video.h:3160](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L3160) · [SDL_video.h:3177](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L3177)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8628d86f9a1f5105).

- [`ui\window\GL_GetAttribute`](../../docs/core_catalog/bindings/ui.lm2#L12502)

  Получите фактическое значение атрибута из текущего context.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_GL_GetAttribute`](../../docs/core_catalog/bindings/ui.lm2#L12502):**

  ```lm2
  ui\window\sdl\GL_GetAttribute(input_attr input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_video.h:3248](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L3248) · [SDL_video.h:3264](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L3264)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_90a4b122207659ea).

- [`ui\window\GL_GetCurrentContext`](../../docs/core_catalog/bindings/ui.lm2#L13111)

  Получите текущий активный context OpenGL.

  **Результат:** текущий активный context OpenGL или NULL в случае сбоя; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_GL_GetCurrentContext`](../../docs/core_catalog/bindings/ui.lm2#L13111):**

  ```lm2
  ui\window\sdl\GL_GetCurrentContext()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [SDL_video.h:3326](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L3326) · [SDL_video.h:3338](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L3338)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0169c8e48f0b40a4).

- [`ui\window\GL_GetCurrentWindow`](../../docs/core_catalog/bindings/ui.lm2#L13176)

  Получите текущее активное окно OpenGL.

  **Результат:** текущее активное окно OpenGL в случае успеха или NULL в случае сбоя; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_GL_GetCurrentWindow`](../../docs/core_catalog/bindings/ui.lm2#L13176):**

  ```lm2
  ui\window\sdl\GL_GetCurrentWindow()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [SDL_video.h:3314](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L3314) · [SDL_video.h:3324](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L3324)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ce73d5d4f9e35ceb).

- [`ui\window\GL_GetProcAddress`](../../docs/core_catalog/bindings/ui.lm2#L12371)

  Получите function OpenGL по имени.

  **Результат:** pointer на именованную function OpenGL. Возвращенный pointer должен быть приведен к соответствующей signature function.

  **Форма вызова [`SDL_GL_GetProcAddress`](../../docs/core_catalog/bindings/ui.lm2#L12371):**

  ```lm2
  ui\window\sdl\GL_GetProcAddress(input_proc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_video.h:3105](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L3105) · [SDL_video.h:3158](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L3158)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c3c4f5754bc13823).

- [`ui\window\GL_GetSwapInterval`](../../docs/core_catalog/bindings/ui.lm2#L13534)

  Получите интервал подкачки для текущего context OpenGL.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_GL_GetSwapInterval`](../../docs/core_catalog/bindings/ui.lm2#L13534):**

  ```lm2
  ui\window\sdl\GL_GetSwapInterval(input_interval)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_video.h:3432](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L3432) · [SDL_video.h:3451](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L3451)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5b1d698fc2d70a54).

- [`ui\window\GetCurrentVideoDriver`](../../docs/core_catalog/bindings/ui.lm2#L13155)

  Получите имя инициализированного в данный момент видеодрайвера.

  **Результат:** имя текущего видеодрайвера или NULL, если драйвер не был инициализирован.

  **Форма вызова [`SDL_GetCurrentVideoDriver`](../../docs/core_catalog/bindings/ui.lm2#L13155):**

  ```lm2
  ui\window\sdl\GetCurrentVideoDriver()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [SDL_video.h:587](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L587) · [SDL_video.h:604](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L604)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_36829273fa2d2295).

- [`ui\window\GetNumVideoDrivers`](../../docs/core_catalog/bindings/ui.lm2#L13165)

  Получите количество видеодрайверов, скомпилированных в SDL.

  **Результат:** количество встроенных видеодрайверов.

  **Форма вызова [`SDL_GetNumVideoDrivers`](../../docs/core_catalog/bindings/ui.lm2#L13165):**

  ```lm2
  ui\window\sdl\GetNumVideoDrivers()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [SDL_video.h:552](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L552) · [SDL_video.h:563](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L563)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c5fc7f2d9f847bd3).

- [`ui\window\GetVideoDriver`](../../docs/core_catalog/bindings/ui.lm2#L12383)

  Получите имя встроенного видеодрайвера.

  **Результат:** имя видеодрайвера с заданным **index** или NULL, если index выходит за пределы.

  **Форма вызова [`SDL_GetVideoDriver`](../../docs/core_catalog/bindings/ui.lm2#L12383):**

  ```lm2
  ui\window\sdl\GetVideoDriver(input_index)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_video.h:565](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L565) · [SDL_video.h:585](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L585)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_84f28b5566501b4a).

- [`ui\window\GetWindowFromID`](../../docs/core_catalog/bindings/ui.lm2#L12302)

  Получите окно из сохраненного ID.

  **Результат:** окно, связанное с `id` или NULL, если оно не существует; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_GetWindowFromID`](../../docs/core_catalog/bindings/ui.lm2#L12302):**

  ```lm2
  ui\window\sdl\GetWindowFromID(input_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_video.h:1468](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L1468) · [SDL_video.h:1484](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L1484)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6d24cf13e5e7c14b).

- [`ui\window\GetWindowICCProfile`](../../docs/core_catalog/bindings/ui.lm2#L13069)

  Получите необработанные данные профиля ICC для экрана, на котором в данный момент открыто окно.

  **Результат:** необработанные данные профиля ICC в случае успеха или NULL в случае неудачи; позвоните SDL_GetError() для получения дополнительной информации. Его следует освободить с помощью SDL_free(), когда он больше не нужен.

  **Форма вызова [`SDL_GetWindowICCProfile`](../../docs/core_catalog/bindings/ui.lm2#L13069):**

  ```lm2
  ui\window\sdl\GetWindowICCProfile(input_window input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_video.h:1052](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L1052) · [SDL_video.h:1065](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L1065)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_877ea54c41c6826c).

- [`ui\window\GetWindowID`](../../docs/core_catalog/bindings/ui.lm2#L13314)

  Получите числовой ID окна.

  **Результат:** ID окна в случае успеха или 0 в случае неудачи; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_GetWindowID`](../../docs/core_catalog/bindings/ui.lm2#L13314):**

  ```lm2
  ui\window\sdl\GetWindowID(input_window)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_video.h:1450](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L1450) · [SDL_video.h:1466](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L1466)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b663f1d6ea172c94).

- [`ui\window\GetWindowMouseRect`](../../docs/core_catalog/bindings/ui.lm2#L13431)

  Получите прямоугольник ограничения мыши окна.

  **Результат:** pointer на прямоугольник ограничения мыши окна или NULL, если его нет.

  **Форма вызова [`SDL_GetWindowMouseRect`](../../docs/core_catalog/bindings/ui.lm2#L13431):**

  ```lm2
  ui\window\sdl\GetWindowMouseRect(input_window)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_video.h:2669](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L2669) · [SDL_video.h:2684](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L2684)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_02f0415607aac07e).

- [`ui\window\GetWindowSafeArea`](../../docs/core_catalog/bindings/ui.lm2#L12918)

  Найдите безопасную зону для этого окна.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_GetWindowSafeArea`](../../docs/core_catalog/bindings/ui.lm2#L12918):**

  ```lm2
  ui\window\sdl\GetWindowSafeArea(input_window input_rect)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_video.h:1876](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L1876) · [SDL_video.h:1896](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L1896)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6348dcd7e8ad8df5).

- [`ui\window\GetWindows`](../../docs/core_catalog/bindings/ui.lm2#L13521)

  Получите список допустимых окон.

  **Результат:** завершенный array pointer NULL SDL_Window или NULL в случае сбоя; вызовите SDL_GetError() для получения дополнительной информации. Это единственное выделение, которое следует освободить с помощью SDL_free(), когда оно больше не нужно.

  **Форма вызова [`SDL_GetWindows`](../../docs/core_catalog/bindings/ui.lm2#L13521):**

  ```lm2
  ui\window\sdl\GetWindows(input_count)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_video.h:1081](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L1081) · [SDL_video.h:1095](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L1095)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_501185f51fde4e7d).

### Операции над рабочим состоянием

Следующие методы выполняют действия над состоянием и данными выбранного семейства.

| Аргументы | Назначение и применение |
| --- | --- |
| `window`, `context` | Window — окно для обмена buffers, синхронизации или уведомления. MakeCurrent связывает окно с переданным OpenGL context. |
| `operation` | SDL_FlashOperation выбирает, как привлекать внимание к окну. |
| `extension`, `path` | Extension — проверяемое имя расширения OpenGL; path — библиотека для загрузки, NULL выбирает системную. |

- [`ui\window\FlashWindow`](../../docs/core_catalog/bindings/ui.lm2#L12534)

  Запросите окно, чтобы привлечь внимание пользователя.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_FlashWindow`](../../docs/core_catalog/bindings/ui.lm2#L12534):**

  ```lm2
  ui\window\sdl\FlashWindow(input_window input_operation)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_video.h:2928](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L2928) · [SDL_video.h:2940](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L2940)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_12e29b306a54150f).

- [`ui\window\GL_ExtensionSupported`](../../docs/core_catalog/bindings/ui.lm2#L12340)

  Проверьте, поддерживается ли расширение OpenGL для текущего context.

  **Результат:** true, если расширение поддерживается, в противном случае — false.

  **Форма вызова [`SDL_GL_ExtensionSupported`](../../docs/core_catalog/bindings/ui.lm2#L12340):**

  ```lm2
  ui\window\sdl\GL_ExtensionSupported(input_extension)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_video.h:3190](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L3190) · [SDL_video.h:3211](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L3211)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_becfacc3e4b47719).

- [`ui\window\GL_LoadLibrary`](../../docs/core_catalog/bindings/ui.lm2#L12351)

  Динамически загружать библиотеку OpenGL.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_GL_LoadLibrary`](../../docs/core_catalog/bindings/ui.lm2#L12351):**

  ```lm2
  ui\window\sdl\GL_LoadLibrary(input_path)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_video.h:3081](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L3081) · [SDL_video.h:3103](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L3103)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_bee34dcccf7ecdf6).

- [`ui\window\GL_MakeCurrent`](../../docs/core_catalog/bindings/ui.lm2#L12548)

  Настройте context OpenGL для рендеринга в окно OpenGL.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_GL_MakeCurrent`](../../docs/core_catalog/bindings/ui.lm2#L12548):**

  ```lm2
  ui\window\sdl\GL_MakeCurrent(input_window input_context)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_video.h:3296](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L3296) · [SDL_video.h:3312](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L3312)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6a0e855ab20ac364).

- [`ui\window\GL_SwapWindow`](../../docs/core_catalog/bindings/ui.lm2#L13332)

  Обновите окно с помощью рендеринга OpenGL.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_GL_SwapWindow`](../../docs/core_catalog/bindings/ui.lm2#L13332):**

  ```lm2
  ui\window\sdl\GL_SwapWindow(input_window)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_video.h:3453](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L3453) · [SDL_video.h:3471](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L3471)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3a39e7e961937190).

- [`ui\window\SyncWindow`](../../docs/core_catalog/bindings/ui.lm2#L13395)

  Блокировать до тех пор, пока не будет завершено любое ожидающее состояние окна.

  **Результат:** true в случае успеха или false, если время ожидания операции истекло до того, как окно перешло в запрошенное состояние.

  **Форма вызова [`SDL_SyncWindow`](../../docs/core_catalog/bindings/ui.lm2#L13395):**

  ```lm2
  ui\window\sdl\SyncWindow(input_window)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_video.h:2362](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L2362) · [SDL_video.h:2391](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L2391)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ea0c17ac0015abe6).

### Подготовка и сброс состояния

Создание и инициализация подготавливают рабочее состояние; reset возвращает его к исходной точке выбранного протокола.

Без аргументов. Возвращает атрибуты создаваемого OpenGL context к значениям по умолчанию.

- [`ui\window\GL_ResetAttributes`](../../docs/core_catalog/bindings/ui.lm2#L13191)

  Сбросьте все ранее установленные атрибуты context OpenGL к значениям по умолчанию.

  **Форма вызова [`SDL_GL_ResetAttributes`](../../docs/core_catalog/bindings/ui.lm2#L13191):**

  ```lm2
  ui\window\sdl\GL_ResetAttributes()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [SDL_video.h:3213](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L3213) · [SDL_video.h:3223](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L3223)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c571ba5a39a02311).

### Завершение и освобождение

Завершающие операции закрывают обмен или освобождают принадлежащие объекту ресурсы.

Без аргументов. Освобождает библиотеку OpenGL, загруженную SDL_GL_LoadLibrary.

- [`ui\window\GL_UnloadLibrary`](../../docs/core_catalog/bindings/ui.lm2#L13197)

  Выгрузите библиотеку OpenGL, ранее загруженную функцией SDL_GL_LoadLibrary().

  **Форма вызова [`SDL_GL_UnloadLibrary`](../../docs/core_catalog/bindings/ui.lm2#L13197):**

  ```lm2
  ui\window\sdl\GL_UnloadLibrary()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [SDL_video.h:3179](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L3179) · [SDL_video.h:3188](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L3188)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_55c7e2612ae9e3ce).

[Все группы операторов](../operators.ru.md)
