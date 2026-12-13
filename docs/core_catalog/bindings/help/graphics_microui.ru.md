# graphics:microui — справка по методам

Закреплённая версия исходников: `0850aba86095`. Лицензия: MIT.

<a id="example"></a>
## Пример на LMX · `mu_check_clip`

Область вывода начинается в (0, 0) и имеет размер 10 × 10. Прямоугольник 2 × 2 начинается в (20, 20). Стоит ли его рисовать?

```lm2
SkipRectangle:
    @ui\microui\mu_Context: context
    ui\microui\mu_Rect: rectangle
    return: int
    run:
        int: clipping := ui\microui\mu_check_clip(context rectangle)
        return: clipping = 2
```

Код 2 означает, что прямоугольник полностью за пределами области. Рисование можно пропустить.

[`mu_check_clip`](#method-capi_05763b940ffc14fe)

## Практические примеры

- [Накопить текст и состояние клавиш для интерфейса](#scenario-more_systems_microui_input)

## Примеры вызовов

[`mu_get_clip_rect`](#worked-capi_461d2d4ceb40b242) · [`mu_number_ex`](#worked-capi_583ebf2abbe13ba1) · [`mu_text`](#worked-capi_e5782e156d4eac67)

## Как читать справку

В форме вызова `input_` обозначает значение из таблицы аргументов. До вызова подготовьте объекты и буферы. Сохраняйте их, пока библиотека ими пользуется.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени и типу аргумента с учётом того, что делает функция. Ссылки на исходники приведены под её описанием.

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

**Реализация C:** [microui.c:138](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-138)

Источник: [microui.h:221](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-221) · [Адаптер LMX: ui.lm2:753](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-753)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: microui.h:221 (microui: mu_begin)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-221) · [Адаптер LMX: ui.lm2:753](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-753)


<a id="method-capi_ec41f61be4d8bbee"></a>
## `mu_begin_panel_ex`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@mu_Context` | Контекст пользовательского интерфейса непосредственного режима: ввод, компоновка и рисование. † |
| `name` | `const: @char` | Имя, идентифицирующее контейнер, панель или всплывающее окно. † |
| `opt` | `int` | Битовая комбинация параметров MU_OPT элемента интерфейса или размещения. † |

```c
void mu_begin_panel_ex ( mu_Context * ctx , const char * name , int opt )
```

**Нативный результат:** `void`.

**Форма вызова [`mu_begin_panel_ex`](../ui.lm2#L137):**

```lm2
ui\microui\mu_begin_panel_ex(input_ctx input_name input_opt)
```

**Реализация C:** [microui.c:1191](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-1191)

Источник: [microui.h:293](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-293) · [Адаптер LMX: ui.lm2:129](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-129) · [microui.h:293](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-293) · [Адаптер LMX: ui.lm2:129](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-129)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: microui.h:293 (microui: mu_begin_panel_ex)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-293) · [Адаптер LMX: ui.lm2:129](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-129)


<a id="method-capi_7f2c7a678beb9097"></a>
## `mu_begin_popup`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@mu_Context` | Контекст пользовательского интерфейса непосредственного режима: ввод, компоновка и рисование. † |
| `name` | `const: @char` | Имя, идентифицирующее контейнер, панель или всплывающее окно. † |

**Тип результата LMX:** `int`.

```c
int mu_begin_popup ( mu_Context * ctx , const char * name )
```

**Нативный результат:** `int`.

**Форма вызова [`mu_begin_popup`](../ui.lm2#L61):**

```lm2
ui\microui\mu_begin_popup(input_ctx input_name)
```

**Реализация C:** [microui.c:1179](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-1179)

Источник: [microui.h:291](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-291) · [Адаптер LMX: ui.lm2:54](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-54) · [microui.h:291](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-291) · [Адаптер LMX: ui.lm2:54](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-54)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: microui.h:291 (microui: mu_begin_popup)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-291) · [Адаптер LMX: ui.lm2:54](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-54)


<a id="method-capi_0a37f6f91a932946"></a>
## `mu_begin_treenode_ex`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@mu_Context` | Контекст пользовательского интерфейса непосредственного режима: ввод, компоновка и рисование. † |
| `label` | `const: @char` | Текстовая подпись элемента интерфейса. † |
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

**Реализация C:** [microui.c:972](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-972)

Источник: [microui.h:286](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-286) · [Адаптер LMX: ui.lm2:109](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-109) · [microui.h:286](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-286) · [Адаптер LMX: ui.lm2:109](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-109)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: microui.h:286 (microui: mu_begin_treenode_ex)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-286) · [Адаптер LMX: ui.lm2:109](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-109)


<a id="method-capi_b96ef646545a947b"></a>
## `mu_begin_window_ex`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@mu_Context` | Контекст пользовательского интерфейса непосредственного режима: ввод, компоновка и рисование. † |
| `title` | `const: @char` | Текст заголовка элемента интерфейса или окна. † |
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

**Реализация C:** [microui.c:1083](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-1083)

Источник: [microui.h:288](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-288) · [Адаптер LMX: ui.lm2:158](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-158) · [microui.h:288](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-288) · [Адаптер LMX: ui.lm2:158](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-158)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: microui.h:288 (microui: mu_begin_window_ex)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-288) · [Адаптер LMX: ui.lm2:158](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-158)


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

