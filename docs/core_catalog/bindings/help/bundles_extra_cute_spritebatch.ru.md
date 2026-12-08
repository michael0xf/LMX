# bundles_extra:cute_spritebatch — справка по методам

Закреплённая версия исходников: `1.08`. Лицензия: zlib (выбранный вариант; вариант с передачей в общественное достояние также сохранён).

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени аргумента, его типу и контексту функции; источники приведены у соответствующей функции.

<a id="method-capi_4ed153e8708e1d06"></a>
## `spritebatch_clear`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sb` | `@spritebatch_t` | Состояние пакетной отрисовки с очередью спрайтов, записями кеша изображений и созданными атласами текстур. † |

```c
void spritebatch_clear ( spritebatch_t * sb )
```

Очищает buffer из `spritebatch_flush` на тот случай, если вам нужно отказаться от рендеринга по какой-либо причине, например, при работе с отложенными context.

**Нативный результат:** `void`.

**Форма вызова [`spritebatch_clear`](../image.lm2#L76952):**

```lm2
image\sprite\cute_spritebatch\spritebatch_clear(input_sb)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cute_spritebatch.h:1416](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_spritebatch.h&lang=ru#line-1416)

Источник: [cute_spritebatch.h:266](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_spritebatch.h#L266) · [cute_spritebatch.h:268](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_spritebatch.h#L268)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Спрайт (компьютерная графика)](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D1%80%D0%B0%D0%B9%D1%82_%28%D0%BA%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0%29) · [Репозиторий: cute_spritebatch](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_fecf3aa8bb805184"></a>
## `spritebatch_defrag`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sb` | `@spritebatch_t` | Состояние пакетной отрисовки с очередью спрайтов, записями кеша изображений и созданными атласами текстур. † |

**Тип результата LMX:** `int`.

```c
int spritebatch_defrag ( spritebatch_t * sb )
```

Все texture, созданные на данный момент `spritebatch_flush`, будут рассматриваться как кандидаты для создания новых внутренних атласов texture. Внутренние атласы texture сжимают изображения внутри одной texture, что значительно сокращает количество вызовов отрисовки. При создании атласа приоритет отдается последним использованным instance `image_id`, чтобы обеспечить заполнение атласов изображениями, нарисованными одновременно. Поскольку некоторые texture перестают прорисовываться на экране, они со временем "decay". Как только достаточное количество изображений в атласе распадается, атлас удаляется, а любые изображения "live" в атласе используются для создания новых атласов. Может вызываться каждый 1/N раз, когда вызывается `spritebatch_flush`.

**Нативный результат:** `int`.

**Форма вызова [`spritebatch_defrag`](../image.lm2#L76933):**

```lm2
image\sprite\cute_spritebatch\spritebatch_defrag(input_sb)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cute_spritebatch.h:1865](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_spritebatch.h&lang=ru#line-1865)

Источник: [cute_spritebatch.h:270](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_spritebatch.h#L270) · [cute_spritebatch.h:277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_spritebatch.h#L277)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Спрайт (компьютерная графика)](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D1%80%D0%B0%D0%B9%D1%82_%28%D0%BA%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0%29) · [Репозиторий: cute_spritebatch](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_2192b2a42c554c8c"></a>
## `spritebatch_fetch`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sb` | `@spritebatch_t` | Состояние пакетной отрисовки с очередью спрайтов, записями кеша изображений и созданными атласами текстур. † |
| `image_id` | `SPRITEBATCH_U64` | Идентификатор изображения приложения для поиска кешированных пикселей, текстуры и размещения в атласе. † |
| `w` | `int` | Ширина исходного изображения в пикселях. † |
| `h` | `int` | Высота исходного изображения в пикселях. † |

**Тип результата LMX:** `spritebatch_sprite_t`.

```c
spritebatch_sprite_t spritebatch_fetch ( spritebatch_t * sb , SPRITEBATCH_U64 image_id , int w , int h )
```

Если совпадение с `image_id` найдено, идентификатор texture и UV-координаты ищутся и возвращаются в виде instance спрайта. Иногда это полезно для рендеринга спрайтов с помощью внешнего механизма, такого как Dear ImGui. Возвращаемый результат будет действителен до следующего вызова `spritebatch_defrag`.

**Нативный результат:** `spritebatch_sprite_t`.

**Форма вызова [`spritebatch_fetch`](../image.lm2#L76823):**

```lm2
image\sprite\cute_spritebatch\spritebatch_fetch(input_sb input_image_id input_w input_h)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cute_spritebatch.h:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_spritebatch.h&lang=ru#line-1022)

Источник: [cute_spritebatch.h:251](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_spritebatch.h#L251) · [cute_spritebatch.h:254](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_spritebatch.h#L254)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Спрайт (компьютерная графика)](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D1%80%D0%B0%D0%B9%D1%82_%28%D0%BA%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0%29) · [Репозиторий: cute_spritebatch](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_edf027e54d5ea7ce"></a>
## `spritebatch_flush`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sb` | `@spritebatch_t` | Состояние пакетной отрисовки с очередью спрайтов, записями кеша изображений и созданными атласами текстур. † |

**Тип результата LMX:** `int`.

```c
int spritebatch_flush ( spritebatch_t * sb )
```

Сортирует внутренние спрайты и очищает buffer, созданный `spritebatch_push`. Вызовет function `submit_batch_fn` для каждого пакета спрайтов и вернет их в виде array. Любой `image_id` в buffer `spritebatch_push`, который еще не имеет handle texture, будет запрашивать пиксели изображения через `get_pixels_fn` и запрашивать handle texture через `generate_texture_handle_fn`. Возвращает количество созданных и отправленных пакетов.

**Нативный результат:** `int`.

**Форма вызова [`spritebatch_flush`](../image.lm2#L76942):**

```lm2
image\sprite\cute_spritebatch\spritebatch_flush(input_sb)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cute_spritebatch.h:1321](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_spritebatch.h&lang=ru#line-1321)

Источник: [cute_spritebatch.h:259](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_spritebatch.h#L259) · [cute_spritebatch.h:264](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_spritebatch.h#L264)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Спрайт (компьютерная графика)](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D1%80%D0%B0%D0%B9%D1%82_%28%D0%BA%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0%29) · [Репозиторий: cute_spritebatch](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_a71dca423fcf2f97"></a>
## `spritebatch_init`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sb` | `@spritebatch_t` | Состояние пакетной отрисовки с очередью спрайтов, записями кеша изображений и созданными атласами текстур. † |
| `config` | `@spritebatch_config_t` | Настройки пакетной отрисовки с ограничениями текстур, политикой кеша и обработчиками отрисовки и ресурсов. † |
| `udata` | `@` | Контекст приложения, передаваемый настроенным обработчикам пакетной отрисовки. † |

**Тип результата LMX:** `int`.

```c
int spritebatch_init ( spritebatch_t * sb , spritebatch_config_t * config , void * udata )
```

**Нативный результат:** `int`.

**Форма вызова [`spritebatch_init`](../image.lm2#L76877):**

```lm2
image\sprite\cute_spritebatch\spritebatch_init(input_sb input_config input_udata)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cute_spritebatch.h:804](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_spritebatch.h&lang=ru#line-804)

Источник: [cute_spritebatch.h:279](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_spritebatch.h#L279)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Спрайт (компьютерная графика)](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D1%80%D0%B0%D0%B9%D1%82_%28%D0%BA%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0%29) · [Репозиторий: cute_spritebatch](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_65f09563ddaca1b9"></a>
## `spritebatch_invalidate`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sb` | `@spritebatch_t` | Состояние пакетной отрисовки с очередью спрайтов, записями кеша изображений и созданными атласами текстур. † |
| `image_id` | `SPRITEBATCH_U64` | Идентификатор изображения приложения для поиска кешированных пикселей, текстуры и размещения в атласе. † |

```c
void spritebatch_invalidate ( spritebatch_t * sb , SPRITEBATCH_U64 image_id )
```

Полезно для повторной загрузки пикселей в GPU. Делает недействительным внутренний cache для определенного спрайта. Если этот спрайт находится в атласе texture, весь атлас перекомпилируется. Если спрайт находится в одиночном buffer, воссоздается только отдельная texture. Возможно, вы захотите усилить `lonely_buffer_count_till_flush` в конфигурации `spritebatch_config_t`, если хотите часто делать спрайты недействительными — это может помочь предотвратить постоянное признание недействительными внутренних атласов и их перекомпиляцию, а вместо этого помещать ваши динамические texture в одиночный buffer.

**Нативный результат:** `void`.

**Форма вызова [`spritebatch_invalidate`](../image.lm2#L76804):**

```lm2
image\sprite\cute_spritebatch\spritebatch_invalidate(input_sb input_image_id)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cute_spritebatch.h:1837](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_spritebatch.h&lang=ru#line-1837)

Источник: [cute_spritebatch.h:242](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_spritebatch.h#L242) · [cute_spritebatch.h:249](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_spritebatch.h#L249)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Спрайт (компьютерная графика)](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D1%80%D0%B0%D0%B9%D1%82_%28%D0%BA%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0%29) · [Репозиторий: cute_spritebatch](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_30fa220f414eded9"></a>
## `spritebatch_prefetch`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sb` | `@spritebatch_t` | Состояние пакетной отрисовки с очередью спрайтов, записями кеша изображений и созданными атласами текстур. † |
| `image_id` | `SPRITEBATCH_U64` | Идентификатор изображения приложения для поиска кешированных пикселей, текстуры и размещения в атласе. † |
| `w` | `int` | Ширина исходного изображения в пикселях. † |
| `h` | `int` | Высота исходного изображения в пикселях. † |

```c
void spritebatch_prefetch ( spritebatch_t * sb , SPRITEBATCH_U64 image_id , int w , int h )
```

Гарантирует, что изображение, связанное с вашим уникальным `image_id`, загружается в пакет спрайтов. Эта function делает вид, что рисует спрайт, ссылающийся на `image_id`, но на самом деле вообще не рисует. Используйте эту function в качестве оптимизации для предварительной загрузки изображений, которые, как вы знаете, будут нарисованы очень скоро, например. выполнить предварительную выборку всех десяти изображений в одной анимации, как только она начнет воспроизводиться.

**Нативный результат:** `void`.

**Форма вызова [`spritebatch_prefetch`](../image.lm2#L76841):**

```lm2
image\sprite\cute_spritebatch\spritebatch_prefetch(input_sb input_image_id input_w input_h)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cute_spritebatch.h:1013](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_spritebatch.h&lang=ru#line-1013)

Источник: [cute_spritebatch.h:235](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_spritebatch.h#L235) · [cute_spritebatch.h:240](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_spritebatch.h#L240)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Спрайт (компьютерная графика)](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D1%80%D0%B0%D0%B9%D1%82_%28%D0%BA%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0%29) · [Репозиторий: cute_spritebatch](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_91dda54fc45d72ef"></a>
## `spritebatch_push`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sb` | `@spritebatch_t` | Состояние пакетной отрисовки с очередью спрайтов, записями кеша изображений и созданными атласами текстур. † |
| `sprite` | `spritebatch_sprite_t` | Экземпляр спрайта с идентификатором изображения, положением, преобразованием и данными сортировки. † |

```c
void spritebatch_push ( spritebatch_t * sb , spritebatch_sprite_t sprite )
```

Помещает спрайт во внутренний buffer. Никакой другой логики.

**Нативный результат:** `void`.

**Форма вызова [`spritebatch_push`](../image.lm2#L76910):**

```lm2
image\sprite\cute_spritebatch\spritebatch_push(input_sb input_sprite)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cute_spritebatch.h:983](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_spritebatch.h&lang=ru#line-983)

Источник: [cute_spritebatch.h:232](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_spritebatch.h#L232) · [cute_spritebatch.h:233](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_spritebatch.h#L233)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Спрайт (компьютерная графика)](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D1%80%D0%B0%D0%B9%D1%82_%28%D0%BA%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0%29) · [Репозиторий: cute_spritebatch](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_d9a2f8c667816cf8"></a>
## `spritebatch_register_premade_atlas`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sb` | `@spritebatch_t` | Состояние пакетной отрисовки с очередью спрайтов, записями кеша изображений и созданными атласами текстур. † |
| `texture_id` | `SPRITEBATCH_U64` | Дескриптор текстуры приложения, обозначающий уже созданный атлас. † |
| `w` | `int` | Полная ширина текстуры атласа в пикселях. † |
| `h` | `int` | Полная высота текстуры атласа в пикселях. † |
| `sprite_count` | `int` | Число описателей спрайтов в переданном массиве атласа. † |
| `sprites` | `@spritebatch_premade_sprite_t` | Массив соответствий идентификаторов изображений размерам спрайтов и границам текстурных координат в существующем атласе. † |

```c
void spritebatch_register_premade_atlas ( spritebatch_t * sb , SPRITEBATCH_U64 texture_id , int w , int h , int sprite_count , spritebatch_premade_sprite_t * sprites )
```

Регистрирует готовый атлас в дозаторе спрайтов. Эта function представлена ​​здесь в основном для удобства. Иногда у вас уже есть предварительно созданный атлас и вам нужен простой способ отрисовки всех спрайтов с помощью spritebatch.

С точки зрения производительности готовые атласы предоставляют еще один способ настройки производительности пакетной обработки.
Если вы заранее знаете, что лучше внедрить готовый атлас в пакет спрайтов вместо использования `spritebatch_push`, это может быть хорошим вариантом. Например, это имеет смысл для систем рендеринга текста, которые создают собственный атлас texture шрифтов. Понять влияние на производительность может оказаться намного проще, чем заполнять `spritebatch_push` множеством уникальных глифов, используемых вкратце.

**Нативный результат:** `void`.

**Форма вызова [`spritebatch_register_premade_atlas`](../image.lm2#L76863):**

```lm2
image\sprite\cute_spritebatch\spritebatch_register_premade_atlas(input_sb input_texture_id input_w input_h input_sprite_count input_sprites)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cute_spritebatch.h:990](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_spritebatch.h&lang=ru#line-990)

Источник: [cute_spritebatch.h:292](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_spritebatch.h#L292) · [cute_spritebatch.h:301](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_spritebatch.h#L301)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Спрайт (компьютерная графика)](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D1%80%D0%B0%D0%B9%D1%82_%28%D0%BA%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0%29) · [Репозиторий: cute_spritebatch](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_a4cd6d1af5ae1d8f"></a>
## `spritebatch_reset_function_ptrs`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sb` | `@spritebatch_t` | Состояние пакетной отрисовки с очередью спрайтов, записями кеша изображений и созданными атласами текстур. † |
| `batch_callback` | `@submit_batch_fn` | Обработчик передачи отсортированного набора спрайтов на отрисовку. † |
| `get_pixels_callback` | `@get_pixels_fn` | Обработчик получения исходных пикселей по идентификатору изображения. † |
| `generate_texture_callback` | `@generate_texture_handle_fn` | Обработчик создания текстуры приложения из переданных пикселей. † |
| `delete_texture_callback` | `@destroy_texture_handle_fn` | Обработчик освобождения дескриптора текстуры приложения. † |
| `sprites_sorter_callback` | `@sprites_sorter_fn` | Обработчик упорядочивания спрайтов очереди перед отправкой набора на отрисовку. † |

```c
void spritebatch_reset_function_ptrs ( spritebatch_t * sb , submit_batch_fn * batch_callback , get_pixels_fn * get_pixels_callback , generate_texture_handle_fn * generate_texture_callback , destroy_texture_handle_fn * delete_texture_callback , sprites_sorter_fn * sprites_sorter_callback )
```

Устанавливает все pointer function, первоначально определенные в структуре `config` при вызове `spritebatch_init`. Полезно, если DLL перезагружаются, заменяются местами и т. д.

**Нативный результат:** `void`.

**Форма вызова [`spritebatch_reset_function_ptrs`](../image.lm2#L76898):**

```lm2
image\sprite\cute_spritebatch\spritebatch_reset_function_ptrs(input_sb input_batch_callback input_get_pixels_callback input_generate_texture_callback input_delete_texture_callback input_sprites_sorter_callback)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cute_spritebatch.h:909](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_spritebatch.h&lang=ru#line-909)

Источник: [cute_spritebatch.h:345](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_spritebatch.h#L345) · [cute_spritebatch.h:347](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_spritebatch.h#L347)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Спрайт (компьютерная графика)](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D1%80%D0%B0%D0%B9%D1%82_%28%D0%BA%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0%29) · [Репозиторий: cute_spritebatch](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_ae053d8d071335f5"></a>
## `spritebatch_set_default_config`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `config` | `@spritebatch_config_t` | Целевая конфигурация для начальных настроек пакетной отрисовки и атласов. † |

```c
void spritebatch_set_default_config ( spritebatch_config_t * config )
```

Инициализирует набор хороших параметров по умолчанию. Пользователи по-прежнему должны установить четыре callback внутри `config`.

**Нативный результат:** `void`.

**Форма вызова [`spritebatch_set_default_config`](../image.lm2#L76920):**

```lm2
image\sprite\cute_spritebatch\spritebatch_set_default_config(input_config)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cute_spritebatch.h:918](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_spritebatch.h&lang=ru#line-918)

Источник: [cute_spritebatch.h:349](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_spritebatch.h#L349) · [cute_spritebatch.h:351](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_spritebatch.h#L351)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Спрайт (компьютерная графика)](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D1%80%D0%B0%D0%B9%D1%82_%28%D0%BA%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0%29) · [Репозиторий: cute_spritebatch](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_5465e17ef7c86d30"></a>
## `spritebatch_term`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sb` | `@spritebatch_t` | Состояние пакетной отрисовки с очередью спрайтов, записями кеша изображений и созданными атласами текстур. † |

```c
void spritebatch_term ( spritebatch_t * sb )
```

**Нативный результат:** `void`.

**Форма вызова [`spritebatch_term`](../image.lm2#L76957):**

```lm2
image\sprite\cute_spritebatch\spritebatch_term(input_sb)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cute_spritebatch.h:878](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_spritebatch.h&lang=ru#line-878)

Источник: [cute_spritebatch.h:280](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_spritebatch.h#L280)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Спрайт (компьютерная графика)](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D1%80%D0%B0%D0%B9%D1%82_%28%D0%BA%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0%29) · [Репозиторий: cute_spritebatch](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_14dc1957bc8d46f2"></a>
## `spritebatch_tick`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sb` | `@spritebatch_t` | Состояние пакетной отрисовки с очередью спрайтов, записями кеша изображений и созданными атласами текстур. † |

```c
void spritebatch_tick ( spritebatch_t * sb )
```

Увеличивает внутренние timestamp всех texture для использования в `spritebatch_defrag`.

**Нативный результат:** `void`.

**Форма вызова [`spritebatch_tick`](../image.lm2#L76963):**

```lm2
image\sprite\cute_spritebatch\spritebatch_tick(input_sb)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cute_spritebatch.h:1300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_spritebatch.h&lang=ru#line-1300)

Источник: [cute_spritebatch.h:256](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_spritebatch.h#L256) · [cute_spritebatch.h:257](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_spritebatch.h#L257)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Спрайт (компьютерная графика)](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D1%80%D0%B0%D0%B9%D1%82_%28%D0%BA%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0%29) · [Репозиторий: cute_spritebatch](https://github.com/RandyGaul/cute_headers)
