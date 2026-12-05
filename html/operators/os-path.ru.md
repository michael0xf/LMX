# Пути файловой системы

Пути файловой системы — библиотеки cwalk, gb, tinydir и whereami.

[Все группы операторов](../operators.ru.md)

Группа: `os\path`.

| Библиотека | Справка | Адаптеры | Каталог |
| --- | --- | --- | --- |
| gb | [Справка](../../docs/core_catalog/bindings/bundles_extra_gb.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/bundles_extra_gb.lm3) | [Каталог](../../docs/core_catalog/catalog/bundles_extra_gb.lmx) |
| whereami | [Справка](../../docs/core_catalog/bindings/extras_whereami.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/extras_whereami.lm3) | [Каталог](../../docs/core_catalog/catalog/extras_whereami.lmx) |
| tinydir | [Справка](../../docs/core_catalog/bindings/systems_tinydir.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/systems_tinydir.lm3) | [Каталог](../../docs/core_catalog/catalog/systems_tinydir.lmx) |
| cwalk | [Справка](../../docs/core_catalog/bindings/text_paths_cwalk.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/text_paths_cwalk.lm3) | [Каталог](../../docs/core_catalog/catalog/text_paths_cwalk.lmx) |

## Содержание

- [Части пути](#purpose-parts)
- [Соединение и нормализация](#purpose-compose)
- [Проверка и сравнение путей](#purpose-comparison)

<a id="purpose-parts"></a>
## Части пути

- [`os\path\cwk_path_change_basename`](../../docs/core_catalog/catalog/text_paths_cwalk.lmx#L41) — Изменить имя файла в пути.
- [`os\path\cwk_path_change_extension`](../../docs/core_catalog/catalog/text_paths_cwalk.lmx#L42) — Изменить расширение файла в пути.
- [`os\path\cwk_path_change_root`](../../docs/core_catalog/catalog/text_paths_cwalk.lmx#L43) — Изменить корень пути.
- [`os\path\cwk_path_change_segment`](../../docs/core_catalog/catalog/text_paths_cwalk.lmx#L44) — Изменить содержимое сегмента.
- [`os\path\cwk_path_get_basename`](../../docs/core_catalog/catalog/text_paths_cwalk.lmx#L46) — Получить имя файла из пути.
- [`os\path\cwk_path_get_dirname`](../../docs/core_catalog/catalog/text_paths_cwalk.lmx#L47) — Получить путь к каталогу из пути к файлу.
- [`os\path\cwk_path_get_extension`](../../docs/core_catalog/catalog/text_paths_cwalk.lmx#L48) — Получить расширение файла из пути.
- [`os\path\cwk_path_get_first_segment`](../../docs/core_catalog/catalog/text_paths_cwalk.lmx#L49) — Получить первый сегмент пути.
- [`os\path\cwk_path_get_last_segment`](../../docs/core_catalog/catalog/text_paths_cwalk.lmx#L51) — Получить последний сегмент пути.
- [`os\path\cwk_path_get_next_segment`](../../docs/core_catalog/catalog/text_paths_cwalk.lmx#L52) — Перейти к следующему сегменту.
- [`os\path\cwk_path_get_previous_segment`](../../docs/core_catalog/catalog/text_paths_cwalk.lmx#L53) — Перейти к предыдущему сегменту.
- [`os\path\cwk_path_get_root`](../../docs/core_catalog/catalog/text_paths_cwalk.lmx#L55) — Определить корень пути.
- [`os\path\cwk_path_get_segment_type`](../../docs/core_catalog/catalog/text_paths_cwalk.lmx#L56) — Получить тип переданного сегмента пути.
- [`os\path\cwk_path_has_extension`](../../docs/core_catalog/catalog/text_paths_cwalk.lmx#L59) — Проверить наличие расширения в пути к файлу.
- [`os\path\gb_path_extension`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L545)
- [`os\path\gb_path_is_root`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L549)

<a id="purpose-compose"></a>
## Соединение и нормализация

- [`os\path\cwk_path_get_absolute`](../../docs/core_catalog/catalog/text_paths_cwalk.lmx#L45) — Построить абсолютный путь от указанного базового пути.
- [`os\path\cwk_path_get_relative`](../../docs/core_catalog/catalog/text_paths_cwalk.lmx#L54) — Построить относительный путь от указанного базового пути.
- [`os\path\cwk_path_is_absolute`](../../docs/core_catalog/catalog/text_paths_cwalk.lmx#L60) — Проверить, является ли путь абсолютным.
- [`os\path\cwk_path_is_relative`](../../docs/core_catalog/catalog/text_paths_cwalk.lmx#L61) — Проверить, является ли путь относительным.
- [`os\path\cwk_path_join`](../../docs/core_catalog/catalog/text_paths_cwalk.lmx#L63) — Соединить два пути.
- [`os\path\cwk_path_join_multiple`](../../docs/core_catalog/catalog/text_paths_cwalk.lmx#L64) — Соединить несколько путей.
- [`os\path\cwk_path_normalize`](../../docs/core_catalog/catalog/text_paths_cwalk.lmx#L65)
- [`os\path\gb_path_is_absolute`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L547)
- [`os\path\gb_path_is_relative`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L548)

<a id="example-capi_1470bbef0221734d"></a>
### Пример: `os\path\cwk_path_normalize`

Нормализация /a/./b/../c по правилам Unix в четырёхбайтовый путь /a/c.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_text_paths_cwalk\capi_1470bbef0221734d(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `arg_path` | Доступная для чтения строка `/a/./b/../c` с завершающим NUL. |
| `arg_buffer` | Отдельный доступный для записи буфер назначения ёмкостью не менее восьми байтов. |
| `arg_buffer_size` | `8` — Ёмкость назначения в байтах с местом для завершающего NUL. |

Условия примера:

- Независимо от ОС хоста выберите для примера `CWK_STYLE_UNIX`; после изолированной проверки восстановите прежний стиль путей библиотеки.
- Профиль подключённого адаптера должен требовать неперекрывающиеся области входа и выхода. Поддержка операции на месте в исходной библиотеке не отменяет более строгий контракт моста LMX.
- Вызывающий владеет обоими буферами. Возвращаемая длина не включает завершающий символ и сообщает полную требуемую длину даже при недостаточной ёмкости.

В проверке примера ожидается: `4`.

[Пример и проверка результата](../../docs/core_catalog/bindings/text_paths_cwalk.help.lmx)

<a id="purpose-comparison"></a>
## Проверка и сравнение путей

- [`os\path\cwk_path_get_intersection`](../../docs/core_catalog/catalog/text_paths_cwalk.lmx#L50) — Найти общие части двух путей.
- [`os\path\cwk_path_get_style`](../../docs/core_catalog/catalog/text_paths_cwalk.lmx#L57) — Получить настройку стиля путей.
- [`os\path\cwk_path_guess_style`](../../docs/core_catalog/catalog/text_paths_cwalk.lmx#L58) — Определить стиль пути по его записи.
- [`os\path\cwk_path_is_separator`](../../docs/core_catalog/catalog/text_paths_cwalk.lmx#L62) — Проверить, указывает ли переданный указатель на разделитель.
- [`os\path\cwk_path_set_style`](../../docs/core_catalog/catalog/text_paths_cwalk.lmx#L66) — Задать стиль путей.
- [`os\path\gb_path_base_name`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L544)
- [`os\path\gb_path_get_full_name`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L546)
- [`os\path\tinydir_close`](../../docs/core_catalog/catalog/systems_tinydir.lmx#L48)
- [`os\path\tinydir_file_open`](../../docs/core_catalog/catalog/systems_tinydir.lmx#L49)
- [`os\path\tinydir_next`](../../docs/core_catalog/catalog/systems_tinydir.lmx#L50)
- [`os\path\tinydir_open`](../../docs/core_catalog/catalog/systems_tinydir.lmx#L51)
- [`os\path\tinydir_open_sorted`](../../docs/core_catalog/catalog/systems_tinydir.lmx#L52)
- [`os\path\tinydir_open_subdir_n`](../../docs/core_catalog/catalog/systems_tinydir.lmx#L53)
- [`os\path\tinydir_readfile`](../../docs/core_catalog/catalog/systems_tinydir.lmx#L54)
- [`os\path\tinydir_readfile_n`](../../docs/core_catalog/catalog/systems_tinydir.lmx#L55)
- [`os\path\wai_getExecutablePath`](../../docs/core_catalog/catalog/extras_whereami.lmx#L44)
- [`os\path\wai_getModulePath`](../../docs/core_catalog/catalog/extras_whereami.lmx#L45)

<a id="example-capi_5f8b741ff264264e"></a>
### Пример: `os\path\wai_getExecutablePath`

Чтение точной длины пути исполняемого файла в байтах без записи в выходной буфер.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_extras_whereami\capi_5f8b741ff264264e(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `out` | Допустимый нулевой указатель `char`; это документированная форма запроса длины. |
| `capacity` | `0` — Буфер назначения не передаётся. |
| `dirname_length` | Допустимый нулевой указатель `int`; длина имени каталога не запрашивается. |

Условия примера:

- Пример на хосте передаёт независимо известную длину пути исполняемого файла в байтах как положительный `int`.
- Используйте явно поддерживаемую нативную платформу: эта операция зависит от ОС.

В проверке примера ожидается: `expectedPathLength`.

[Пример и проверка результата](../../docs/core_catalog/bindings/extras_whereami.help.lmx)

<a id="example-capi_a1cfc64ca51a6dae"></a>
### Пример: `os\path\tinydir_open`

Отклонение пустого пути каталога с результатом -1.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_systems_tinydir\capi_a1cfc64ca51a6dae(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `arg_dir` | Допустимый доступный для записи `tinydir_dir`. Эта ветвь некорректного пути не инициализирует и не выделяет дескриптор каталога. |
| `arg_path` | `""` — Доступный для чтения пустой путь с завершающим NUL. |

Условия примера:

- На этой ветви каталог не открывается. Пример владеет выходным объектом; неуспешный вызов не создаёт открытый итератор.

В проверке примера ожидается: `-1`.

[Пример и проверка результата](../../docs/core_catalog/bindings/systems_tinydir.help.lmx)

[Все группы операторов](../operators.ru.md)
