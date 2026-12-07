# systems:libvterm — справка по методам

Закреплённая версия исходников: `v0.3.3`. Лицензия: MIT.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

<a id="method-capi_f1bdb717b32b3dfe"></a>
## `vterm_build`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `builder` | `const struct VTermBuilder *` | Параметр исходного C-объявления. |

```c
VTerm * vterm_build ( const struct VTermBuilder * builder )
```

Удобный макрос для значений по умолчанию из field компоновщика.

**Native result:** `VTerm *`.

**Форма вызова:**

```lm2
ui\terminal\libvterm\vterm_build(builder := input_builder)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [vterm.c:48](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/src/vterm.c#L48) · [vterm.h:338](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L338)


<a id="method-capi_f67aa59dbb9b9df8"></a>
## `vterm_check_version`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `major` | `int` | Параметр исходного C-объявления. |
| `minor` | `int` | Параметр исходного C-объявления. |

```c
void vterm_check_version ( int major , int minor )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
ui\terminal\libvterm\vterm_check_version(major := input_major; minor := input_minor)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [vterm.h:323](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L323)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_be609c042b02976e"></a>
## `vterm_color_indexed`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `col` | `VTermColor *` | Параметр исходного C-объявления. |
| `idx` | `uint8_t` | Параметр исходного C-объявления. |

```c
static inline void vterm_color_indexed ( VTermColor * col , uint8_t idx )
```

Создайте новый instance VTermColor, представляющий индексированный цвет с заданным index.

**Native result:** `void`.

**Форма вызова:**