**Реализация C:** [microui.c:337](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-337)

Источник: [microui.h:233](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-233) · [Адаптер LMX: ui.lm2:528](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-528) · [microui.h:233](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-233) · [Адаптер LMX: ui.lm2:528](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-528)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: microui.h:233 (microui: mu_bring_to_front)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-233) · [Адаптер LMX: ui.lm2:528](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-528)


<a id="method-capi_bb254a3d1f6ce65d"></a>
## `mu_button_ex`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@mu_Context` | Контекст пользовательского интерфейса непосредственного режима: ввод, компоновка и рисование. † |
| `label` | `const: @char` | Текстовая подпись элемента интерфейса. † |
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

**Реализация C:** [microui.c:732](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-732)

Источник: [microui.h:279](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-279) · [Адаптер LMX: ui.lm2:142](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-142) · [microui.h:279](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-279) · [Адаптер LMX: ui.lm2:142](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-142)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: microui.h:279 (microui: mu_button_ex)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-279) · [Адаптер LMX: ui.lm2:142](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-142)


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

**Реализация C:** [microui.c:266](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-266)

Источник: [microui.h:230](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-230) · [Адаптер LMX: ui.lm2:420](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-420) · [microui.h:230](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-230) · [Адаптер LMX: ui.lm2:420](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-420)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: microui.h:230 (microui: mu_check_clip)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-230) · [Адаптер LMX: ui.lm2:420](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-420)


<a id="method-capi_45100e8e7c3ae024"></a>
## `mu_checkbox`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@mu_Context` | Контекст пользовательского интерфейса непосредственного режима: ввод, компоновка и рисование. † |
| `label` | `const: @char` | Текстовая подпись элемента интерфейса. † |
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

**Реализация C:** [microui.c:750](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-750)

Источник: [microui.h:280](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-280) · [Адаптер LMX: ui.lm2:191](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-191) · [microui.h:280](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-280) · [Адаптер LMX: ui.lm2:191](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-191)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: microui.h:280 (microui: mu_checkbox)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-280) · [Адаптер LMX: ui.lm2:191](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-191)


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

**Реализация C:** [microui.c:90](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-90)

Источник: [microui.h:218](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-218) · [Адаптер LMX: ui.lm2:12](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-12) · [microui.h:218](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-218) · [Адаптер LMX: ui.lm2:12](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-12)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: microui.h:218 (microui: mu_color)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-218) · [Адаптер LMX: ui.lm2:12](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-12)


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

**Реализация C:** [microui.c:477](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-477)

Источник: [microui.h:251](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-251) · [Адаптер LMX: ui.lm2:472](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-472) · [microui.h:251](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-251) · [Адаптер LMX: ui.lm2:472](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-472)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: microui.h:251 (microui: mu_draw_box)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-251) · [Адаптер LMX: ui.lm2:472](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-472)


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

**Реализация C:** [microui.c:643](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-643)

Источник: [microui.h:263](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-263) · [Адаптер LMX: ui.lm2:403](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-403) · [microui.h:263](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-263) · [Адаптер LMX: ui.lm2:403](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-403)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: microui.h:263 (microui: mu_draw_control_frame)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-263) · [Адаптер LMX: ui.lm2:403](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-403)


<a id="method-capi_c5d789809e7c95ec"></a>
## `mu_draw_control_text`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@mu_Context` | Контекст пользовательского интерфейса непосредственного режима: ввод, компоновка и рисование. † |
| `str` | `const: @char` | Символьные данные, обрабатываемые текстовой операцией. † |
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

**Реализация C:** [microui.c:652](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-652)

Источник: [microui.h:264](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-264) · [Адаптер LMX: ui.lm2:174](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-174) · [microui.h:264](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-264) · [Адаптер LMX: ui.lm2:174](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-174)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: microui.h:264 (microui: mu_draw_control_text)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-264) · [Адаптер LMX: ui.lm2:174](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-174)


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

