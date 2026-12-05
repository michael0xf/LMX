# Спрайты

Спрайты — библиотеки cute_aseprite и cute_spritebatch.

[Все группы операторов](../operators.ru.md)

Группа: `image\sprite`.

| Библиотека | Справка | Адаптеры | Каталог |
| --- | --- | --- | --- |
| cute_aseprite | [Справка](../../docs/core_catalog/bindings/bundles_extra_cute_aseprite.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/bundles_extra_cute_aseprite.lm3) | [Каталог](../../docs/core_catalog/catalog/bundles_extra_cute_aseprite.lmx) |
| cute_spritebatch | [Справка](../../docs/core_catalog/bindings/bundles_extra_cute_spritebatch.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/bundles_extra_cute_spritebatch.lm3) | [Каталог](../../docs/core_catalog/catalog/bundles_extra_cute_spritebatch.lmx) |

## Содержание

- [Упаковка прямоугольников](#purpose-packing)
- [Спрайты и анимация](#purpose-sprites)

<a id="purpose-packing"></a>
## Упаковка прямоугольников

- [`image\sprite\spritebatch_register_premade_atlas`](../../docs/core_catalog/catalog/bundles_extra_cute_spritebatch.lmx#L110)

<a id="purpose-sprites"></a>
## Спрайты и анимация

- [`image\sprite\cute_aseprite_free`](../../docs/core_catalog/catalog/bundles_extra_cute_aseprite.lmx#L51)
- [`image\sprite\cute_aseprite_load_from_file`](../../docs/core_catalog/catalog/bundles_extra_cute_aseprite.lmx#L52)
- [`image\sprite\cute_aseprite_load_from_memory`](../../docs/core_catalog/catalog/bundles_extra_cute_aseprite.lmx#L53)
- [`image\sprite\spritebatch_clear`](../../docs/core_catalog/catalog/bundles_extra_cute_spritebatch.lmx#L63)
- [`image\sprite\spritebatch_defrag`](../../docs/core_catalog/catalog/bundles_extra_cute_spritebatch.lmx#L64)
- [`image\sprite\spritebatch_fetch`](../../docs/core_catalog/catalog/bundles_extra_cute_spritebatch.lmx#L65)
- [`image\sprite\spritebatch_flush`](../../docs/core_catalog/catalog/bundles_extra_cute_spritebatch.lmx#L66)
- [`image\sprite\spritebatch_init`](../../docs/core_catalog/catalog/bundles_extra_cute_spritebatch.lmx#L67)
- [`image\sprite\spritebatch_invalidate`](../../docs/core_catalog/catalog/bundles_extra_cute_spritebatch.lmx#L92)
- [`image\sprite\spritebatch_prefetch`](../../docs/core_catalog/catalog/bundles_extra_cute_spritebatch.lmx#L108)
- [`image\sprite\spritebatch_push`](../../docs/core_catalog/catalog/bundles_extra_cute_spritebatch.lmx#L109)
- [`image\sprite\spritebatch_reset_function_ptrs`](../../docs/core_catalog/catalog/bundles_extra_cute_spritebatch.lmx#L111)
- [`image\sprite\spritebatch_set_default_config`](../../docs/core_catalog/catalog/bundles_extra_cute_spritebatch.lmx#L112)
- [`image\sprite\spritebatch_term`](../../docs/core_catalog/catalog/bundles_extra_cute_spritebatch.lmx#L114)
- [`image\sprite\spritebatch_tick`](../../docs/core_catalog/catalog/bundles_extra_cute_spritebatch.lmx#L115)

<a id="example-capi_b2567857a78fadec"></a>
### Пример: `image\sprite\cute_aseprite_load_from_file`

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
| `path` | Путь с завершающим нулём к отсутствующему файлу в изолированном каталоге примера, например `fixture/absent.aseprite`. |
| `mem_ctx` | `0` — Нулевой нативный контекст выделения памяти выбирает allocator по умолчанию. |

Условия примера:

- Используйте каталог, в котором указанный файл заведомо отсутствует. Не передавайте загрузчику повреждённую память: его парсер содержит проверки-утверждения.

В проверке примера ожидается: `1`.

[Пример и проверка результата](../../docs/core_catalog/bindings/bundles_extra_cute_aseprite.help.lmx)

<a id="example-capi_edf027e54d5ea7ce"></a>
### Пример: `image\sprite\spritebatch_flush`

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
| `sb` | Успешно инициализированный `spritebatch_t`: нет ожидающих входных спрайтов, выходных спрайтов в очереди и ранее сохранённых текстур. |

Условия примера:

- Вызовите `spritebatch_init` с корректной конфигурацией и живыми зарегистрированными синхронными callback. Для этого пустого примера callback вызываться не должны. После проверки завершите работу пакета.

В проверке примера ожидается: `0`.

[Пример и проверка результата](../../docs/core_catalog/bindings/bundles_extra_cute_spritebatch.help.lmx)

[Все группы операторов](../operators.ru.md)
