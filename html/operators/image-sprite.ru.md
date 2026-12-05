# Спрайты

Спрайты — библиотеки cute_aseprite и cute_spritebatch.

[Все группы операторов](../operators.ru.md)

Группа: `image\sprite`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| cute_aseprite | [Справка](../../docs/core_catalog/bindings/bundles_extra_cute_aseprite.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/bundles_extra_cute_aseprite.lm3) | Загрузка Aseprite в объект ase_t с кадрами, слоями и пикселями. |
| cute_spritebatch | [Справка](../../docs/core_catalog/bindings/bundles_extra_cute_spritebatch.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/bundles_extra_cute_spritebatch.lm3) | Учёт атласов текстур и пакетная отрисовка спрайтов через предоставленные приложением функции управления текстурами и отправки команд. |

## Содержание

- [Упаковка прямоугольников](#purpose-packing)
- [Спрайты и анимация](#purpose-sprites)

<a id="purpose-packing"></a>
## Упаковка прямоугольников

Атлас объединяет несколько изображений в одну текстуру. Готовый атлас можно зарегистрировать заранее; координаты каждого фрагмента затем используются при построении пакетов спрайтов.

- `image\sprite\spritebatch_register_premade_atlas`

<a id="purpose-sprites"></a>
## Спрайты и анимация

Спрайты добавляются в очередь, после чего flush передаёт собранные пакеты на рисование. Данные Aseprite содержат кадры и слои исходной анимации; их время жизни связано с загруженным документом.

- `image\sprite\cute_aseprite_free`
- `image\sprite\cute_aseprite_load_from_file`
- `image\sprite\cute_aseprite_load_from_memory`
- `image\sprite\spritebatch_clear`
- `image\sprite\spritebatch_defrag`
- `image\sprite\spritebatch_fetch`
- `image\sprite\spritebatch_flush`
- `image\sprite\spritebatch_init`
- `image\sprite\spritebatch_invalidate`
- `image\sprite\spritebatch_prefetch`
- `image\sprite\spritebatch_push`
- `image\sprite\spritebatch_reset_function_ptrs`
- `image\sprite\spritebatch_set_default_config`
- `image\sprite\spritebatch_term`
- `image\sprite\spritebatch_tick`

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

[Пример на LMX](../../docs/core_catalog/bindings/bundles_extra_cute_aseprite.help.lmx#L53) · [Тест на LMX](../../docs/core_catalog/bindings/bundles_extra_cute_aseprite.help.lmx#L75)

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

[Пример на LMX](../../docs/core_catalog/bindings/bundles_extra_cute_spritebatch.help.lmx#L49) · [Тест на LMX](../../docs/core_catalog/bindings/bundles_extra_cute_spritebatch.help.lmx#L71)

[Все группы операторов](../operators.ru.md)