```lm2
ui\terminal\libvterm\vterm_color_indexed(col := input_col; idx := input_idx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [vterm.h:195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L195) · [vterm.h:199](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L199)


<a id="method-capi_227a9c57f3389ea0"></a>
## `vterm_color_is_equal`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `const VTermColor *` | Параметр исходного C-объявления. |
| `b` | `const VTermColor *` | Параметр исходного C-объявления. |

```c
int vterm_color_is_equal ( const VTermColor * a , const VTermColor * b )
```

Сравнивает два цвета. Возвращает true, если цвета равны, и false в противном случае.

**Native result:** `int`.

**Форма вызова:**

```lm2
ui\terminal\libvterm\vterm_color_is_equal(a := input_a; b := input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [vterm.h:205](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L205) · [vterm.h:208](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L208)


<a id="method-capi_83ea1f683507bbe2"></a>
## `vterm_color_rgb`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `col` | `VTermColor *` | Параметр исходного C-объявления. |
| `red` | `uint8_t` | Параметр исходного C-объявления. |
| `green` | `uint8_t` | Параметр исходного C-объявления. |
| `blue` | `uint8_t` | Параметр исходного C-объявления. |

```c
static inline void vterm_color_rgb ( VTermColor * col , uint8_t red , uint8_t green , uint8_t blue )
```

Создает новый instance VTermColor, представляющий заданные значения RGB.

**Native result:** `void`.

**Форма вызова:**

```lm2
ui\terminal\libvterm\vterm_color_rgb(col := input_col; red := input_red; green := input_green; blue := input_blue)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [vterm.h:183](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L183) · [vterm.h:186](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L186)


<a id="method-capi_019a709477c59251"></a>
## `vterm_copy_cells`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dest` | `VTermRect` | Параметр исходного C-объявления. |
| `src` | `VTermRect` | Параметр исходного C-объявления. |
| `copycell` | `void ( * ) ( VTermPos dest , VTermPos src , void * user )` | Параметр исходного C-объявления. |
| `user` | `void *` | Параметр исходного C-объявления. |

```c
void vterm_copy_cells ( VTermRect dest , VTermRect src , void ( * copycell ) ( VTermPos dest , VTermPos src , void * user ) , void * user )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
ui\terminal\libvterm\vterm_copy_cells(dest := input_dest; src := input_src; copycell := input_copycell; user := input_user)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [vterm.h:628](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L628)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_07121186a227ba91"></a>
## `vterm_free`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `vt` | `VTerm *` | Параметр исходного C-объявления. |

```c
void vterm_free ( VTerm * vt )
```

**Native result:** `void`.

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

**Форма вызова:**

```lm2
ui\terminal\libvterm\vterm_free(vt := input_vt)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [vterm.h:345](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L345) · [vterm-dump.c:242](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libvterm/bin/vterm-dump.c#L242)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f01f95274566fd96"></a>
## `vterm_get_attr_type`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `attr` | `VTermAttr` | Параметр исходного C-объявления. |

```c
VTermValueType vterm_get_attr_type ( VTermAttr attr )
```

**Native result:** `VTermValueType`.

**Форма вызова:**

```lm2
ui\terminal\libvterm\vterm_get_attr_type(attr := input_attr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [vterm.h:618](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L618)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_30fadd04f31dc713"></a>
## `vterm_get_prop_type`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `prop` | `VTermProp` | Параметр исходного C-объявления. |

```c
VTermValueType vterm_get_prop_type ( VTermProp prop )
```

**Native result:** `VTermValueType`.

**Форма вызова:**

```lm2
ui\terminal\libvterm\vterm_get_prop_type(prop := input_prop)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [vterm.h:619](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L619)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_04ecb73768a778a9"></a>
## `vterm_get_size`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `vt` | `const VTerm *` | Параметр исходного C-объявления. |
| `rowsp` | `int *` | Параметр исходного C-объявления. |
| `colsp` | `int *` | Параметр исходного C-объявления. |

```c
void vterm_get_size ( const VTerm * vt , int * rowsp , int * colsp )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
ui\terminal\libvterm\vterm_get_size(vt := input_vt; rowsp := input_rowsp; colsp := input_colsp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [vterm.h:347](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L347)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a997d3a3397f5c92"></a>
## `vterm_get_utf8`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `vt` | `const VTerm *` | Параметр исходного C-объявления. |

```c
int vterm_get_utf8 ( const VTerm * vt )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
ui\terminal\libvterm\vterm_get_utf8(vt := input_vt)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [vterm.h:350](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L350)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1c04d5e5b12cc7e6"></a>
## `vterm_input_write`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `vt` | `VTerm *` | Параметр исходного C-объявления. |
| `bytes` | `const char *` | Параметр исходного C-объявления. |
| `len` | `size_t` | Параметр исходного C-объявления. |

```c
size_t vterm_input_write ( VTerm * vt , const char * bytes , size_t len )
```

**Native result:** `size_t`.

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

**Форма вызова:**

```lm2
ui\terminal\libvterm\vterm_input_write(vt := input_vt; bytes := input_bytes; len := input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [vterm.h:353](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L353) · [vterm-dump.c:236](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libvterm/bin/vterm-dump.c#L236)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_90536870260477b1"></a>
## `vterm_keyboard_end_paste`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `vt` | `VTerm *` | Параметр исходного C-объявления. |

```c
void vterm_keyboard_end_paste ( VTerm * vt )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
ui\terminal\libvterm\vterm_keyboard_end_paste(vt := input_vt)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [vterm.h:372](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L372)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f505fd0f1bb22226"></a>
## `vterm_keyboard_key`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `vt` | `VTerm *` | Параметр исходного C-объявления. |
| `key` | `VTermKey` | Параметр исходного C-объявления. |
| `mod` | `VTermModifier` | Параметр исходного C-объявления. |

```c
void vterm_keyboard_key ( VTerm * vt , VTermKey key , VTermModifier mod )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
ui\terminal\libvterm\vterm_keyboard_key(vt := input_vt; key := input_key; mod := input_mod)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [vterm.h:369](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L369)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7aa2b2b1cb10b997"></a>
## `vterm_keyboard_start_paste`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `vt` | `VTerm *` | Параметр исходного C-объявления. |

```c
void vterm_keyboard_start_paste ( VTerm * vt )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
ui\terminal\libvterm\vterm_keyboard_start_paste(vt := input_vt)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [vterm.h:371](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L371)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8ba2589fb922ce4e"></a>
## `vterm_keyboard_unichar`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `vt` | `VTerm *` | Параметр исходного C-объявления. |
| `c` | `uint32_t` | Параметр исходного C-объявления. |
| `mod` | `VTermModifier` | Параметр исходного C-объявления. |

```c
void vterm_keyboard_unichar ( VTerm * vt , uint32_t c , VTermModifier mod )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
ui\terminal\libvterm\vterm_keyboard_unichar(vt := input_vt; c := input_c; mod := input_mod)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [vterm.h:368](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L368)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_efd529beb786bf8f"></a>
## `vterm_mouse_button`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `vt` | `VTerm *` | Параметр исходного C-объявления. |
| `button` | `int` | Параметр исходного C-объявления. |
| `pressed` | `bool` | Параметр исходного C-объявления. |
| `mod` | `VTermModifier` | Параметр исходного C-объявления. |

```c
void vterm_mouse_button ( VTerm * vt , int button , bool pressed , VTermModifier mod )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
ui\terminal\libvterm\vterm_mouse_button(vt := input_vt; button := input_button; pressed := input_pressed; mod := input_mod)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [vterm.h:375](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L375)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_3e384bf9a2a1a9ce"></a>
## `vterm_mouse_move`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `vt` | `VTerm *` | Параметр исходного C-объявления. |
| `row` | `int` | Параметр исходного C-объявления. |
| `col` | `int` | Параметр исходного C-объявления. |
| `mod` | `VTermModifier` | Параметр исходного C-объявления. |

```c
void vterm_mouse_move ( VTerm * vt , int row , int col , VTermModifier mod )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
ui\terminal\libvterm\vterm_mouse_move(vt := input_vt; row := input_row; col := input_col; mod := input_mod)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [vterm.h:374](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L374)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_89640449f9e1bbb3"></a>
## `vterm_new`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `rows` | `int` | Параметр исходного C-объявления. |
| `cols` | `int` | Параметр исходного C-объявления. |

```c
VTerm * vterm_new ( int rows , int cols )
```

Удобный ярлык для случаев по умолчанию

**Native result:** `VTerm *`.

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

**Форма вызова:**

```lm2
ui\terminal\libvterm\vterm_new(rows := input_rows; cols := input_cols)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [vterm.h:340](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L340) · [vterm.h:341](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L341) · [vterm-dump.c:228](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libvterm/bin/vterm-dump.c#L228)


<a id="method-capi_492ac9a7dec72247"></a>
## `vterm_new_with_allocator`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `rows` | `int` | Параметр исходного C-объявления. |
| `cols` | `int` | Параметр исходного C-объявления. |
| `funcs` | `VTermAllocatorFunctions *` | Параметр исходного C-объявления. |
| `allocdata` | `void *` | Параметр исходного C-объявления. |

```c
VTerm * vterm_new_with_allocator ( int rows , int cols , VTermAllocatorFunctions * funcs , void * allocdata )
```

Эти ярлыки обычно не рекомендуются в пользу простого использования vterm_build().

**Native result:** `VTerm *`.

**Форма вызова:**

```lm2
ui\terminal\libvterm\vterm_new_with_allocator(rows := input_rows; cols := input_cols; funcs := input_funcs; allocdata := input_allocdata)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [vterm.h:342](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L342) · [vterm.h:343](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L343)


<a id="method-capi_1a9f4034070d4c76"></a>
## `vterm_obtain_screen`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `vt` | `VTerm *` | Параметр исходного C-объявления. |

```c
VTermScreen * vterm_obtain_screen ( VTerm * vt )
```

**Native result:** `VTermScreen *`.

**Форма вызова:**

```lm2
ui\terminal\libvterm\vterm_obtain_screen(vt := input_vt)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [vterm.h:546](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L546)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d1da4cd62d5f5846"></a>
## `vterm_obtain_state`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `vt` | `VTerm *` | Параметр исходного C-объявления. |

```c
VTermState * vterm_obtain_state ( VTerm * vt )
```

**Native result:** `VTermState *`.

**Форма вызова:**

```lm2
ui\terminal\libvterm\vterm_obtain_state(vt := input_vt)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [vterm.h:457](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L457)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_bc77f92f848ea8a1"></a>
## `vterm_output_get_buffer_current`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `vt` | `const VTerm *` | Параметр исходного C-объявления. |

```c
size_t vterm_output_get_buffer_current ( const VTerm * vt )
```

**Native result:** `size_t`.

**Форма вызова:**

```lm2
ui\terminal\libvterm\vterm_output_get_buffer_current(vt := input_vt)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [vterm.h:362](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L362)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1e940cdd92a9508d"></a>
## `vterm_output_get_buffer_remaining`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `vt` | `const VTerm *` | Параметр исходного C-объявления. |

```c
size_t vterm_output_get_buffer_remaining ( const VTerm * vt )
```

**Native result:** `size_t`.

**Форма вызова:**

```lm2
ui\terminal\libvterm\vterm_output_get_buffer_remaining(vt := input_vt)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [vterm.h:363](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L363)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4189fea112c1b213"></a>
## `vterm_output_get_buffer_size`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `vt` | `const VTerm *` | Параметр исходного C-объявления. |

```c
size_t vterm_output_get_buffer_size ( const VTerm * vt )
```

Эти буферные function работают только в том случае, если не установлен выходной callback. Они устарели и будут удалены в более поздней версии.

**Native result:** `size_t`.

**Форма вызова:**

```lm2
ui\terminal\libvterm\vterm_output_get_buffer_size(vt := input_vt)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [vterm.h:359](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L359) · [vterm.h:361](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L361)


<a id="method-capi_2f4df65fd6cac47e"></a>
## `vterm_output_read`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `vt` | `VTerm *` | Параметр исходного C-объявления. |
| `buffer` | `char *` | Параметр исходного C-объявления. |
| `len` | `size_t` | Параметр исходного C-объявления. |

```c
size_t vterm_output_read ( VTerm * vt , char * buffer , size_t len )
```

Это тоже

**Native result:** `size_t`.

**Форма вызова:**

```lm2
ui\terminal\libvterm\vterm_output_read(vt := input_vt; buffer := input_buffer; len := input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [vterm.h:365](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L365) · [vterm.h:366](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L366)


<a id="method-capi_fcb66b4b84a3f48b"></a>
## `vterm_output_set_callback`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `vt` | `VTerm *` | Параметр исходного C-объявления. |
| `func` | `VTermOutputCallback *` | Параметр исходного C-объявления. |
| `user` | `void *` | Параметр исходного C-объявления. |

```c
void vterm_output_set_callback ( VTerm * vt , VTermOutputCallback * func , void * user )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
ui\terminal\libvterm\vterm_output_set_callback(vt := input_vt; func := input_func; user := input_user)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [vterm.h:357](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L357)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b56507befabaa18b"></a>
## `vterm_parser_get_cbdata`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `vt` | `VTerm *` | Параметр исходного C-объявления. |

```c
void * vterm_parser_get_cbdata ( VTerm * vt )
```

**Native result:** `void *`.

**Форма вызова:**

```lm2
ui\terminal\libvterm\vterm_parser_get_cbdata(vt := input_vt)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [vterm.h:416](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L416)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_73924eec648e5832"></a>
## `vterm_parser_set_callbacks`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `vt` | `VTerm *` | Параметр исходного C-объявления. |
| `callbacks` | `const VTermParserCallbacks *` | Параметр исходного C-объявления. |
| `user` | `void *` | Параметр исходного C-объявления. |

```c
void vterm_parser_set_callbacks ( VTerm * vt , const VTermParserCallbacks * callbacks , void * user )
```

**Native result:** `void`.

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

**Форма вызова:**

```lm2
ui\terminal\libvterm\vterm_parser_set_callbacks(vt := input_vt; callbacks := input_callbacks; user := input_user)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [vterm.h:415](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L415) · [vterm-dump.c:230](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libvterm/bin/vterm-dump.c#L230)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4452c67a1ff86acb"></a>
## `vterm_parser_set_emit_nul`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `vt` | `VTerm *` | Параметр исходного C-объявления. |
| `emit` | `bool` | Параметр исходного C-объявления. |

```c
void vterm_parser_set_emit_nul ( VTerm * vt , bool emit )
```

Обычно NUL, can, SUB и DEL игнорируются. Установка этого значения true приводит к тому, что они будут генерироваться callback 'control'.

**Native result:** `void`.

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

**Форма вызова:**

```lm2
ui\terminal\libvterm\vterm_parser_set_emit_nul(vt := input_vt; emit := input_emit)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [vterm.h:418](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L418) · [vterm.h:421](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L421) · [vterm-dump.c:231](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libvterm/bin/vterm-dump.c#L231)


<a id="method-capi_e5cf20a7d347d0f6"></a>
## `vterm_pos_cmp`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `VTermPos` | Параметр исходного C-объявления. |
| `b` | `VTermPos` | Параметр исходного C-объявления. |

```c
static inline int vterm_pos_cmp ( VTermPos a , VTermPos b )
```

упорядочить точки по порядку потока на экране

**Native result:** `int`.

**Форма вызова:**

```lm2
ui\terminal\libvterm\vterm_pos_cmp(a := input_a; b := input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [vterm.h:37](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L37) · [vterm.h:38](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L38)


<a id="method-capi_eaa1e66a9ccf2476"></a>
## `vterm_rect_contains`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `r` | `VTermRect` | Параметр исходного C-объявления. |
| `p` | `VTermPos` | Параметр исходного C-объявления. |

```c
static inline int vterm_rect_contains ( VTermRect r , VTermPos p )
```

true, если прямоугольник содержит точку

**Native result:** `int`.

**Форма вызова:**

```lm2
ui\terminal\libvterm\vterm_rect_contains(r := input_r; p := input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [vterm.h:50](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L50) · [vterm.h:51](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L51)


<a id="method-capi_458aa5ed4a42d0b0"></a>
## `vterm_rect_move`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `rect` | `VTermRect *` | Параметр исходного C-объявления. |
| `row_delta` | `int` | Параметр исходного C-объявления. |
| `col_delta` | `int` | Параметр исходного C-объявления. |

```c
static inline void vterm_rect_move ( VTermRect * rect , int row_delta , int col_delta )
```

переместить прямоугольник

**Native result:** `void`.

**Форма вызова:**

```lm2
ui\terminal\libvterm\vterm_rect_move(rect := input_rect; row_delta := input_row_delta; col_delta := input_col_delta)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [vterm.h:57](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L57) · [vterm.h:58](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L58)


<a id="method-capi_045d2378cdbcc563"></a>
## `vterm_screen_convert_color_to_rgb`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `screen` | `const VTermScreen *` | Параметр исходного C-объявления. |
| `col` | `VTermColor *` | Параметр исходного C-объявления. |

```c
void vterm_screen_convert_color_to_rgb ( const VTermScreen * screen , VTermColor * col )
```

То же, что vterm_state_convert_color_to_rgb(), но вместо instance `state` принимает instance `screen`.

**Native result:** `void`.

**Форма вызова:**

```lm2
ui\terminal\libvterm\vterm_screen_convert_color_to_rgb(screen := input_screen; col := input_col)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [vterm.h:602](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L602) · [vterm.h:606](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L606)


<a id="method-capi_05c683806eaffc60"></a>
## `vterm_screen_enable_altscreen`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `screen` | `VTermScreen *` | Параметр исходного C-объявления. |
| `altscreen` | `int` | Параметр исходного C-объявления. |

```c
void vterm_screen_enable_altscreen ( VTermScreen * screen , int altscreen )
```

Псевдоним обратной совместимости на короткое время, когда он был в 0.3-RC1.

**Native result:** `void`.

**Форма вызова:**

```lm2
ui\terminal\libvterm\vterm_screen_enable_altscreen(screen := input_screen; altscreen := input_altscreen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [vterm.h:556](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L556) · [vterm.h:559](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L559)


<a id="method-capi_ed1341e7a5f773e4"></a>
## `vterm_screen_enable_reflow`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `screen` | `VTermScreen *` | Параметр исходного C-объявления. |
| `reflow` | `bool` | Параметр исходного C-объявления. |

```c
void vterm_screen_enable_reflow ( VTermScreen * screen , bool reflow )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
ui\terminal\libvterm\vterm_screen_enable_reflow(screen := input_screen; reflow := input_reflow)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [vterm.h:554](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L554)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_fd754292cb5c7dd3"></a>
## `vterm_screen_flush_damage`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `screen` | `VTermScreen *` | Параметр исходного C-объявления. |

```c
void vterm_screen_flush_damage ( VTermScreen * screen )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
ui\terminal\libvterm\vterm_screen_flush_damage(screen := input_screen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [vterm.h:570](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L570)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_683b0a4f8e541da8"></a>
## `vterm_screen_get_attrs_extent`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `screen` | `const VTermScreen *` | Параметр исходного C-объявления. |
| `extent` | `VTermRect *` | Параметр исходного C-объявления. |
| `pos` | `VTermPos` | Параметр исходного C-объявления. |
| `attrs` | `VTermAttrMask` | Параметр исходного C-объявления. |

```c
int vterm_screen_get_attrs_extent ( const VTermScreen * screen , VTermRect * extent , VTermPos pos , VTermAttrMask attrs )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
ui\terminal\libvterm\vterm_screen_get_attrs_extent(screen := input_screen; extent := input_extent; pos := input_pos; attrs := input_attrs)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [vterm.h:596](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L596)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c0e2b2ac90c6fc92"></a>
## `vterm_screen_get_cbdata`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `screen` | `VTermScreen *` | Параметр исходного C-объявления. |

```c
void * vterm_screen_get_cbdata ( VTermScreen * screen )
```

**Native result:** `void *`.

**Форма вызова:**

```lm2
ui\terminal\libvterm\vterm_screen_get_cbdata(screen := input_screen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [vterm.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L549)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_785d273718067876"></a>
## `vterm_screen_get_cell`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `screen` | `const VTermScreen *` | Параметр исходного C-объявления. |
| `pos` | `VTermPos` | Параметр исходного C-объявления. |
| `cell` | `VTermScreenCell *` | Параметр исходного C-объявления. |

```c
int vterm_screen_get_cell ( const VTermScreen * screen , VTermPos pos , VTermScreenCell * cell )
```

Копирование внутреннего представления ячейки экрана во внешнее

**Native result:** `int`.

**Форма вызова:**

```lm2
ui\terminal\libvterm\vterm_screen_get_cell(screen := input_screen; pos := input_pos; cell := input_cell)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [screen.c:970](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/src/screen.c#L970) · [vterm.h:598](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L598)


<a id="method-capi_7fa46852b5b4ab83"></a>
## `vterm_screen_get_chars`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `screen` | `const VTermScreen *` | Параметр исходного C-объявления. |
| `chars` | `uint32_t *` | Параметр исходного C-объявления. |
| `len` | `size_t` | Параметр исходного C-объявления. |
| `rect` | `const VTermRect` | Параметр исходного C-объявления. |

```c
size_t vterm_screen_get_chars ( const VTermScreen * screen , uint32_t * chars , size_t len , const VTermRect rect )
```

Ни одна из этих function NUL-завершает buffer

**Native result:** `size_t`.

**Форма вызова:**

```lm2
ui\terminal\libvterm\vterm_screen_get_chars(screen := input_screen; chars := input_chars; len := input_len; rect := input_rect)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [vterm.h:575](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L575) · [vterm.h:576](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L576)


<a id="method-capi_b3d6ef158424b050"></a>
## `vterm_screen_get_text`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `screen` | `const VTermScreen *` | Параметр исходного C-объявления. |
| `str` | `char *` | Параметр исходного C-объявления. |
| `len` | `size_t` | Параметр исходного C-объявления. |
| `rect` | `const VTermRect` | Параметр исходного C-объявления. |

```c
size_t vterm_screen_get_text ( const VTermScreen * screen , char * str , size_t len , const VTermRect rect )
```

**Native result:** `size_t`.

**Форма вызова:**

```lm2
ui\terminal\libvterm\vterm_screen_get_text(screen := input_screen; str := input_str; len := input_len; rect := input_rect)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [vterm.h:577](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L577)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_cd6e95f0fd7d1944"></a>
## `vterm_screen_get_unrecognised_fbdata`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `screen` | `VTermScreen *` | Параметр исходного C-объявления. |

```c
void * vterm_screen_get_unrecognised_fbdata ( VTermScreen * screen )
```

**Native result:** `void *`.

**Форма вызова:**

```lm2
ui\terminal\libvterm\vterm_screen_get_unrecognised_fbdata(screen := input_screen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [vterm.h:552](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L552)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1efba1fdf20de5cb"></a>
## `vterm_screen_is_eol`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `screen` | `const VTermScreen *` | Параметр исходного C-объявления. |
| `pos` | `VTermPos` | Параметр исходного C-объявления. |

```c
int vterm_screen_is_eol ( const VTermScreen * screen , VTermPos pos )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
ui\terminal\libvterm\vterm_screen_is_eol(screen := input_screen; pos := input_pos)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [vterm.h:600](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L600)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5ce61d39f0b6a75b"></a>
## `vterm_screen_reset`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `screen` | `VTermScreen *` | Параметр исходного C-объявления. |
| `hard` | `int` | Параметр исходного C-объявления. |

```c
void vterm_screen_reset ( VTermScreen * screen , int hard )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
ui\terminal\libvterm\vterm_screen_reset(screen := input_screen; hard := input_hard)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [vterm.h:573](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L573)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f0098d09cae5d12a"></a>
## `vterm_screen_set_callbacks`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `screen` | `VTermScreen *` | Параметр исходного C-объявления. |
| `callbacks` | `const VTermScreenCallbacks *` | Параметр исходного C-объявления. |
| `user` | `void *` | Параметр исходного C-объявления. |

```c
void vterm_screen_set_callbacks ( VTermScreen * screen , const VTermScreenCallbacks * callbacks , void * user )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
ui\terminal\libvterm\vterm_screen_set_callbacks(screen := input_screen; callbacks := input_callbacks; user := input_user)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [vterm.h:548](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L548)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_aee53d16e0045d42"></a>
## `vterm_screen_set_damage_merge`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `screen` | `VTermScreen *` | Параметр исходного C-объявления. |
| `size` | `VTermDamageSize` | Параметр исходного C-объявления. |

```c
void vterm_screen_set_damage_merge ( VTermScreen * screen , VTermDamageSize size )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
ui\terminal\libvterm\vterm_screen_set_damage_merge(screen := input_screen; size := input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [vterm.h:571](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L571)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2cffd7d8c381b9e0"></a>
## `vterm_screen_set_default_colors`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `screen` | `VTermScreen *` | Параметр исходного C-объявления. |
| `default_fg` | `const VTermColor *` | Параметр исходного C-объявления. |
| `default_bg` | `const VTermColor *` | Параметр исходного C-объявления. |

```c
void vterm_screen_set_default_colors ( VTermScreen * screen , const VTermColor * default_fg , const VTermColor * default_bg )
```

Аналогично vterm_state_set_default_colors(), но также сбрасывает цвета в экранном buffer(ах).

**Native result:** `void`.

**Форма вызова:**

```lm2
ui\terminal\libvterm\vterm_screen_set_default_colors(screen := input_screen; default_fg := input_default_fg; default_bg := input_default_bg)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [vterm.h:608](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L608) · [vterm.h:612](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L612)


<a id="method-capi_886cfa9f8a24aec6"></a>
## `vterm_screen_set_unrecognised_fallbacks`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `screen` | `VTermScreen *` | Параметр исходного C-объявления. |
| `fallbacks` | `const VTermStateFallbacks *` | Параметр исходного C-объявления. |
| `user` | `void *` | Параметр исходного C-объявления. |

```c
void vterm_screen_set_unrecognised_fallbacks ( VTermScreen * screen , const VTermStateFallbacks * fallbacks , void * user )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
ui\terminal\libvterm\vterm_screen_set_unrecognised_fallbacks(screen := input_screen; fallbacks := input_fallbacks; user := input_user)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [vterm.h:551](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L551)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_fccd963344d5302c"></a>
## `vterm_scroll_rect`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `rect` | `VTermRect` | Параметр исходного C-объявления. |
| `downward` | `int` | Параметр исходного C-объявления. |
| `rightward` | `int` | Параметр исходного C-объявления. |
| `moverect` | `int ( * ) ( VTermRect src , VTermRect dest , void * user )` | Параметр исходного C-объявления. |
| `eraserect` | `int ( * ) ( VTermRect rect , int selective , void * user )` | Параметр исходного C-объявления. |
| `user` | `void *` | Параметр исходного C-объявления. |

```c
void vterm_scroll_rect ( VTermRect rect , int downward , int rightward , int ( * moverect ) ( VTermRect src , VTermRect dest , void * user ) , int ( * eraserect ) ( VTermRect rect , int selective , void * user ) , void * user )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
ui\terminal\libvterm\vterm_scroll_rect(rect := input_rect; downward := input_downward; rightward := input_rightward; moverect := input_moverect; eraserect := input_eraserect; user := input_user)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [vterm.h:621](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L621)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b7a6ef968218c237"></a>
## `vterm_set_size`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `vt` | `VTerm *` | Параметр исходного C-объявления. |
| `rows` | `int` | Параметр исходного C-объявления. |
| `cols` | `int` | Параметр исходного C-объявления. |

```c
void vterm_set_size ( VTerm * vt , int rows , int cols )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
ui\terminal\libvterm\vterm_set_size(vt := input_vt; rows := input_rows; cols := input_cols)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [vterm.h:348](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L348)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ca8bfde612dab884"></a>
## `vterm_set_utf8`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `vt` | `VTerm *` | Параметр исходного C-объявления. |
| `is_utf8` | `int` | Параметр исходного C-объявления. |

```c
void vterm_set_utf8 ( VTerm * vt , int is_utf8 )
```

**Native result:** `void`.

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

**Форма вызова:**

```lm2
ui\terminal\libvterm\vterm_set_utf8(vt := input_vt; is_utf8 := input_is_utf8)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [vterm.h:351](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L351) · [vterm-dump.c:229](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libvterm/bin/vterm-dump.c#L229)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8c9ee29f273bbf0e"></a>
## `vterm_state_convert_color_to_rgb`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `state` | `const VTermState *` | — это instance VTermState, из которого следует извлечь цветовую палитру. |
| `col` | `VTermColor *` | — это pointer на instance VTermColor, который необходимо преобразовать в цвет RGB. |

```c
void vterm_state_convert_color_to_rgb ( const VTermState * state , VTermColor * col )
```

Проверяет, что данный цвет `col` действительно является цветом RGB. После завершения этой function VTERM_COLOR_IS_RGB(col) вернет true, а все остальные flag, хранящиеся в `col->type`, будут сброшены.

**Native result:** `void`.

**Форма вызова:**

```lm2
ui\terminal\libvterm\vterm_state_convert_color_to_rgb(state := input_state; col := input_col)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [vterm.h:478](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L478) · [vterm.h:488](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L488)


<a id="method-capi_faf312a9966e23c4"></a>
## `vterm_state_focus_in`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `state` | `VTermState *` | Параметр исходного C-объявления. |

```c
void vterm_state_focus_in ( VTermState * state )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
ui\terminal\libvterm\vterm_state_focus_in(state := input_state)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [vterm.h:474](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L474)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a14240399b2d9956"></a>
## `vterm_state_focus_out`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `state` | `VTermState *` | Параметр исходного C-объявления. |

```c
void vterm_state_focus_out ( VTermState * state )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
ui\terminal\libvterm\vterm_state_focus_out(state := input_state)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [vterm.h:475](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L475)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c137b70e854df2ee"></a>
## `vterm_state_get_cbdata`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `state` | `VTermState *` | Параметр исходного C-объявления. |

```c
void * vterm_state_get_cbdata ( VTermState * state )
```

**Native result:** `void *`.

**Форма вызова:**

```lm2
ui\terminal\libvterm\vterm_state_get_cbdata(state := input_state)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [vterm.h:460](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L460)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_34ca528ffcc31c4e"></a>
## `vterm_state_get_cursorpos`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `state` | `const VTermState *` | Параметр исходного C-объявления. |
| `cursorpos` | `VTermPos *` | Параметр исходного C-объявления. |

```c
void vterm_state_get_cursorpos ( const VTermState * state , VTermPos * cursorpos )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
ui\terminal\libvterm\vterm_state_get_cursorpos(state := input_state; cursorpos := input_cursorpos)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [vterm.h:466](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L466)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_3e04f86b8912a23e"></a>
## `vterm_state_get_default_colors`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `state` | `const VTermState *` | Параметр исходного C-объявления. |
| `default_fg` | `VTermColor *` | Параметр исходного C-объявления. |
| `default_bg` | `VTermColor *` | Параметр исходного C-объявления. |

```c
void vterm_state_get_default_colors ( const VTermState * state , VTermColor * default_fg , VTermColor * default_bg )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
ui\terminal\libvterm\vterm_state_get_default_colors(state := input_state; default_fg := input_default_fg; default_bg := input_default_bg)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [vterm.h:467](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L467)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_fb542d4f37658ab1"></a>
## `vterm_state_get_lineinfo`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `state` | `const VTermState *` | Параметр исходного C-объявления. |
| `row` | `int` | Параметр исходного C-объявления. |

```c
const VTermLineInfo * vterm_state_get_lineinfo ( const VTermState * state , int row )
```

**Native result:** `const VTermLineInfo *`.

**Форма вызова:**

```lm2
ui\terminal\libvterm\vterm_state_get_lineinfo(state := input_state; row := input_row)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [vterm.h:476](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L476)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_bf437423a05bbe50"></a>
## `vterm_state_get_palette_color`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `state` | `const VTermState *` | Параметр исходного C-объявления. |
| `index` | `int` | Параметр исходного C-объявления. |
| `col` | `VTermColor *` | Параметр исходного C-объявления. |

```c
void vterm_state_get_palette_color ( const VTermState * state , int index , VTermColor * col )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
ui\terminal\libvterm\vterm_state_get_palette_color(state := input_state; index := input_index; col := input_col)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [vterm.h:468](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L468)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_fa8c8c1620e2089c"></a>
## `vterm_state_get_penattr`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `state` | `const VTermState *` | Параметр исходного C-объявления. |
| `attr` | `VTermAttr` | Параметр исходного C-объявления. |
| `val` | `VTermValue *` | Параметр исходного C-объявления. |

```c
int vterm_state_get_penattr ( const VTermState * state , VTermAttr attr , VTermValue * val )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
ui\terminal\libvterm\vterm_state_get_penattr(state := input_state; attr := input_attr; val := input_val)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [vterm.h:472](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L472)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c4a6ca7ba3adeca6"></a>
## `vterm_state_get_unrecognised_fbdata`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `state` | `VTermState *` | Параметр исходного C-объявления. |

```c
void * vterm_state_get_unrecognised_fbdata ( VTermState * state )
```

**Native result:** `void *`.

**Форма вызова:**

```lm2
ui\terminal\libvterm\vterm_state_get_unrecognised_fbdata(state := input_state)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [vterm.h:463](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L463)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_19941ef2b7805c22"></a>
## `vterm_state_reset`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `state` | `VTermState *` | Параметр исходного C-объявления. |
| `hard` | `int` | Параметр исходного C-объявления. |

```c
void vterm_state_reset ( VTermState * state , int hard )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
ui\terminal\libvterm\vterm_state_reset(state := input_state; hard := input_hard)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [vterm.h:465](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L465)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_28bf56124e7472eb"></a>
## `vterm_state_send_selection`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `state` | `VTermState *` | Параметр исходного C-объявления. |
| `mask` | `VTermSelectionMask` | Параметр исходного C-объявления. |
| `frag` | `VTermStringFragment` | Параметр исходного C-объявления. |

```c
void vterm_state_send_selection ( VTermState * state , VTermSelectionMask mask , VTermStringFragment frag )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
ui\terminal\libvterm\vterm_state_send_selection(state := input_state; mask := input_mask; frag := input_frag)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [vterm.h:493](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L493)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_11e3f68f71657fea"></a>
## `vterm_state_set_bold_highbright`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `state` | `VTermState *` | Параметр исходного C-объявления. |
| `bold_is_highbright` | `int` | Параметр исходного C-объявления. |

```c
void vterm_state_set_bold_highbright ( VTermState * state , int bold_is_highbright )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
ui\terminal\libvterm\vterm_state_set_bold_highbright(state := input_state; bold_is_highbright := input_bold_is_highbright)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [vterm.h:471](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L471)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_63fc385ca2cbf368"></a>
## `vterm_state_set_callbacks`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `state` | `VTermState *` | Параметр исходного C-объявления. |
| `callbacks` | `const VTermStateCallbacks *` | Параметр исходного C-объявления. |
| `user` | `void *` | Параметр исходного C-объявления. |

```c
void vterm_state_set_callbacks ( VTermState * state , const VTermStateCallbacks * callbacks , void * user )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
ui\terminal\libvterm\vterm_state_set_callbacks(state := input_state; callbacks := input_callbacks; user := input_user)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [vterm.h:459](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L459)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6d26dc0bcdfb03b0"></a>
## `vterm_state_set_default_colors`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `state` | `VTermState *` | Параметр исходного C-объявления. |
| `default_fg` | `const VTermColor *` | Параметр исходного C-объявления. |
| `default_bg` | `const VTermColor *` | Параметр исходного C-объявления. |

```c
void vterm_state_set_default_colors ( VTermState * state , const VTermColor * default_fg , const VTermColor * default_bg )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
ui\terminal\libvterm\vterm_state_set_default_colors(state := input_state; default_fg := input_default_fg; default_bg := input_default_bg)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [vterm.h:469](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L469)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_487c619a32b5f535"></a>
## `vterm_state_set_palette_color`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `state` | `VTermState *` | Параметр исходного C-объявления. |
| `index` | `int` | Параметр исходного C-объявления. |
| `col` | `const VTermColor *` | Параметр исходного C-объявления. |

```c
void vterm_state_set_palette_color ( VTermState * state , int index , const VTermColor * col )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
ui\terminal\libvterm\vterm_state_set_palette_color(state := input_state; index := input_index; col := input_col)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [vterm.h:470](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L470)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_da1727c93f89e1a5"></a>
## `vterm_state_set_selection_callbacks`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `state` | `VTermState *` | Параметр исходного C-объявления. |
| `callbacks` | `const VTermSelectionCallbacks *` | Параметр исходного C-объявления. |
| `user` | `void *` | Параметр исходного C-объявления. |
| `buffer` | `char *` | Параметр исходного C-объявления. |
| `buflen` | `size_t` | Параметр исходного C-объявления. |

```c
void vterm_state_set_selection_callbacks ( VTermState * state , const VTermSelectionCallbacks * callbacks , void * user , char * buffer , size_t buflen )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
ui\terminal\libvterm\vterm_state_set_selection_callbacks(state := input_state; callbacks := input_callbacks; user := input_user; buffer := input_buffer; buflen := input_buflen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [vterm.h:490](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L490)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8c3ccc8ff2f4f1e0"></a>
## `vterm_state_set_termprop`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `state` | `VTermState *` | Параметр исходного C-объявления. |
| `prop` | `VTermProp` | Параметр исходного C-объявления. |
| `val` | `VTermValue *` | Параметр исходного C-объявления. |

```c
int vterm_state_set_termprop ( VTermState * state , VTermProp prop , VTermValue * val )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
ui\terminal\libvterm\vterm_state_set_termprop(state := input_state; prop := input_prop; val := input_val)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [vterm.h:473](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L473)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ea995af0b7f35903"></a>
## `vterm_state_set_unrecognised_fallbacks`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `state` | `VTermState *` | Параметр исходного C-объявления. |
| `fallbacks` | `const VTermStateFallbacks *` | Параметр исходного C-объявления. |
| `user` | `void *` | Параметр исходного C-объявления. |

```c
void vterm_state_set_unrecognised_fallbacks ( VTermState * state , const VTermStateFallbacks * fallbacks , void * user )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
ui\terminal\libvterm\vterm_state_set_unrecognised_fallbacks(state := input_state; fallbacks := input_fallbacks; user := input_user)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [vterm.h:462](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L462)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.
