# Спрайты

[Все группы операторов](../operators.ru.md)

Группа: `image\sprite`.

## Библиотеки

- [cute_aseprite](#library-bundles-extra-cute-aseprite)
- [cute_spritebatch](#library-bundles-extra-cute-spritebatch)

<a id="library-bundles-extra-cute-aseprite"></a>
## cute_aseprite

Загрузка Aseprite в объект ase_t с кадрами, слоями и пикселями. Успешно загруженный документ освобождается через cute_aseprite_free.

[Справка библиотеки](../../docs/core_catalog/bindings/bundles_extra_cute_aseprite.help.lmx) · [Адаптеры LMX](../../docs/core_catalog/bindings/bundles_extra_cute_aseprite.lm3) · [Каталог операций](../../docs/core_catalog/catalog/bundles_extra_cute_aseprite.lmx)

### Пример

Проверка, что заведомо отсутствующий файл даёт нулевой C-указатель документа.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_bundles_extra_cute_aseprite\capi_b2567857a78fadec(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `path` | A zero-terminated path absent from an isolated fixture directory, for example fixture/absent.aseprite. |
| `mem_ctx` | `0` — Native null allocation context using the default allocator. |

Условия примера:

- Use a fixture directory where the named file is known not to exist; do not feed malformed memory to this loader because its parser contains assertions.

Ожидаемое значение в проверке примера: `1`.

[Пример, проверка результата и источники](../../docs/core_catalog/bindings/bundles_extra_cute_aseprite.help.lmx)

### Операции

В первом столбце указан путь из каталога; сигнатура описывает интерфейс C.

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`image\sprite\cute_aseprite_free`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_aseprite.h#L109) | `void cute_aseprite_free ( ase_t * aseprite )` |
| [`image\sprite\cute_aseprite_load_from_file`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_aseprite.h#L107) | `ase_t * cute_aseprite_load_from_file ( const char * path , void * mem_ctx )` |
| [`image\sprite\cute_aseprite_load_from_memory`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_aseprite.h#L108) | `ase_t * cute_aseprite_load_from_memory ( const void * memory , int size , void * mem_ctx )` |

<a id="library-bundles-extra-cute-spritebatch"></a>
## cute_spritebatch

Учёт атласов текстур и пакетная отрисовка через callbacks текстур и отправки команд. GPU-ресурсами, представленными дескрипторами callbacks, владеет вызывающая система.

[Справка библиотеки](../../docs/core_catalog/bindings/bundles_extra_cute_spritebatch.help.lmx) · [Адаптеры LMX](../../docs/core_catalog/bindings/bundles_extra_cute_spritebatch.lm3) · [Каталог операций](../../docs/core_catalog/catalog/bundles_extra_cute_spritebatch.lmx)

### Пример

Отправка пустого инициализированного набора и проверка отсутствия выданных пакетов.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_bundles_extra_cute_spritebatch\capi_edf027e54d5ea7ce(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `sb` | A successfully initialized spritebatch\_t with zero pending input sprites, zero queued output sprites and no previously retained textures. |

Условия примера:

- Use spritebatch\_init with a valid configuration and live synchronous callback registrations; no callback should run for this empty fixture. Terminate the batch after the test.

В проверке примера ожидается: `0`.

[Пример, проверка результата и источники](../../docs/core_catalog/bindings/bundles_extra_cute_spritebatch.help.lmx)

### Операции

В первом столбце указан путь из каталога; сигнатура описывает интерфейс C.

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`image\sprite\spritebatch_clear`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_spritebatch.h#L268) | `void spritebatch_clear ( spritebatch_t * sb )` |
| [`image\sprite\spritebatch_defrag`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_spritebatch.h#L277) | `int spritebatch_defrag ( spritebatch_t * sb )` |
| [`image\sprite\spritebatch_fetch`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_spritebatch.h#L254) | `spritebatch_sprite_t spritebatch_fetch ( spritebatch_t * sb , SPRITEBATCH_U64 image_id , int w , int h )` |
| [`image\sprite\spritebatch_flush`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_spritebatch.h#L264) | `int spritebatch_flush ( spritebatch_t * sb )` |
| [`image\sprite\spritebatch_init`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_spritebatch.h#L279) | `int spritebatch_init ( spritebatch_t * sb , spritebatch_config_t * config , void * udata )` |
| [`image\sprite\spritebatch_invalidate`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_spritebatch.h#L249) | `void spritebatch_invalidate ( spritebatch_t * sb , SPRITEBATCH_U64 image_id )` |
| [`image\sprite\spritebatch_prefetch`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_spritebatch.h#L240) | `void spritebatch_prefetch ( spritebatch_t * sb , SPRITEBATCH_U64 image_id , int w , int h )` |
| [`image\sprite\spritebatch_push`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_spritebatch.h#L233) | `void spritebatch_push ( spritebatch_t * sb , spritebatch_sprite_t sprite )` |
| [`image\sprite\spritebatch_register_premade_atlas`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_spritebatch.h#L301) | `void spritebatch_register_premade_atlas ( spritebatch_t * sb , SPRITEBATCH_U64 texture_id , int w , int h , int sprite_count , spritebatch_premade_sprite_t * sprites )` |
| [`image\sprite\spritebatch_reset_function_ptrs`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_spritebatch.h#L347) | `void spritebatch_reset_function_ptrs ( spritebatch_t * sb , submit_batch_fn * batch_callback , get_pixels_fn * get_pixels_callback , generate_texture_handle_fn * generate_texture_callback , destroy_texture_handle_fn * delete_texture_callback , sprites_sorter_fn * sprites_sorter_callback )` |
| [`image\sprite\spritebatch_set_default_config`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_spritebatch.h#L351) | `void spritebatch_set_default_config ( spritebatch_config_t * config )` |
| [`image\sprite\spritebatch_term`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_spritebatch.h#L280) | `void spritebatch_term ( spritebatch_t * sb )` |
| [`image\sprite\spritebatch_tick`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_spritebatch.h#L257) | `void spritebatch_tick ( spritebatch_t * sb )` |

[Все группы операторов](../operators.ru.md)
