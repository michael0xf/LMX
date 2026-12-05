# Спрайты

Спрайты — библиотеки cute_aseprite и cute_spritebatch.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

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

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `sb` | Состояние построителя пакетов спрайтов. |
| `texture_id`, `w`, `h` | Идентификатор готовой текстуры атласа и её размеры. |
| `sprites`, `sprite_count` | Массив описаний спрайтов в атласе и число описаний. |

- [`image\sprite\spritebatch_register_premade_atlas`](../../docs/core_catalog/bindings/bundles_extra_cute_spritebatch.lm3#L232)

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

- [`image\sprite\cute_aseprite_free`](../../docs/core_catalog/bindings/bundles_extra_cute_aseprite.lm3#L36)
- [`image\sprite\cute_aseprite_load_from_file`](../../docs/core_catalog/bindings/bundles_extra_cute_aseprite.lm3#L48)
- [`image\sprite\cute_aseprite_load_from_memory`](../../docs/core_catalog/bindings/bundles_extra_cute_aseprite.lm3#L61)
- [`image\sprite\spritebatch_clear`](../../docs/core_catalog/bindings/bundles_extra_cute_spritebatch.lm3#L126)
- [`image\sprite\spritebatch_defrag`](../../docs/core_catalog/bindings/bundles_extra_cute_spritebatch.lm3#L138)
- [`image\sprite\spritebatch_fetch`](../../docs/core_catalog/bindings/bundles_extra_cute_spritebatch.lm3#L150)
- [`image\sprite\spritebatch_flush`](../../docs/core_catalog/bindings/bundles_extra_cute_spritebatch.lm3#L165)
- [`image\sprite\spritebatch_init`](../../docs/core_catalog/bindings/bundles_extra_cute_spritebatch.lm3#L177)
- [`image\sprite\spritebatch_invalidate`](../../docs/core_catalog/bindings/bundles_extra_cute_spritebatch.lm3#L191)
- [`image\sprite\spritebatch_prefetch`](../../docs/core_catalog/bindings/bundles_extra_cute_spritebatch.lm3#L204)
- [`image\sprite\spritebatch_push`](../../docs/core_catalog/bindings/bundles_extra_cute_spritebatch.lm3#L219)
- [`image\sprite\spritebatch_reset_function_ptrs`](../../docs/core_catalog/bindings/bundles_extra_cute_spritebatch.lm3#L249)
- [`image\sprite\spritebatch_set_default_config`](../../docs/core_catalog/bindings/bundles_extra_cute_spritebatch.lm3#L266)
- [`image\sprite\spritebatch_term`](../../docs/core_catalog/bindings/bundles_extra_cute_spritebatch.lm3#L278)
- [`image\sprite\spritebatch_tick`](../../docs/core_catalog/bindings/bundles_extra_cute_spritebatch.lm3#L290)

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
