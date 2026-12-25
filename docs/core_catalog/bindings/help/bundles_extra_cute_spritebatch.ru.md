# bundles_extra:cute_spritebatch — справка по методам

Закреплённая версия исходников: `1.08`. Лицензия: zlib (выбранный вариант; вариант с передачей в общественное достояние также сохранён).

<a id="example"></a>
## Пример на LMX · `spritebatch_flush`

Очередь спрайтов создана, но за кадр в неё не попало ни одного изображения. Завершим накопление команд рисования.

```lm2
FlushEmptyBatch:
    batch :@image.sprite\cute_spritebatch\spritebatch_t
    return: int
    run:
        return: image.sprite\cute_spritebatch\spritebatch_flush(batch)
```

Число отправленных групп равно 0. Для пустой очереди обработчик рисования не вызывается.

[`spritebatch_flush`](#method-capi_edf027e54d5ea7ce)

## Практические примеры

- [Собрать три спрайта с общей текстурой](#scenario-more_systems_spritebatch_reuse)

## Примеры вызовов

[`spritebatch_register_premade_atlas`](#worked-capi_d9a2f8c667816cf8) · [`spritebatch_tick`](#worked-capi_14dc1957bc8d46f2)

## Как читать справку

В форме вызова `input_` обозначает значение из таблицы аргументов. До вызова подготовьте объекты и буферы. Сохраняйте их, пока библиотека ими пользуется.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени и типу аргумента с учётом того, что делает функция. Ссылки на исходники приведены под её описанием.

<a id="method-capi_4ed153e8708e1d06"></a>
## `spritebatch_clear`

Очищает buffer из `spritebatch_flush` на тот случай, если вам нужно отказаться от рендеринга по какой-либо причине, например, при работе с отложенными context.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sb` | `@spritebatch_t` | Состояние пакетной отрисовки с очередью спрайтов, записями кеша изображений и созданными атласами текстур. † |

```c
void spritebatch_clear ( spritebatch_t * sb )
```

**Нативный результат:** `void`.

**Форма вызова [`spritebatch_clear`](../image.lm2#L73627):**

```lm2
image.sprite\cute_spritebatch\spritebatch_clear(input_sb)
```

**Реализация в заголовке:** [cute_spritebatch.h:1416](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_spritebatch.h&lang=ru#line-1416) · [LMX adapter: image.lm2:73620](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-73620)

Источник: [cute_spritebatch.h:266](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_spritebatch.h&lang=ru#line-266) · [LMX adapter: image.lm2:73620](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-73620) · [cute_spritebatch.h:268](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_spritebatch.h&lang=ru#line-268) · [LMX adapter: image.lm2:73620](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-73620)

[По теме: Как sprites образуют движущуюся сцену и рисуются через batching](../../../../html/read.html?doc=html/reading/sprites.ru.md&lang=ru)


<a id="method-capi_fecf3aa8bb805184"></a>
## `spritebatch_defrag`

Все texture, созданные на данный момент `spritebatch_flush`, будут рассматриваться как кандидаты для создания новых внутренних атласов texture. Внутренние атласы texture сжимают изображения внутри одной texture, что значительно сокращает количество вызовов отрисовки. При создании атласа приоритет отдается последним использованным instance `image_id`, чтобы обеспечить заполнение атласов изображениями, нарисованными одновременно.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sb` | `@spritebatch_t` | Состояние пакетной отрисовки с очередью спрайтов, записями кеша изображений и созданными атласами текстур. † |

**Тип результата LMX:** `int`.

```c
int spritebatch_defrag ( spritebatch_t * sb )
```

**Нативный результат:** `int`.

**Форма вызова [`spritebatch_defrag`](../image.lm2#L73606):**

```lm2
image.sprite\cute_spritebatch\spritebatch_defrag(input_sb)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Все texture, созданные на данный момент `spritebatch_flush`, будут рассматриваться как кандидаты для создания новых внутренних атласов texture. Внутренние атласы texture сжимают изображения внутри одной texture, что значительно сокращает количество вызовов отрисовки. При создании атласа приоритет отдается последним использованным instance `image_id`, чтобы обеспечить заполнение атласов изображениями, нарисованными одновременно.

Поскольку некоторые texture перестают прорисовываться на экране, они со временем "decay". Как только достаточное количество изображений в атласе распадается, атлас удаляется, а любые изображения "live" в атласе используются для создания новых атласов. Может вызываться каждый 1/N раз, когда вызывается `spritebatch_flush`.

</details>

**Реализация в заголовке:** [cute_spritebatch.h:1865](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_spritebatch.h&lang=ru#line-1865) · [LMX adapter: image.lm2:73597](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-73597)

Источник: [cute_spritebatch.h:270](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_spritebatch.h&lang=ru#line-270) · [LMX adapter: image.lm2:73597](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-73597) · [cute_spritebatch.h:277](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_spritebatch.h&lang=ru#line-277) · [LMX adapter: image.lm2:73597](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-73597)

[По теме: Как sprites образуют движущуюся сцену и рисуются через batching](../../../../html/read.html?doc=html/reading/sprites.ru.md&lang=ru)


<a id="method-capi_2192b2a42c554c8c"></a>
## `spritebatch_fetch`

Если совпадение с `image_id` найдено, идентификатор texture и UV-координаты ищутся и возвращаются в виде instance спрайта. Иногда это полезно для рендеринга спрайтов с помощью внешнего механизма, такого как Dear ImGui. Возвращаемый результат будет действителен до следующего вызова `spritebatch_defrag`.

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

**Нативный результат:** `spritebatch_sprite_t`.

**Форма вызова [`spritebatch_fetch`](../image.lm2#L73487):**

```lm2
image.sprite\cute_spritebatch\spritebatch_fetch(input_sb input_image_id input_w input_h)
```

**Реализация в заголовке:** [cute_spritebatch.h:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_spritebatch.h&lang=ru#line-1022) · [LMX adapter: image.lm2:73472](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-73472)

Источник: [cute_spritebatch.h:251](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_spritebatch.h&lang=ru#line-251) · [LMX adapter: image.lm2:73472](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-73472) · [cute_spritebatch.h:254](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_spritebatch.h&lang=ru#line-254) · [LMX adapter: image.lm2:73472](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-73472)

[По теме: Как sprites образуют движущуюся сцену и рисуются через batching](../../../../html/read.html?doc=html/reading/sprites.ru.md&lang=ru)


<a id="method-capi_edf027e54d5ea7ce"></a>
## `spritebatch_flush`

Сортирует внутренние спрайты и очищает buffer, созданный `spritebatch_push`. Вызовет function `submit_batch_fn` для каждого пакета спрайтов и вернет их в виде array. Любой `image_id` в buffer `spritebatch_push`, который еще не имеет handle texture, будет запрашивать пиксели изображения через `get_pixels_fn` и запрашивать handle texture через `generate_texture_handle_fn`. Возвращает количество созданных и отправленных пакетов.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sb` | `@spritebatch_t` | Состояние пакетной отрисовки с очередью спрайтов, записями кеша изображений и созданными атласами текстур. † |

**Тип результата LMX:** `int`.

```c
int spritebatch_flush ( spritebatch_t * sb )
```

**Нативный результат:** `int`.

**Форма вызова [`spritebatch_flush`](../image.lm2#L73616):**

```lm2
image.sprite\cute_spritebatch\spritebatch_flush(input_sb)
```

**Реализация в заголовке:** [cute_spritebatch.h:1321](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_spritebatch.h&lang=ru#line-1321) · [LMX adapter: image.lm2:73597](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-73597)

Источник: [cute_spritebatch.h:259](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_spritebatch.h&lang=ru#line-259) · [LMX adapter: image.lm2:73597](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-73597) · [cute_spritebatch.h:264](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_spritebatch.h&lang=ru#line-264) · [LMX adapter: image.lm2:73597](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-73597)

[По теме: Как sprites образуют движущуюся сцену и рисуются через batching](../../../../html/read.html?doc=html/reading/sprites.ru.md&lang=ru)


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

**Форма вызова [`spritebatch_init`](../image.lm2#L73544):**

```lm2
image.sprite\cute_spritebatch\spritebatch_init(input_sb input_config input_udata)
```

**Реализация в заголовке:** [cute_spritebatch.h:804](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_spritebatch.h&lang=ru#line-804) · [LMX adapter: image.lm2:73533](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-73533)

Источник: [cute_spritebatch.h:279](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_spritebatch.h&lang=ru#line-279) · [LMX adapter: image.lm2:73533](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-73533)

[По теме: Как sprites образуют движущуюся сцену и рисуются через batching](../../../../html/read.html?doc=html/reading/sprites.ru.md&lang=ru)


<a id="method-capi_65f09563ddaca1b9"></a>
## `spritebatch_invalidate`

Полезно для повторной загрузки пикселей в GPU.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sb` | `@spritebatch_t` | Состояние пакетной отрисовки с очередью спрайтов, записями кеша изображений и созданными атласами текстур. † |
| `image_id` | `SPRITEBATCH_U64` | Идентификатор изображения приложения для поиска кешированных пикселей, текстуры и размещения в атласе. † |

```c
void spritebatch_invalidate ( spritebatch_t * sb , SPRITEBATCH_U64 image_id )
```

**Нативный результат:** `void`.

**Форма вызова [`spritebatch_invalidate`](../image.lm2#L73467):**

```lm2
image.sprite\cute_spritebatch\spritebatch_invalidate(input_sb input_image_id)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Полезно для повторной загрузки пикселей в GPU. Делает недействительным внутренний cache для определенного спрайта. Если этот спрайт находится в атласе texture, весь атлас перекомпилируется. Если спрайт находится в одиночном buffer, воссоздается только отдельная texture. Возможно, вы захотите усилить `lonely_buffer_count_till_flush` в конфигурации `spritebatch_config_t`, если хотите часто делать спрайты недействительными — это может помочь предотвратить постоянное признание недействительными внутренних атласов и их перекомпиляцию, а вместо этого помещать ваши динамические texture в одиночный buffer.

</details>

**Реализация в заголовке:** [cute_spritebatch.h:1837](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_spritebatch.h&lang=ru#line-1837) · [LMX adapter: image.lm2:73456](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-73456)

Источник: [cute_spritebatch.h:242](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_spritebatch.h&lang=ru#line-242) · [LMX adapter: image.lm2:73456](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-73456) · [cute_spritebatch.h:249](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_spritebatch.h&lang=ru#line-249) · [LMX adapter: image.lm2:73456](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-73456)

[По теме: Как sprites образуют движущуюся сцену и рисуются через batching](../../../../html/read.html?doc=html/reading/sprites.ru.md&lang=ru)


<a id="method-capi_30fa220f414eded9"></a>
## `spritebatch_prefetch`

Гарантирует, что изображение, связанное с вашим уникальным `image_id`, загружается в пакет спрайтов. Эта function делает вид, что рисует спрайт, ссылающийся на `image_id`, но на самом деле вообще не рисует. Используйте эту function в качестве оптимизации для предварительной загрузки изображений, которые, как вы знаете, будут нарисованы очень скоро, например. выполнить предварительную выборку всех десяти изображений в одной анимации, как только она начнет воспроизводиться.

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

**Нативный результат:** `void`.

**Форма вызова [`spritebatch_prefetch`](../image.lm2#L73506):**

```lm2
image.sprite\cute_spritebatch\spritebatch_prefetch(input_sb input_image_id input_w input_h)
```

**Реализация в заголовке:** [cute_spritebatch.h:1013](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_spritebatch.h&lang=ru#line-1013) · [LMX adapter: image.lm2:73491](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-73491)

Источник: [cute_spritebatch.h:235](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_spritebatch.h&lang=ru#line-235) · [LMX adapter: image.lm2:73491](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-73491) · [cute_spritebatch.h:240](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_spritebatch.h&lang=ru#line-240) · [LMX adapter: image.lm2:73491](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-73491)

[По теме: Как sprites образуют движущуюся сцену и рисуются через batching](../../../../html/read.html?doc=html/reading/sprites.ru.md&lang=ru)


<a id="method-capi_91dda54fc45d72ef"></a>
## `spritebatch_push`

Помещает спрайт во внутренний buffer. Никакой другой логики.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sb` | `@spritebatch_t` | Состояние пакетной отрисовки с очередью спрайтов, записями кеша изображений и созданными атласами текстур. † |
| `sprite` | `spritebatch_sprite_t` | Экземпляр спрайта с идентификатором изображения, положением, преобразованием и данными сортировки. † |

```c
void spritebatch_push ( spritebatch_t * sb , spritebatch_sprite_t sprite )
```

**Нативный результат:** `void`.

**Форма вызова [`spritebatch_push`](../image.lm2#L73581):**

```lm2
image.sprite\cute_spritebatch\spritebatch_push(input_sb input_sprite)
```

**Реализация в заголовке:** [cute_spritebatch.h:983](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_spritebatch.h&lang=ru#line-983) · [LMX adapter: image.lm2:73572](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-73572)

Источник: [cute_spritebatch.h:232](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_spritebatch.h&lang=ru#line-232) · [LMX adapter: image.lm2:73572](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-73572) · [cute_spritebatch.h:233](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_spritebatch.h&lang=ru#line-233) · [LMX adapter: image.lm2:73572](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-73572)

[По теме: Как sprites образуют движущуюся сцену и рисуются через batching](../../../../html/read.html?doc=html/reading/sprites.ru.md&lang=ru)


<a id="method-capi_d9a2f8c667816cf8"></a>
## `spritebatch_register_premade_atlas`

Регистрирует готовый атлас в дозаторе спрайтов. Эта function представлена ​​здесь в основном для удобства. Иногда у вас уже есть предварительно созданный атлас и вам нужен простой способ отрисовки всех спрайтов с помощью spritebatch.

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

**Нативный результат:** `void`.

**Форма вызова [`spritebatch_register_premade_atlas`](../image.lm2#L73528):**

```lm2
image.sprite\cute_spritebatch\spritebatch_register_premade_atlas(input_sb input_texture_id input_w input_h input_sprite_count input_sprites)
```

<a id="worked-capi_d9a2f8c667816cf8"></a>
**Пример на LMX · `spritebatch_register_premade_atlas`**

Посчитаем вызовы `spritebatch_register_premade_atlas` при обработке очередного элемента.

```lm2
if: hasItem
    image.sprite\cute_spritebatch\spritebatch_register_premade_atlas(sb texture_id w h sprite_count sprites)
    calls += 1
```

Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

<details>
<summary>Подробности из документации библиотеки</summary>

С точки зрения производительности готовые атласы предоставляют еще один способ настройки производительности пакетной обработки.
Если вы заранее знаете, что лучше внедрить готовый атлас в пакет спрайтов вместо использования `spritebatch_push`, это может быть хорошим вариантом. Например, это имеет смысл для систем рендеринга текста, которые создают собственный атлас texture шрифтов. Понять влияние на производительность может оказаться намного проще, чем заполнять `spritebatch_push` множеством уникальных глифов, используемых вкратце.

</details>

**Реализация в заголовке:** [cute_spritebatch.h:990](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_spritebatch.h&lang=ru#line-990) · [LMX adapter: image.lm2:73511](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-73511)

Источник: [cute_spritebatch.h:292](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_spritebatch.h&lang=ru#line-292) · [LMX adapter: image.lm2:73511](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-73511) · [cute_spritebatch.h:301](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_spritebatch.h&lang=ru#line-301) · [LMX adapter: image.lm2:73511](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-73511)

[По теме: Как sprites образуют движущуюся сцену и рисуются через batching](../../../../html/read.html?doc=html/reading/sprites.ru.md&lang=ru)


<a id="method-capi_a4cd6d1af5ae1d8f"></a>
## `spritebatch_reset_function_ptrs`

Устанавливает все pointer function, первоначально определенные в структуре `config` при вызове `spritebatch_init`. Полезно, если DLL перезагружаются, заменяются местами и т. д.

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

**Нативный результат:** `void`.

**Форма вызова [`spritebatch_reset_function_ptrs`](../image.lm2#L73567):**

```lm2
image.sprite\cute_spritebatch\spritebatch_reset_function_ptrs(input_sb input_batch_callback input_get_pixels_callback input_generate_texture_callback input_delete_texture_callback input_sprites_sorter_callback)
```

**Реализация в заголовке:** [cute_spritebatch.h:909](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_spritebatch.h&lang=ru#line-909) · [LMX adapter: image.lm2:73549](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-73549)

Источник: [cute_spritebatch.h:345](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_spritebatch.h&lang=ru#line-345) · [LMX adapter: image.lm2:73549](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-73549) · [cute_spritebatch.h:347](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_spritebatch.h&lang=ru#line-347) · [LMX adapter: image.lm2:73549](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-73549)

[По теме: Как sprites образуют движущуюся сцену и рисуются через batching](../../../../html/read.html?doc=html/reading/sprites.ru.md&lang=ru)


<a id="method-capi_ae053d8d071335f5"></a>
## `spritebatch_set_default_config`

Инициализирует набор хороших параметров по умолчанию. Пользователи по-прежнему должны установить четыре callback внутри `config`.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `config` | `@spritebatch_config_t` | Целевая конфигурация для начальных настроек пакетной отрисовки и атласов. † |

```c
void spritebatch_set_default_config ( spritebatch_config_t * config )
```

**Нативный результат:** `void`.

**Форма вызова [`spritebatch_set_default_config`](../image.lm2#L73592):**

```lm2
image.sprite\cute_spritebatch\spritebatch_set_default_config(input_config)
```

**Реализация в заголовке:** [cute_spritebatch.h:918](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_spritebatch.h&lang=ru#line-918) · [LMX adapter: image.lm2:73586](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-73586)

Источник: [cute_spritebatch.h:349](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_spritebatch.h&lang=ru#line-349) · [LMX adapter: image.lm2:73586](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-73586) · [cute_spritebatch.h:351](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_spritebatch.h&lang=ru#line-351) · [LMX adapter: image.lm2:73586](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-73586)

[По теме: Как sprites образуют движущуюся сцену и рисуются через batching](../../../../html/read.html?doc=html/reading/sprites.ru.md&lang=ru)

<a id="scenario-more_systems_spritebatch_reuse"></a>
**Собрать три спрайта с общей текстурой**

Отправим в пакет три экземпляра изображения 2 × 2. Обратные вызовы предоставляют пиксели и учитывают создание, отправку и удаление текстур без графического устройства.

```lm3
include: "../bindings/image.lm2"
include: "../bindings/standard.lm2"
include: "../bindings/extensions/bundles_extra_cute_spritebatch.lm2"

MoreSystemsSpritebatchReuse:
    return: int
    run:
        config :image.sprite\cute_spritebatch\spritebatch_config_t
        batch :image.sprite\cute_spritebatch\spritebatch_t
        sprite :image.sprite\cute_spritebatch\spritebatch_sprite_t
        bundles_extra_cute_spritebatch.Counters: state
        standard.memset(@sprite 0 sizeof(sprite))
        standard.memset(@state 0 sizeof(state))
        image.sprite\cute_spritebatch\spritebatch_set_default_config(@config)
        bundles_extra_cute_spritebatch.configureCallbacks(@config)
        standard.assert(image.sprite\cute_spritebatch\spritebatch_init(@batch @config @state) = 0)
        sprite\image_id := 7
        sprite\w := 2
        sprite\h := 2
        i :int 0
        while: i < 3
            image.sprite\cute_spritebatch\spritebatch_push(@batch sprite)
            i += 1
        image.sprite\cute_spritebatch\spritebatch_flush(@batch)
        standard.assert(state\submitted = 3 && state\created = 1)
        image.sprite\cute_spritebatch\spritebatch_term(@batch)
        standard.assert(state\freed = 1)
        standard.puts("sprites submitted = 3; textures created/freed = 1/1")
        return: 0
```

Отправлены все три спрайта, но текстура создана один раз. Завершение пакета освобождает этот единственный ресурс.

[Прототип C99](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_spritebatch_reuse.c&lang=ru&ref=main#line-1) · [Пример LMX](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_spritebatch_reuse.lm3&lang=ru&ref=main#line-1)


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

**Форма вызова [`spritebatch_term`](../image.lm2#L73633):**

```lm2
image.sprite\cute_spritebatch\spritebatch_term(input_sb)
```

**Реализация в заголовке:** [cute_spritebatch.h:878](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_spritebatch.h&lang=ru#line-878) · [LMX adapter: image.lm2:73620](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-73620)

Источник: [cute_spritebatch.h:280](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_spritebatch.h&lang=ru#line-280) · [LMX adapter: image.lm2:73620](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-73620)

[По теме: Как sprites образуют движущуюся сцену и рисуются через batching](../../../../html/read.html?doc=html/reading/sprites.ru.md&lang=ru)


<a id="method-capi_14dc1957bc8d46f2"></a>
## `spritebatch_tick`

Увеличивает внутренние timestamp всех texture для использования в `spritebatch_defrag`.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sb` | `@spritebatch_t` | Состояние пакетной отрисовки с очередью спрайтов, записями кеша изображений и созданными атласами текстур. † |

```c
void spritebatch_tick ( spritebatch_t * sb )
```

**Нативный результат:** `void`.

**Форма вызова [`spritebatch_tick`](../image.lm2#L73640):**

```lm2
image.sprite\cute_spritebatch\spritebatch_tick(input_sb)
```

<a id="worked-capi_14dc1957bc8d46f2"></a>
**Пример на LMX · `spritebatch_tick`**

Посчитаем вызовы `spritebatch_tick` при обработке очередного элемента.

```lm2
if: hasItem
    image.sprite\cute_spritebatch\spritebatch_tick(sb)
    calls += 1
```

Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

**Реализация в заголовке:** [cute_spritebatch.h:1300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_spritebatch.h&lang=ru#line-1300) · [LMX adapter: image.lm2:73620](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-73620)

Источник: [cute_spritebatch.h:256](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_spritebatch.h&lang=ru#line-256) · [LMX adapter: image.lm2:73620](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-73620) · [cute_spritebatch.h:257](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_spritebatch.h&lang=ru#line-257) · [LMX adapter: image.lm2:73620](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-73620)

[По теме: Как sprites образуют движущуюся сцену и рисуются через batching](../../../../html/read.html?doc=html/reading/sprites.ru.md&lang=ru)