**Реализация C:** [microui.c:507](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-507)

Источник: [microui.h:253](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-253) · [Адаптер LMX: ui.lm2:343](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-343) · [microui.h:253](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-253) · [Адаптер LMX: ui.lm2:343](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-343)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: microui.h:253 (microui: mu_draw_icon)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-253) · [Адаптер LMX: ui.lm2:343](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-343)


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

**Реализация C:** [microui.c:466](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-466)

Источник: [microui.h:250](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-250) · [Адаптер LMX: ui.lm2:472](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-472) · [microui.h:250](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-250) · [Адаптер LMX: ui.lm2:472](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-472)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: microui.h:250 (microui: mu_draw_rect)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-250) · [Адаптер LMX: ui.lm2:472](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-472)


<a id="method-capi_0f5f7940de6338f7"></a>
## `mu_draw_text`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@mu_Context` | Контекст пользовательского интерфейса непосредственного режима: ввод, компоновка и рисование. † |
| `font` | `mu_Font` | Шрифт для рисования текста. † |
| `str` | `const: @char` | Символьные данные, обрабатываемые текстовой операцией. † |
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

**Реализация C:** [microui.c:485](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-485)

Источник: [microui.h:252](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-252) · [Адаптер LMX: ui.lm2:358](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-358) · [microui.h:252](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-252) · [Адаптер LMX: ui.lm2:358](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-358)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: microui.h:252 (microui: mu_draw_text)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-252) · [Адаптер LMX: ui.lm2:358](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-358)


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

**Реализация C:** [microui.c:156](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-156)

Источник: [microui.h:222](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-222) · [Адаптер LMX: ui.lm2:753](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-753)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: microui.h:222 (microui: mu_end)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-222) · [Адаптер LMX: ui.lm2:753](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-753)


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

**Реализация C:** [microui.c:1205](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-1205)

Источник: [microui.h:294](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-294) · [Адаптер LMX: ui.lm2:753](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-753)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: microui.h:294 (microui: mu_end_panel)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-294) · [Адаптер LMX: ui.lm2:753](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-753)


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

**Реализация C:** [microui.c:1186](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-1186)

Источник: [microui.h:292](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-292) · [Адаптер LMX: ui.lm2:753](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-753)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: microui.h:292 (microui: mu_end_popup)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-292) · [Адаптер LMX: ui.lm2:753](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-753)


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

**Реализация C:** [microui.c:982](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-982)

Источник: [microui.h:287](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-287) · [Адаптер LMX: ui.lm2:753](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-753)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: microui.h:287 (microui: mu_end_treenode)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-287) · [Адаптер LMX: ui.lm2:753](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-753)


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

**Реализация C:** [microui.c:1162](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-1162)

Источник: [microui.h:289](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-289) · [Адаптер LMX: ui.lm2:753](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-753)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: microui.h:289 (microui: mu_end_window)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-289) · [Адаптер LMX: ui.lm2:753](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-753)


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

<a id="worked-capi_461d2d4ceb40b242"></a>
**Пример на LMX · `mu_get_clip_rect`**

Соберём входные данные для `mu_get_clip_rect` в одном описании метода.

```lm2
ReadMuGetClipRect:
    @ui\microui\mu_Context: ctx
    return: ui\microui\mu_Rect
    run:
        return: ui\microui\mu_get_clip_rect(ctx)
```

При вызове `run` получим значение типа `mu_Rect`. Его можно передать следующему методу с таким же типом входа.

**Реализация C:** [microui.c:260](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-260)

Источник: [microui.h:229](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-229) · [Адаптер LMX: ui.lm2:730](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-730)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: microui.h:229 (microui: mu_get_clip_rect)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-229) · [Адаптер LMX: ui.lm2:730](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-730)


<a id="method-capi_d263b1f54cb7ebdf"></a>
## `mu_get_container`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@mu_Context` | Контекст пользовательского интерфейса непосредственного режима: ввод, компоновка и рисование. † |
| `name` | `const: @char` | Имя, идентифицирующее контейнер, панель или всплывающее окно. † |

**Тип результата LMX:** `@mu_Container`.

```c
mu_Container * mu_get_container ( mu_Context * ctx , const char * name )
```

**Нативный результат:** `mu_Container *`.

**Форма вызова [`mu_get_container`](../ui.lm2#L72):**

```lm2
ui\microui\mu_get_container(input_ctx input_name)
```

**Реализация C:** [microui.c:331](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-331)

Источник: [microui.h:232](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-232) · [Адаптер LMX: ui.lm2:65](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-65) · [microui.h:232](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-232) · [Адаптер LMX: ui.lm2:65](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-65)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: microui.h:232 (microui: mu_get_container)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-232) · [Адаптер LMX: ui.lm2:65](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-65)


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

