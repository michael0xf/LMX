# Пути файловой системы

Пути файловой системы — библиотеки cwalk, gb, tinydir и whereami.

[Все группы операторов](../operators.ru.md)

Группа: `os\path`.

Путь можно разобрать на корень, каталог и имя, соединить с другой частью или нормализовать. Строковое преобразование пути и чтение состояния файловой системы — отдельные операции: для второго нужен доступ к реальному файлу или каталогу.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| gb | [Справка](../../docs/core_catalog/bindings/bundles_extra_gb.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/bundles_extra_gb.lm3) | Память, строки, контейнеры, файлы и системные службы. |
| whereami | [Справка](../../docs/core_catalog/bindings/extras_whereami.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/extras_whereami.lm3) | Определение пути текущего исполняемого файла или модуля средствами выбранной платформы. |
| tinydir | [Справка](../../docs/core_catalog/bindings/systems_tinydir.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/systems_tinydir.lm3) | Перечисление файлов и каталогов и чтение их свойств. |
| cwalk | [Справка](../../docs/core_catalog/bindings/text_paths_cwalk.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/text_paths_cwalk.lm3) | Обработка корней, разделителей и сегментов . и .. независимо от файловой системы и без открытия файлов. |

## Содержание

- [Части пути](#purpose-parts)
- [Соединение и нормализация](#purpose-compose)
- [Проверка и сравнение путей](#purpose-comparison)

<a id="purpose-parts"></a>
## Части пути

Разбор выделяет корень, каталог, имя и расширение без чтения содержимого файла.

- `os\path\cwk_path_change_basename` — Изменить имя файла в пути.
- `os\path\cwk_path_change_extension` — Изменить расширение файла в пути.
- `os\path\cwk_path_change_root` — Изменить корень пути.
- `os\path\cwk_path_change_segment` — Изменить содержимое сегмента.
- `os\path\cwk_path_get_basename` — Получить имя файла из пути.
- `os\path\cwk_path_get_dirname` — Получить путь к каталогу из пути к файлу.
- `os\path\cwk_path_get_extension` — Получить расширение файла из пути.
- `os\path\cwk_path_get_first_segment` — Получить первый сегмент пути.
- `os\path\cwk_path_get_last_segment` — Получить последний сегмент пути.
- `os\path\cwk_path_get_next_segment` — Перейти к следующему сегменту.
- `os\path\cwk_path_get_previous_segment` — Перейти к предыдущему сегменту.
- `os\path\cwk_path_get_root` — Определить корень пути.
- `os\path\cwk_path_get_segment_type` — Получить тип переданного сегмента пути.
- `os\path\cwk_path_has_extension` — Проверить наличие расширения в пути к файлу.
- `os\path\gb_path_extension`
- `os\path\gb_path_is_root`

<a id="purpose-compose"></a>
## Соединение и нормализация

Соединение учитывает корень пути, а нормализация упрощает его текстовые компоненты.

- `os\path\cwk_path_get_absolute` — Построить абсолютный путь от указанного базового пути.
- `os\path\cwk_path_get_relative` — Построить относительный путь от указанного базового пути.
- `os\path\cwk_path_is_absolute` — Проверить, является ли путь абсолютным.
- `os\path\cwk_path_is_relative` — Проверить, является ли путь относительным.
- `os\path\cwk_path_join` — Соединить два пути.
- `os\path\cwk_path_join_multiple` — Соединить несколько путей.
- `os\path\cwk_path_normalize`
- `os\path\gb_path_is_absolute`
- `os\path\gb_path_is_relative`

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

[Пример на LMX](../../docs/core_catalog/bindings/text_paths_cwalk.help.lmx#L62) · [Тест на LMX](../../docs/core_catalog/bindings/text_paths_cwalk.help.lmx#L84)


<a id="purpose-comparison"></a>
## Проверка и сравнение путей

Эта группа объединяет сравнение пути с запросами состояния реального файла или каталога.

- `os\path\cwk_path_get_intersection` — Найти общие части двух путей.
- `os\path\cwk_path_get_style` — Получить настройку стиля путей.
- `os\path\cwk_path_guess_style` — Определить стиль пути по его записи.
- `os\path\cwk_path_is_separator` — Проверить, указывает ли переданный указатель на разделитель.
- `os\path\cwk_path_set_style` — Задать стиль путей.
- `os\path\gb_path_base_name`
- `os\path\gb_path_get_full_name`
- `os\path\tinydir_close`
- `os\path\tinydir_file_open`
- `os\path\tinydir_next`
- `os\path\tinydir_open`
- `os\path\tinydir_open_sorted`
- `os\path\tinydir_open_subdir_n`
- `os\path\tinydir_readfile`
- `os\path\tinydir_readfile_n`
- `os\path\wai_getExecutablePath`
- `os\path\wai_getModulePath`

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

[Пример на LMX](../../docs/core_catalog/bindings/extras_whereami.help.lmx#L52) · [Тест на LMX](../../docs/core_catalog/bindings/extras_whereami.help.lmx#L70)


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

[Пример на LMX](../../docs/core_catalog/bindings/systems_tinydir.help.lmx#L48) · [Тест на LMX](../../docs/core_catalog/bindings/systems_tinydir.help.lmx#L65)


[Все группы операторов](../operators.ru.md)
