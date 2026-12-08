# graphics:microui — справка по методам

Закреплённая версия исходников: `0850aba86095`. Лицензия: MIT.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени аргумента, его типу и контексту функции; источники приведены у соответствующей функции.

<a id="method-capi_cd5612ad9db98577"></a>
## `mu_begin`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@mu_Context` | Контекст пользовательского интерфейса непосредственного режима: ввод, компоновка и рисование. † |

```c
void mu_begin ( mu_Context * ctx )
```

**Нативный результат:** `void`.

**Форма вызова [`mu_begin`](../ui.lm2#L757):**

```lm2
ui\microui\mu_begin(input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [microui.c:138](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-138)

Источник: [microui.h:221](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L221)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: microui: mu_begin](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L221)


<a id="method-capi_ec41f61be4d8bbee"></a>
## `mu_begin_panel_ex`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@mu_Context` | Контекст пользовательского интерфейса непосредственного режима: ввод, компоновка и рисование. † |
| `name` | `const_char_ptr` | Имя, идентифицирующее контейнер, панель или всплывающее окно. † |
| `opt` | `int` | Битовая комбинация параметров MU_OPT элемента интерфейса или размещения. † |

```c
void mu_begin_panel_ex ( mu_Context * ctx , const char * name , int opt )
```

**Нативный результат:** `void`.

**Форма вызова [`mu_begin_panel_ex`](../ui.lm2#L137):**

```lm2
ui\microui\mu_begin_panel_ex(input_ctx input_name input_opt)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [microui.c:1191](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-1191)

Источник: [microui.h:293](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L293) · [microui.h:293](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/microui/src/microui.h#L293)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: microui: mu_begin_panel_ex](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L293)


<a id="method-capi_7f2c7a678beb9097"></a>
## `mu_begin_popup`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@mu_Context` | Контекст пользовательского интерфейса непосредственного режима: ввод, компоновка и рисование. † |
| `name` | `const_char_ptr` | Имя, идентифицирующее контейнер, панель или всплывающее окно. † |

**Тип результата LMX:** `int`.

```c
int mu_begin_popup ( mu_Context * ctx , const char * name )
```

**Нативный результат:** `int`.

**Форма вызова [`mu_begin_popup`](../ui.lm2#L61):**

```lm2
ui\microui\mu_begin_popup(input_ctx input_name)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [microui.c:1179](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-1179)

Источник: [microui.h:291](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L291) · [microui.h:291](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/microui/src/microui.h#L291)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: microui: mu_begin_popup](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L291)


<a id="method-capi_0a37f6f91a932946"></a>
## `mu_begin_treenode_ex`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@mu_Context` | Контекст пользовательского интерфейса непосредственного режима: ввод, компоновка и рисование. † |
| `label` | `const_char_ptr` | Текстовая подпись элемента интерфейса. † |
| `opt` | `int` | Битовая комбинация параметров MU_OPT элемента интерфейса или размещения. † |

**Тип результата LMX:** `int`.

```c
int mu_begin_treenode_ex ( mu_Context * ctx , const char * label , int opt )
```

**Нативный результат:** `int`.

**Форма вызова [`mu_begin_treenode_ex`](../ui.lm2#L118):**

```lm2
ui\microui\mu_begin_treenode_ex(input_ctx input_label input_opt)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [microui.c:972](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-972)

Источник: [microui.h:286](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L286) · [microui.h:286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/microui/src/microui.h#L286)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: microui: mu_begin_treenode_ex](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L286)


<a id="method-capi_b96ef646545a947b"></a>
## `mu_begin_window_ex`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@mu_Context` | Контекст пользовательского интерфейса непосредственного режима: ввод, компоновка и рисование. † |
| `title` | `const_char_ptr` | Текст заголовка элемента интерфейса или окна. † |
| `rect` | `mu_Rect` | Прямоугольник, задающий элемент интерфейса, область рисования или область отсечения. † |
| `opt` | `int` | Битовая комбинация параметров MU_OPT элемента интерфейса или размещения. † |

**Тип результата LMX:** `int`.

```c
int mu_begin_window_ex ( mu_Context * ctx , const char * title , mu_Rect rect , int opt )
```

**Нативный результат:** `int`.

**Форма вызова [`mu_begin_window_ex`](../ui.lm2#L169):**

```lm2
ui\microui\mu_begin_window_ex(input_ctx input_title input_rect input_opt)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [microui.c:1083](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-1083)

Источник: [microui.h:288](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L288) · [microui.h:288](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/microui/src/microui.h#L288)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: microui: mu_begin_window_ex](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L288)


<a id="method-capi_b37e0f4a1dcce090"></a>
## `mu_bring_to_front`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@mu_Context` | Контекст пользовательского интерфейса непосредственного режима: ввод, компоновка и рисование. † |
| `cnt` | `@mu_Container` | Контейнер, который требуется переместить на передний план. † |

```c
void mu_bring_to_front ( mu_Context * ctx , mu_Container * cnt )
```

**Нативный результат:** `void`.

**Форма вызова [`mu_bring_to_front`](../ui.lm2#L534):**

```lm2
ui\microui\mu_bring_to_front(input_ctx input_cnt)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [microui.c:337](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-337)

Источник: [microui.h:233](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L233) · [microui.h:233](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/microui/src/microui.h#L233)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: microui: mu_bring_to_front](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L233)


<a id="method-capi_bb254a3d1f6ce65d"></a>
## `mu_button_ex`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@mu_Context` | Контекст пользовательского интерфейса непосредственного режима: ввод, компоновка и рисование. † |
| `label` | `const_char_ptr` | Текстовая подпись элемента интерфейса. † |
| `icon` | `int` | Необязательный идентификатор встроенного значка кнопки. † |
| `opt` | `int` | Битовая комбинация параметров MU_OPT элемента интерфейса или размещения. † |

**Тип результата LMX:** `int`.

```c
int mu_button_ex ( mu_Context * ctx , const char * label , int icon , int opt )
```

**Нативный результат:** `int`.

**Форма вызова [`mu_button_ex`](../ui.lm2#L153):**

```lm2
ui\microui\mu_button_ex(input_ctx input_label input_icon input_opt)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [microui.c:732](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-732)

Источник: [microui.h:279](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L279) · [microui.h:279](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/microui/src/microui.h#L279)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: microui: mu_button_ex](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L279)


<a id="method-capi_05763b940ffc14fe"></a>
## `mu_check_clip`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@mu_Context` | Контекст пользовательского интерфейса непосредственного режима: ввод, компоновка и рисование. † |
| `r` | `mu_Rect` | Прямоугольник, проверяемый относительно текущей области отсечения. † |

**Тип результата LMX:** `int`.

```c
int mu_check_clip ( mu_Context * ctx , mu_Rect r )
```

**Нативный результат:** `int`.

**Форма вызова [`mu_check_clip`](../ui.lm2#L427):**

```lm2
ui\microui\mu_check_clip(input_ctx input_r)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [microui.c:266](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-266)

Источник: [microui.h:230](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L230) · [microui.h:230](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/microui/src/microui.h#L230)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: microui: mu_check_clip](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L230)


<a id="method-capi_45100e8e7c3ae024"></a>
## `mu_checkbox`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@mu_Context` | Контекст пользовательского интерфейса непосредственного режима: ввод, компоновка и рисование. † |
| `label` | `const_char_ptr` | Текстовая подпись элемента интерфейса. † |
| `state` | `@int` | Состояние флажка, считываемое и изменяемое элементом интерфейса. † |

**Тип результата LMX:** `int`.

```c
int mu_checkbox ( mu_Context * ctx , const char * label , int * state )
```

**Нативный результат:** `int`.

**Форма вызова [`mu_checkbox`](../ui.lm2#L200):**

```lm2
ui\microui\mu_checkbox(input_ctx input_label input_state)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [microui.c:750](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-750)

Источник: [microui.h:280](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L280) · [microui.h:280](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/microui/src/microui.h#L280)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: microui: mu_checkbox](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L280)


<a id="method-capi_b443fcf4cc0970b5"></a>
## `mu_color`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `int` | Красная компонента цвета. † |
| `g` | `int` | Зелёная компонента цвета. † |
| `b` | `int` | Синяя компонента цвета. † |
| `a` | `int` | Альфа- компонента цвета. † |

**Тип результата LMX:** `mu_Color`.

```c
mu_Color mu_color ( int r , int g , int b , int a )
```

**Нативный результат:** `mu_Color`.

**Форма вызова [`mu_color`](../ui.lm2#L23):**

```lm2
ui\microui\mu_color(input_r input_g input_b input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [microui.c:90](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-90)

Источник: [microui.h:218](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L218) · [microui.h:218](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/microui/src/microui.h#L218)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: microui: mu_color](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L218)


<a id="method-capi_ccba02d05aeb0903"></a>
## `mu_draw_box`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@mu_Context` | Контекст пользовательского интерфейса непосредственного режима: ввод, компоновка и рисование. † |
| `rect` | `mu_Rect` | Прямоугольник, задающий элемент интерфейса, область рисования или область отсечения. † |
| `color` | `mu_Color` | Цвет рисования в представлении RGBA. † |

```c
void mu_draw_box ( mu_Context * ctx , mu_Rect rect , mu_Color color )
```

**Нативный результат:** `void`.

**Форма вызова [`mu_draw_box`](../ui.lm2#L480):**

```lm2
ui\microui\mu_draw_box(input_ctx input_rect input_color)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [microui.c:477](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-477)

Источник: [microui.h:251](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L251) · [microui.h:251](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/microui/src/microui.h#L251)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: microui: mu_draw_box](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L251)


<a id="method-capi_9c527178352816c4"></a>
## `mu_draw_control_frame`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@mu_Context` | Контекст пользовательского интерфейса непосредственного режима: ввод, компоновка и рисование. † |
| `id` | `mu_Id` | Идентификатор элемента интерфейса для состояния фокуса и взаимодействия. † |
| `rect` | `mu_Rect` | Прямоугольник, задающий элемент интерфейса, область рисования или область отсечения. † |
| `colorid` | `int` | Индекс цвета стиля, выбирающий цвет элемента интерфейса. † |
| `opt` | `int` | Битовая комбинация параметров MU_OPT элемента интерфейса или размещения. † |

```c
void mu_draw_control_frame ( mu_Context * ctx , mu_Id id , mu_Rect rect , int colorid , int opt )
```

**Нативный результат:** `void`.

**Форма вызова [`mu_draw_control_frame`](../ui.lm2#L415):**

```lm2
ui\microui\mu_draw_control_frame(input_ctx input_id input_rect input_colorid input_opt)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [microui.c:643](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-643)

Источник: [microui.h:263](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L263) · [microui.h:263](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/microui/src/microui.h#L263)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: microui: mu_draw_control_frame](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L263)


<a id="method-capi_c5d789809e7c95ec"></a>
## `mu_draw_control_text`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@mu_Context` | Контекст пользовательского интерфейса непосредственного режима: ввод, компоновка и рисование. † |
| `str` | `const_char_ptr` | Символьные данные, обрабатываемые текстовой операцией. † |
| `rect` | `mu_Rect` | Прямоугольник, задающий элемент интерфейса, область рисования или область отсечения. † |
| `colorid` | `int` | Индекс цвета стиля, выбирающий цвет элемента интерфейса. † |
| `opt` | `int` | Битовая комбинация параметров MU_OPT элемента интерфейса или размещения. † |

```c
void mu_draw_control_text ( mu_Context * ctx , const char * str , mu_Rect rect , int colorid , int opt )
```

**Нативный результат:** `void`.

**Форма вызова [`mu_draw_control_text`](../ui.lm2#L186):**

```lm2
ui\microui\mu_draw_control_text(input_ctx input_str input_rect input_colorid input_opt)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [microui.c:652](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-652)

Источник: [microui.h:264](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L264) · [microui.h:264](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/microui/src/microui.h#L264)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: microui: mu_draw_control_text](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L264)


<a id="method-capi_c87d5671af99e7ed"></a>
## `mu_draw_icon`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@mu_Context` | Контекст пользовательского интерфейса непосредственного режима: ввод, компоновка и рисование. † |
| `id` | `int` | Идентификатор встроенного значка для рисования. † |
| `rect` | `mu_Rect` | Прямоугольник, задающий элемент интерфейса, область рисования или область отсечения. † |
| `color` | `mu_Color` | Цвет рисования в представлении RGBA. † |

```c
void mu_draw_icon ( mu_Context * ctx , int id , mu_Rect rect , mu_Color color )
```

**Нативный результат:** `void`.

**Форма вызова [`mu_draw_icon`](../ui.lm2#L353):**

```lm2
ui\microui\mu_draw_icon(input_ctx input_id input_rect input_color)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [microui.c:507](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-507)

Источник: [microui.h:253](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L253) · [microui.h:253](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/microui/src/microui.h#L253)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: microui: mu_draw_icon](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L253)


<a id="method-capi_7f31eaa7dc8c1e50"></a>
## `mu_draw_rect`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@mu_Context` | Контекст пользовательского интерфейса непосредственного режима: ввод, компоновка и рисование. † |
| `rect` | `mu_Rect` | Прямоугольник, задающий элемент интерфейса, область рисования или область отсечения. † |
| `color` | `mu_Color` | Цвет рисования в представлении RGBA. † |

```c
void mu_draw_rect ( mu_Context * ctx , mu_Rect rect , mu_Color color )
```

**Нативный результат:** `void`.

**Форма вызова [`mu_draw_rect`](../ui.lm2#L487):**

```lm2
ui\microui\mu_draw_rect(input_ctx input_rect input_color)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [microui.c:466](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-466)

Источник: [microui.h:250](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L250) · [microui.h:250](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/microui/src/microui.h#L250)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: microui: mu_draw_rect](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L250)


<a id="method-capi_0f5f7940de6338f7"></a>
## `mu_draw_text`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@mu_Context` | Контекст пользовательского интерфейса непосредственного режима: ввод, компоновка и рисование. † |
| `font` | `mu_Font` | Шрифт для рисования текста. † |
| `str` | `const_char_ptr` | Символьные данные, обрабатываемые текстовой операцией. † |
| `len` | `int` | Длина выводимого текста; специальное значение API выбирает строку, завершаемую нулём. † |
| `pos` | `mu_Vec2` | Положение начала рисования текста. † |
| `color` | `mu_Color` | Цвет рисования в представлении RGBA. † |

```c
void mu_draw_text ( mu_Context * ctx , mu_Font font , const char * str , int len , mu_Vec2 pos , mu_Color color )
```

**Нативный результат:** `void`.

**Форма вызова [`mu_draw_text`](../ui.lm2#L372):**

```lm2
ui\microui\mu_draw_text(input_ctx input_font input_str input_len input_pos input_color)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [microui.c:485](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-485)

Источник: [microui.h:252](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L252) · [microui.h:252](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/microui/src/microui.h#L252)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: microui: mu_draw_text](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L252)


<a id="method-capi_5aec43c5e9520547"></a>
## `mu_end`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@mu_Context` | Контекст пользовательского интерфейса непосредственного режима: ввод, компоновка и рисование. † |

```c
void mu_end ( mu_Context * ctx )
```

**Нативный результат:** `void`.

**Форма вызова [`mu_end`](../ui.lm2#L762):**

```lm2
ui\microui\mu_end(input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [microui.c:156](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-156)

Источник: [microui.h:222](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L222)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: microui: mu_end](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L222)


<a id="method-capi_534a833699627fa8"></a>
## `mu_end_panel`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@mu_Context` | Контекст пользовательского интерфейса непосредственного режима: ввод, компоновка и рисование. † |

```c
void mu_end_panel ( mu_Context * ctx )
```

**Нативный результат:** `void`.

**Форма вызова [`mu_end_panel`](../ui.lm2#L767):**

```lm2
ui\microui\mu_end_panel(input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [microui.c:1205](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-1205)

Источник: [microui.h:294](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L294)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: microui: mu_end_panel](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L294)


<a id="method-capi_78bd37124d0e84ff"></a>
## `mu_end_popup`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@mu_Context` | Контекст пользовательского интерфейса непосредственного режима: ввод, компоновка и рисование. † |

```c
void mu_end_popup ( mu_Context * ctx )
```

**Нативный результат:** `void`.

**Форма вызова [`mu_end_popup`](../ui.lm2#L772):**

```lm2
ui\microui\mu_end_popup(input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [microui.c:1186](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-1186)

Источник: [microui.h:292](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L292)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: microui: mu_end_popup](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L292)


<a id="method-capi_d8c8b7ec74853b0a"></a>
## `mu_end_treenode`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@mu_Context` | Контекст пользовательского интерфейса непосредственного режима: ввод, компоновка и рисование. † |

```c
void mu_end_treenode ( mu_Context * ctx )
```

**Нативный результат:** `void`.

**Форма вызова [`mu_end_treenode`](../ui.lm2#L777):**

```lm2
ui\microui\mu_end_treenode(input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [microui.c:982](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-982)

Источник: [microui.h:287](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L287)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: microui: mu_end_treenode](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L287)


<a id="method-capi_4c3ba45c0ba43af6"></a>
## `mu_end_window`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@mu_Context` | Контекст пользовательского интерфейса непосредственного режима: ввод, компоновка и рисование. † |

```c
void mu_end_window ( mu_Context * ctx )
```

**Нативный результат:** `void`.

**Форма вызова [`mu_end_window`](../ui.lm2#L782):**

```lm2
ui\microui\mu_end_window(input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [microui.c:1162](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-1162)

Источник: [microui.h:289](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L289)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: microui: mu_end_window](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L289)


<a id="method-capi_461d2d4ceb40b242"></a>
## `mu_get_clip_rect`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@mu_Context` | Контекст пользовательского интерфейса непосредственного режима: ввод, компоновка и рисование. † |

**Тип результата LMX:** `mu_Rect`.

```c
mu_Rect mu_get_clip_rect ( mu_Context * ctx )
```

**Нативный результат:** `mu_Rect`.

**Форма вызова [`mu_get_clip_rect`](../ui.lm2#L735):**

```lm2
ui\microui\mu_get_clip_rect(input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [microui.c:260](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-260)

Источник: [microui.h:229](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L229)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: microui: mu_get_clip_rect](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L229)


<a id="method-capi_d263b1f54cb7ebdf"></a>
## `mu_get_container`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@mu_Context` | Контекст пользовательского интерфейса непосредственного режима: ввод, компоновка и рисование. † |
| `name` | `const_char_ptr` | Имя, идентифицирующее контейнер, панель или всплывающее окно. † |

**Тип результата LMX:** `@mu_Container`.

```c
mu_Container * mu_get_container ( mu_Context * ctx , const char * name )
```

**Нативный результат:** `mu_Container *`.

**Форма вызова [`mu_get_container`](../ui.lm2#L72):**

```lm2
ui\microui\mu_get_container(input_ctx input_name)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [microui.c:331](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-331)

Источник: [microui.h:232](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L232) · [microui.h:232](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/microui/src/microui.h#L232)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: microui: mu_get_container](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L232)


<a id="method-capi_f3759cab1bd9548c"></a>
## `mu_get_current_container`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@mu_Context` | Контекст пользовательского интерфейса непосредственного режима: ввод, компоновка и рисование. † |

**Тип результата LMX:** `@mu_Container`.

```c
mu_Container * mu_get_current_container ( mu_Context * ctx )
```

**Нативный результат:** `mu_Container *`.

**Форма вызова [`mu_get_current_container`](../ui.lm2#L749):**

```lm2
ui\microui\mu_get_current_container(input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [microui.c:304](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-304)

Источник: [microui.h:231](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L231)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: microui: mu_get_current_container](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L231)


<a id="method-capi_e77b5d299ed23b20"></a>
## `mu_get_id`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@mu_Context` | Контекст пользовательского интерфейса непосредственного режима: ввод, компоновка и рисование. † |
| `data` | `const_void_ptr` | Байты, содержимое которых участвует в вычислении идентификатора элемента. † |
| `size` | `int` | Количество исходных байтов, участвующих в вычислении идентификатора элемента. † |

**Тип результата LMX:** `mu_Id`.

```c
mu_Id mu_get_id ( mu_Context * ctx , const void * data , int size )
```

**Нативный результат:** `mu_Id`.

**Форма вызова [`mu_get_id`](../ui.lm2#L214):**

```lm2
ui\microui\mu_get_id(input_ctx input_data input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [microui.c:230](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-230)

Источник: [microui.h:224](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L224) · [microui.h:224](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/microui/src/microui.h#L224)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: microui: mu_get_id](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L224)


<a id="method-capi_db951bd3d78f0130"></a>
## `mu_header_ex`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@mu_Context` | Контекст пользовательского интерфейса непосредственного режима: ввод, компоновка и рисование. † |
| `label` | `const_char_ptr` | Текстовая подпись элемента интерфейса. † |
| `opt` | `int` | Битовая комбинация параметров MU_OPT элемента интерфейса или размещения. † |

**Тип результата LMX:** `int`.

```c
int mu_header_ex ( mu_Context * ctx , const char * label , int opt )
```

**Нативный результат:** `int`.

**Форма вызова [`mu_header_ex`](../ui.lm2#L125):**

```lm2
ui\microui\mu_header_ex(input_ctx input_label input_opt)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [microui.c:967](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-967)

Источник: [microui.h:285](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L285) · [microui.h:285](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/microui/src/microui.h#L285)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: microui: mu_header_ex](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L285)


<a id="method-capi_1369b8d08ade99f6"></a>
## `mu_init`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@mu_Context` | Контекст пользовательского интерфейса непосредственного режима: ввод, компоновка и рисование. † |

```c
void mu_init ( mu_Context * ctx )
```

**Нативный результат:** `void`.

**Форма вызова [`mu_init`](../ui.lm2#L787):**

```lm2
ui\microui\mu_init(input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [microui.c:130](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-130)

Источник: [microui.h:220](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L220)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: microui: mu_init](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L220)


<a id="method-capi_eedd50edf66365f2"></a>
## `mu_input_keydown`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@mu_Context` | Контекст пользовательского интерфейса непосредственного режима: ввод, компоновка и рисование. † |
| `key` | `int` | Бит клавиши, выбранный константой MU_KEY. † |

```c
void mu_input_keydown ( mu_Context * ctx , int key )
```

**Нативный результат:** `void`.

**Форма вызова [`mu_input_keydown`](../ui.lm2#L247):**

```lm2
ui\microui\mu_input_keydown(input_ctx input_key)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [microui.c:404](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-404)

Источник: [microui.h:243](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L243) · [microui.h:243](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/microui/src/microui.h#L243)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: microui: mu_input_keydown](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L243)


<a id="method-capi_042c8cf174be87d0"></a>
## `mu_input_keyup`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@mu_Context` | Контекст пользовательского интерфейса непосредственного режима: ввод, компоновка и рисование. † |
| `key` | `int` | Бит клавиши, выбранный константой MU_KEY. † |

```c
void mu_input_keyup ( mu_Context * ctx , int key )
```

**Нативный результат:** `void`.

**Форма вызова [`mu_input_keyup`](../ui.lm2#L253):**

```lm2
ui\microui\mu_input_keyup(input_ctx input_key)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [microui.c:410](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-410)

Источник: [microui.h:244](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L244) · [microui.h:244](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/microui/src/microui.h#L244)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: microui: mu_input_keyup](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L244)


<a id="method-capi_8613e02d94caf006"></a>
## `mu_input_mousedown`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@mu_Context` | Контекст пользовательского интерфейса непосредственного режима: ввод, компоновка и рисование. † |
| `x` | `int` | Координата указателя мыши по оси x. † |
| `y` | `int` | Координата указателя мыши по оси y. † |
| `btn` | `int` | Бит кнопки мыши, выбранный константой MU_MOUSE. † |

```c
void mu_input_mousedown ( mu_Context * ctx , int x , int y , int btn )
```

**Нативный результат:** `void`.

**Форма вызова [`mu_input_mousedown`](../ui.lm2#L330):**

```lm2
ui\microui\mu_input_mousedown(input_ctx input_x input_y input_btn)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [microui.c:385](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-385)

Источник: [microui.h:240](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L240) · [microui.h:240](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/microui/src/microui.h#L240)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: microui: mu_input_mousedown](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L240)


<a id="method-capi_1d0c0b2ac3a89ace"></a>
## `mu_input_mousemove`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@mu_Context` | Контекст пользовательского интерфейса непосредственного режима: ввод, компоновка и рисование. † |
| `x` | `int` | Координата указателя мыши по оси x. † |
| `y` | `int` | Координата указателя мыши по оси y. † |

```c
void mu_input_mousemove ( mu_Context * ctx , int x , int y )
```

========================================================================= * обработчики ввода *=========================================================================

**Нативный результат:** `void`.

**Форма вызова [`mu_input_mousemove`](../ui.lm2#L308):**

```lm2
ui\microui\mu_input_mousemove(input_ctx input_x input_y)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [microui.c:380](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-380)

Источник: [microui.c:376](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.c#L376) · [microui.h:239](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L239) · [microui.h:239](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/microui/src/microui.h#L239)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: microui: mu_input_mousemove](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L239)


<a id="method-capi_82c3ed0e056e3cf9"></a>
## `mu_input_mouseup`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@mu_Context` | Контекст пользовательского интерфейса непосредственного режима: ввод, компоновка и рисование. † |
| `x` | `int` | Координата указателя мыши по оси x. † |
| `y` | `int` | Координата указателя мыши по оси y. † |
| `btn` | `int` | Бит кнопки мыши, выбранный константой MU_MOUSE. † |

```c
void mu_input_mouseup ( mu_Context * ctx , int x , int y , int btn )
```

**Нативный результат:** `void`.

**Форма вызова [`mu_input_mouseup`](../ui.lm2#L338):**

```lm2
ui\microui\mu_input_mouseup(input_ctx input_x input_y input_btn)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [microui.c:392](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-392)

Источник: [microui.h:241](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L241) · [microui.h:241](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/microui/src/microui.h#L241)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: microui: mu_input_mouseup](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L241)


<a id="method-capi_02fc9a66167c1c0b"></a>
## `mu_input_scroll`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@mu_Context` | Контекст пользовательского интерфейса непосредственного режима: ввод, компоновка и рисование. † |
| `x` | `int` | Горизонтальное смещение прокрутки. † |
| `y` | `int` | Вертикальное смещение прокрутки. † |

```c
void mu_input_scroll ( mu_Context * ctx , int x , int y )
```

**Нативный результат:** `void`.

**Форма вызова [`mu_input_scroll`](../ui.lm2#L315):**

```lm2
ui\microui\mu_input_scroll(input_ctx input_x input_y)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [microui.c:398](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-398)

Источник: [microui.h:242](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L242) · [microui.h:242](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/microui/src/microui.h#L242)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: microui: mu_input_scroll](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L242)


<a id="method-capi_9337684adb90e6e7"></a>
## `mu_input_text`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@mu_Context` | Контекст пользовательского интерфейса непосредственного режима: ввод, компоновка и рисование. † |
| `text` | `const_char_ptr` | Символьные данные, обрабатываемые текстовой операцией. † |

```c
void mu_input_text ( mu_Context * ctx , const char * text )
```

**Нативный результат:** `void`.

**Форма вызова [`mu_input_text`](../ui.lm2#L92):**

```lm2
ui\microui\mu_input_text(input_ctx input_text)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [microui.c:415](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-415)

Источник: [microui.h:245](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L245)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: microui: mu_input_text](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L245)


<a id="method-capi_7d8e27ce63444cab"></a>
## `mu_label`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@mu_Context` | Контекст пользовательского интерфейса непосредственного режима: ввод, компоновка и рисование. † |
| `text` | `const_char_ptr` | Символьные данные, обрабатываемые текстовой операцией. † |

```c
void mu_label ( mu_Context * ctx , const char * text )
```

**Нативный результат:** `void`.

**Форма вызова [`mu_label`](../ui.lm2#L98):**

```lm2
ui\microui\mu_label(input_ctx input_text)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [microui.c:727](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-727)

Источник: [microui.h:278](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L278)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: microui: mu_label](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L278)


<a id="method-capi_d64874a26056620f"></a>
## `mu_layout_begin_column`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@mu_Context` | Контекст пользовательского интерфейса непосредственного режима: ввод, компоновка и рисование. † |

```c
void mu_layout_begin_column ( mu_Context * ctx )
```

**Нативный результат:** `void`.

**Форма вызова [`mu_layout_begin_column`](../ui.lm2#L792):**

```lm2
ui\microui\mu_layout_begin_column(input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [microui.c:530](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-530)

Источник: [microui.h:258](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L258)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: microui: mu_layout_begin_column](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L258)


<a id="method-capi_69e944b2876d0f5c"></a>
## `mu_layout_end_column`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@mu_Context` | Контекст пользовательского интерфейса непосредственного режима: ввод, компоновка и рисование. † |

```c
void mu_layout_end_column ( mu_Context * ctx )
```

**Нативный результат:** `void`.

**Форма вызова [`mu_layout_end_column`](../ui.lm2#L797):**

```lm2
ui\microui\mu_layout_end_column(input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [microui.c:535](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-535)

Источник: [microui.h:259](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L259)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: microui: mu_layout_end_column](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L259)


<a id="method-capi_fa663b6afbd37dc8"></a>
## `mu_layout_height`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@mu_Context` | Контекст пользовательского интерфейса непосредственного режима: ввод, компоновка и рисование. † |
| `height` | `int` | Высота последующих элементов размещения. † |

```c
void mu_layout_height ( mu_Context * ctx , int height )
```

**Нативный результат:** `void`.

**Форма вызова [`mu_layout_height`](../ui.lm2#L237):**

```lm2
ui\microui\mu_layout_height(input_ctx input_height)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [microui.c:566](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-566)

Источник: [microui.h:257](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L257) · [microui.h:257](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/microui/src/microui.h#L257)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: microui: mu_layout_height](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L257)


<a id="method-capi_9de6aa3e7a91dd8d"></a>
## `mu_layout_next`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@mu_Context` | Контекст пользовательского интерфейса непосредственного режима: ввод, компоновка и рисование. † |

**Тип результата LMX:** `mu_Rect`.

```c
mu_Rect mu_layout_next ( mu_Context * ctx )
```

**Нативный результат:** `mu_Rect`.

**Форма вызова [`mu_layout_next`](../ui.lm2#L740):**

```lm2
ui\microui\mu_layout_next(input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [microui.c:578](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-578)

Источник: [microui.h:261](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L261)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: microui: mu_layout_next](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L261)


<a id="method-capi_d0157644497f8dfb"></a>
## `mu_layout_row`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@mu_Context` | Контекст пользовательского интерфейса непосредственного режима: ввод, компоновка и рисование. † |
| `items` | `int` | Количество элементов в строке размещения. † |
| `widths` | `const_int_ptr` | Ширины отдельных элементов строки размещения. † |
| `height` | `int` | Высота строки размещения. † |

```c
void mu_layout_row ( mu_Context * ctx , int items , const int * widths , int height )
```

**Нативный результат:** `void`.

**Форма вызова [`mu_layout_row`](../ui.lm2#L278):**

```lm2
ui\microui\mu_layout_row(input_ctx input_items input_widths input_height)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [microui.c:548](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-548)

Источник: [microui.h:255](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L255) · [microui.h:255](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/microui/src/microui.h#L255)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: microui: mu_layout_row](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L255)


<a id="method-capi_dcddca99f811ef86"></a>
## `mu_layout_set_next`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@mu_Context` | Контекст пользовательского интерфейса непосредственного режима: ввод, компоновка и рисование. † |
| `r` | `mu_Rect` | Прямоугольник для следующего элемента размещения. † |
| `relative` | `int` | Признак задания прямоугольника относительно текущей области размещения. † |

```c
void mu_layout_set_next ( mu_Context * ctx , mu_Rect r , int relative )
```

**Нативный результат:** `void`.

**Форма вызова [`mu_layout_set_next`](../ui.lm2#L467):**

```lm2
ui\microui\mu_layout_set_next(input_ctx input_r input_relative)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [microui.c:571](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-571)

Источник: [microui.h:260](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L260) · [microui.h:260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/microui/src/microui.h#L260)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: microui: mu_layout_set_next](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L260)


<a id="method-capi_bbe8a353d1a86430"></a>
## `mu_layout_width`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@mu_Context` | Контекст пользовательского интерфейса непосредственного режима: ввод, компоновка и рисование. † |
| `width` | `int` | Ширина последующих элементов размещения. † |

```c
void mu_layout_width ( mu_Context * ctx , int width )
```

**Нативный результат:** `void`.

**Форма вызова [`mu_layout_width`](../ui.lm2#L263):**

```lm2
ui\microui\mu_layout_width(input_ctx input_width)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [microui.c:561](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-561)

Источник: [microui.h:256](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L256) · [microui.h:256](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/microui/src/microui.h#L256)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: microui: mu_layout_width](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L256)


<a id="method-capi_c0803dc311e54d6c"></a>
## `mu_mouse_over`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@mu_Context` | Контекст пользовательского интерфейса непосредственного режима: ввод, компоновка и рисование. † |
| `rect` | `mu_Rect` | Прямоугольник, задающий элемент интерфейса, область рисования или область отсечения. † |

**Тип результата LMX:** `int`.

```c
int mu_mouse_over ( mu_Context * ctx , mu_Rect rect )
```

**Нативный результат:** `int`.

**Форма вызова [`mu_mouse_over`](../ui.lm2#L438):**

```lm2
ui\microui\mu_mouse_over(input_ctx input_rect)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [microui.c:672](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-672)

Источник: [microui.h:265](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L265) · [microui.h:265](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/microui/src/microui.h#L265)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: microui: mu_mouse_over](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L265)


<a id="method-capi_9f68b93aeeb0db4e"></a>
## `mu_next_command`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@mu_Context` | Контекст пользовательского интерфейса непосредственного режима: ввод, компоновка и рисование. † |
| `cmd` | `@@mu_Command` | Указатель текущей команды, передвигаемый к следующей команде рисования. † |

**Тип результата LMX:** `int`.

```c
int mu_next_command ( mu_Context * ctx , mu_Command * * cmd )
```

**Нативный результат:** `int`.

**Форма вызова [`mu_next_command`](../ui.lm2#L625):**

```lm2
ui\microui\mu_next_command(input_ctx input_cmd)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [microui.c:437](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-437)

Источник: [microui.h:248](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L248) · [microui.h:248](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/microui/src/microui.h#L248)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: microui: mu_next_command](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L248)


<a id="method-capi_583ebf2abbe13ba1"></a>
## `mu_number_ex`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@mu_Context` | Контекст пользовательского интерфейса непосредственного режима: ввод, компоновка и рисование. † |
| `value` | `@mu_Real` | Числовое значение, редактируемое элементом интерфейса. † |
| `step` | `mu_Real` | Числовой шаг изменения значения элемента интерфейса. † |
| `fmt` | `const_char_ptr` | Строка формата отображения значения числового элемента интерфейса. † |
| `opt` | `int` | Битовая комбинация параметров MU_OPT элемента интерфейса или размещения. † |

**Тип результата LMX:** `int`.

```c
int mu_number_ex ( mu_Context * ctx , mu_Real * value , mu_Real step , const char * fmt , int opt )
```

**Нативный результат:** `int`.

**Форма вызова [`mu_number_ex`](../ui.lm2#L591):**

```lm2
ui\microui\mu_number_ex(input_ctx input_value input_step input_fmt input_opt)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [microui.c:894](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-894)

Источник: [microui.h:284](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L284) · [microui.h:284](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/microui/src/microui.h#L284)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: microui: mu_number_ex](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L284)


<a id="method-capi_bacfa7b7bef63452"></a>
## `mu_open_popup`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@mu_Context` | Контекст пользовательского интерфейса непосредственного режима: ввод, компоновка и рисование. † |
| `name` | `const_char_ptr` | Имя, идентифицирующее контейнер, панель или всплывающее окно. † |

```c
void mu_open_popup ( mu_Context * ctx , const char * name )
```

**Нативный результат:** `void`.

**Форма вызова [`mu_open_popup`](../ui.lm2#L82):**

```lm2
ui\microui\mu_open_popup(input_ctx input_name)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [microui.c:1168](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-1168)

Источник: [microui.h:290](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L290) · [microui.h:290](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/microui/src/microui.h#L290)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: microui: mu_open_popup](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L290)


<a id="method-capi_8ba51ec2cbb04ab7"></a>
## `mu_pool_get`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@mu_Context` | Контекст пользовательского интерфейса непосредственного режима: ввод, компоновка и рисование. † |
| `items` | `@mu_PoolItem` | Элементы пула сохраняемого состояния. † |
| `len` | `int` | Количество элементов пула сохраняемого состояния. † |
| `id` | `mu_Id` | Идентификатор элемента сохраняемого состояния для поиска или инициализации. † |

**Тип результата LMX:** `int`.

```c
int mu_pool_get ( mu_Context * ctx , mu_PoolItem * items , int len , mu_Id id )
```

**Нативный результат:** `int`.

**Форма вызова [`mu_pool_get`](../ui.lm2#L563):**

```lm2
ui\microui\mu_pool_get(input_ctx input_items input_len input_id)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [microui.c:361](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-361)

Источник: [microui.h:236](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L236) · [microui.h:236](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/microui/src/microui.h#L236)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: microui: mu_pool_get](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L236)


<a id="method-capi_6e65f834d74a240c"></a>
## `mu_pool_init`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@mu_Context` | Контекст пользовательского интерфейса непосредственного режима: ввод, компоновка и рисование. † |
| `items` | `@mu_PoolItem` | Элементы пула сохраняемого состояния. † |
| `len` | `int` | Количество элементов пула сохраняемого состояния. † |
| `id` | `mu_Id` | Идентификатор элемента сохраняемого состояния для поиска или инициализации. † |

**Тип результата LMX:** `int`.

```c
int mu_pool_init ( mu_Context * ctx , mu_PoolItem * items , int len , mu_Id id )
```

========================================================================= * пул *=========================================================================

**Нативный результат:** `int`.

**Форма вызова [`mu_pool_init`](../ui.lm2#L573):**

```lm2
ui\microui\mu_pool_init(input_ctx input_items input_len input_id)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [microui.c:346](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-346)

Источник: [microui.c:342](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.c#L342) · [microui.h:235](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L235) · [microui.h:235](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/microui/src/microui.h#L235)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: microui: mu_pool_init](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L235)


<a id="method-capi_0345c61b95e44f04"></a>
## `mu_pool_update`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@mu_Context` | Контекст пользовательского интерфейса непосредственного режима: ввод, компоновка и рисование. † |
| `items` | `@mu_PoolItem` | Элементы пула сохраняемого состояния. † |
| `idx` | `int` | Индекс элемента пула, для которого обновляется состояние последнего использования. † |

```c
void mu_pool_update ( mu_Context * ctx , mu_PoolItem * items , int idx )
```

**Нативный результат:** `void`.

**Форма вызова [`mu_pool_update`](../ui.lm2#L547):**

```lm2
ui\microui\mu_pool_update(input_ctx input_items input_idx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [microui.c:371](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-371)

Источник: [microui.h:237](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L237) · [microui.h:237](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/microui/src/microui.h#L237)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: microui: mu_pool_update](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L237)


<a id="method-capi_e40bc8f105fa114f"></a>
## `mu_pop_clip_rect`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@mu_Context` | Контекст пользовательского интерфейса непосредственного режима: ввод, компоновка и рисование. † |

```c
void mu_pop_clip_rect ( mu_Context * ctx )
```

**Нативный результат:** `void`.

**Форма вызова [`mu_pop_clip_rect`](../ui.lm2#L802):**

```lm2
ui\microui\mu_pop_clip_rect(input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [microui.c:255](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-255)

Источник: [microui.h:228](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L228)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: microui: mu_pop_clip_rect](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L228)


<a id="method-capi_2b3284adfe27f1ea"></a>
## `mu_pop_id`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@mu_Context` | Контекст пользовательского интерфейса непосредственного режима: ввод, компоновка и рисование. † |

```c
void mu_pop_id ( mu_Context * ctx )
```

**Нативный результат:** `void`.

**Форма вызова [`mu_pop_id`](../ui.lm2#L807):**

```lm2
ui\microui\mu_pop_id(input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [microui.c:244](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-244)

Источник: [microui.h:226](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L226)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: microui: mu_pop_id](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L226)


<a id="method-capi_df4e3077e5acb394"></a>
## `mu_push_clip_rect`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@mu_Context` | Контекст пользовательского интерфейса непосредственного режима: ввод, компоновка и рисование. † |
| `rect` | `mu_Rect` | Прямоугольник, задающий элемент интерфейса, область рисования или область отсечения. † |

```c
void mu_push_clip_rect ( mu_Context * ctx , mu_Rect rect )
```

**Нативный результат:** `void`.

**Форма вызова [`mu_push_clip_rect`](../ui.lm2#L448):**

```lm2
ui\microui\mu_push_clip_rect(input_ctx input_rect)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [microui.c:249](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-249)

Источник: [microui.h:227](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L227) · [microui.h:227](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/microui/src/microui.h#L227)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: microui: mu_push_clip_rect](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L227)


<a id="method-capi_07cc2a8d0a5d8757"></a>
## `mu_push_command`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@mu_Context` | Контекст пользовательского интерфейса непосредственного режима: ввод, компоновка и рисование. † |
| `type` | `int` | Вид команды рисования. † |
| `size` | `int` | Размер памяти записи команды. † |

**Тип результата LMX:** `@mu_Command`.

```c
mu_Command * mu_push_command ( mu_Context * ctx , int type , int size )
```

========================================================================= * список команд *=========================================================================

**Нативный результат:** `mu_Command *`.

**Форма вызова [`mu_push_command`](../ui.lm2#L294):**

```lm2
ui\microui\mu_push_command(input_ctx input_type input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [microui.c:427](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-427)

Источник: [microui.c:423](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.c#L423) · [microui.h:247](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L247) · [microui.h:247](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/microui/src/microui.h#L247)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: microui: mu_push_command](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L247)


<a id="method-capi_7665d6b05cc96eb8"></a>
## `mu_push_id`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@mu_Context` | Контекст пользовательского интерфейса непосредственного режима: ввод, компоновка и рисование. † |
| `data` | `const_void_ptr` | Байты, содержимое которых участвует в вычислении идентификатора элемента. † |
| `size` | `int` | Количество исходных байтов, участвующих в вычислении идентификатора элемента. † |

```c
void mu_push_id ( mu_Context * ctx , const void * data , int size )
```

**Нативный результат:** `void`.

**Форма вызова [`mu_push_id`](../ui.lm2#L226):**

```lm2
ui\microui\mu_push_id(input_ctx input_data input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [microui.c:239](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-239)

Источник: [microui.h:225](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L225) · [microui.h:225](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/microui/src/microui.h#L225)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: microui: mu_push_id](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L225)


<a id="method-capi_6601e60ce9e2b712"></a>
## `mu_rect`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `int` | Горизонтальное значение координаты. † |
| `y` | `int` | Вертикальное значение координаты. † |
| `w` | `int` | Ширина прямоугольника. † |
| `h` | `int` | Высота прямоугольника. † |

**Тип результата LMX:** `mu_Rect`.

```c
mu_Rect mu_rect ( int x , int y , int w , int h )
```

**Нативный результат:** `mu_Rect`.

**Форма вызова [`mu_rect`](../ui.lm2#L49):**

```lm2
ui\microui\mu_rect(input_x input_y input_w input_h)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [microui.c:83](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-83)

Источник: [microui.h:217](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L217) · [microui.h:217](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/microui/src/microui.h#L217)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: microui: mu_rect](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L217)


<a id="method-capi_237fcdcb8275707e"></a>
## `mu_set_clip`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@mu_Context` | Контекст пользовательского интерфейса непосредственного режима: ввод, компоновка и рисование. † |
| `rect` | `mu_Rect` | Прямоугольник, задающий элемент интерфейса, область рисования или область отсечения. † |

```c
void mu_set_clip ( mu_Context * ctx , mu_Rect rect )
```

**Нативный результат:** `void`.

**Форма вызова [`mu_set_clip`](../ui.lm2#L454):**

```lm2
ui\microui\mu_set_clip(input_ctx input_rect)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [microui.c:459](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-459)

Источник: [microui.h:249](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L249) · [microui.h:249](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/microui/src/microui.h#L249)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: microui: mu_set_clip](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L249)


<a id="method-capi_df77cc2472027e23"></a>
## `mu_set_focus`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@mu_Context` | Контекст пользовательского интерфейса непосредственного режима: ввод, компоновка и рисование. † |
| `id` | `mu_Id` | Идентификатор элемента интерфейса для состояния фокуса и взаимодействия. † |

```c
void mu_set_focus ( mu_Context * ctx , mu_Id id )
```

**Нативный результат:** `void`.

**Форма вызова [`mu_set_focus`](../ui.lm2#L383):**

```lm2
ui\microui\mu_set_focus(input_ctx input_id)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [microui.c:213](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-213)

Источник: [microui.h:223](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L223) · [microui.h:223](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/microui/src/microui.h#L223)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: microui: mu_set_focus](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L223)


<a id="method-capi_f31ff2ffb4c9cfce"></a>
## `mu_slider_ex`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@mu_Context` | Контекст пользовательского интерфейса непосредственного режима: ввод, компоновка и рисование. † |
| `value` | `@mu_Real` | Числовое значение, редактируемое элементом интерфейса. † |
| `low` | `mu_Real` | Нижняя граница значения ползунка. † |
| `high` | `mu_Real` | Верхняя граница значения ползунка. † |
| `step` | `mu_Real` | Числовой шаг изменения значения элемента интерфейса. † |
| `fmt` | `const_char_ptr` | Строка формата отображения значения числового элемента интерфейса. † |
| `opt` | `int` | Битовая комбинация параметров MU_OPT элемента интерфейса или размещения. † |

**Тип результата LMX:** `int`.

```c
int mu_slider_ex ( mu_Context * ctx , mu_Real * value , mu_Real low , mu_Real high , mu_Real step , const char * fmt , int opt )
```

**Нативный результат:** `int`.

**Форма вызова [`mu_slider_ex`](../ui.lm2#L613):**

```lm2
ui\microui\mu_slider_ex(input_ctx input_value input_low input_high input_step input_fmt input_opt)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [microui.c:852](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-852)

Источник: [microui.h:283](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L283) · [microui.h:283](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/microui/src/microui.h#L283)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: microui: mu_slider_ex](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L283)


<a id="method-capi_e5782e156d4eac67"></a>
## `mu_text`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@mu_Context` | Контекст пользовательского интерфейса непосредственного режима: ввод, компоновка и рисование. † |
| `text` | `const_char_ptr` | Символьные данные, обрабатываемые текстовой операцией. † |

```c
void mu_text ( mu_Context * ctx , const char * text )
```

**Нативный результат:** `void`.

**Форма вызова [`mu_text`](../ui.lm2#L104):**

```lm2
ui\microui\mu_text(input_ctx input_text)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [microui.c:701](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-701)

Источник: [microui.h:277](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L277)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: microui: mu_text](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L277)


<a id="method-capi_e01993f4208da50f"></a>
## `mu_textbox_ex`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@mu_Context` | Контекст пользовательского интерфейса непосредственного режима: ввод, компоновка и рисование. † |
| `buf` | `@char` | Редактируемый текстовый буфер поля ввода. † |
| `bufsz` | `int` | Вместимость буфера текстового поля. † |
| `opt` | `int` | Битовая комбинация параметров MU_OPT элемента интерфейса или размещения. † |

**Тип результата LMX:** `int`.

```c
int mu_textbox_ex ( mu_Context * ctx , char * buf , int bufsz , int opt )
```

**Нативный результат:** `int`.

**Форма вызова [`mu_textbox_ex`](../ui.lm2#L503):**

```lm2
ui\microui\mu_textbox_ex(input_ctx input_buf input_bufsz input_opt)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [microui.c:845](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-845)

Источник: [microui.h:282](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L282) · [microui.h:282](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/microui/src/microui.h#L282)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: microui: mu_textbox_ex](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L282)


<a id="method-capi_0a03f7d932efd4b6"></a>
## `mu_textbox_raw`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@mu_Context` | Контекст пользовательского интерфейса непосредственного режима: ввод, компоновка и рисование. † |
| `buf` | `@char` | Редактируемый текстовый буфер поля ввода. † |
| `bufsz` | `int` | Вместимость буфера текстового поля. † |
| `id` | `mu_Id` | Идентификатор элемента интерфейса для состояния фокуса и взаимодействия. † |
| `r` | `mu_Rect` | Прямоугольник, задающий элемент интерфейса, область рисования или область отсечения. † |
| `opt` | `int` | Битовая комбинация параметров MU_OPT элемента интерфейса или размещения. † |

**Тип результата LMX:** `int`.

```c
int mu_textbox_raw ( mu_Context * ctx , char * buf , int bufsz , mu_Id id , mu_Rect r , int opt )
```

**Нативный результат:** `int`.

**Форма вызова [`mu_textbox_raw`](../ui.lm2#L523):**

```lm2
ui\microui\mu_textbox_raw(input_ctx input_buf input_bufsz input_id input_r input_opt)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [microui.c:772](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-772)

Источник: [microui.h:281](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L281) · [microui.h:281](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/microui/src/microui.h#L281)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: microui: mu_textbox_raw](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L281)


<a id="method-capi_d89900f84e1126cc"></a>
## `mu_update_control`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@mu_Context` | Контекст пользовательского интерфейса непосредственного режима: ввод, компоновка и рисование. † |
| `id` | `mu_Id` | Идентификатор элемента интерфейса для состояния фокуса и взаимодействия. † |
| `rect` | `mu_Rect` | Прямоугольник, задающий элемент интерфейса, область рисования или область отсечения. † |
| `opt` | `int` | Битовая комбинация параметров MU_OPT элемента интерфейса или размещения. † |

```c
void mu_update_control ( mu_Context * ctx , mu_Id id , mu_Rect rect , int opt )
```

**Нативный результат:** `void`.

**Форма вызова [`mu_update_control`](../ui.lm2#L398):**

```lm2
ui\microui\mu_update_control(input_ctx input_id input_rect input_opt)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [microui.c:679](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-679)

Источник: [microui.h:266](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L266) · [microui.h:266](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/microui/src/microui.h#L266)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: microui: mu_update_control](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L266)


<a id="method-capi_1b7eb576f0330764"></a>
## `mu_vec2`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `int` | Горизонтальное значение координаты. † |
| `y` | `int` | Вертикальное значение координаты. † |

**Тип результата LMX:** `mu_Vec2`.

```c
mu_Vec2 mu_vec2 ( int x , int y )
```

**Нативный результат:** `mu_Vec2`.

**Форма вызова [`mu_vec2`](../ui.lm2#L34):**

```lm2
ui\microui\mu_vec2(input_x input_y)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [microui.c:76](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-76)

Источник: [microui.h:216](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L216) · [microui.h:216](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/microui/src/microui.h#L216)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: microui: mu_vec2](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L216)