**Реализация C:** [microui.c:304](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-304)

Источник: [microui.h:231](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-231) · [Адаптер LMX: ui.lm2:744](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-744)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: microui.h:231 (microui: mu_get_current_container)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-231) · [Адаптер LMX: ui.lm2:744](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-744)


<a id="method-capi_e77b5d299ed23b20"></a>
## `mu_get_id`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@mu_Context` | Контекст пользовательского интерфейса непосредственного режима: ввод, компоновка и рисование. † |
| `data` | `const: @` | Байты, содержимое которых участвует в вычислении идентификатора элемента. † |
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

**Реализация C:** [microui.c:230](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-230)

Источник: [microui.h:224](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-224) · [Адаптер LMX: ui.lm2:205](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-205) · [microui.h:224](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-224) · [Адаптер LMX: ui.lm2:205](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-205)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: microui.h:224 (microui: mu_get_id)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-224) · [Адаптер LMX: ui.lm2:205](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-205)


<a id="method-capi_db951bd3d78f0130"></a>
## `mu_header_ex`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@mu_Context` | Контекст пользовательского интерфейса непосредственного режима: ввод, компоновка и рисование. † |
| `label` | `const: @char` | Текстовая подпись элемента интерфейса. † |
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

**Реализация C:** [microui.c:967](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-967)

Источник: [microui.h:285](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-285) · [Адаптер LMX: ui.lm2:109](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-109) · [microui.h:285](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-285) · [Адаптер LMX: ui.lm2:109](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-109)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: microui.h:285 (microui: mu_header_ex)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-285) · [Адаптер LMX: ui.lm2:109](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-109)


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

**Реализация C:** [microui.c:130](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-130)

Источник: [microui.h:220](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-220) · [Адаптер LMX: ui.lm2:753](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-753)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: microui.h:220 (microui: mu_init)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-220) · [Адаптер LMX: ui.lm2:753](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-753)

<a id="scenario-more_systems_microui_input"></a>
**Накопить текст и состояние клавиш для интерфейса**

Передадим MicroUI две порции текста и нажатия Shift и Ctrl. Текстовый ввод и удерживаемые клавиши хранятся раздельно.

```lm3
include: "../bindings/ui.lm2"
include: "../bindings/standard.lm2"
include: "../bindings/extensions/graphics_microui.lm2"

MoreSystemsMicrouiInput:
    return: int
    run:
        ui\microui\mu_Context: context
        ui\microui\mu_init(@context)
        ui\microui\mu_input_text(@context "hel")
        ui\microui\mu_input_text(@context "lo")
        ui\microui\mu_input_keydown(@context MicrouiNative\MU_KEY_SHIFT())
        ui\microui\mu_input_keydown(@context MicrouiNative\MU_KEY_CTRL())
        ui\microui\mu_input_keyup(@context MicrouiNative\MU_KEY_SHIFT())
        Standard\assert(Standard\strcmp(context\input_text "hello") = 0)
        Standard\assert(context\key_down = MicrouiNative\MU_KEY_CTRL())
        Standard\assert(context\key_pressed = (MicrouiNative\MU_KEY_SHIFT() | MicrouiNative\MU_KEY_CTRL()))
        Standard\puts("MicroUI: hello; Ctrl held; Shift released")
        return: 0
```

Текст складывается в «hello». Отпускание Shift оставляет Ctrl нажатым; отдельная маска нажатий сохраняет оба события.

[Прототип C99](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_microui_input.c&lang=ru&ref=main#line-1) · [Пример LMX](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_microui_input.lm3&lang=ru&ref=main#line-1)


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

**Реализация C:** [microui.c:404](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-404)

Источник: [microui.h:243](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-243) · [Адаптер LMX: ui.lm2:241](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-241) · [microui.h:243](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-243) · [Адаптер LMX: ui.lm2:241](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-241)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: microui.h:243 (microui: mu_input_keydown)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-243) · [Адаптер LMX: ui.lm2:241](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-241)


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

**Реализация C:** [microui.c:410](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-410)

Источник: [microui.h:244](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-244) · [Адаптер LMX: ui.lm2:241](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-241) · [microui.h:244](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-244) · [Адаптер LMX: ui.lm2:241](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-241)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: microui.h:244 (microui: mu_input_keyup)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-244) · [Адаптер LMX: ui.lm2:241](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-241)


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

**Реализация C:** [microui.c:385](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-385)

