# bundles_extra:cute_spritebatch — справка по методам

Закреплённая версия исходников: `1.08`. Лицензия: zlib (выбранный вариант; вариант с передачей в общественное достояние также сохранён).

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

<a id="method-capi_4ed153e8708e1d06"></a>
## `spritebatch_clear`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `sb` | `spritebatch_t *` | Параметр исходного C-объявления. |

```c
void spritebatch_clear ( spritebatch_t * sb )
```

Очищает buffer из `spritebatch_flush` на тот случай, если вам нужно отказаться от рендеринга по какой-либо причине, например, при работе с отложенными context.

**Native result:** `void`.

**Форма вызова:**

```lm2
image\sprite\cute_spritebatch\spritebatch_clear(sb := input_sb)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cute_spritebatch.h:266](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_spritebatch.h#L266) · [cute_spritebatch.h:268](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_spritebatch.h#L268)


<a id="method-capi_fecf3aa8bb805184"></a>
## `spritebatch_defrag`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `sb` | `spritebatch_t *` | Параметр исходного C-объявления. |

```c
int spritebatch_defrag ( spritebatch_t * sb )
```

Все texture, созданные на данный момент `spritebatch_flush`, будут рассматриваться как кандидаты для создания новых внутренних атласов texture. Внутренние атласы texture сжимают изображения внутри одной texture, что значительно сокращает количество вызовов отрисовки. При создании атласа приоритет отдается последним использованным instance `image_id`, чтобы обеспечить заполнение атласов изображениями, нарисованными одновременно. Поскольку некоторые texture перестают прорисовываться на экране, они со временем "decay". Как только достаточное количество изображений в атласе распадается, атлас удаляется, а любые изображения "live" в атласе используются для создания новых атласов. Может вызываться каждый 1/N раз, когда вызывается `spritebatch_flush`.

**Native result:** `int`.

**Форма вызова:**

```lm2
image\sprite\cute_spritebatch\spritebatch_defrag(sb := input_sb)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cute_spritebatch.h:270](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_spritebatch.h#L270) · [cute_spritebatch.h:277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_spritebatch.h#L277)


<a id="method-capi_2192b2a42c554c8c"></a>
## `spritebatch_fetch`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `sb` | `spritebatch_t *` | Параметр исходного C-объявления. |
| `image_id` | `SPRITEBATCH_U64` | Параметр исходного C-объявления. |
| `w` | `int` | Параметр исходного C-объявления. |
| `h` | `int` | Параметр исходного C-объявления. |

```c
spritebatch_sprite_t spritebatch_fetch ( spritebatch_t * sb , SPRITEBATCH_U64 image_id , int w , int h )
```

Если совпадение с `image_id` найдено, идентификатор texture и UV-координаты ищутся и возвращаются в виде instance спрайта. Иногда это полезно для рендеринга спрайтов с помощью внешнего механизма, такого как Dear ImGui. Возвращаемый результат будет действителен до следующего вызова `spritebatch_defrag`.

**Native result:** `spritebatch_sprite_t`.

**Форма вызова:**

```lm2
image\sprite\cute_spritebatch\spritebatch_fetch(sb := input_sb; image_id := input_image_id; w := input_w; h := input_h)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cute_spritebatch.h:251](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_spritebatch.h#L251) · [cute_spritebatch.h:254](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_spritebatch.h#L254)


<a id="method-capi_edf027e54d5ea7ce"></a>
## `spritebatch_flush`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `sb` | `spritebatch_t *` | Параметр исходного C-объявления. |

```c
int spritebatch_flush ( spritebatch_t * sb )
```

Сортирует внутренние спрайты и очищает buffer, созданный `spritebatch_push`. Вызовет function `submit_batch_fn` для каждого пакета спрайтов и вернет их в виде array. Любой `image_id` в buffer `spritebatch_push`, который еще не имеет handle texture, будет запрашивать пиксели изображения через `get_pixels_fn` и запрашивать handle texture через `generate_texture_handle_fn`. Возвращает количество созданных и отправленных пакетов.

**Native result:** `int`.

**Форма вызова:**

```lm2
image\sprite\cute_spritebatch\spritebatch_flush(sb := input_sb)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cute_spritebatch.h:259](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_spritebatch.h#L259) · [cute_spritebatch.h:264](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_spritebatch.h#L264)


<a id="method-capi_a71dca423fcf2f97"></a>
## `spritebatch_init`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `sb` | `spritebatch_t *` | Параметр исходного C-объявления. |
| `config` | `spritebatch_config_t *` | Параметр исходного C-объявления. |
| `udata` | `void *` | Параметр исходного C-объявления. |

```c
int spritebatch_init ( spritebatch_t * sb , spritebatch_config_t * config , void * udata )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
image\sprite\cute_spritebatch\spritebatch_init(sb := input_sb; config := input_config; udata := input_udata)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cute_spritebatch.h:279](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_spritebatch.h#L279)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_65f09563ddaca1b9"></a>
## `spritebatch_invalidate`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `sb` | `spritebatch_t *` | Параметр исходного C-объявления. |
| `image_id` | `SPRITEBATCH_U64` | Параметр исходного C-объявления. |

```c
void spritebatch_invalidate ( spritebatch_t * sb , SPRITEBATCH_U64 image_id )
```

Полезно для повторной загрузки пикселей в GPU. Делает недействительным внутренний cache для определенного спрайта. Если этот спрайт находится в атласе texture, весь атлас перекомпилируется. Если спрайт находится в одиночном buffer, воссоздается только отдельная texture. Возможно, вы захотите усилить `lonely_buffer_count_till_flush` в конфигурации `spritebatch_config_t`, если хотите часто делать спрайты недействительными — это может помочь предотвратить постоянное признание недействительными внутренних атласов и их перекомпиляцию, а вместо этого помещать ваши динамические texture в одиночный buffer.

**Native result:** `void`.

**Форма вызова:**

```lm2
image\sprite\cute_spritebatch\spritebatch_invalidate(sb := input_sb; image_id := input_image_id)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cute_spritebatch.h:242](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_spritebatch.h#L242) · [cute_spritebatch.h:249](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_spritebatch.h#L249)


<a id="method-capi_30fa220f414eded9"></a>
## `spritebatch_prefetch`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `sb` | `spritebatch_t *` | Параметр исходного C-объявления. |
| `image_id` | `SPRITEBATCH_U64` | Параметр исходного C-объявления. |
| `w` | `int` | Параметр исходного C-объявления. |
| `h` | `int` | Параметр исходного C-объявления. |

```c
void spritebatch_prefetch ( spritebatch_t * sb , SPRITEBATCH_U64 image_id , int w , int h )
```

Гарантирует, что изображение, связанное с вашим уникальным `image_id`, загружается в пакет спрайтов. Эта function делает вид, что рисует спрайт, ссылающийся на `image_id`, но на самом деле вообще не рисует. Используйте эту function в качестве оптимизации для предварительной загрузки изображений, которые, как вы знаете, будут нарисованы очень скоро, например. выполнить предварительную выборку всех десяти изображений в одной анимации, как только она начнет воспроизводиться.

**Native result:** `void`.

**Форма вызова:**

```lm2
image\sprite\cute_spritebatch\spritebatch_prefetch(sb := input_sb; image_id := input_image_id; w := input_w; h := input_h)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cute_spritebatch.h:235](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_spritebatch.h#L235) · [cute_spritebatch.h:240](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_spritebatch.h#L240)


<a id="method-capi_91dda54fc45d72ef"></a>
## `spritebatch_push`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `sb` | `spritebatch_t *` | Параметр исходного C-объявления. |
| `sprite` | `spritebatch_sprite_t` | Параметр исходного C-объявления. |

```c
void spritebatch_push ( spritebatch_t * sb , spritebatch_sprite_t sprite )
```

Помещает спрайт во внутренний buffer. Никакой другой логики.

**Native result:** `void`.

**Форма вызова:**

```lm2
image\sprite\cute_spritebatch\spritebatch_push(sb := input_sb; sprite := input_sprite)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cute_spritebatch.h:232](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_spritebatch.h#L232) · [cute_spritebatch.h:233](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_spritebatch.h#L233)


<a id="method-capi_d9a2f8c667816cf8"></a>
## `spritebatch_register_premade_atlas`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `sb` | `spritebatch_t *` | Параметр исходного C-объявления. |
| `texture_id` | `SPRITEBATCH_U64` | Параметр исходного C-объявления. |
| `w` | `int` | Параметр исходного C-объявления. |
| `h` | `int` | Параметр исходного C-объявления. |
| `sprite_count` | `int` | Параметр исходного C-объявления. |
| `sprites` | `spritebatch_premade_sprite_t *` | Параметр исходного C-объявления. |

```c
void spritebatch_register_premade_atlas ( spritebatch_t * sb , SPRITEBATCH_U64 texture_id , int w , int h , int sprite_count , spritebatch_premade_sprite_t * sprites )
```

Регистрирует готовый атлас в дозаторе спрайтов. Эта function представлена ​​здесь в основном для удобства. Иногда у вас уже есть предварительно созданный атлас и вам нужен простой способ отрисовки всех спрайтов с помощью spritebatch.

С точки зрения производительности готовые атласы предоставляют еще один способ настройки производительности пакетной обработки.
Если вы заранее знаете, что лучше внедрить готовый атлас в пакет спрайтов вместо использования `spritebatch_push`, это может быть хорошим вариантом. Например, это имеет смысл для систем рендеринга текста, которые создают собственный атлас texture шрифтов. Понять влияние на производительность может оказаться намного проще, чем заполнять `spritebatch_push` множеством уникальных глифов, используемых вкратце.

**Native result:** `void`.

**Форма вызова:**

```lm2
image\sprite\cute_spritebatch\spritebatch_register_premade_atlas(sb := input_sb; texture_id := input_texture_id; w := input_w; h := input_h; sprite_count := input_sprite_count; sprites := input_sprites)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cute_spritebatch.h:292](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_spritebatch.h#L292) · [cute_spritebatch.h:301](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_spritebatch.h#L301)


<a id="method-capi_a4cd6d1af5ae1d8f"></a>
## `spritebatch_reset_function_ptrs`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `sb` | `spritebatch_t *` | Параметр исходного C-объявления. |
| `batch_callback` | `submit_batch_fn *` | Параметр исходного C-объявления. |
| `get_pixels_callback` | `get_pixels_fn *` | Параметр исходного C-объявления. |
| `generate_texture_callback` | `generate_texture_handle_fn *` | Параметр исходного C-объявления. |
| `delete_texture_callback` | `destroy_texture_handle_fn *` | Параметр исходного C-объявления. |
| `sprites_sorter_callback` | `sprites_sorter_fn *` | Параметр исходного C-объявления. |

```c
void spritebatch_reset_function_ptrs ( spritebatch_t * sb , submit_batch_fn * batch_callback , get_pixels_fn * get_pixels_callback , generate_texture_handle_fn * generate_texture_callback , destroy_texture_handle_fn * delete_texture_callback , sprites_sorter_fn * sprites_sorter_callback )
```

Устанавливает все pointer function, первоначально определенные в структуре `config` при вызове `spritebatch_init`. Полезно, если DLL перезагружаются, заменяются местами и т. д.

**Native result:** `void`.

**Форма вызова:**

```lm2
image\sprite\cute_spritebatch\spritebatch_reset_function_ptrs(sb := input_sb; batch_callback := input_batch_callback; get_pixels_callback := input_get_pixels_callback; generate_texture_callback := input_generate_texture_callback; delete_texture_callback := input_delete_texture_callback; sprites_sorter_callback := input_sprites_sorter_callback)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cute_spritebatch.h:345](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_spritebatch.h#L345) · [cute_spritebatch.h:347](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_spritebatch.h#L347)


<a id="method-capi_ae053d8d071335f5"></a>
## `spritebatch_set_default_config`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `config` | `spritebatch_config_t *` | Параметр исходного C-объявления. |

```c
void spritebatch_set_default_config ( spritebatch_config_t * config )
```

Инициализирует набор хороших параметров по умолчанию. Пользователи по-прежнему должны установить четыре callback внутри `config`.

**Native result:** `void`.

**Форма вызова:**

```lm2
image\sprite\cute_spritebatch\spritebatch_set_default_config(config := input_config)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cute_spritebatch.h:349](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_spritebatch.h#L349) · [cute_spritebatch.h:351](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_spritebatch.h#L351)


<a id="method-capi_5465e17ef7c86d30"></a>
## `spritebatch_term`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `sb` | `spritebatch_t *` | Параметр исходного C-объявления. |

```c
void spritebatch_term ( spritebatch_t * sb )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\sprite\cute_spritebatch\spritebatch_term(sb := input_sb)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cute_spritebatch.h:280](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_spritebatch.h#L280)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_14dc1957bc8d46f2"></a>
## `spritebatch_tick`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `sb` | `spritebatch_t *` | Параметр исходного C-объявления. |

```c
void spritebatch_tick ( spritebatch_t * sb )
```

Увеличивает внутренние timestamp всех texture для использования в `spritebatch_defrag`.

**Native result:** `void`.

**Форма вызова:**

```lm2
image\sprite\cute_spritebatch\spritebatch_tick(sb := input_sb)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cute_spritebatch.h:256](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_spritebatch.h#L256) · [cute_spritebatch.h:257](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_spritebatch.h#L257)
