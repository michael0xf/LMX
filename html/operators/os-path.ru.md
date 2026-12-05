# Пути файловой системы

Пути файловой системы — библиотеки cwalk, gb, tinydir и whereami.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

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

| Аргументы | Назначение и применение |
| --- | --- |
| `path` | Исходная строка пути с завершающим NUL. Разбор cwalk возвращает части этой строки без открытия файла; исходная память должна оставаться доступной, пока используются указатели на её части. |
| `new_basename`, `new_extension`, `new_root`, `value` | Строка, которой заменяется имя, расширение, корень либо выбранный сегмент. Результат преобразования целого пути записывается в buffer. |
| `buffer`, `buffer_size` | Выходной буфер и его ёмкость в байтах, включая место для NUL. Функции change возвращают полную требуемую длину без NUL, даже при усечении; для полного результата требуется возвращённая длина + 1 байт. |
| `basename`, `extension`, `length` | basename и extension получают указатель внутрь path, length — длину найденной части в байтах. Расширение cwalk начинается с точки; используйте его выходы только при true. get_dirname и get_root возвращают через length длину начальной части пути. Найденная часть не обязательно заканчивается NUL на своей границе. |
| `segment` | Структура обхода cwalk: get_first_segment/get_last_segment заполняют её по path, get_next_segment/get_previous_segment изменяют текущую позицию. get_segment_type читает выбранный сегмент; change_segment берёт из него исходный путь и заменяемую часть. |