Источник: [microui.h:240](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-240) · [Адаптер LMX: ui.lm2:320](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-320) · [microui.h:240](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-240) · [Адаптер LMX: ui.lm2:320](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-320)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: microui.h:240 (microui: mu_input_mousedown)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-240) · [Адаптер LMX: ui.lm2:320](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-320)


<a id="method-capi_1d0c0b2ac3a89ace"></a>
## `mu_input_mousemove`

========================================================================= * обработчики ввода *=========================================================================

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@mu_Context` | Контекст пользовательского интерфейса непосредственного режима: ввод, компоновка и рисование. † |
| `x` | `int` | Координата указателя мыши по оси x. † |
| `y` | `int` | Координата указателя мыши по оси y. † |

```c
void mu_input_mousemove ( mu_Context * ctx , int x , int y )
```

**Нативный результат:** `void`.

**Форма вызова [`mu_input_mousemove`](../ui.lm2#L308):**

```lm2
ui\microui\mu_input_mousemove(input_ctx input_x input_y)
```

**Реализация C:** [microui.c:380](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-380)

Источник: [microui.c:376](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-376) · [microui.h:239](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-239) · [Адаптер LMX: ui.lm2:298](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-298) · [microui.h:239](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-239) · [Адаптер LMX: ui.lm2:298](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-298)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: microui.h:239 (microui: mu_input_mousemove)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-239) · [Адаптер LMX: ui.lm2:298](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-298)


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

**Реализация C:** [microui.c:392](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-392)

Источник: [microui.h:241](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-241) · [Адаптер LMX: ui.lm2:320](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-320) · [microui.h:241](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-241) · [Адаптер LMX: ui.lm2:320](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-320)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: microui.h:241 (microui: mu_input_mouseup)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-241) · [Адаптер LMX: ui.lm2:320](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-320)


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

**Реализация C:** [microui.c:398](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-398)

Источник: [microui.h:242](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-242) · [Адаптер LMX: ui.lm2:298](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-298) · [microui.h:242](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-242) · [Адаптер LMX: ui.lm2:298](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-298)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: microui.h:242 (microui: mu_input_scroll)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-242) · [Адаптер LMX: ui.lm2:298](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-298)


<a id="method-capi_9337684adb90e6e7"></a>
## `mu_input_text`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@mu_Context` | Контекст пользовательского интерфейса непосредственного режима: ввод, компоновка и рисование. † |
| `text` | `const: @char` | Символьные данные, обрабатываемые текстовой операцией. † |

```c
void mu_input_text ( mu_Context * ctx , const char * text )
```

**Нативный результат:** `void`.

**Форма вызова [`mu_input_text`](../ui.lm2#L92):**

```lm2
ui\microui\mu_input_text(input_ctx input_text)
```

**Реализация C:** [microui.c:415](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-415)

Источник: [microui.h:245](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-245) · [Адаптер LMX: ui.lm2:86](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-86)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: microui.h:245 (microui: mu_input_text)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-245) · [Адаптер LMX: ui.lm2:86](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-86)


<a id="method-capi_7d8e27ce63444cab"></a>
## `mu_label`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@mu_Context` | Контекст пользовательского интерфейса непосредственного режима: ввод, компоновка и рисование. † |
| `text` | `const: @char` | Символьные данные, обрабатываемые текстовой операцией. † |

```c
void mu_label ( mu_Context * ctx , const char * text )
```

**Нативный результат:** `void`.

**Форма вызова [`mu_label`](../ui.lm2#L98):**

```lm2
ui\microui\mu_label(input_ctx input_text)
```

**Реализация C:** [microui.c:727](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-727)

Источник: [microui.h:278](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-278) · [Адаптер LMX: ui.lm2:86](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-86)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: microui.h:278 (microui: mu_label)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-278) · [Адаптер LMX: ui.lm2:86](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-86)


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

**Реализация C:** [microui.c:530](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-530)

Источник: [microui.h:258](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-258) · [Адаптер LMX: ui.lm2:753](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-753)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: microui.h:258 (microui: mu_layout_begin_column)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-258) · [Адаптер LMX: ui.lm2:753](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-753)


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

**Реализация C:** [microui.c:535](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-535)

Источник: [microui.h:259](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-259) · [Адаптер LMX: ui.lm2:753](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-753)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: microui.h:259 (microui: mu_layout_end_column)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-259) · [Адаптер LMX: ui.lm2:753](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-753)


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

**Реализация C:** [microui.c:566](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-566)

Источник: [microui.h:257](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-257) · [Адаптер LMX: ui.lm2:231](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-231) · [microui.h:257](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-257) · [Адаптер LMX: ui.lm2:231](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-231)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: microui.h:257 (microui: mu_layout_height)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-257) · [Адаптер LMX: ui.lm2:231](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-231)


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

