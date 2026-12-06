# Спрайты

Спрайты — библиотеки cute_aseprite и cute_spritebatch.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `image\sprite`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| cute_aseprite | [Справка](../../docs/core_catalog/bindings/bundles_extra_cute_aseprite.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L67680) | Загрузка Aseprite в объект ase_t с кадрами, слоями и пикселями. |
| cute_spritebatch | [Справка](../../docs/core_catalog/bindings/bundles_extra_cute_spritebatch.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L67722) | Учёт атласов текстур и пакетная отрисовка спрайтов через предоставленные приложением функции управления текстурами и отправки команд. |

## Содержание

- [Упаковка прямоугольников](#purpose-packing)
- [Спрайты и анимация](#purpose-sprites)

<a id="purpose-packing"></a>
## Упаковка прямоугольников

Атлас объединяет несколько изображений в одну текстуру. Готовый атлас можно зарегистрировать заранее; координаты каждого фрагмента затем используются при построении пакетов спрайтов.

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `sb` | Состояние построителя пакетов спрайтов. |
| `texture_id`, `w`, `h` | Идентификатор готовой текстуры атласа и её размеры. |
| `sprites`, `sprite_count` | Массив описаний спрайтов в атласе и число описаний. |

- [`image\sprite\spritebatch_register_premade_atlas`](../../docs/core_catalog/bindings/image.lm2#L67793)

  Registers a premade atlas into the sprite batcher. This function is provided here mostly for convenience. Sometimes you may already have a pre-created atlas and want a simple way to draw all sprites through spritebatch.

  **Форма вызова:**

  ```lm2
  image\sprite\cute_spritebatch\spritebatch_register_premade_atlas(sb := input_sb; texture_id := input_texture_id; w := input_w; h := input_h; sprite_count := input_sprite_count; sprites := input_sprites)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [cute_spritebatch.h:292](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_spritebatch.h#L292) · [cute_spritebatch.h:301](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_spritebatch.h#L301)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_spritebatch.md#method-capi_d9a2f8c667816cf8).

<a id="purpose-sprites"></a>
## Спрайты и анимация

Спрайты добавляются в очередь, после чего flush передаёт собранные пакеты на рисование. Данные Aseprite содержат кадры и слои исходной анимации; их время жизни связано с загруженным документом.

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `sb`, `config` | Построитель пакетов и его настройки. |
| `sprite`, `image_id`, `w`, `h` | Добавляемый спрайт, идентификатор его изображения и размеры. |
| `generate_texture_callback`, `delete_texture_callback`, `get_pixels_callback`, `batch_callback`, `sprites_sorter_callback`, `udata` | Обработчики создания/удаления текстур, получения пикселей, вывода пакета и сортировки; udata передаётся им как данные приложения. |
| `aseprite`, `memory`, `size`, `path`, `mem_ctx` | Документ Aseprite, его источник в памяти/файле и контекст выделения памяти. |

- [`image\sprite\cute_aseprite_free`](../../docs/core_catalog/bindings/image.lm2#L67713)

  **Форма вызова:**

  ```lm2
  image\sprite\cute_aseprite\cute_aseprite_free(aseprite := input_aseprite)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [cute_aseprite.h:109](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_aseprite.h#L109)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_aseprite.md#method-capi_eb71cc28916198ee).

- [`image\sprite\cute_aseprite_load_from_file`](../../docs/core_catalog/bindings/image.lm2#L67690)

  **Форма вызова:**

  ```lm2
  image\sprite\cute_aseprite\cute_aseprite_load_from_file(path := input_path; mem_ctx := input_mem_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [cute_aseprite.h:107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_aseprite.h#L107)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_aseprite.md#method-capi_b2567857a78fadec).

- [`image\sprite\cute_aseprite_load_from_memory`](../../docs/core_catalog/bindings/image.lm2#L67704)

  **Форма вызова:**

  ```lm2
  image\sprite\cute_aseprite\cute_aseprite_load_from_memory(memory := input_memory; size := input_size; mem_ctx := input_mem_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [cute_aseprite.h:108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_aseprite.h#L108)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_aseprite.md#method-capi_99b452c5565428c3).

- [`image\sprite\spritebatch_clear`](../../docs/core_catalog/bindings/image.lm2#L67882)

  Clears buffers from `spritebatch_flush` in case you need to bail on rendering for any reason, such as working with deferred contexts.

  **Форма вызова:**

  ```lm2
  image\sprite\cute_spritebatch\spritebatch_clear(sb := input_sb)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [cute_spritebatch.h:266](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_spritebatch.h#L266) · [cute_spritebatch.h:268](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_spritebatch.h#L268)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_spritebatch.md#method-capi_4ed153e8708e1d06).

- [`image\sprite\spritebatch_defrag`](../../docs/core_catalog/bindings/image.lm2#L67863)

  All textures created so far by `spritebatch_flush` will be considered as candidates for creating new internal texture atlases. Internal texture atlases compress images together inside of one texture to dramatically reduce draw calls. When an atlas is created, the most recently used `image_id` instances are prioritized, to ensure atlases are filled with images all drawn at the same time. As some textures cease to draw on screen, they "decay" over time. Once enough images in an atlas decay, the atlas is removed, and any "live" images in the atlas are used to create new atlases. Can be called every 1/N times `spritebatch_flush` is called.

  **Форма вызова:**

  ```lm2
  image\sprite\cute_spritebatch\spritebatch_defrag(sb := input_sb)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [cute_spritebatch.h:270](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_spritebatch.h#L270) · [cute_spritebatch.h:277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_spritebatch.h#L277)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_spritebatch.md#method-capi_fecf3aa8bb805184).

- [`image\sprite\spritebatch_fetch`](../../docs/core_catalog/bindings/image.lm2#L67753)

  If a match for `image_id` is found, the texture id and uv coordinates are looked up and returned as a sprite instance. This is sometimes useful to render sprites through an external mechanism, such as Dear ImGui. The return result will be valid until the next call to `spritebatch_defrag`.

  **Форма вызова:**

  ```lm2
  image\sprite\cute_spritebatch\spritebatch_fetch(sb := input_sb; image_id := input_image_id; w := input_w; h := input_h)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [cute_spritebatch.h:251](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_spritebatch.h#L251) · [cute_spritebatch.h:254](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_spritebatch.h#L254)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_spritebatch.md#method-capi_2192b2a42c554c8c).

- [`image\sprite\spritebatch_flush`](../../docs/core_catalog/bindings/image.lm2#L67872)

  Sorts the internal sprites and flushes the buffer built by `spritebatch_push`. Will call the `submit_batch_fn` function for each batch of sprites and return them as an array. Any `image_id` within the `spritebatch_push` buffer that do not yet have a texture handle will request pixels from the image via `get_pixels_fn` and request a texture handle via `generate_texture_handle_fn`. Returns the number of batches created and submitted.

  **Форма вызова:**

  ```lm2
  image\sprite\cute_spritebatch\spritebatch_flush(sb := input_sb)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [cute_spritebatch.h:259](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_spritebatch.h#L259) · [cute_spritebatch.h:264](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_spritebatch.h#L264)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_spritebatch.md#method-capi_edf027e54d5ea7ce).

- [`image\sprite\spritebatch_init`](../../docs/core_catalog/bindings/image.lm2#L67819)

  **Форма вызова:**

  ```lm2
  image\sprite\cute_spritebatch\spritebatch_init(sb := input_sb; config := input_config; udata := input_udata)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [cute_spritebatch.h:279](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_spritebatch.h#L279)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_spritebatch.md#method-capi_a71dca423fcf2f97).

- [`image\sprite\spritebatch_invalidate`](../../docs/core_catalog/bindings/image.lm2#L67734)

  Useful for re-uploading pixels to the GPU. Invalidates the internal cache for a specific sprite. If this sprite resides in a texture atlas the entire atlas is recompiled. If the sprite resides in the lonely buffer only the individual texture gets recreated. You may want to beef up `lonely_buffer_count_till_flush` in the config `spritebatch_config_t` if you want to invalidate sprites often -- this can help prevent constantly invalidating internal atlases and recompiling them, and instead get your dynamic textures into the lonely buffer.

  **Форма вызова:**

  ```lm2
  image\sprite\cute_spritebatch\spritebatch_invalidate(sb := input_sb; image_id := input_image_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [cute_spritebatch.h:242](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_spritebatch.h#L242) · [cute_spritebatch.h:249](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_spritebatch.h#L249)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_spritebatch.md#method-capi_65f09563ddaca1b9).

- [`image\sprite\spritebatch_prefetch`](../../docs/core_catalog/bindings/image.lm2#L67771)

  Ensures the image associated with your unique `image_id` is loaded up into spritebatch. This function pretends to draw a sprite referencing `image_id` but doesn't actually do any drawing at all. Use this function as an optimization to pre-load images you know will be drawn very soon, e.g. prefetch all ten images within a single animation just as it starts playing.

  **Форма вызова:**

  ```lm2
  image\sprite\cute_spritebatch\spritebatch_prefetch(sb := input_sb; image_id := input_image_id; w := input_w; h := input_h)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [cute_spritebatch.h:235](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_spritebatch.h#L235) · [cute_spritebatch.h:240](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_spritebatch.h#L240)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_spritebatch.md#method-capi_30fa220f414eded9).

- [`image\sprite\spritebatch_push`](../../docs/core_catalog/bindings/image.lm2#L67805)

  Pushes a sprite onto an internal buffer. Does no other logic.

  **Форма вызова:**

  ```lm2
  image\sprite\cute_spritebatch\spritebatch_push(sb := input_sb; sprite := input_sprite)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [cute_spritebatch.h:232](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_spritebatch.h#L232) · [cute_spritebatch.h:233](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_spritebatch.h#L233)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_spritebatch.md#method-capi_91dda54fc45d72ef).

- [`image\sprite\spritebatch_reset_function_ptrs`](../../docs/core_catalog/bindings/image.lm2#L67840)

  Sets all function pointers originally defined in the `config` struct when calling `spritebatch_init`. Useful if DLL's are reloaded, or swapped, etc.

  **Форма вызова:**

  ```lm2
  image\sprite\cute_spritebatch\spritebatch_reset_function_ptrs(sb := input_sb; batch_callback := input_batch_callback; get_pixels_callback := input_get_pixels_callback; generate_texture_callback := input_generate_texture_callback; delete_texture_callback := input_delete_texture_callback; sprites_sorter_callback := input_sprites_sorter_callback)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [cute_spritebatch.h:345](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_spritebatch.h#L345) · [cute_spritebatch.h:347](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_spritebatch.h#L347)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_spritebatch.md#method-capi_a4cd6d1af5ae1d8f).

- [`image\sprite\spritebatch_set_default_config`](../../docs/core_catalog/bindings/image.lm2#L67850)

  Initializes a set of good default paramaters. The users must still set the four callbacks inside of `config`.

  **Форма вызова:**

  ```lm2
  image\sprite\cute_spritebatch\spritebatch_set_default_config(config := input_config)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [cute_spritebatch.h:349](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_spritebatch.h#L349) · [cute_spritebatch.h:351](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_spritebatch.h#L351)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_spritebatch.md#method-capi_ae053d8d071335f5).

- [`image\sprite\spritebatch_term`](../../docs/core_catalog/bindings/image.lm2#L67887)

  **Форма вызова:**

  ```lm2
  image\sprite\cute_spritebatch\spritebatch_term(sb := input_sb)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [cute_spritebatch.h:280](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_spritebatch.h#L280)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_spritebatch.md#method-capi_5465e17ef7c86d30).

- [`image\sprite\spritebatch_tick`](../../docs/core_catalog/bindings/image.lm2#L67893)

  Increments internal timestamps on all textures, for use in `spritebatch_defrag`.

  **Форма вызова:**

  ```lm2
  image\sprite\cute_spritebatch\spritebatch_tick(sb := input_sb)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [cute_spritebatch.h:256](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_spritebatch.h#L256) · [cute_spritebatch.h:257](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_spritebatch.h#L257)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_spritebatch.md#method-capi_14dc1957bc8d46f2).

<a id="example-capi_b2567857a78fadec"></a>
### Шаблон вызова: `image\sprite\cute_aseprite_load_from_file`

Проверка, что загрузка заведомо отсутствующего файла возвращает нулевой нативный указатель на документ.

Для этого вызова вызывающий код подготавливает значения DATA, описанные ниже. Шаблон использует уже созданные нативные ресурсы и буферы; их время жизни охватывает вызов.

```lm2
Examples:
    usage:
        c.lmx_bundles_extra_cute_aseprite_readonly_char_c40be75f2c: path
        @: mem_ctx
        return: @c.ase_t
        run:
            return: image\sprite\cute_aseprite_load_from_file(path := path; mem_ctx := mem_ctx)
```

Нативные входы этого примера:

| Аргумент | Значение и смысл |
| --- | --- |
| `path` | A zero-terminated path absent from an isolated fixture directory, for example fixture/absent.aseprite. |
| `mem_ctx` | `0` — Native null allocation context using the default allocator. |

Условия этого примера:

- Use a fixture directory where the named file is known not to exist; do not feed malformed memory to this loader because its parser contains assertions.

Проверка ожидает нативный результат: `NULL`.

[Пример LMX](../../docs/core_catalog/bindings/bundles_extra_cute_aseprite.help.lm2#L51) · [Проверка LMX](../../docs/core_catalog/bindings/bundles_extra_cute_aseprite.help.lm2#L65)

Статус исполнения проверок: `NOT_RUN`.

<a id="example-capi_edf027e54d5ea7ce"></a>
### Шаблон вызова: `image\sprite\spritebatch_flush`

Отправка пустого инициализированного набора и проверка отсутствия выданных пакетов.

Для этого вызова вызывающий код подготавливает значения DATA, описанные ниже. Шаблон использует уже созданные нативные ресурсы и буферы; их время жизни охватывает вызов.

```lm2
Examples:
    usage:
        @c.spritebatch_t: sb
        return: int
        run:
            return: image\sprite\spritebatch_flush(sb := sb)
```

Нативные входы этого примера:

| Аргумент | Значение и смысл |
| --- | --- |
| `sb` | A successfully initialized spritebatch_t with zero pending input sprites, zero queued output sprites and no previously retained textures. |

Условия этого примера:

- Use spritebatch_init with a valid configuration and live synchronous callback registrations; no callback should run for this empty fixture. Terminate the batch after the test.

Проверка ожидает нативный результат: `0`.

Проверка наблюдает результат и выходные данные:

| Наблюдение | Ожидается |
| --- | --- |
| Read the actual number of batch_callback invocations during this operation. | `0` |

[Пример LMX](../../docs/core_catalog/bindings/bundles_extra_cute_spritebatch.help.lm2#L51) · [Проверка LMX](../../docs/core_catalog/bindings/bundles_extra_cute_spritebatch.help.lm2#L70)

Статус исполнения проверок: `NOT_RUN`.