- [`os\path\cwk_path_change_basename`](../../docs/core_catalog/bindings/text_paths_cwalk.lm3#L243) — Изменить имя файла в пути.
- [`os\path\cwk_path_change_extension`](../../docs/core_catalog/bindings/text_paths_cwalk.lm3#L258) — Изменить расширение файла в пути.
- [`os\path\cwk_path_change_root`](../../docs/core_catalog/bindings/text_paths_cwalk.lm3#L273) — Изменить корень пути.
- [`os\path\cwk_path_change_segment`](../../docs/core_catalog/bindings/text_paths_cwalk.lm3#L288) — Изменить содержимое сегмента.
- [`os\path\cwk_path_get_basename`](../../docs/core_catalog/bindings/text_paths_cwalk.lm3#L318) — Получить имя файла из пути.
- [`os\path\cwk_path_get_dirname`](../../docs/core_catalog/bindings/text_paths_cwalk.lm3#L332) — Получить путь к каталогу из пути к файлу.
- [`os\path\cwk_path_get_extension`](../../docs/core_catalog/bindings/text_paths_cwalk.lm3#L345) — Получить расширение файла из пути.
- [`os\path\cwk_path_get_first_segment`](../../docs/core_catalog/bindings/text_paths_cwalk.lm3#L359) — Получить первый сегмент пути.
- [`os\path\cwk_path_get_last_segment`](../../docs/core_catalog/bindings/text_paths_cwalk.lm3#L385) — Получить последний сегмент пути.
- [`os\path\cwk_path_get_next_segment`](../../docs/core_catalog/bindings/text_paths_cwalk.lm3#L398) — Перейти к следующему сегменту.
- [`os\path\cwk_path_get_previous_segment`](../../docs/core_catalog/bindings/text_paths_cwalk.lm3#L410) — Перейти к предыдущему сегменту.
- [`os\path\cwk_path_get_root`](../../docs/core_catalog/bindings/text_paths_cwalk.lm3#L437) — Определить корень пути.
- [`os\path\cwk_path_get_segment_type`](../../docs/core_catalog/bindings/text_paths_cwalk.lm3#L450) — Получить тип переданного сегмента пути.
- [`os\path\cwk_path_has_extension`](../../docs/core_catalog/bindings/text_paths_cwalk.lm3#L485) — Проверить наличие расширения в пути к файлу.
- [`os\path\gb_path_extension`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L4553)
- [`os\path\gb_path_is_root`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L4602)

<a id="purpose-compose"></a>
## Соединение и нормализация

Соединение учитывает корень пути, а нормализация упрощает его текстовые компоненты.

| Аргументы | Назначение и применение |
| --- | --- |
| `base`, `base_directory`, `path` | Для get_absolute base задаёт базовый путь, а path — присоединяемый путь. Для get_relative base_directory задаёт каталог, относительно которого выражается целевой path. normalize и проверки is_absolute/is_relative получают только path. |
| `path_a`, `path_b`, `paths` | join соединяет две строки path_a и path_b; join_multiple получает массив строк paths, заканчивающийся указателем NULL. Все строки путей имеют завершающий NUL. |
| `buffer`, `buffer_size` | Выходной буфер и его ёмкость в байтах с местом для NUL. Возвращаемое значение — длина полного результата без NUL; сравнивайте её с buffer_size, чтобы обнаружить усечение. Для размещения всего результата нужно на один байт больше возвращённой длины. |

- [`os\path\cwk_path_get_absolute`](../../docs/core_catalog/bindings/text_paths_cwalk.lm3#L303) — Построить абсолютный путь от указанного базового пути.
- [`os\path\cwk_path_get_relative`](../../docs/core_catalog/bindings/text_paths_cwalk.lm3#L422) — Построить относительный путь от указанного базового пути.
- [`os\path\cwk_path_is_absolute`](../../docs/core_catalog/bindings/text_paths_cwalk.lm3#L497) — Проверить, является ли путь абсолютным.
- [`os\path\cwk_path_is_relative`](../../docs/core_catalog/bindings/text_paths_cwalk.lm3#L509) — Проверить, является ли путь относительным.
- [`os\path\cwk_path_join`](../../docs/core_catalog/bindings/text_paths_cwalk.lm3#L533) — Соединить два пути.
- [`os\path\cwk_path_join_multiple`](../../docs/core_catalog/bindings/text_paths_cwalk.lm3#L548) — Соединить несколько путей.
- [`os\path\cwk_path_normalize`](../../docs/core_catalog/bindings/text_paths_cwalk.lm3#L562)
- [`os\path\gb_path_is_absolute`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L4578)
- [`os\path\gb_path_is_relative`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L4590)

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

| Аргументы | Назначение и применение |
| --- | --- |
| `path_base`, `path_other` | Два пути для cwk_path_get_intersection; результат задаёт длину совпадающей начальной части path_base в байтах. |
| `path`, `str`, `style` | path — строка анализируемого пути. cwk_path_is_separator проверяет символ по адресу str внутри строки с завершающим NUL. style выбирает правила CWK_STYLE_UNIX или CWK_STYLE_WINDOWS; get_style вызывается без аргументов, guess_style определяет стиль по path. |
| `a` | Распределитель gb для результата gb_path_get_full_name. Возвращённая строка принадлежит вызывающему и освобождается через этот же распределитель. |
| `dir`, `path` | tinydir_open/tinydir_open_sorted открывают каталог path и заполняют dir. tinydir_next передвигает обычный обход, пока dir.has_next установлен; tinydir_close освобождает ресурсы dir. |
| `file` | Выходная запись tinydir_file: file_open заполняет её по path, readfile — для текущего элемента dir, readfile_n — для выбранного индекса. |
| `i` | Индекс от 0 до dir.n_files − 1 для каталога, открытого через tinydir_open_sorted. readfile_n получает запись с этим индексом; open_subdir_n открывает выбранный подкаталог в том же dir. |
| `out`, `capacity` | Буфер whereami и его ёмкость в байтах. Первый вызов с out = NULL и capacity = 0 получает длину пути; выделите длина + 1 байт, повторите вызов и самостоятельно запишите NUL после пути. whereami не добавляет NUL. Возвращается длина без NUL либо -1 при ошибке. |
| `dirname_length` | Необязательный выходной указатель whereami для длины каталога в полученном пути. Заполняется только при достаточной capacity; NULL означает, что эта длина не нужна. |

- [`os\path\cwk_path_get_intersection`](../../docs/core_catalog/bindings/text_paths_cwalk.lm3#L372) — Найти общие части двух путей.
- [`os\path\cwk_path_get_style`](../../docs/core_catalog/bindings/text_paths_cwalk.lm3#L462) — Получить настройку стиля путей.
- [`os\path\cwk_path_guess_style`](../../docs/core_catalog/bindings/text_paths_cwalk.lm3#L473) — Определить стиль пути по его записи.
- [`os\path\cwk_path_is_separator`](../../docs/core_catalog/bindings/text_paths_cwalk.lm3#L521) — Проверить, указывает ли переданный указатель на разделитель.
- [`os\path\cwk_path_set_style`](../../docs/core_catalog/bindings/text_paths_cwalk.lm3#L576) — Задать стиль путей.
- [`os\path\gb_path_base_name`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L4541)
- [`os\path\gb_path_get_full_name`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L4565)
- [`os\path\tinydir_close`](../../docs/core_catalog/bindings/systems_tinydir.lm3#L81)
- [`os\path\tinydir_file_open`](../../docs/core_catalog/bindings/systems_tinydir.lm3#L93)
- [`os\path\tinydir_next`](../../docs/core_catalog/bindings/systems_tinydir.lm3#L106)
- [`os\path\tinydir_open`](../../docs/core_catalog/bindings/systems_tinydir.lm3#L118)
- [`os\path\tinydir_open_sorted`](../../docs/core_catalog/bindings/systems_tinydir.lm3#L131)
- [`os\path\tinydir_open_subdir_n`](../../docs/core_catalog/bindings/systems_tinydir.lm3#L144)
- [`os\path\tinydir_readfile`](../../docs/core_catalog/bindings/systems_tinydir.lm3#L157)
- [`os\path\tinydir_readfile_n`](../../docs/core_catalog/bindings/systems_tinydir.lm3#L170)
- [`os\path\wai_getExecutablePath`](../../docs/core_catalog/bindings/extras_whereami.lm3#L27)
- [`os\path\wai_getModulePath`](../../docs/core_catalog/bindings/extras_whereami.lm3#L41)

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