**Реализация C:** [microui.c:578](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-578)

Источник: [microui.h:261](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-261) · [Адаптер LMX: ui.lm2:730](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-730)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: microui.h:261 (microui: mu_layout_next)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-261) · [Адаптер LMX: ui.lm2:730](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-730)


<a id="method-capi_d0157644497f8dfb"></a>
## `mu_layout_row`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@mu_Context` | Контекст пользовательского интерфейса непосредственного режима: ввод, компоновка и рисование. † |
| `items` | `int` | Количество элементов в строке размещения. † |
| `widths` | `const: @int` | Ширины отдельных элементов строки размещения. † |
| `height` | `int` | Высота строки размещения. † |

```c
void mu_layout_row ( mu_Context * ctx , int items , const int * widths , int height )
```

**Нативный результат:** `void`.

**Форма вызова [`mu_layout_row`](../ui.lm2#L278):**

```lm2
ui\microui\mu_layout_row(input_ctx input_items input_widths input_height)
```

**Реализация C:** [microui.c:548](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-548)

Источник: [microui.h:255](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-255) · [Адаптер LMX: ui.lm2:268](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-268) · [microui.h:255](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-255) · [Адаптер LMX: ui.lm2:268](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-268)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: microui.h:255 (microui: mu_layout_row)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-255) · [Адаптер LMX: ui.lm2:268](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-268)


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

**Реализация C:** [microui.c:571](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-571)

Источник: [microui.h:260](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-260) · [Адаптер LMX: ui.lm2:459](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-459) · [microui.h:260](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-260) · [Адаптер LMX: ui.lm2:459](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-459)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: microui.h:260 (microui: mu_layout_set_next)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-260) · [Адаптер LMX: ui.lm2:459](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-459)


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

**Реализация C:** [microui.c:561](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-561)

Источник: [microui.h:256](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-256) · [Адаптер LMX: ui.lm2:257](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-257) · [microui.h:256](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-256) · [Адаптер LMX: ui.lm2:257](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-257)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: microui.h:256 (microui: mu_layout_width)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-256) · [Адаптер LMX: ui.lm2:257](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-257)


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

**Реализация C:** [microui.c:672](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-672)

Источник: [microui.h:265](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-265) · [Адаптер LMX: ui.lm2:431](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-431) · [microui.h:265](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-265) · [Адаптер LMX: ui.lm2:431](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-431)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: microui.h:265 (microui: mu_mouse_over)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-265) · [Адаптер LMX: ui.lm2:431](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-431)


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

**Реализация C:** [microui.c:437](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-437)

Источник: [microui.h:248](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-248) · [Адаптер LMX: ui.lm2:618](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-618) · [microui.h:248](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-248) · [Адаптер LMX: ui.lm2:618](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-618)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: microui.h:248 (microui: mu_next_command)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-248) · [Адаптер LMX: ui.lm2:618](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-618)


<a id="method-capi_583ebf2abbe13ba1"></a>
## `mu_number_ex`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@mu_Context` | Контекст пользовательского интерфейса непосредственного режима: ввод, компоновка и рисование. † |
| `value` | `@mu_Real` | Числовое значение, редактируемое элементом интерфейса. † |
| `step` | `mu_Real` | Числовой шаг изменения значения элемента интерфейса. † |
| `fmt` | `const: @char` | Строка формата отображения значения числового элемента интерфейса. † |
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

<a id="worked-capi_583ebf2abbe13ba1"></a>
**Пример на LMX · `mu_number_ex`**

Покажем числовое поле с шагом 0,5. Перерисовывать зависимый график нужно только при изменении значения.

```lm2
ui\microui\mu_Real: step := 0.5
int: flags := ui\microui\mu_number_ex(ctx amount step format options)
int: redraw := flags = 4
```

При изменении числа перетаскиванием функция устанавливает флаг `MU_RES_CHANGE` со значением 4. Тогда `redraw` равно 1.

**Реализация C:** [microui.c:894](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-894)

Источник: [microui.h:284](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-284) · [Адаптер LMX: ui.lm2:578](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-578) · [microui.h:284](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-284) · [Адаптер LMX: ui.lm2:578](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-578)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: microui.h:284 (microui: mu_number_ex)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-284) · [Адаптер LMX: ui.lm2:578](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-578)


<a id="method-capi_bacfa7b7bef63452"></a>
## `mu_open_popup`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@mu_Context` | Контекст пользовательского интерфейса непосредственного режима: ввод, компоновка и рисование. † |
| `name` | `const: @char` | Имя, идентифицирующее контейнер, панель или всплывающее окно. † |

