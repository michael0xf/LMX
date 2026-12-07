# bundles_extra:cute_png — справка по методам

Закреплённая версия исходников: `1.06`. Лицензия: zlib (выбранный вариант; вариант с передачей в общественное достояние также сохранён).

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

<a id="method-capi_9686327f68b1fc15"></a>
## `cp_default_save_atlas`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `out_path_image` | `const char *` | Параметр исходного C-объявления. |
| `out_path_atlas_txt` | `const char *` | Параметр исходного C-объявления. |
| `atlas` | `const cp_image_t *` | Параметр исходного C-объявления. |
| `imgs` | `const cp_atlas_image_t *` | Параметр исходного C-объявления. |
| `img_count` | `int` | Параметр исходного C-объявления. |
| `names` | `const char * *` | Параметр исходного C-объявления. |

```c
int cp_default_save_atlas ( const char * out_path_image , const char * out_path_atlas_txt , const cp_image_t * atlas , const cp_atlas_image_t * imgs , int img_count , const char * * names )
```

Достойная function "default", готовая к использованию «из коробки». Сохраняет удобный для анализа текстовый информационный файл вместе с изображением атласа. Параметр `names` может быть опционально NULL.

**Native result:** `int`.

**Форма вызова:**

```lm2
image\cute_png\cp_default_save_atlas(out_path_image := input_out_path_image; out_path_atlas_txt := input_out_path_atlas_txt; atlas := input_atlas; imgs := input_imgs; img_count := input_img_count; names := input_names)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cute_png.h:163](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_png.h#L163) · [cute_png.h:165](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_png.h#L165)


<a id="method-capi_97f6352b0124b7f7"></a>
## `cp_depallete_indexed_image`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `img` | `cp_indexed_image_t *` | Параметр исходного C-объявления. |

```c
cp_image_t cp_depallete_indexed_image ( cp_indexed_image_t * img )
```

конвертирует изображение из палитры в стандартное изображение RGBA, бесплатно вызывая cp_image_t::pix после завершения

**Native result:** `cp_image_t`.

**Форма вызова:**

```lm2
image\cute_png\cp_depallete_indexed_image(img := input_img)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cute_png.h:185](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_png.h#L185) · [cute_png.h:187](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_png.h#L187)


<a id="method-capi_87b5c4379f0af786"></a>
## `cp_flip_image_horizontal`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `img` | `cp_image_t *` | Параметр исходного C-объявления. |

```c
void cp_flip_image_horizontal ( cp_image_t * img )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\cute_png\cp_flip_image_horizontal(img := input_img)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cute_png.h:173](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_png.h#L173)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_abf6533300e25000"></a>
## `cp_free_indexed_png`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `img` | `cp_indexed_image_t *` | Параметр исходного C-объявления. |

```c
void cp_free_indexed_png ( cp_indexed_image_t * img )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\cute_png\cp_free_indexed_png(img := input_img)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cute_png.h:183](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_png.h#L183)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4f6ded70ef9f9e9e"></a>
## `cp_free_png`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `img` | `cp_image_t *` | Параметр исходного C-объявления. |

```c
void cp_free_png ( cp_image_t * img )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\cute_png\cp_free_png(img := input_img)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cute_png.h:172](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_png.h#L172)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_aaeba1d4aaa853bc"></a>
## `cp_inflate`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `in` | `void *` | Параметр исходного C-объявления. |
| `in_bytes` | `int` | Параметр исходного C-объявления. |
| `out` | `void *` | Параметр исходного C-объявления. |
| `out_bytes` | `int` | Параметр исходного C-объявления. |

```c
int cp_inflate ( void * in , int in_bytes , void * out , int out_bytes )
```

верните 1 в случае успеха, 0 в случае неудачи.

**Native result:** `int`.

**Форма вызова:**

```lm2
image\cute_png\cp_inflate(in := input_in; in_bytes := input_in_bytes; out := input_out; out_bytes := input_out_bytes)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cute_png.h:141](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_png.h#L141) · [cute_png.h:142](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_png.h#L142)


<a id="method-capi_c045a2adb353bc95"></a>
## `cp_load_blank`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `w` | `int` | Параметр исходного C-объявления. |
| `h` | `int` | Параметр исходного C-объявления. |

```c
cp_image_t cp_load_blank ( int w , int h )
```

**Native result:** `cp_image_t`.

**Форма вызова:**

```lm2
image\cute_png\cp_load_blank(w := input_w; h := input_h)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cute_png.h:171](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_png.h#L171)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d6624ab61d095213"></a>
## `cp_load_indexed_png`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `file_name` | `const char *` | Параметр исходного C-объявления. |

```c
cp_indexed_image_t cp_load_indexed_png ( const char * file_name )
```

загружает индексированные (с палитрой) png-файлы, но не разделяет изображение на пиксели RGBA. Эти две function возвращают cp_indexed_image_t::pix как 0. В случае ошибок вызовите бесплатно cp_indexed_image_t::pix, когда закончите, или вызовите cp_free_indexed_png.

**Native result:** `cp_indexed_image_t`.

**Форма вызова:**

```lm2
image\cute_png\cp_load_indexed_png(file_name := input_file_name)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cute_png.h:178](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_png.h#L178) · [cute_png.h:181](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_png.h#L181)


<a id="method-capi_91c3e3dc9376e220"></a>
## `cp_load_indexed_png_mem`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `png_data` | `const void *` | Параметр исходного C-объявления. |
| `png_length` | `int` | Параметр исходного C-объявления. |

```c
cp_indexed_image_t cp_load_indexed_png_mem ( const void * png_data , int png_length )
```

**Native result:** `cp_indexed_image_t`.

**Форма вызова:**

```lm2
image\cute_png\cp_load_indexed_png_mem(png_data := input_png_data; png_length := input_png_length)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cute_png.h:182](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_png.h#L182)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c45af86eae44e39f"></a>
## `cp_load_png`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `file_name` | `const char *` | Параметр исходного C-объявления. |

```c
cp_image_t cp_load_png ( const char * file_name )
```

эти две function возвращают cp_image_t::pix как 0 в случае ошибок, вызовите бесплатно cp_image_t::pix после завершения или вызовите cp_free_png

**Native result:** `cp_image_t`.

**Форма вызова:**

```lm2
image\cute_png\cp_load_png(file_name := input_file_name)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cute_png.h:167](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_png.h#L167) · [cute_png.h:169](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_png.h#L169)


<a id="method-capi_45d4b590b141bf91"></a>
## `cp_load_png_mem`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `png_data` | `const void *` | Параметр исходного C-объявления. |
| `png_length` | `int` | Параметр исходного C-объявления. |

```c
cp_image_t cp_load_png_mem ( const void * png_data , int png_length )
```

**Native result:** `cp_image_t`.

**Форма вызова:**

```lm2
image\cute_png\cp_load_png_mem(png_data := input_png_data; png_length := input_png_length)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cute_png.h:170](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_png.h#L170)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1f6c5ef8d872f001"></a>
## `cp_load_png_wh`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `png_data` | `const void *` | Параметр исходного C-объявления. |
| `png_length` | `int` | Параметр исходного C-объявления. |
| `w` | `int *` | Параметр исходного C-объявления. |
| `h` | `int *` | Параметр исходного C-объявления. |

```c
void cp_load_png_wh ( const void * png_data , int png_length , int * w , int * h )
```

Считывает w/h png без выполнения какой-либо другой распаковки или анализа.

**Native result:** `void`.

**Форма вызова:**

```lm2
image\cute_png\cp_load_png_wh(png_data := input_png_data; png_length := input_png_length; w := input_w; h := input_h)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cute_png.h:175](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_png.h#L175) · [cute_png.h:176](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_png.h#L176)


<a id="method-capi_51dcaf983d581812"></a>
## `cp_make_atlas`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `atlasWidth` | `int` | Параметр исходного C-объявления. |
| `atlasHeight` | `int` | Параметр исходного C-объявления. |
| `pngs` | `const cp_image_t *` | Параметр исходного C-объявления. |
| `png_count` | `int` | Параметр исходного C-объявления. |
| `imgs_out` | `cp_atlas_image_t *` | Параметр исходного C-объявления. |

```c
cp_image_t cp_make_atlas ( int atlasWidth , int atlasHeight , const cp_image_t * pngs , int png_count , cp_atlas_image_t * imgs_out )
```

Создает изображение атласа в memory. Пиксели атласа сохраняются в возвращенном изображении. освободите пиксели, когда закончите с ними. Пользователь должен предоставить array cp_atlas_image_t для параметра `imgs`. `imgs` содержит информацию об ультрафиолетовых координатах связанного изображения в array `pngs`. Выходное изображение имеет buffer пикселей NULL на случай ошибок.

**Native result:** `cp_image_t`.

**Форма вызова:**

```lm2
image\cute_png\cp_make_atlas(atlasWidth := input_atlasWidth; atlasHeight := input_atlasHeight; pngs := input_pngs; png_count := input_png_count; imgs_out := input_imgs_out)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cute_png.h:157](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_png.h#L157) · [cute_png.h:161](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_png.h#L161)


<a id="method-capi_1a750512c208ee2c"></a>
## `cp_premultiply`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `img` | `cp_image_t *` | Параметр исходного C-объявления. |

```c
void cp_premultiply ( cp_image_t * img )
```

Предварительно обработайте пиксели, чтобы преобразовать данные изображения в предварительно умноженный альфа-format. Ресурс: http://www.essentialmath.com/GDC2015/VanVerth_Jim_DoingMathwRGB.pdf

**Native result:** `void`.

**Форма вызова:**

```lm2
image\cute_png\cp_premultiply(img := input_img)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cute_png.h:189](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_png.h#L189) · [cute_png.h:191](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_png.h#L191)


<a id="method-capi_37079dffbc2f0d45"></a>
## `cp_save_png`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `file_name` | `const char *` | Параметр исходного C-объявления. |
| `img` | `const cp_image_t *` | Параметр исходного C-объявления. |

```c
int cp_save_png ( const char * file_name , const cp_image_t * img )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
image\cute_png\cp_save_png(file_name := input_file_name; img := input_img)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cute_png.h:143](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_png.h#L143)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6e4e61fa1afc35de"></a>
## `cp_save_png_to_memory`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `img` | `const cp_image_t *` | Параметр исходного C-объявления. |

```c
cp_saved_png_t cp_save_png_to_memory ( const cp_image_t * img )
```

Сохраняет файл PNG в memory. Когда закончите, вызовите CUTE_PNG_FREE в .data.

**Native result:** `cp_saved_png_t`.

**Форма вызова:**

```lm2
image\cute_png\cp_save_png_to_memory(img := input_img)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cute_png.h:153](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_png.h#L153) · [cute_png.h:155](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_png.h#L155)
