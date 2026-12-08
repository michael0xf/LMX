# systems:libvterm — справка по методам

Закреплённая версия исходников: `v0.3.3`. Лицензия: MIT.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени аргумента, его типу и контексту функции; источники приведены у соответствующей функции.

<a id="method-capi_f1bdb717b32b3dfe"></a>
## `vterm_build`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `builder` | `@const_struct_VTermBuilder` | Настройки создания терминала с размерами, обработчиками памяти и параметрами построения. † |

**Тип результата LMX:** `@VTerm`.

```c
VTerm * vterm_build ( const struct VTermBuilder * builder )
```

Удобный макрос для значений по умолчанию из field компоновщика.

**Нативный результат:** `VTerm *`.

**Форма вызова [`vterm_build`](../ui.lm2#L13521):**

```lm2
ui\terminal\libvterm\vterm_build(input_builder)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [vterm.c:51](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fvterm.c&lang=ru#line-51)

Источник: [vterm.c:48](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/src/vterm.c#L48) · [vterm.h:338](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L338)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Эмулятор терминала](https://ru.wikipedia.org/wiki/%D0%AD%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80_%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D0%B0) · [Исходники автора: libvterm](https://www.leonerd.org.uk/code/libvterm/)


<a id="method-capi_f67aa59dbb9b9df8"></a>
## `vterm_check_version`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `major` | `int` | Основной номер версии API, ожидаемой вызывающим кодом. † |
| `minor` | `int` | Дополнительный номер версии API, ожидаемой вызывающим кодом. † |

```c
void vterm_check_version ( int major , int minor )
```

**Нативный результат:** `void`.

**Форма вызова [`vterm_check_version`](../ui.lm2#L12725):**

```lm2
ui\terminal\libvterm\vterm_check_version(input_major input_minor)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [vterm.c:415](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fvterm.c&lang=ru#line-415)

Источник: [vterm.h:323](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L323)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Эмулятор терминала](https://ru.wikipedia.org/wiki/%D0%AD%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80_%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D0%B0) · [Исходники автора: libvterm](https://www.leonerd.org.uk/code/libvterm/)


<a id="method-capi_be609c042b02976e"></a>
## `vterm_color_indexed`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `col` | `@VTermColor` | Описатель цвета, инициализируемый индексным либо RGB-представлением. † |
| `idx` | `uint8_t` | Индекс цветовой палитры терминала. † |

```c
static inline void vterm_color_indexed ( VTermColor * col , uint8_t idx )
```

Создайте новый instance VTermColor, представляющий индексированный цвет с заданным index.

**Нативный результат:** `void`.

**Форма вызова [`vterm_color_indexed`](../ui.lm2#L12813):**

```lm2
ui\terminal\libvterm\vterm_color_indexed(input_col input_idx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [vterm.h:199](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Finclude%2Fvterm.h&lang=ru#line-199)

Источник: [vterm.h:195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L195) · [vterm.h:199](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L199)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Эмулятор терминала](https://ru.wikipedia.org/wiki/%D0%AD%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80_%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D0%B0) · [Исходники автора: libvterm](https://www.leonerd.org.uk/code/libvterm/)


<a id="method-capi_227a9c57f3389ea0"></a>
## `vterm_color_is_equal`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@const_VTermColor` | Одно из двух описаний цвета терминала, сравниваемых на равенство. † |
| `b` | `@const_VTermColor` | Одно из двух описаний цвета терминала, сравниваемых на равенство. † |

**Тип результата LMX:** `int`.

```c
int vterm_color_is_equal ( const VTermColor * a , const VTermColor * b )
```

Сравнивает два цвета. Возвращает true, если цвета равны, и false в противном случае.

**Нативный результат:** `int`.

**Форма вызова [`vterm_color_is_equal`](../ui.lm2#L13510):**

```lm2
ui\terminal\libvterm\vterm_color_is_equal(input_a input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pen.c:211](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fpen.c&lang=ru#line-211)

Источник: [vterm.h:205](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L205) · [vterm.h:208](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L208)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Эмулятор терминала](https://ru.wikipedia.org/wiki/%D0%AD%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80_%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D0%B0) · [Исходники автора: libvterm](https://www.leonerd.org.uk/code/libvterm/)


<a id="method-capi_83ea1f683507bbe2"></a>
## `vterm_color_rgb`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `col` | `@VTermColor` | Описатель цвета, инициализируемый индексным либо RGB-представлением. † |
| `red` | `uint8_t` | Красная компонента от 0 до 255. † |
| `green` | `uint8_t` | Зелёная компонента от 0 до 255. † |
| `blue` | `uint8_t` | Синяя компонента от 0 до 255. † |

```c
static inline void vterm_color_rgb ( VTermColor * col , uint8_t red , uint8_t green , uint8_t blue )
```

Создает новый instance VTermColor, представляющий заданные значения RGB.

**Нативный результат:** `void`.

**Форма вызова [`vterm_color_rgb`](../ui.lm2#L12829):**

```lm2
ui\terminal\libvterm\vterm_color_rgb(input_col input_red input_green input_blue)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [vterm.h:186](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Finclude%2Fvterm.h&lang=ru#line-186)

Источник: [vterm.h:183](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L183) · [vterm.h:186](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L186)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Эмулятор терминала](https://ru.wikipedia.org/wiki/%D0%AD%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80_%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D0%B0) · [Исходники автора: libvterm](https://www.leonerd.org.uk/code/libvterm/)


<a id="method-capi_019a709477c59251"></a>
## `vterm_copy_cells`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dest` | `VTermRect` | Целевой прямоугольник ячеек для копируемого содержимого. † |
| `src` | `VTermRect` | Исходный прямоугольник ячеек, содержимое которого копируется. † |
| `copycell` | `vterm_copy_cells_copycell_callback` | Обработчик копирования одной ячейки из исходной позиции в целевую. † |
| `user` | `@` | Контекст приложения, передаваемый установленным обработчикам терминала без изменения. † |

```c
void vterm_copy_cells ( VTermRect dest , VTermRect src , void ( * copycell ) ( VTermPos dest , VTermPos src , void * user ) , void * user )
```

**Нативный результат:** `void`.

**Форма вызова [`vterm_copy_cells`](../ui.lm2#L12765):**

```lm2
ui\terminal\libvterm\vterm_copy_cells(input_dest input_src input_copycell input_user)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [vterm.c:374](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fvterm.c&lang=ru#line-374)

Источник: [vterm.h:628](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L628)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Эмулятор терминала](https://ru.wikipedia.org/wiki/%D0%AD%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80_%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D0%B0) · [Исходники автора: libvterm](https://www.leonerd.org.uk/code/libvterm/)


<a id="method-capi_07121186a227ba91"></a>
## `vterm_free`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `vt` | `@VTerm` | Экземпляр виртуального терминала с размерами, разборщиком и состоянием ввода-вывода. † |

```c
void vterm_free ( VTerm * vt )
```

**Нативный результат:** `void`.

**Фрагмент исходного примера:**

```c
  }

  printf("\n");

  close(fd);
  vterm_free(vt);

  return 0;
}
```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT. Пример не запускался (NOT_RUN). Условия запуска: Файл с текстом и экранированными последовательностями либо stdin; тестовые двоичные и медиафайлы не требуются.

**Форма вызова [`vterm_free`](../ui.lm2#L13405):**

```lm2
ui\terminal\libvterm\vterm_free(input_vt)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [vterm.c:84](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fvterm.c&lang=ru#line-84)

Источник: [vterm.h:345](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L345) · [vterm-dump.c:242](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libvterm/bin/vterm-dump.c#L242)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Эмулятор терминала](https://ru.wikipedia.org/wiki/%D0%AD%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80_%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D0%B0) · [Исходники автора: libvterm](https://www.leonerd.org.uk/code/libvterm/)


<a id="method-capi_f01f95274566fd96"></a>
## `vterm_get_attr_type`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `attr` | `VTermAttr` | Идентификатор атрибута вывода текста, например полужирности, подчёркивания либо цвета символов. † |

**Тип результата LMX:** `VTermValueType`.

```c
VTermValueType vterm_get_attr_type ( VTermAttr attr )
```

**Нативный результат:** `VTermValueType`.

**Форма вызова [`vterm_get_attr_type`](../ui.lm2#L12421):**

```lm2
ui\terminal\libvterm\vterm_get_attr_type(input_attr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [vterm.c:266](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fvterm.c&lang=ru#line-266)

Источник: [vterm.h:618](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L618)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Эмулятор терминала](https://ru.wikipedia.org/wiki/%D0%AD%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80_%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D0%B0) · [Исходники автора: libvterm](https://www.leonerd.org.uk/code/libvterm/)


<a id="method-capi_30fadd04f31dc713"></a>
## `vterm_get_prop_type`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `prop` | `VTermProp` | Идентификатор свойства терминала для выбора курсора, заголовка, альтернативного экрана либо другого свойства. † |

**Тип результата LMX:** `VTermValueType`.

```c
VTermValueType vterm_get_prop_type ( VTermProp prop )
```

**Нативный результат:** `VTermValueType`.

**Форма вызова [`vterm_get_prop_type`](../ui.lm2#L12514):**

```lm2
ui\terminal\libvterm\vterm_get_prop_type(input_prop)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [vterm.c:287](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fvterm.c&lang=ru#line-287)

Источник: [vterm.h:619](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L619)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Эмулятор терминала](https://ru.wikipedia.org/wiki/%D0%AD%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80_%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D0%B0) · [Исходники автора: libvterm](https://www.leonerd.org.uk/code/libvterm/)


<a id="method-capi_04ecb73768a778a9"></a>
## `vterm_get_size`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `vt` | `@const_VTerm` | Экземпляр виртуального терминала с размерами, разборщиком и состоянием ввода-вывода. † |
| `rowsp` | `@int` | Принимает высоту терминала в строках символьных ячеек. † |
| `colsp` | `@int` | Принимает ширину терминала в столбцах символьных ячеек. † |

```c
void vterm_get_size ( const VTerm * vt , int * rowsp , int * colsp )
```

**Нативный результат:** `void`.

**Форма вызова [`vterm_get_size`](../ui.lm2#L13369):**

```lm2
ui\terminal\libvterm\vterm_get_size(input_vt input_rowsp input_colsp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [vterm.c:108](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fvterm.c&lang=ru#line-108)

Источник: [vterm.h:347](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L347)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Эмулятор терминала](https://ru.wikipedia.org/wiki/%D0%AD%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80_%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D0%B0) · [Исходники автора: libvterm](https://www.leonerd.org.uk/code/libvterm/)


<a id="method-capi_a997d3a3397f5c92"></a>
## `vterm_get_utf8`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `vt` | `@const_VTerm` | Экземпляр виртуального терминала с размерами, разборщиком и состоянием ввода-вывода. † |

**Тип результата LMX:** `int`.

```c
int vterm_get_utf8 ( const VTerm * vt )
```

**Нативный результат:** `int`.

**Форма вызова [`vterm_get_utf8`](../ui.lm2#L13476):**

```lm2
ui\terminal\libvterm\vterm_get_utf8(input_vt)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [vterm.c:128](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fvterm.c&lang=ru#line-128)

Источник: [vterm.h:350](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L350)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Эмулятор терминала](https://ru.wikipedia.org/wiki/%D0%AD%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80_%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D0%B0) · [Исходники автора: libvterm](https://www.leonerd.org.uk/code/libvterm/)


<a id="method-capi_1c04d5e5b12cc7e6"></a>
## `vterm_input_write`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `vt` | `@VTerm` | Экземпляр виртуального терминала с размерами, разборщиком и состоянием ввода-вывода. † |
| `bytes` | `const_char_ptr` | Входные байты терминала, включая текст и управляющие последовательности, для разбора. † |
| `len` | `size_t` | Число переданных входных байтов. † |

**Тип результата LMX:** `size_t`.

```c
size_t vterm_input_write ( VTerm * vt , const char * bytes , size_t len )
```

**Нативный результат:** `size_t`.

**Фрагмент исходного примера:**

```c
vterm_parser_set_emit_nul(vt, true);

int len;
char buffer[1024];
while((len = read(fd, buffer, sizeof(buffer))) > 0) {
  vterm_input_write(vt, buffer, len);
}

printf("\n");

close(fd);
vterm_free(vt);

```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT. Пример не запускался (NOT_RUN). Условия запуска: Файл с текстом и экранированными последовательностями либо stdin; тестовые двоичные и медиафайлы не требуются.

**Форма вызова [`vterm_input_write`](../ui.lm2#L13071):**

```lm2
ui\terminal\libvterm\vterm_input_write(input_vt input_bytes input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [parser.c:111](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fparser.c&lang=ru#line-111)

Источник: [vterm.h:353](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L353) · [vterm-dump.c:236](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libvterm/bin/vterm-dump.c#L236)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Эмулятор терминала](https://ru.wikipedia.org/wiki/%D0%AD%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80_%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D0%B0) · [Исходники автора: libvterm](https://www.leonerd.org.uk/code/libvterm/)


<a id="method-capi_90536870260477b1"></a>
## `vterm_keyboard_end_paste`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `vt` | `@VTerm` | Экземпляр виртуального терминала с размерами, разборщиком и состоянием ввода-вывода. † |

```c
void vterm_keyboard_end_paste ( VTerm * vt )
```

**Нативный результат:** `void`.

**Форма вызова [`vterm_keyboard_end_paste`](../ui.lm2#L13410):**

```lm2
ui\terminal\libvterm\vterm_keyboard_end_paste(input_vt)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [keyboard.c:222](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fkeyboard.c&lang=ru#line-222)

Источник: [vterm.h:372](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L372)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Эмулятор терминала](https://ru.wikipedia.org/wiki/%D0%AD%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80_%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D0%B0) · [Исходники автора: libvterm](https://www.leonerd.org.uk/code/libvterm/)


<a id="method-capi_f505fd0f1bb22226"></a>
## `vterm_keyboard_key`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `vt` | `@VTerm` | Экземпляр виртуального терминала с размерами, разборщиком и состоянием ввода-вывода. † |
| `key` | `VTermKey` | Символический идентификатор несимвольной клавиши для кодирования терминалом. † |
| `mod` | `VTermModifier` | Маска активных модификаторов Shift, Alt и Control. † |

```c
void vterm_keyboard_key ( VTerm * vt , VTermKey key , VTermModifier mod )
```

**Нативный результат:** `void`.

**Форма вызова [`vterm_keyboard_key`](../ui.lm2#L13057):**

```lm2
ui\terminal\libvterm\vterm_keyboard_key(input_vt input_key input_mod)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [keyboard.c:128](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fkeyboard.c&lang=ru#line-128)

Источник: [vterm.h:369](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L369)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Эмулятор терминала](https://ru.wikipedia.org/wiki/%D0%AD%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80_%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D0%B0) · [Исходники автора: libvterm](https://www.leonerd.org.uk/code/libvterm/)


<a id="method-capi_7aa2b2b1cb10b997"></a>
## `vterm_keyboard_start_paste`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `vt` | `@VTerm` | Экземпляр виртуального терминала с размерами, разборщиком и состоянием ввода-вывода. † |

```c
void vterm_keyboard_start_paste ( VTerm * vt )
```

**Нативный результат:** `void`.

**Форма вызова [`vterm_keyboard_start_paste`](../ui.lm2#L13415):**

```lm2
ui\terminal\libvterm\vterm_keyboard_start_paste(input_vt)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [keyboard.c:216](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fkeyboard.c&lang=ru#line-216)

Источник: [vterm.h:371](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L371)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Эмулятор терминала](https://ru.wikipedia.org/wiki/%D0%AD%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80_%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D0%B0) · [Исходники автора: libvterm](https://www.leonerd.org.uk/code/libvterm/)


<a id="method-capi_8ba2589fb922ce4e"></a>
## `vterm_keyboard_unichar`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `vt` | `@VTerm` | Экземпляр виртуального терминала с размерами, разборщиком и состоянием ввода-вывода. † |
| `c` | `uint32_t` | Кодовая точка Unicode введённого символа. † |
| `mod` | `VTermModifier` | Маска активных модификаторов Shift, Alt и Control. † |

```c
void vterm_keyboard_unichar ( VTerm * vt , uint32_t c , VTermModifier mod )
```

**Нативный результат:** `void`.

**Форма вызова [`vterm_keyboard_unichar`](../ui.lm2#L13192):**

```lm2
ui\terminal\libvterm\vterm_keyboard_unichar(input_vt input_c input_mod)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [keyboard.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fkeyboard.c&lang=ru#line-7)

Источник: [vterm.h:368](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L368)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Эмулятор терминала](https://ru.wikipedia.org/wiki/%D0%AD%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80_%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D0%B0) · [Исходники автора: libvterm](https://www.leonerd.org.uk/code/libvterm/)


<a id="method-capi_efd529beb786bf8f"></a>
## `vterm_mouse_button`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `vt` | `@VTerm` | Экземпляр виртуального терминала с размерами, разборщиком и состоянием ввода-вывода. † |
| `button` | `int` | Номер кнопки мыши, состояние которой передаётся. † |
| `pressed` | `native_bool` | Истина сообщает о нажатии кнопки, ложь — об отпускании. † |
| `mod` | `VTermModifier` | Маска активных модификаторов Shift, Alt и Control. † |

```c
void vterm_mouse_button ( VTerm * vt , int button , bool pressed , VTermModifier mod )
```

**Нативный результат:** `void`.

**Форма вызова [`vterm_mouse_button`](../ui.lm2#L13125):**

```lm2
ui\terminal\libvterm\vterm_mouse_button(input_vt input_button input_pressed input_mod)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mouse.c:73](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fmouse.c&lang=ru#line-73)

Источник: [vterm.h:375](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L375)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Эмулятор терминала](https://ru.wikipedia.org/wiki/%D0%AD%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80_%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D0%B0) · [Исходники автора: libvterm](https://www.leonerd.org.uk/code/libvterm/)


<a id="method-capi_3e384bf9a2a1a9ce"></a>
## `vterm_mouse_move`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `vt` | `@VTerm` | Экземпляр виртуального терминала с размерами, разборщиком и состоянием ввода-вывода. † |
| `row` | `int` | Позиция мыши в строках ячеек терминала. † |
| `col` | `int` | Позиция мыши в столбцах ячеек терминала. † |
| `mod` | `VTermModifier` | Маска активных модификаторов Shift, Alt и Control. † |

```c
void vterm_mouse_move ( VTerm * vt , int row , int col , VTermModifier mod )
```

**Нативный результат:** `void`.

**Форма вызова [`vterm_mouse_move`](../ui.lm2#L13110):**

```lm2
ui\terminal\libvterm\vterm_mouse_move(input_vt input_row input_col input_mod)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mouse.c:54](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fmouse.c&lang=ru#line-54)

Источник: [vterm.h:374](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L374)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Эмулятор терминала](https://ru.wikipedia.org/wiki/%D0%AD%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80_%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D0%B0) · [Исходники автора: libvterm](https://www.leonerd.org.uk/code/libvterm/)


<a id="method-capi_89640449f9e1bbb3"></a>
## `vterm_new`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rows` | `int` | Высота терминала, измеренная строками символьных ячеек. † |
| `cols` | `int` | Ширина терминала, измеренная столбцами символьных ячеек. † |

**Тип результата LMX:** `@VTerm`.

```c
VTerm * vterm_new ( int rows , int cols )
```

Удобный ярлык для случаев по умолчанию

**Нативный результат:** `VTerm *`.

**Фрагмент исходного примера:**

```c
  special_begin = "\x1b[7m{";
  special_end   = "}\x1b[m";
}

/* Size matters not for the parser */
VTerm *vt = vterm_new(25, 80);
vterm_set_utf8(vt, 1);
vterm_parser_set_callbacks(vt, &parser_cbs, NULL);
vterm_parser_set_emit_nul(vt, true);

int len;
char buffer[1024];
while((len = read(fd, buffer, sizeof(buffer))) > 0) {
```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT. Пример не запускался (NOT_RUN). Условия запуска: Файл с текстом и экранированными последовательностями либо stdin; тестовые двоичные и медиафайлы не требуются.

**Форма вызова [`vterm_new`](../ui.lm2#L12737):**

```lm2
ui\terminal\libvterm\vterm_new(input_rows input_cols)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [vterm.c:30](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fvterm.c&lang=ru#line-30)

Источник: [vterm.h:340](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L340) · [vterm.h:341](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L341) · [vterm-dump.c:228](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libvterm/bin/vterm-dump.c#L228)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Эмулятор терминала](https://ru.wikipedia.org/wiki/%D0%AD%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80_%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D0%B0) · [Исходники автора: libvterm](https://www.leonerd.org.uk/code/libvterm/)


<a id="method-capi_492ac9a7dec72247"></a>
## `vterm_new_with_allocator`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rows` | `int` | Высота терминала, измеренная строками символьных ячеек. † |
| `cols` | `int` | Ширина терминала, измеренная столбцами символьных ячеек. † |
| `funcs` | `@VTermAllocatorFunctions` | Таблица пользовательских обработчиков выделения и освобождения памяти. † |
| `allocdata` | `@` | Контекст приложения, передаваемый обработчикам выделения памяти. † |

**Тип результата LMX:** `@VTerm`.

```c
VTerm * vterm_new_with_allocator ( int rows , int cols , VTermAllocatorFunctions * funcs , void * allocdata )
```

Эти ярлыки обычно не рекомендуются в пользу простого использования vterm_build().

**Нативный результат:** `VTerm *`.

**Форма вызова [`vterm_new_with_allocator`](../ui.lm2#L12801):**

```lm2
ui\terminal\libvterm\vterm_new_with_allocator(input_rows input_cols input_funcs input_allocdata)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [vterm.c:38](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fvterm.c&lang=ru#line-38)

Источник: [vterm.h:342](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L342) · [vterm.h:343](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L343)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Эмулятор терминала](https://ru.wikipedia.org/wiki/%D0%AD%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80_%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D0%B0) · [Исходники автора: libvterm](https://www.leonerd.org.uk/code/libvterm/)


<a id="method-capi_1a9f4034070d4c76"></a>
## `vterm_obtain_screen`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `vt` | `@VTerm` | Экземпляр виртуального терминала с размерами, разборщиком и состоянием ввода-вывода. † |

**Тип результата LMX:** `@VTermScreen`.

```c
VTermScreen * vterm_obtain_screen ( VTerm * vt )
```

**Нативный результат:** `VTermScreen *`.

**Форма вызова [`vterm_obtain_screen`](../ui.lm2#L13388):**

```lm2
ui\terminal\libvterm\vterm_obtain_screen(input_vt)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [screen.c:1021](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fscreen.c&lang=ru#line-1021)

Источник: [vterm.h:546](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L546)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Эмулятор терминала](https://ru.wikipedia.org/wiki/%D0%AD%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80_%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D0%B0) · [Исходники автора: libvterm](https://www.leonerd.org.uk/code/libvterm/)


<a id="method-capi_d1da4cd62d5f5846"></a>
## `vterm_obtain_state`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `vt` | `@VTerm` | Экземпляр виртуального терминала с размерами, разборщиком и состоянием ввода-вывода. † |

**Тип результата LMX:** `@VTermState`.

```c
VTermState * vterm_obtain_state ( VTerm * vt )
```

**Нативный результат:** `VTermState *`.

**Форма вызова [`vterm_obtain_state`](../ui.lm2#L13397):**

```lm2
ui\terminal\libvterm\vterm_obtain_state(input_vt)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [state.c:2059](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fstate.c&lang=ru#line-2059)

Источник: [vterm.h:457](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L457)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Эмулятор терминала](https://ru.wikipedia.org/wiki/%D0%AD%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80_%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D0%B0) · [Исходники автора: libvterm](https://www.leonerd.org.uk/code/libvterm/)


<a id="method-capi_bc77f92f848ea8a1"></a>
## `vterm_output_get_buffer_current`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `vt` | `@const_VTerm` | Экземпляр виртуального терминала с размерами, разборщиком и состоянием ввода-вывода. † |

**Тип результата LMX:** `size_t`.

```c
size_t vterm_output_get_buffer_current ( const VTerm * vt )
```

**Нативный результат:** `size_t`.

**Форма вызова [`vterm_output_get_buffer_current`](../ui.lm2#L13485):**

```lm2
ui\terminal\libvterm\vterm_output_get_buffer_current(input_vt)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [vterm.c:241](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fvterm.c&lang=ru#line-241)

Источник: [vterm.h:362](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L362)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Эмулятор терминала](https://ru.wikipedia.org/wiki/%D0%AD%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80_%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D0%B0) · [Исходники автора: libvterm](https://www.leonerd.org.uk/code/libvterm/)


<a id="method-capi_1e940cdd92a9508d"></a>
## `vterm_output_get_buffer_remaining`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `vt` | `@const_VTerm` | Экземпляр виртуального терминала с размерами, разборщиком и состоянием ввода-вывода. † |

**Тип результата LMX:** `size_t`.

```c
size_t vterm_output_get_buffer_remaining ( const VTerm * vt )
```

**Нативный результат:** `size_t`.

**Форма вызова [`vterm_output_get_buffer_remaining`](../ui.lm2#L13490):**

```lm2
ui\terminal\libvterm\vterm_output_get_buffer_remaining(input_vt)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [vterm.c:246](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fvterm.c&lang=ru#line-246)

Источник: [vterm.h:363](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L363)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Эмулятор терминала](https://ru.wikipedia.org/wiki/%D0%AD%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80_%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D0%B0) · [Исходники автора: libvterm](https://www.leonerd.org.uk/code/libvterm/)


<a id="method-capi_4189fea112c1b213"></a>
## `vterm_output_get_buffer_size`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `vt` | `@const_VTerm` | Экземпляр виртуального терминала с размерами, разборщиком и состоянием ввода-вывода. † |

**Тип результата LMX:** `size_t`.

```c
size_t vterm_output_get_buffer_size ( const VTerm * vt )
```

Эти буферные function работают только в том случае, если не установлен выходной callback. Они устарели и будут удалены в более поздней версии.

**Нативный результат:** `size_t`.

**Форма вызова [`vterm_output_get_buffer_size`](../ui.lm2#L13497):**

```lm2
ui\terminal\libvterm\vterm_output_get_buffer_size(input_vt)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [vterm.c:236](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fvterm.c&lang=ru#line-236)

Источник: [vterm.h:359](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L359) · [vterm.h:361](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L361)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Эмулятор терминала](https://ru.wikipedia.org/wiki/%D0%AD%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80_%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D0%B0) · [Исходники автора: libvterm](https://www.leonerd.org.uk/code/libvterm/)


<a id="method-capi_2f4df65fd6cac47e"></a>
## `vterm_output_read`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `vt` | `@VTerm` | Экземпляр виртуального терминала с размерами, разборщиком и состоянием ввода-вывода. † |
| `buffer` | `@char` | Буфер для байтов, созданных обработкой клавиатуры, мыши либо ответов терминала. † |
| `len` | `size_t` | Максимальное число копируемых выходных байтов из очереди. † |

**Тип результата LMX:** `size_t`.

```c
size_t vterm_output_read ( VTerm * vt , char * buffer , size_t len )
```

Это тоже

**Нативный результат:** `size_t`.

**Форма вызова [`vterm_output_read`](../ui.lm2#L13166):**

```lm2
ui\terminal\libvterm\vterm_output_read(input_vt input_buffer input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [vterm.c:251](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fvterm.c&lang=ru#line-251)

Источник: [vterm.h:365](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L365) · [vterm.h:366](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L366)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Эмулятор терминала](https://ru.wikipedia.org/wiki/%D0%AD%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80_%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D0%B0) · [Исходники автора: libvterm](https://www.leonerd.org.uk/code/libvterm/)


<a id="method-capi_fcb66b4b84a3f48b"></a>
## `vterm_output_set_callback`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `vt` | `@VTerm` | Экземпляр виртуального терминала с размерами, разборщиком и состоянием ввода-вывода. † |
| `func` | `@VTermOutputCallback` | Обработчик получения байтов, созданных для внешней стороны терминала. † |
| `user` | `@` | Контекст приложения, передаваемый установленным обработчикам терминала без изменения. † |

```c
void vterm_output_set_callback ( VTerm * vt , VTermOutputCallback * func , void * user )
```

**Нативный результат:** `void`.

**Форма вызова [`vterm_output_set_callback`](../ui.lm2#L13151):**

```lm2
ui\terminal\libvterm\vterm_output_set_callback(input_vt input_func input_user)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [vterm.c:138](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fvterm.c&lang=ru#line-138)

Источник: [vterm.h:357](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L357)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Эмулятор терминала](https://ru.wikipedia.org/wiki/%D0%AD%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80_%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D0%B0) · [Исходники автора: libvterm](https://www.leonerd.org.uk/code/libvterm/)


<a id="method-capi_b56507befabaa18b"></a>
## `vterm_parser_get_cbdata`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `vt` | `@VTerm` | Экземпляр виртуального терминала с размерами, разборщиком и состоянием ввода-вывода. † |

**Тип результата LMX:** `@`.

```c
void * vterm_parser_get_cbdata ( VTerm * vt )
```

**Нативный результат:** `void *`.

**Форма вызова [`vterm_parser_get_cbdata`](../ui.lm2#L13379):**

```lm2
ui\terminal\libvterm\vterm_parser_get_cbdata(input_vt)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [parser.c:394](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fparser.c&lang=ru#line-394)

Источник: [vterm.h:416](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L416)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Эмулятор терминала](https://ru.wikipedia.org/wiki/%D0%AD%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80_%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D0%B0) · [Исходники автора: libvterm](https://www.leonerd.org.uk/code/libvterm/)


<a id="method-capi_73924eec648e5832"></a>
## `vterm_parser_set_callbacks`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `vt` | `@VTerm` | Экземпляр виртуального терминала с размерами, разборщиком и состоянием ввода-вывода. † |
| `callbacks` | `@const_VTermParserCallbacks` | Таблица обработчиков разбора текста, управляющих символов и событий управляющих последовательностей. † |
| `user` | `@` | Контекст приложения, передаваемый установленным обработчикам терминала без изменения. † |

```c
void vterm_parser_set_callbacks ( VTerm * vt , const VTermParserCallbacks * callbacks , void * user )
```

**Нативный результат:** `void`.

**Фрагмент исходного примера:**

```c
}

/* Size matters not for the parser */
VTerm *vt = vterm_new(25, 80);
vterm_set_utf8(vt, 1);
vterm_parser_set_callbacks(vt, &parser_cbs, NULL);
vterm_parser_set_emit_nul(vt, true);

int len;
char buffer[1024];
while((len = read(fd, buffer, sizeof(buffer))) > 0) {
  vterm_input_write(vt, buffer, len);
}
```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT. Пример не запускался (NOT_RUN). Условия запуска: Файл с текстом и экранированными последовательностями либо stdin; тестовые двоичные и медиафайлы не требуются.

**Форма вызова [`vterm_parser_set_callbacks`](../ui.lm2#L13179):**

```lm2
ui\terminal\libvterm\vterm_parser_set_callbacks(input_vt input_callbacks input_user)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [parser.c:388](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fparser.c&lang=ru#line-388)

Источник: [vterm.h:415](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L415) · [vterm-dump.c:230](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libvterm/bin/vterm-dump.c#L230)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Эмулятор терминала](https://ru.wikipedia.org/wiki/%D0%AD%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80_%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D0%B0) · [Исходники автора: libvterm](https://www.leonerd.org.uk/code/libvterm/)


<a id="method-capi_4452c67a1ff86acb"></a>
## `vterm_parser_set_emit_nul`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `vt` | `@VTerm` | Экземпляр виртуального терминала с размерами, разборщиком и состоянием ввода-вывода. † |
| `emit` | `native_bool` | Истина запрашивает события разбора для нулевых байтов вместо их пропуска. † |

```c
void vterm_parser_set_emit_nul ( VTerm * vt , bool emit )
```

Обычно NUL, can, SUB и DEL игнорируются. Установка этого значения true приводит к тому, что они будут генерироваться callback 'control'.

**Нативный результат:** `void`.

**Фрагмент исходного примера:**

```c

/* Size matters not for the parser */
VTerm *vt = vterm_new(25, 80);
vterm_set_utf8(vt, 1);
vterm_parser_set_callbacks(vt, &parser_cbs, NULL);
vterm_parser_set_emit_nul(vt, true);

int len;
char buffer[1024];
while((len = read(fd, buffer, sizeof(buffer))) > 0) {
  vterm_input_write(vt, buffer, len);
}

```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT. Пример не запускался (NOT_RUN). Условия запуска: Файл с текстом и экранированными последовательностями либо stdin; тестовые двоичные и медиафайлы не требуются.

**Форма вызова [`vterm_parser_set_emit_nul`](../ui.lm2#L13138):**

```lm2
ui\terminal\libvterm\vterm_parser_set_emit_nul(input_vt input_emit)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [parser.c:399](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fparser.c&lang=ru#line-399)

Источник: [vterm.h:418](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L418) · [vterm.h:421](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L421) · [vterm-dump.c:231](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libvterm/bin/vterm-dump.c#L231)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Эмулятор терминала](https://ru.wikipedia.org/wiki/%D0%AD%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80_%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D0%B0) · [Исходники автора: libvterm](https://www.leonerd.org.uk/code/libvterm/)


<a id="method-capi_e5cf20a7d347d0f6"></a>
## `vterm_pos_cmp`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `VTermPos` | Одна из двух позиций строка/столбец терминала, сравниваемых в порядке чтения. † |
| `b` | `VTermPos` | Одна из двух позиций строка/столбец терминала, сравниваемых в порядке чтения. † |

**Тип результата LMX:** `int`.

```c
static inline int vterm_pos_cmp ( VTermPos a , VTermPos b )
```

упорядочить точки по порядку потока на экране

**Нативный результат:** `int`.

**Форма вызова [`vterm_pos_cmp`](../ui.lm2#L12494):**

```lm2
ui\terminal\libvterm\vterm_pos_cmp(input_a input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [vterm.h:38](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Finclude%2Fvterm.h&lang=ru#line-38)

Источник: [vterm.h:37](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L37) · [vterm.h:38](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L38)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Эмулятор терминала](https://ru.wikipedia.org/wiki/%D0%AD%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80_%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D0%B0) · [Исходники автора: libvterm](https://www.leonerd.org.uk/code/libvterm/)


<a id="method-capi_eaa1e66a9ccf2476"></a>
## `vterm_rect_contains`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `VTermRect` | Прямоугольник ячеек, принадлежность которому проверяется. † |
| `p` | `VTermPos` | Позиция строка/столбец, проверяемая на нахождение внутри прямоугольника. † |

**Тип результата LMX:** `int`.

```c
static inline int vterm_rect_contains ( VTermRect r , VTermPos p )
```

true, если прямоугольник содержит точку

**Нативный результат:** `int`.

**Форма вызова [`vterm_rect_contains`](../ui.lm2#L12750):**

```lm2
ui\terminal\libvterm\vterm_rect_contains(input_r input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [vterm.h:51](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Finclude%2Fvterm.h&lang=ru#line-51)

Источник: [vterm.h:50](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L50) · [vterm.h:51](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L51)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Эмулятор терминала](https://ru.wikipedia.org/wiki/%D0%AD%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80_%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D0%B0) · [Исходники автора: libvterm](https://www.leonerd.org.uk/code/libvterm/)


<a id="method-capi_458aa5ed4a42d0b0"></a>
## `vterm_rect_move`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rect` | `@VTermRect` | Входной и выходной прямоугольник ячеек, переносимый на заданные смещения. † |
| `row_delta` | `int` | Знаковый вертикальный перенос в строках ячеек. † |
| `col_delta` | `int` | Знаковый горизонтальный перенос в столбцах ячеек. † |

```c
static inline void vterm_rect_move ( VTermRect * rect , int row_delta , int col_delta )
```

переместить прямоугольник

**Нативный результат:** `void`.

**Форма вызова [`vterm_rect_move`](../ui.lm2#L12843):**

```lm2
ui\terminal\libvterm\vterm_rect_move(input_rect input_row_delta input_col_delta)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [vterm.h:58](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Finclude%2Fvterm.h&lang=ru#line-58)

Источник: [vterm.h:57](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L57) · [vterm.h:58](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L58)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Эмулятор терминала](https://ru.wikipedia.org/wiki/%D0%AD%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80_%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D0%B0) · [Исходники автора: libvterm](https://www.leonerd.org.uk/code/libvterm/)


<a id="method-capi_045d2378cdbcc563"></a>
## `vterm_screen_convert_color_to_rgb`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `screen` | `@const_VTermScreen` | Экранный слой терминала с ячейками, учётом изменённых областей и обработчиками экрана. † |
| `col` | `@VTermColor` | Входной и выходной цвет, индексное представление которого преобразуется в RGB. † |

```c
void vterm_screen_convert_color_to_rgb ( const VTermScreen * screen , VTermColor * col )
```

То же, что vterm_state_convert_color_to_rgb(), но вместо instance `state` принимает instance `screen`.

**Нативный результат:** `void`.

**Форма вызова [`vterm_screen_convert_color_to_rgb`](../ui.lm2#L13231):**

```lm2
ui\terminal\libvterm\vterm_screen_convert_color_to_rgb(input_screen input_col)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [screen.c:1155](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fscreen.c&lang=ru#line-1155)

Источник: [vterm.h:602](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L602) · [vterm.h:606](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L606)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Эмулятор терминала](https://ru.wikipedia.org/wiki/%D0%AD%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80_%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D0%B0) · [Исходники автора: libvterm](https://www.leonerd.org.uk/code/libvterm/)


<a id="method-capi_05c683806eaffc60"></a>
## `vterm_screen_enable_altscreen`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `screen` | `@VTermScreen` | Экранный слой терминала с ячейками, учётом изменённых областей и обработчиками экрана. † |
| `altscreen` | `int` | Ненулевое значение включает поддержку отдельного альтернативного экранного буфера. † |

```c
void vterm_screen_enable_altscreen ( VTermScreen * screen , int altscreen )
```

Псевдоним обратной совместимости на короткое время, когда он был в 0.3-RC1.

**Нативный результат:** `void`.

**Форма вызова [`vterm_screen_enable_altscreen`](../ui.lm2#L12866):**

```lm2
ui\terminal\libvterm\vterm_screen_enable_altscreen(input_screen input_altscreen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [screen.c:1043](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fscreen.c&lang=ru#line-1043)

Источник: [vterm.h:556](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L556) · [vterm.h:559](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L559)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Эмулятор терминала](https://ru.wikipedia.org/wiki/%D0%AD%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80_%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D0%B0) · [Исходники автора: libvterm](https://www.leonerd.org.uk/code/libvterm/)


<a id="method-capi_ed1341e7a5f773e4"></a>
## `vterm_screen_enable_reflow`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `screen` | `@VTermScreen` | Экранный слой терминала с ячейками, учётом изменённых областей и обработчиками экрана. † |
| `reflow` | `native_bool` | Истина включает повторный перенос содержимого экрана при изменении ширины терминала. † |

```c
void vterm_screen_enable_reflow ( VTermScreen * screen , bool reflow )
```

**Нативный результат:** `void`.

**Форма вызова [`vterm_screen_enable_reflow`](../ui.lm2#L12887):**

```lm2
ui\terminal\libvterm\vterm_screen_enable_reflow(input_screen input_reflow)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [screen.c:1032](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fscreen.c&lang=ru#line-1032)

Источник: [vterm.h:554](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L554)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Эмулятор терминала](https://ru.wikipedia.org/wiki/%D0%AD%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80_%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D0%B0) · [Исходники автора: libvterm](https://www.leonerd.org.uk/code/libvterm/)


<a id="method-capi_fd754292cb5c7dd3"></a>
## `vterm_screen_flush_damage`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `screen` | `@VTermScreen` | Экранный слой терминала с ячейками, учётом изменённых областей и обработчиками экрана. † |

```c
void vterm_screen_flush_damage ( VTermScreen * screen )
```

**Нативный результат:** `void`.

**Форма вызова [`vterm_screen_flush_damage`](../ui.lm2#L13438):**

```lm2
ui\terminal\libvterm\vterm_screen_flush_damage(input_screen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [screen.c:1074](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fscreen.c&lang=ru#line-1074)

Источник: [vterm.h:570](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L570)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Эмулятор терминала](https://ru.wikipedia.org/wiki/%D0%AD%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80_%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D0%B0) · [Исходники автора: libvterm](https://www.leonerd.org.uk/code/libvterm/)


<a id="method-capi_683b0a4f8e541da8"></a>
## `vterm_screen_get_attrs_extent`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `screen` | `@const_VTermScreen` | Экранный слой терминала с ячейками, учётом изменённых областей и обработчиками экрана. † |
| `extent` | `@VTermRect` | Принимает прямоугольник ячеек с выбранными общими атрибутами вокруг позиции. † |
| `pos` | `VTermPos` | Строка и столбец просматриваемой экранной ячейки. † |
| `attrs` | `VTermAttrMask` | Маска атрибутов, выбирающая свойства текста для определения общей области. † |

**Тип результата LMX:** `int`.

```c
int vterm_screen_get_attrs_extent ( const VTermScreen * screen , VTermRect * extent , VTermPos pos , VTermAttrMask attrs )
```

**Нативный результат:** `int`.

**Форма вызова [`vterm_screen_get_attrs_extent`](../ui.lm2#L13247):**

```lm2
ui\terminal\libvterm\vterm_screen_get_attrs_extent(input_screen input_extent input_pos input_attrs)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [screen.c:1127](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fscreen.c&lang=ru#line-1127)

Источник: [vterm.h:596](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L596)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Эмулятор терминала](https://ru.wikipedia.org/wiki/%D0%AD%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80_%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D0%B0) · [Исходники автора: libvterm](https://www.leonerd.org.uk/code/libvterm/)


<a id="method-capi_c0e2b2ac90c6fc92"></a>
## `vterm_screen_get_cbdata`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `screen` | `@VTermScreen` | Экранный слой терминала с ячейками, учётом изменённых областей и обработчиками экрана. † |

**Тип результата LMX:** `@`.

```c
void * vterm_screen_get_cbdata ( VTermScreen * screen )
```

**Нативный результат:** `void *`.

**Форма вызова [`vterm_screen_get_cbdata`](../ui.lm2#L13425):**

```lm2
ui\terminal\libvterm\vterm_screen_get_cbdata(input_screen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [screen.c:1059](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fscreen.c&lang=ru#line-1059)

Источник: [vterm.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L549)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Эмулятор терминала](https://ru.wikipedia.org/wiki/%D0%AD%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80_%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D0%B0) · [Исходники автора: libvterm](https://www.leonerd.org.uk/code/libvterm/)


<a id="method-capi_785d273718067876"></a>
## `vterm_screen_get_cell`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `screen` | `@const_VTermScreen` | Экранный слой терминала с ячейками, учётом изменённых областей и обработчиками экрана. † |
| `pos` | `VTermPos` | Строка и столбец просматриваемой экранной ячейки. † |
| `cell` | `@VTermScreenCell` | Принимает символы, ширину, атрибуты текста и цвета ячейки. † |

**Тип результата LMX:** `int`.

```c
int vterm_screen_get_cell ( const VTermScreen * screen , VTermPos pos , VTermScreenCell * cell )
```

Копирование внутреннего представления ячейки экрана во внешнее

**Нативный результат:** `int`.

**Форма вызова [`vterm_screen_get_cell`](../ui.lm2#L13219):**

```lm2
ui\terminal\libvterm\vterm_screen_get_cell(input_screen input_pos input_cell)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [screen.c:971](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fscreen.c&lang=ru#line-971)

Источник: [screen.c:970](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/src/screen.c#L970) · [vterm.h:598](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L598)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Эмулятор терминала](https://ru.wikipedia.org/wiki/%D0%AD%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80_%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D0%B0) · [Исходники автора: libvterm](https://www.leonerd.org.uk/code/libvterm/)


<a id="method-capi_7fa46852b5b4ab83"></a>
## `vterm_screen_get_chars`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `screen` | `@const_VTermScreen` | Экранный слой терминала с ячейками, учётом изменённых областей и обработчиками экрана. † |
| `chars` | `@uint32_t` | Выходной массив кодовых точек Unicode, извлечённых из области экрана. † |
| `len` | `size_t` | Вместимость выходного массива в кодовых точках Unicode. † |
| `rect` | `const_VTermRect` | Прямоугольник ячеек, из которого извлекается текст. † |

**Тип результата LMX:** `size_t`.

```c
size_t vterm_screen_get_chars ( const VTermScreen * screen , uint32_t * chars , size_t len , const VTermRect rect )
```

Ни одна из этих function NUL-завершает buffer

**Нативный результат:** `size_t`.

**Форма вызова [`vterm_screen_get_chars`](../ui.lm2#L13280):**

```lm2
ui\terminal\libvterm\vterm_screen_get_chars(input_screen input_chars input_len input_rect)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [screen.c:960](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fscreen.c&lang=ru#line-960)

Источник: [vterm.h:575](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L575) · [vterm.h:576](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L576)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Эмулятор терминала](https://ru.wikipedia.org/wiki/%D0%AD%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80_%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D0%B0) · [Исходники автора: libvterm](https://www.leonerd.org.uk/code/libvterm/)


<a id="method-capi_b3d6ef158424b050"></a>
## `vterm_screen_get_text`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `screen` | `@const_VTermScreen` | Экранный слой терминала с ячейками, учётом изменённых областей и обработчиками экрана. † |
| `str` | `@char` | Символьные данные, обрабатываемые текстовой операцией. † |
| `len` | `size_t` | Вместимость выходного текстового буфера UTF-8 в байтах. † |
| `rect` | `const_VTermRect` | Прямоугольник ячеек, из которого извлекается текст. † |

**Тип результата LMX:** `size_t`.

```c
size_t vterm_screen_get_text ( const VTermScreen * screen , char * str , size_t len , const VTermRect rect )
```

**Нативный результат:** `size_t`.

**Форма вызова [`vterm_screen_get_text`](../ui.lm2#L13263):**

```lm2
ui\terminal\libvterm\vterm_screen_get_text(input_screen input_str input_len input_rect)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [screen.c:965](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fscreen.c&lang=ru#line-965)

Источник: [vterm.h:577](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L577)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Эмулятор терминала](https://ru.wikipedia.org/wiki/%D0%AD%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80_%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D0%B0) · [Исходники автора: libvterm](https://www.leonerd.org.uk/code/libvterm/)


<a id="method-capi_cd6e95f0fd7d1944"></a>
## `vterm_screen_get_unrecognised_fbdata`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `screen` | `@VTermScreen` | Экранный слой терминала с ячейками, учётом изменённых областей и обработчиками экрана. † |

**Тип результата LMX:** `@`.

```c
void * vterm_screen_get_unrecognised_fbdata ( VTermScreen * screen )
```

**Нативный результат:** `void *`.

**Форма вызова [`vterm_screen_get_unrecognised_fbdata`](../ui.lm2#L13430):**

```lm2
ui\terminal\libvterm\vterm_screen_get_unrecognised_fbdata(input_screen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [screen.c:1069](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fscreen.c&lang=ru#line-1069)

Источник: [vterm.h:552](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L552)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Эмулятор терминала](https://ru.wikipedia.org/wiki/%D0%AD%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80_%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D0%B0) · [Исходники автора: libvterm](https://www.leonerd.org.uk/code/libvterm/)


<a id="method-capi_1efba1fdf20de5cb"></a>
## `vterm_screen_is_eol`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `screen` | `@const_VTermScreen` | Экранный слой терминала с ячейками, учётом изменённых областей и обработчиками экрана. † |
| `pos` | `VTermPos` | Строка и столбец просматриваемой экранной ячейки. † |

**Тип результата LMX:** `int`.

```c
int vterm_screen_is_eol ( const VTermScreen * screen , VTermPos pos )
```

**Нативный результат:** `int`.

**Форма вызова [`vterm_screen_is_eol`](../ui.lm2#L13204):**

```lm2
ui\terminal\libvterm\vterm_screen_is_eol(input_screen input_pos)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [screen.c:1009](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fscreen.c&lang=ru#line-1009)

Источник: [vterm.h:600](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L600)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Эмулятор терминала](https://ru.wikipedia.org/wiki/%D0%AD%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80_%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D0%B0) · [Исходники автора: libvterm](https://www.leonerd.org.uk/code/libvterm/)


<a id="method-capi_5ce61d39f0b6a75b"></a>
## `vterm_screen_reset`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `screen` | `@VTermScreen` | Экранный слой терминала с ячейками, учётом изменённых областей и обработчиками экрана. † |
| `hard` | `int` | Ненулевое значение запрашивает полный сброс, ноль выполняет мягкий сброс. † |

```c
void vterm_screen_reset ( VTermScreen * screen , int hard )
```

**Нативный результат:** `void`.

**Форма вызова [`vterm_screen_reset`](../ui.lm2#L12876):**

```lm2
ui\terminal\libvterm\vterm_screen_reset(input_screen input_hard)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [screen.c:902](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fscreen.c&lang=ru#line-902)

Источник: [vterm.h:573](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L573)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Эмулятор терминала](https://ru.wikipedia.org/wiki/%D0%AD%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80_%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D0%B0) · [Исходники автора: libvterm](https://www.leonerd.org.uk/code/libvterm/)


<a id="method-capi_f0098d09cae5d12a"></a>
## `vterm_screen_set_callbacks`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `screen` | `@VTermScreen` | Экранный слой терминала с ячейками, учётом изменённых областей и обработчиками экрана. † |
| `callbacks` | `@const_VTermScreenCallbacks` | Таблица экранных обработчиков изменений, прокрутки, движения курсора и свойств экрана. † |
| `user` | `@` | Контекст приложения, передаваемый установленным обработчикам терминала без изменения. † |

```c
void vterm_screen_set_callbacks ( VTermScreen * screen , const VTermScreenCallbacks * callbacks , void * user )
```

**Нативный результат:** `void`.

**Форма вызова [`vterm_screen_set_callbacks`](../ui.lm2#L12914):**

```lm2
ui\terminal\libvterm\vterm_screen_set_callbacks(input_screen input_callbacks input_user)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [screen.c:1053](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fscreen.c&lang=ru#line-1053)

Источник: [vterm.h:548](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L548)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Эмулятор терминала](https://ru.wikipedia.org/wiki/%D0%AD%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80_%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D0%B0) · [Исходники автора: libvterm](https://www.leonerd.org.uk/code/libvterm/)


<a id="method-capi_aee53d16e0045d42"></a>
## `vterm_screen_set_damage_merge`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `screen` | `@VTermScreen` | Экранный слой терминала с ячейками, учётом изменённых областей и обработчиками экрана. † |
| `size` | `VTermDamageSize` | Детальность объединения изменённых областей экрана перед уведомлением. † |

```c
void vterm_screen_set_damage_merge ( VTermScreen * screen , VTermDamageSize size )
```

**Нативный результат:** `void`.

**Форма вызова [`vterm_screen_set_damage_merge`](../ui.lm2#L12854):**

```lm2
ui\terminal\libvterm\vterm_screen_set_damage_merge(input_screen input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [screen.c:1091](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fscreen.c&lang=ru#line-1091)

Источник: [vterm.h:571](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L571)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Эмулятор терминала](https://ru.wikipedia.org/wiki/%D0%AD%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80_%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D0%B0) · [Исходники автора: libvterm](https://www.leonerd.org.uk/code/libvterm/)


<a id="method-capi_2cffd7d8c381b9e0"></a>
## `vterm_screen_set_default_colors`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `screen` | `@VTermScreen` | Экранный слой терминала с ячейками, учётом изменённых областей и обработчиками экрана. † |
| `default_fg` | `@const_VTermColor` | Цвет символов по умолчанию для текста терминала. † |
| `default_bg` | `@const_VTermColor` | Цвет фона по умолчанию для ячеек терминала. † |

```c
void vterm_screen_set_default_colors ( VTermScreen * screen , const VTermColor * default_fg , const VTermColor * default_bg )
```

Аналогично vterm_state_set_default_colors(), но также сбрасывает цвета в экранном buffer(ах).

**Нативный результат:** `void`.

**Форма вызова [`vterm_screen_set_default_colors`](../ui.lm2#L12901):**

```lm2
ui\terminal\libvterm\vterm_screen_set_default_colors(input_screen input_default_fg input_default_bg)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [screen.c:1172](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fscreen.c&lang=ru#line-1172)

Источник: [vterm.h:608](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L608) · [vterm.h:612](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L612)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Эмулятор терминала](https://ru.wikipedia.org/wiki/%D0%AD%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80_%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D0%B0) · [Исходники автора: libvterm](https://www.leonerd.org.uk/code/libvterm/)


<a id="method-capi_886cfa9f8a24aec6"></a>
## `vterm_screen_set_unrecognised_fallbacks`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `screen` | `@VTermScreen` | Экранный слой терминала с ячейками, учётом изменённых областей и обработчиками экрана. † |
| `fallbacks` | `@const_VTermStateFallbacks` | Таблица резервных обработчиков управляющих последовательностей, не обработанных обычным разбором состояния. † |
| `user` | `@` | Контекст приложения, передаваемый установленным обработчикам терминала без изменения. † |

```c
void vterm_screen_set_unrecognised_fallbacks ( VTermScreen * screen , const VTermStateFallbacks * fallbacks , void * user )
```

**Нативный результат:** `void`.

**Форма вызова [`vterm_screen_set_unrecognised_fallbacks`](../ui.lm2#L12927):**

```lm2
ui\terminal\libvterm\vterm_screen_set_unrecognised_fallbacks(input_screen input_fallbacks input_user)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [screen.c:1064](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fscreen.c&lang=ru#line-1064)

Источник: [vterm.h:551](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L551)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Эмулятор терминала](https://ru.wikipedia.org/wiki/%D0%AD%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80_%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D0%B0) · [Исходники автора: libvterm](https://www.leonerd.org.uk/code/libvterm/)


<a id="method-capi_fccd963344d5302c"></a>
## `vterm_scroll_rect`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rect` | `VTermRect` | Прямоугольник ячеек, внутри которого выполняются прокрутка и очистка открывшейся области. † |
| `downward` | `int` | Знаковое вертикальное смещение прокрутки в строках. † |
| `rightward` | `int` | Знаковое горизонтальное смещение прокрутки в столбцах. † |
| `moverect` | `vterm_scroll_rect_moverect_callback` | Обработчик переноса сохраняемого прямоугольника ячеек в новую позицию. † |
| `eraserect` | `vterm_scroll_rect_eraserect_callback` | Обработчик очистки прямоугольника, открывшегося после прокрутки. † |
| `user` | `@` | Контекст приложения, передаваемый установленным обработчикам терминала без изменения. † |

```c
void vterm_scroll_rect ( VTermRect rect , int downward , int rightward , int ( * moverect ) ( VTermRect src , VTermRect dest , void * user ) , int ( * eraserect ) ( VTermRect rect , int selective , void * user ) , void * user )
```

**Нативный результат:** `void`.

**Форма вызова [`vterm_scroll_rect`](../ui.lm2#L12784):**

```lm2
ui\terminal\libvterm\vterm_scroll_rect(input_rect input_downward input_rightward input_moverect input_eraserect input_user)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [vterm.c:305](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fvterm.c&lang=ru#line-305)

Источник: [vterm.h:621](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L621)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Эмулятор терминала](https://ru.wikipedia.org/wiki/%D0%AD%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80_%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D0%B0) · [Исходники автора: libvterm](https://www.leonerd.org.uk/code/libvterm/)


<a id="method-capi_b7a6ef968218c237"></a>
## `vterm_set_size`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `vt` | `@VTerm` | Экземпляр виртуального терминала с размерами, разборщиком и состоянием ввода-вывода. † |
| `rows` | `int` | Высота терминала, измеренная строками символьных ячеек. † |
| `cols` | `int` | Ширина терминала, измеренная столбцами символьных ячеек. † |

```c
void vterm_set_size ( VTerm * vt , int rows , int cols )
```

**Нативный результат:** `void`.

**Форма вызова [`vterm_set_size`](../ui.lm2#L13095):**

```lm2
ui\terminal\libvterm\vterm_set_size(input_vt input_rows input_cols)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [vterm.c:116](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fvterm.c&lang=ru#line-116)

Источник: [vterm.h:348](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L348)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Эмулятор терминала](https://ru.wikipedia.org/wiki/%D0%AD%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80_%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D0%B0) · [Исходники автора: libvterm](https://www.leonerd.org.uk/code/libvterm/)


<a id="method-capi_ca8bfde612dab884"></a>
## `vterm_set_utf8`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `vt` | `@VTerm` | Экземпляр виртуального терминала с размерами, разборщиком и состоянием ввода-вывода. † |
| `is_utf8` | `int` | Ненулевое значение выбирает декодирование входа UTF-8, ноль — байтовый режим терминала. † |

```c
void vterm_set_utf8 ( VTerm * vt , int is_utf8 )
```

**Нативный результат:** `void`.

**Фрагмент исходного примера:**

```c
  special_end   = "}\x1b[m";
}

/* Size matters not for the parser */
VTerm *vt = vterm_new(25, 80);
vterm_set_utf8(vt, 1);
vterm_parser_set_callbacks(vt, &parser_cbs, NULL);
vterm_parser_set_emit_nul(vt, true);

int len;
char buffer[1024];
while((len = read(fd, buffer, sizeof(buffer))) > 0) {
  vterm_input_write(vt, buffer, len);
```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT. Пример не запускался (NOT_RUN). Условия запуска: Файл с текстом и экранированными последовательностями либо stdin; тестовые двоичные и медиафайлы не требуются.

**Форма вызова [`vterm_set_utf8`](../ui.lm2#L13082):**

```lm2
ui\terminal\libvterm\vterm_set_utf8(input_vt input_is_utf8)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [vterm.c:133](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fvterm.c&lang=ru#line-133)

Источник: [vterm.h:351](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L351) · [vterm-dump.c:229](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libvterm/bin/vterm-dump.c#L229)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Эмулятор терминала](https://ru.wikipedia.org/wiki/%D0%AD%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80_%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D0%B0) · [Исходники автора: libvterm](https://www.leonerd.org.uk/code/libvterm/)


<a id="method-capi_8c9ee29f273bbf0e"></a>
## `vterm_state_convert_color_to_rgb`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `state` | `@const_VTermState` | — это instance VTermState, из которого следует извлечь цветовую палитру. |
| `col` | `@VTermColor` | — это pointer на instance VTermColor, который необходимо преобразовать в цвет RGB. |

```c
void vterm_state_convert_color_to_rgb ( const VTermState * state , VTermColor * col )
```

Проверяет, что данный цвет `col` действительно является цветом RGB. После завершения этой function VTERM_COLOR_IS_RGB(col) вернет true, а все остальные flag, хранящиеся в `col->type`, будут сброшены.

**Нативный результат:** `void`.

**Форма вызова [`vterm_state_convert_color_to_rgb`](../ui.lm2#L13332):**

```lm2
ui\terminal\libvterm\vterm_state_convert_color_to_rgb(input_state input_col)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pen.c:263](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fpen.c&lang=ru#line-263)

Источник: [vterm.h:478](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L478) · [vterm.h:488](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L488)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Эмулятор терминала](https://ru.wikipedia.org/wiki/%D0%AD%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80_%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D0%B0) · [Исходники автора: libvterm](https://www.leonerd.org.uk/code/libvterm/)


<a id="method-capi_faf312a9966e23c4"></a>
## `vterm_state_focus_in`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `state` | `@VTermState` | Слой состояния терминала с курсором, атрибутами текста, режимами, палитрой и обработчиками. † |

```c
void vterm_state_focus_in ( VTermState * state )
```

**Нативный результат:** `void`.

**Форма вызова [`vterm_state_focus_in`](../ui.lm2#L13461):**

```lm2
ui\terminal\libvterm\vterm_state_focus_in(input_state)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [state.c:2239](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fstate.c&lang=ru#line-2239)

Источник: [vterm.h:474](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L474)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Эмулятор терминала](https://ru.wikipedia.org/wiki/%D0%AD%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80_%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D0%B0) · [Исходники автора: libvterm](https://www.leonerd.org.uk/code/libvterm/)


<a id="method-capi_a14240399b2d9956"></a>
## `vterm_state_focus_out`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `state` | `@VTermState` | Слой состояния терминала с курсором, атрибутами текста, режимами, палитрой и обработчиками. † |

```c
void vterm_state_focus_out ( VTermState * state )
```

**Нативный результат:** `void`.

**Форма вызова [`vterm_state_focus_out`](../ui.lm2#L13466):**

```lm2
ui\terminal\libvterm\vterm_state_focus_out(input_state)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [state.c:2245](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fstate.c&lang=ru#line-2245)

Источник: [vterm.h:475](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L475)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Эмулятор терминала](https://ru.wikipedia.org/wiki/%D0%AD%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80_%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D0%B0) · [Исходники автора: libvterm](https://www.leonerd.org.uk/code/libvterm/)


<a id="method-capi_c137b70e854df2ee"></a>
## `vterm_state_get_cbdata`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `state` | `@VTermState` | Слой состояния терминала с курсором, атрибутами текста, режимами, палитрой и обработчиками. † |

**Тип результата LMX:** `@`.

```c
void * vterm_state_get_cbdata ( VTermState * state )
```

**Нативный результат:** `void *`.

**Форма вызова [`vterm_state_get_cbdata`](../ui.lm2#L13448):**

```lm2
ui\terminal\libvterm\vterm_state_get_cbdata(input_state)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [state.c:2159](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fstate.c&lang=ru#line-2159)

Источник: [vterm.h:460](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L460)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Эмулятор терминала](https://ru.wikipedia.org/wiki/%D0%AD%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80_%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D0%B0) · [Исходники автора: libvterm](https://www.leonerd.org.uk/code/libvterm/)


<a id="method-capi_34ca528ffcc31c4e"></a>
## `vterm_state_get_cursorpos`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `state` | `@const_VTermState` | Слой состояния терминала с курсором, атрибутами текста, режимами, палитрой и обработчиками. † |
| `cursorpos` | `@VTermPos` | Принимает текущие строку и столбец курсора. † |

```c
void vterm_state_get_cursorpos ( const VTermState * state , VTermPos * cursorpos )
```

**Нативный результат:** `void`.

**Форма вызова [`vterm_state_get_cursorpos`](../ui.lm2#L13356):**

```lm2
ui\terminal\libvterm\vterm_state_get_cursorpos(input_state input_cursorpos)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [state.c:2139](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fstate.c&lang=ru#line-2139)

Источник: [vterm.h:466](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L466)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Эмулятор терминала](https://ru.wikipedia.org/wiki/%D0%AD%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80_%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D0%B0) · [Исходники автора: libvterm](https://www.leonerd.org.uk/code/libvterm/)


<a id="method-capi_3e04f86b8912a23e"></a>
## `vterm_state_get_default_colors`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `state` | `@const_VTermState` | Слой состояния терминала с курсором, атрибутами текста, режимами, палитрой и обработчиками. † |
| `default_fg` | `@VTermColor` | Принимает цвет символов по умолчанию. † |
| `default_bg` | `@VTermColor` | Принимает цвет фона по умолчанию. † |

```c
void vterm_state_get_default_colors ( const VTermState * state , VTermColor * default_fg , VTermColor * default_bg )
```

**Нативный результат:** `void`.

**Форма вызова [`vterm_state_get_default_colors`](../ui.lm2#L13345):**

```lm2
ui\terminal\libvterm\vterm_state_get_default_colors(input_state input_default_fg input_default_bg)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pen.c:231](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fpen.c&lang=ru#line-231)

Источник: [vterm.h:467](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L467)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Эмулятор терминала](https://ru.wikipedia.org/wiki/%D0%AD%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80_%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D0%B0) · [Исходники автора: libvterm](https://www.leonerd.org.uk/code/libvterm/)


<a id="method-capi_fb542d4f37658ab1"></a>
## `vterm_state_get_lineinfo`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `state` | `@const_VTermState` | Слой состояния терминала с курсором, атрибутами текста, режимами, палитрой и обработчиками. † |
| `row` | `int` | Строка, начиная с нуля, для которой запрашиваются сведения о режиме. † |

**Тип результата LMX:** `@const_VTermLineInfo`.

```c
const VTermLineInfo * vterm_state_get_lineinfo ( const VTermState * state , int row )
```

**Нативный результат:** `const VTermLineInfo *`.

**Форма вызова [`vterm_state_get_lineinfo`](../ui.lm2#L13306):**

```lm2
ui\terminal\libvterm\vterm_state_get_lineinfo(input_state input_row)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [state.c:2251](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fstate.c&lang=ru#line-2251)

Источник: [vterm.h:476](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L476)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Эмулятор терминала](https://ru.wikipedia.org/wiki/%D0%AD%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80_%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D0%B0) · [Исходники автора: libvterm](https://www.leonerd.org.uk/code/libvterm/)


<a id="method-capi_bf437423a05bbe50"></a>
## `vterm_state_get_palette_color`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `state` | `@const_VTermState` | Слой состояния терминала с курсором, атрибутами текста, режимами, палитрой и обработчиками. † |
| `index` | `int` | Индекс элемента цветовой палитры. † |
| `col` | `@VTermColor` | Принимает цвет, хранимый по требуемому индексу палитры. † |

```c
void vterm_state_get_palette_color ( const VTermState * state , int index , VTermColor * col )
```

**Нативный результат:** `void`.

**Форма вызова [`vterm_state_get_palette_color`](../ui.lm2#L13319):**

```lm2
ui\terminal\libvterm\vterm_state_get_palette_color(input_state input_index input_col)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pen.c:237](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fpen.c&lang=ru#line-237)

Источник: [vterm.h:468](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L468)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Эмулятор терминала](https://ru.wikipedia.org/wiki/%D0%AD%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80_%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D0%B0) · [Исходники автора: libvterm](https://www.leonerd.org.uk/code/libvterm/)


<a id="method-capi_fa8c8c1620e2089c"></a>
## `vterm_state_get_penattr`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `state` | `@const_VTermState` | Слой состояния терминала с курсором, атрибутами текста, режимами, палитрой и обработчиками. † |
| `attr` | `VTermAttr` | Идентификатор атрибута вывода текста, например полужирности, подчёркивания либо цвета символов. † |
| `val` | `@VTermValue` | Принимает выбранный атрибут текста в соответствующем представлении значения. † |

**Тип результата LMX:** `int`.

```c
int vterm_state_get_penattr ( const VTermState * state , VTermAttr attr , VTermValue * val )
```

**Нативный результат:** `int`.

**Форма вызова [`vterm_state_get_penattr`](../ui.lm2#L13294):**

```lm2
ui\terminal\libvterm\vterm_state_get_penattr(input_state input_attr input_val)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pen.c:551](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fpen.c&lang=ru#line-551)

Источник: [vterm.h:472](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L472)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Эмулятор терминала](https://ru.wikipedia.org/wiki/%D0%AD%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80_%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D0%B0) · [Исходники автора: libvterm](https://www.leonerd.org.uk/code/libvterm/)


<a id="method-capi_c4a6ca7ba3adeca6"></a>
## `vterm_state_get_unrecognised_fbdata`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `state` | `@VTermState` | Слой состояния терминала с курсором, атрибутами текста, режимами, палитрой и обработчиками. † |

**Тип результата LMX:** `@`.

```c
void * vterm_state_get_unrecognised_fbdata ( VTermState * state )
```

**Нативный результат:** `void *`.

**Форма вызова [`vterm_state_get_unrecognised_fbdata`](../ui.lm2#L13453):**

```lm2
ui\terminal\libvterm\vterm_state_get_unrecognised_fbdata(input_state)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [state.c:2176](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fstate.c&lang=ru#line-2176)

Источник: [vterm.h:463](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L463)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Эмулятор терминала](https://ru.wikipedia.org/wiki/%D0%AD%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80_%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D0%B0) · [Исходники автора: libvterm](https://www.leonerd.org.uk/code/libvterm/)


<a id="method-capi_19941ef2b7805c22"></a>
## `vterm_state_reset`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `state` | `@VTermState` | Слой состояния терминала с курсором, атрибутами текста, режимами, палитрой и обработчиками. † |
| `hard` | `int` | Ненулевое значение запрашивает полный сброс, ноль выполняет мягкий сброс. † |

```c
void vterm_state_reset ( VTermState * state , int hard )
```

**Нативный результат:** `void`.

**Форма вызова [`vterm_state_reset`](../ui.lm2#L12975):**

```lm2
ui\terminal\libvterm\vterm_state_reset(input_state input_hard)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [state.c:2072](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fstate.c&lang=ru#line-2072)

Источник: [vterm.h:465](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L465)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Эмулятор терминала](https://ru.wikipedia.org/wiki/%D0%AD%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80_%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D0%B0) · [Исходники автора: libvterm](https://www.leonerd.org.uk/code/libvterm/)


<a id="method-capi_28bf56124e7472eb"></a>
## `vterm_state_send_selection`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `state` | `@VTermState` | Слой состояния терминала с курсором, атрибутами текста, режимами, палитрой и обработчиками. † |
| `mask` | `VTermSelectionMask` | Маска целей выделения, определяющая буфер обмена либо другой получатель выделения. † |
| `frag` | `VTermStringFragment` | Текстовый фрагмент и флаги продолжения передаваемого содержимого выделения. † |

```c
void vterm_state_send_selection ( VTermState * state , VTermSelectionMask mask , VTermStringFragment frag )
```

**Нативный результат:** `void`.

**Форма вызова [`vterm_state_send_selection`](../ui.lm2#L12954):**

```lm2
ui\terminal\libvterm\vterm_state_send_selection(input_state input_mask input_frag)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [state.c:2268](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fstate.c&lang=ru#line-2268)

Источник: [vterm.h:493](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L493)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Эмулятор терминала](https://ru.wikipedia.org/wiki/%D0%AD%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80_%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D0%B0) · [Исходники автора: libvterm](https://www.leonerd.org.uk/code/libvterm/)


<a id="method-capi_11e3f68f71657fea"></a>
## `vterm_state_set_bold_highbright`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `state` | `@VTermState` | Слой состояния терминала с курсором, атрибутами текста, режимами, палитрой и обработчиками. † |
| `bold_is_highbright` | `int` | Ненулевое значение отображает полужирные цвета младших индексов в яркую часть палитры. † |

```c
void vterm_state_set_bold_highbright ( VTermState * state , int bold_is_highbright )
```

**Нативный результат:** `void`.

**Форма вызова [`vterm_state_set_bold_highbright`](../ui.lm2#L12965):**

```lm2
ui\terminal\libvterm\vterm_state_set_bold_highbright(input_state input_bold_is_highbright)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pen.c:271](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fpen.c&lang=ru#line-271)

Источник: [vterm.h:471](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L471)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Эмулятор терминала](https://ru.wikipedia.org/wiki/%D0%AD%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80_%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D0%B0) · [Исходники автора: libvterm](https://www.leonerd.org.uk/code/libvterm/)


<a id="method-capi_63fc385ca2cbf368"></a>
## `vterm_state_set_callbacks`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `state` | `@VTermState` | Слой состояния терминала с курсором, атрибутами текста, режимами, палитрой и обработчиками. † |
| `callbacks` | `@const_VTermStateCallbacks` | Таблица обработчиков состояния для изменений курсора, текста, режимов, свойств и прокрутки. † |
| `user` | `@` | Контекст приложения, передаваемый установленным обработчикам терминала без изменения. † |

```c
void vterm_state_set_callbacks ( VTermState * state , const VTermStateCallbacks * callbacks , void * user )
```

**Нативный результат:** `void`.

**Форма вызова [`vterm_state_set_callbacks`](../ui.lm2#L13031):**

```lm2
ui\terminal\libvterm\vterm_state_set_callbacks(input_state input_callbacks input_user)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [state.c:2144](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fstate.c&lang=ru#line-2144)

Источник: [vterm.h:459](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L459)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Эмулятор терминала](https://ru.wikipedia.org/wiki/%D0%AD%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80_%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D0%B0) · [Исходники автора: libvterm](https://www.leonerd.org.uk/code/libvterm/)


<a id="method-capi_6d26dc0bcdfb03b0"></a>
## `vterm_state_set_default_colors`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `state` | `@VTermState` | Слой состояния терминала с курсором, атрибутами текста, режимами, палитрой и обработчиками. † |
| `default_fg` | `@const_VTermColor` | Цвет символов по умолчанию для текста терминала. † |
| `default_bg` | `@const_VTermColor` | Цвет фона по умолчанию для ячеек терминала. † |

```c
void vterm_state_set_default_colors ( VTermState * state , const VTermColor * default_fg , const VTermColor * default_bg )
```

**Нативный результат:** `void`.

**Форма вызова [`vterm_state_set_default_colors`](../ui.lm2#L13001):**

```lm2
ui\terminal\libvterm\vterm_state_set_default_colors(input_state input_default_fg input_default_bg)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pen.c:242](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fpen.c&lang=ru#line-242)

Источник: [vterm.h:469](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L469)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Эмулятор терминала](https://ru.wikipedia.org/wiki/%D0%AD%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80_%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D0%B0) · [Исходники автора: libvterm](https://www.leonerd.org.uk/code/libvterm/)


<a id="method-capi_487c619a32b5f535"></a>
## `vterm_state_set_palette_color`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `state` | `@VTermState` | Слой состояния терминала с курсором, атрибутами текста, режимами, палитрой и обработчиками. † |
| `index` | `int` | Индекс элемента цветовой палитры. † |
| `col` | `@const_VTermColor` | Новый цвет выбранного элемента палитры. † |

```c
void vterm_state_set_palette_color ( VTermState * state , int index , const VTermColor * col )
```

**Нативный результат:** `void`.

**Форма вызова [`vterm_state_set_palette_color`](../ui.lm2#L12988):**

```lm2
ui\terminal\libvterm\vterm_state_set_palette_color(input_state input_index input_col)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pen.c:257](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fpen.c&lang=ru#line-257)

Источник: [vterm.h:470](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L470)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Эмулятор терминала](https://ru.wikipedia.org/wiki/%D0%AD%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80_%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D0%B0) · [Исходники автора: libvterm](https://www.leonerd.org.uk/code/libvterm/)


<a id="method-capi_da1727c93f89e1a5"></a>
## `vterm_state_set_selection_callbacks`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `state` | `@VTermState` | Слой состояния терминала с курсором, атрибутами текста, режимами, палитрой и обработчиками. † |
| `callbacks` | `@const_VTermSelectionCallbacks` | Таблица обработчиков выделения терминала и операций буфера обмена. † |
| `user` | `@` | Контекст приложения, передаваемый установленным обработчикам терминала без изменения. † |
| `buffer` | `@char` | Предоставленный вызывающим кодом рабочий буфер обработки текста выделения. † |
| `buflen` | `size_t` | Вместимость рабочего буфера выделения в байтах. † |

```c
void vterm_state_set_selection_callbacks ( VTermState * state , const VTermSelectionCallbacks * callbacks , void * user , char * buffer , size_t buflen )
```

**Нативный результат:** `void`.

**Форма вызова [`vterm_state_set_selection_callbacks`](../ui.lm2#L13018):**

```lm2
ui\terminal\libvterm\vterm_state_set_selection_callbacks(input_state input_callbacks input_user input_buffer input_buflen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [state.c:2256](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fstate.c&lang=ru#line-2256)

Источник: [vterm.h:490](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L490)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Эмулятор терминала](https://ru.wikipedia.org/wiki/%D0%AD%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80_%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D0%B0) · [Исходники автора: libvterm](https://www.leonerd.org.uk/code/libvterm/)


<a id="method-capi_8c3ccc8ff2f4f1e0"></a>
## `vterm_state_set_termprop`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `state` | `@VTermState` | Слой состояния терминала с курсором, атрибутами текста, режимами, палитрой и обработчиками. † |
| `prop` | `VTermProp` | Идентификатор свойства терминала для выбора курсора, заголовка, альтернативного экрана либо другого свойства. † |
| `val` | `@VTermValue` | Новое значение свойства в представлении, требуемом выбранным свойством. † |

**Тип результата LMX:** `int`.

```c
int vterm_state_set_termprop ( VTermState * state , VTermProp prop , VTermValue * val )
```

**Нативный результат:** `int`.

**Форма вызова [`vterm_state_set_termprop`](../ui.lm2#L12941):**

```lm2
ui\terminal\libvterm\vterm_state_set_termprop(input_state input_prop input_val)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [state.c:2181](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fstate.c&lang=ru#line-2181)

Источник: [vterm.h:473](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L473)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Эмулятор терминала](https://ru.wikipedia.org/wiki/%D0%AD%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80_%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D0%B0) · [Исходники автора: libvterm](https://www.leonerd.org.uk/code/libvterm/)


<a id="method-capi_ea995af0b7f35903"></a>
## `vterm_state_set_unrecognised_fallbacks`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `state` | `@VTermState` | Слой состояния терминала с курсором, атрибутами текста, режимами, палитрой и обработчиками. † |
| `fallbacks` | `@const_VTermStateFallbacks` | Таблица резервных обработчиков управляющих последовательностей, не обработанных обычным разбором состояния. † |
| `user` | `@` | Контекст приложения, передаваемый установленным обработчикам терминала без изменения. † |

```c
void vterm_state_set_unrecognised_fallbacks ( VTermState * state , const VTermStateFallbacks * fallbacks , void * user )
```

**Нативный результат:** `void`.

**Форма вызова [`vterm_state_set_unrecognised_fallbacks`](../ui.lm2#L13044):**

```lm2
ui\terminal\libvterm\vterm_state_set_unrecognised_fallbacks(input_state input_fallbacks input_user)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [state.c:2164](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fstate.c&lang=ru#line-2164)

Источник: [vterm.h:462](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L462)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Эмулятор терминала](https://ru.wikipedia.org/wiki/%D0%AD%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80_%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D0%B0) · [Исходники автора: libvterm](https://www.leonerd.org.uk/code/libvterm/)