```c
void mu_open_popup ( mu_Context * ctx , const char * name )
```

**Нативный результат:** `void`.

**Форма вызова [`mu_open_popup`](../ui.lm2#L82):**

```lm2
ui\microui\mu_open_popup(input_ctx input_name)
```

**Реализация C:** [microui.c:1168](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-1168)

Источник: [microui.h:290](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-290) · [Адаптер LMX: ui.lm2:76](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-76) · [microui.h:290](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-290) · [Адаптер LMX: ui.lm2:76](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-76)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: microui.h:290 (microui: mu_open_popup)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-290) · [Адаптер LMX: ui.lm2:76](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-76)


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

**Реализация C:** [microui.c:361](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-361)

Источник: [microui.h:236](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-236) · [Адаптер LMX: ui.lm2:552](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-552) · [microui.h:236](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-236) · [Адаптер LMX: ui.lm2:552](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-552)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: microui.h:236 (microui: mu_pool_get)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-236) · [Адаптер LMX: ui.lm2:552](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-552)


<a id="method-capi_6e65f834d74a240c"></a>
## `mu_pool_init`

========================================================================= * пул *=========================================================================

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

**Нативный результат:** `int`.

**Форма вызова [`mu_pool_init`](../ui.lm2#L573):**

```lm2
ui\microui\mu_pool_init(input_ctx input_items input_len input_id)
```

**Реализация C:** [microui.c:346](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-346)

Источник: [microui.c:342](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-342) · [microui.h:235](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-235) · [Адаптер LMX: ui.lm2:552](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-552) · [microui.h:235](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-235) · [Адаптер LMX: ui.lm2:552](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-552)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: microui.h:235 (microui: mu_pool_init)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-235) · [Адаптер LMX: ui.lm2:552](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-552)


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

**Реализация C:** [microui.c:371](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-371)

Источник: [microui.h:237](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-237) · [Адаптер LMX: ui.lm2:539](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-539) · [microui.h:237](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-237) · [Адаптер LMX: ui.lm2:539](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-539)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: microui.h:237 (microui: mu_pool_update)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-237) · [Адаптер LMX: ui.lm2:539](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-539)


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

**Реализация C:** [microui.c:255](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-255)

Источник: [microui.h:228](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-228) · [Адаптер LMX: ui.lm2:753](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-753)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: microui.h:228 (microui: mu_pop_clip_rect)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-228) · [Адаптер LMX: ui.lm2:753](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-753)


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

**Реализация C:** [microui.c:244](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-244)

Источник: [microui.h:226](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-226) · [Адаптер LMX: ui.lm2:753](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-753)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: microui.h:226 (microui: mu_pop_id)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-226) · [Адаптер LMX: ui.lm2:753](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-753)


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

**Реализация C:** [microui.c:249](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-249)

Источник: [microui.h:227](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-227) · [Адаптер LMX: ui.lm2:442](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-442) · [microui.h:227](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-227) · [Адаптер LMX: ui.lm2:442](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-442)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: microui.h:227 (microui: mu_push_clip_rect)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-227) · [Адаптер LMX: ui.lm2:442](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-442)


<a id="method-capi_07cc2a8d0a5d8757"></a>
## `mu_push_command`

========================================================================= * список команд *=========================================================================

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

**Нативный результат:** `mu_Command *`.

**Форма вызова [`mu_push_command`](../ui.lm2#L294):**

```lm2
ui\microui\mu_push_command(input_ctx input_type input_size)
```

**Реализация C:** [microui.c:427](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-427)

Источник: [microui.c:423](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-423) · [microui.h:247](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-247) · [Адаптер LMX: ui.lm2:283](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-283) · [microui.h:247](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-247) · [Адаптер LMX: ui.lm2:283](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-283)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: microui.h:247 (microui: mu_push_command)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-247) · [Адаптер LMX: ui.lm2:283](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-283)


<a id="method-capi_7665d6b05cc96eb8"></a>
## `mu_push_id`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@mu_Context` | Контекст пользовательского интерфейса непосредственного режима: ввод, компоновка и рисование. † |
| `data` | `const: @` | Байты, содержимое которых участвует в вычислении идентификатора элемента. † |
| `size` | `int` | Количество исходных байтов, участвующих в вычислении идентификатора элемента. † |

```c
void mu_push_id ( mu_Context * ctx , const void * data , int size )
```

**Нативный результат:** `void`.

**Форма вызова [`mu_push_id`](../ui.lm2#L226):**

```lm2
ui\microui\mu_push_id(input_ctx input_data input_size)
```

**Реализация C:** [microui.c:239](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-239)

Источник: [microui.h:225](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-225) · [Адаптер LMX: ui.lm2:218](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-218) · [microui.h:225](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-225) · [Адаптер LMX: ui.lm2:218](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-218)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: microui.h:225 (microui: mu_push_id)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-225) · [Адаптер LMX: ui.lm2:218](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-218)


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

**Реализация C:** [microui.c:83](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-83)

Источник: [microui.h:217](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-217) · [Адаптер LMX: ui.lm2:38](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-38) · [microui.h:217](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-217) · [Адаптер LMX: ui.lm2:38](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-38)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: microui.h:217 (microui: mu_rect)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-217) · [Адаптер LMX: ui.lm2:38](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-38)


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

**Реализация C:** [microui.c:459](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-459)

Источник: [microui.h:249](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-249) · [Адаптер LMX: ui.lm2:442](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-442) · [microui.h:249](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-249) · [Адаптер LMX: ui.lm2:442](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-442)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: microui.h:249 (microui: mu_set_clip)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-249) · [Адаптер LMX: ui.lm2:442](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-442)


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

**Реализация C:** [microui.c:213](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-213)

Источник: [microui.h:223](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-223) · [Адаптер LMX: ui.lm2:377](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-377) · [microui.h:223](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-223) · [Адаптер LMX: ui.lm2:377](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-377)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: microui.h:223 (microui: mu_set_focus)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-223) · [Адаптер LMX: ui.lm2:377](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-377)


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
| `fmt` | `const: @char` | Строка формата отображения значения числового элемента интерфейса. † |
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

**Реализация C:** [microui.c:852](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-852)

Источник: [microui.h:283](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-283) · [Адаптер LMX: ui.lm2:596](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-596) · [microui.h:283](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-283) · [Адаптер LMX: ui.lm2:596](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-596)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: microui.h:283 (microui: mu_slider_ex)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-283) · [Адаптер LMX: ui.lm2:596](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-596)


<a id="method-capi_e5782e156d4eac67"></a>
## `mu_text`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@mu_Context` | Контекст пользовательского интерфейса непосредственного режима: ввод, компоновка и рисование. † |
| `text` | `const: @char` | Символьные данные, обрабатываемые текстовой операцией. † |

```c
void mu_text ( mu_Context * ctx , const char * text )
```

**Нативный результат:** `void`.

**Форма вызова [`mu_text`](../ui.lm2#L104):**

```lm2
ui\microui\mu_text(input_ctx input_text)
```

<a id="worked-capi_e5782e156d4eac67"></a>
**Пример на LMX · `mu_text`**

Посчитаем вызовы `mu_text` при обработке очередного элемента.

```lm2
if: hasItem
    ui\microui\mu_text(ctx text)
    calls += 1
```

Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

**Реализация C:** [microui.c:701](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-701)

Источник: [microui.h:277](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-277) · [Адаптер LMX: ui.lm2:86](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-86)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: microui.h:277 (microui: mu_text)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-277) · [Адаптер LMX: ui.lm2:86](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-86)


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

**Реализация C:** [microui.c:845](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-845)

Источник: [microui.h:282](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-282) · [Адаптер LMX: ui.lm2:492](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-492) · [microui.h:282](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-282) · [Адаптер LMX: ui.lm2:492](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-492)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: microui.h:282 (microui: mu_textbox_ex)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-282) · [Адаптер LMX: ui.lm2:492](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-492)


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

**Реализация C:** [microui.c:772](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-772)

Источник: [microui.h:281](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-281) · [Адаптер LMX: ui.lm2:508](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-508) · [microui.h:281](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-281) · [Адаптер LMX: ui.lm2:508](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-508)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: microui.h:281 (microui: mu_textbox_raw)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-281) · [Адаптер LMX: ui.lm2:508](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-508)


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

**Реализация C:** [microui.c:679](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-679)

Источник: [microui.h:266](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-266) · [Адаптер LMX: ui.lm2:388](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-388) · [microui.h:266](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-266) · [Адаптер LMX: ui.lm2:388](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-388)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: microui.h:266 (microui: mu_update_control)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-266) · [Адаптер LMX: ui.lm2:388](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-388)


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

**Реализация C:** [microui.c:76](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-76)

Источник: [microui.h:216](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-216) · [Адаптер LMX: ui.lm2:27](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-27) · [microui.h:216](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-216) · [Адаптер LMX: ui.lm2:27](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-27)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: microui.h:216 (microui: mu_vec2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-216) · [Адаптер LMX: ui.lm2:27](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-27)
