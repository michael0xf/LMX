# Текст

Текст — библиотеки Apache APR, Embedded Artistry libc, gb, LibWapcaplet, Ryū, SDL 3, stb, tiny-regex-c и utf8.h.

[Все группы операторов](../operators.ru.md)

Группа: `text`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| stb | [Справка](../../docs/core_catalog/bindings/base_stb.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/base_stb.lm3) | Загрузка и обработка изображений, шрифты, геометрия и вспомогательные контейнеры. |
| Embedded Artistry libc | [Справка](../../docs/core_catalog/bindings/bundles_extra_ea_libc.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/bundles_extra_ea_libc.lm3) | Строки, память и переносимые операции стандартной библиотеки. |
| gb | [Справка](../../docs/core_catalog/bindings/bundles_extra_gb.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/bundles_extra_gb.lm3) | Память, строки, контейнеры, файлы и системные службы. |
| Ryū | [Справка](../../docs/core_catalog/bindings/core_helpers_ryu.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/core_helpers_ryu.lm3) | Кратчайшая запись числа с плавающей точкой, восстанавливающая исходное значение, а также фиксированный и экспоненциальный форматы. |
| tiny-regex-c | [Справка](../../docs/core_catalog/bindings/extras_tiny_regex_c.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/extras_tiny_regex_c.lm3) | Сопоставление компактного подмножества регулярных выражений с возвратом позиции и длины совпадения. |
| LibWapcaplet | [Справка](../../docs/core_catalog/bindings/netsurf_extra_libwapcaplet.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/netsurf_extra_libwapcaplet.lm3) | Интернирование строк байтов в общей таблице со счётчиками ссылок: одинаковые строки используют одну запись. |
| Apache APR | [Справка](../../docs/core_catalog/bindings/platform_extra_apr.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/platform_extra_apr.lm3) | Строки в пулах памяти, экранирование, разбиение и форматирование. |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3) | Переносимые строковые функции, форматирование и преобразование UTF-8. |
| utf8.h | [Справка](../../docs/core_catalog/bindings/text_paths_utf8.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/text_paths_utf8.lm3) | Операции строк UTF-8 учитывают кодовую точку и число байтов её кодирования как отдельные величины. |

## Связанные группы

- [Шрифты](text-font.ru.md) — `text\font`.
- [Регулярные выражения](text-regex.ru.md) — `text\regex`.
- [Поиск в тексте](text-search.ru.md) — `text\search`.
- [Текст Unicode](text-unicode.ru.md) — `text\unicode`.

## Стандартные методы

### Поиск и преобразование текста

| Метод | Форма | Действие |
| --- | --- | --- |
| [`text\compare`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardText.lmx#L98) | `compare(first, second, order)` | Сравнить байтовые строки лексикографически и вернуть -1, 0 или 1. По умолчанию: `order` — `0`. |
| [`text\format`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardText.lmx#L297) | `format(value, base)` | Записать точное целое в системе счисления с основанием от 2 до 36. По умолчанию: `base` — `10`. |
| [`text\indexOf`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardText.lmx#L49) | `indexOf(text, part, start, same)` | Найти первое вхождение байтовой подстроки с указанной позиции; вернуть -1 при отсутствии. По умолчанию: `start` — `0`, `same` — `0`. |
| [`text\lastIndexOf`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardText.lmx#L60) | `lastIndexOf(text, part, start, same)` | Найти последнее вхождение байтовой подстроки не позже указанной позиции. По умолчанию: `start` — `length(text)`, `same` — `0`. |
| [`text\padLeft`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardText.lmx#L214) | `padLeft(text, width, fill)` | Дополнить текст слева повторением заполнителя до заданной ширины. |
| [`text\padRight`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardText.lmx#L220) | `padRight(text, width, fill)` | Дополнить текст справа повторением заполнителя до заданной ширины. |
| [`text\parse`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardText.lmx#L327) | `parse(text, base)` | Разобрать целую строку как точное знаковое целое с основанием от 2 до 36. По умолчанию: `base` — `10`. |
| [`text\removePrefix`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardText.lmx#L281) | `removePrefix(text, affix, same)` | Удалить один совпавший буквальный префикс. По умолчанию: `same` — `0`. |
| [`text\removeSuffix`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardText.lmx#L287) | `removeSuffix(text, affix, same)` | Удалить один совпавший буквальный суффикс. По умолчанию: `same` — `0`. |
| [`text\translate`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardText.lmx#L231) | `translate(text, from, to, same)` | Одновременно заменить байты по двум равным по длине алфавитам. По умолчанию: `same` — `0`. |
| [`text\trim`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardText.lmx#L164) | `trim(text, chars, predicate, same)` | Удалить выбранные граничные символы с обоих концов текста. По умолчанию: `predicate` — `0`, `same` — `0`. |
| [`text\trimEnd`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardText.lmx#L176) | `trimEnd(text, chars, predicate, same)` | Удалить выбранные символы в конце текста. По умолчанию: `predicate` — `0`, `same` — `0`. |
| [`text\trimStart`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardText.lmx#L170) | `trimStart(text, chars, predicate, same)` | Удалить выбранные символы в начале текста. По умолчанию: `predicate` — `0`, `same` — `0`. |

### Профили последовательностей и текста

| Метод | Форма | Действие |
| --- | --- | --- |
| [`text\cycle`](../../docs/spec/patterns/LMX_Fn_Receivers/src/sequence_profiles.lmx#L114) (text) | `cycle(items, count, rejectNegative)` | Повторить текст заданное конечное число раз. По умолчанию: `rejectNegative` — `0`. |
| [`text\join`](../../docs/spec/patterns/LMX_Fn_Receivers/src/sequence_profiles.lmx#L104) (text) | `join(parts, separator)` | Объединить текстовые части с заданным разделителем. |
| [`text\padLeft`](../../docs/spec/patterns/LMX_Fn_Receivers/src/sequence_profiles.lmx#L92) (text) | `padLeft(text, width, fill)` | Дополнить текст слева до заданной ширины; профиль предоставляет пробел по умолчанию. `fill` по умолчанию — один пробел. |
| [`text\padRight`](../../docs/spec/patterns/LMX_Fn_Receivers/src/sequence_profiles.lmx#L95) (text) | `padRight(text, width, fill)` | Дополнить текст справа до заданной ширины; профиль предоставляет пробел по умолчанию. `fill` по умолчанию — один пробел. |
| [`text\trim`](../../docs/spec/patterns/LMX_Fn_Receivers/src/sequence_profiles.lmx#L76) (text) | `trim(text, chars, predicate, same)` | Удалить выбранные символы с обоих концов текста; профиль предоставляет пробельный набор по умолчанию. По умолчанию `chars` задаёт пробельные символы, `predicate` и `same` равны `0`. |
| [`text\trimEnd`](../../docs/spec/patterns/LMX_Fn_Receivers/src/sequence_profiles.lmx#L82) (text) | `trimEnd(text, chars, predicate, same)` | Удалить выбранные символы в конце текста; профиль предоставляет пробельный набор по умолчанию. По умолчанию `chars` задаёт пробельные символы, `predicate` и `same` равны `0`. |
| [`text\trimStart`](../../docs/spec/patterns/LMX_Fn_Receivers/src/sequence_profiles.lmx#L79) (text) | `trimStart(text, chars, predicate, same)` | Удалить выбранные символы в начале текста; профиль предоставляет пробельный набор по умолчанию. По умолчанию `chars` задаёт пробельные символы, `predicate` и `same` равны `0`. |

[Полные контракты методов](../../docs/core_catalog/core/inventory.lmx)

## Содержание

- [Строковые буферы и размеры](#purpose-storage)
- [Классы символов и регистр](#purpose-classification)
- [Сравнение и поиск](#purpose-comparison)
- [Копирование, соединение и изменение](#purpose-editing)
- [Разделение и разбор](#purpose-tokenization)
- [Форматирование и преобразование чисел](#purpose-format)
- [Кодировки и Unicode](#purpose-encoding)

<a id="purpose-storage"></a>
## Строковые буферы и размеры

Строковый буфер имеет длину и ёмкость; владеющая строка освобождает выделенную память. Интернирование объединяет равные строки в одной записи, а заимствованное представление зависит от исходного буфера.

- `text\SDL_GUIDToString` — Получить строковое представление `SDL_GUID` в ASCII.
- `text\SDL_GetPreferredLocales` — Получить предпочитаемую пользователем локаль.
- `text\SDL_StringToGUID` — Преобразовать строку GUID в структуру `SDL_GUID`.
- `text\SDL_strlen` — Получить длину строки как `strlen()` без зависимости от стандартного runtime C.
- `text\SDL_strlwr` — Перевести строку в нижний регистр.
- `text\SDL_strnlen` — Получить ограниченную длину строки как `strnlen()` без зависимости от стандартного runtime C.
- `text\SDL_strnstr` — Найти первое вхождение подстроки, проверяя не более `n` байтов.
- `text\SDL_strpbrk` — Найти первое вхождение любого символа из `breakset` и вернуть указатель на него.
- `text\SDL_strrev` — Развернуть содержимое строки.
- `text\SDL_strupr` — Перевести строку в верхний регистр.
- `text\apr_cstr_atoui` — Прочитать беззнаковое 32-битное число из строки `str` с завершающим NUL и записать его в `*n`.
- `text\apr_cstr_atoui64` — Прочитать беззнаковое 64-битное число из строки `str` с завершающим NUL и записать его в `*n`.
- `text\apr_cstr_count_newlines`
- `text\apr_cstr_skip_prefix` — Пропустить префикс `prefix` в строке `str` с завершающим NUL и вернуть указатель на следующий символ.
- `text\apr_filepath_name_get`
- `text\apr_off_t_toa` — Преобразовать `apr_off_t` в строку, выделенную из пула.
- `text\apr_strfsize` — Представить размер `apr_off_t` компактной строкой из четырёх символов: байты, K, M, T и т. д.; единицы растут в 2^10, а не в 10^3 раз.
- `text\gb_str_has_prefix`
- `text\gb_str_has_suffix`
- `text\gb_str_to_f32`
- `text\gb_str_to_f64`
- `text\gb_str_to_i64`
- `text\gb_str_to_u64`
- `text\gb_string_capacity`
- `text\gb_string_clear`
- `text\gb_string_free`
- `text\gb_string_length`
- `text\gb_string_make`
- `text\gb_string_make_length`
- `text\gb_string_make_reserve`
- `text\gb_string_set`
- `text\gb_strlen`
- `text\gb_strnlen`
- `text\gb_strrev`
- `text\lmx_ea_strcoll`
- `text\lmx_ea_strlen`
- `text\lmx_ea_strnlen`
- `text\lmx_ea_strnstr`
- `text\lmx_ea_strpbrk`
- `text\lwc_intern_string`
- `text\lwc_iterate_strings`
- `text\lwc_string_destroy` — Уничтожить `lwc_string`, на которую не осталось ссылок.
- `text\lwc_string_ref`

<a id="example-capi_6ed903f5d6d05d4f"></a>
### Пример: `text\lwc_intern_string`

Интернирование трёх ASCII-байтов LMX и проверка сохранённых длины и содержимого.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_netsurf_extra_libwapcaplet\capi_6ed903f5d6d05d4f(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `s` | Три доступных для чтения ASCII-байта `L,M,X`. |
| `slen` | `3` — Число байтов; завершающий NUL во входе не обязателен. |
| `ret` | Доступная для записи ячейка нативного указателя `lwc_string`, первоначально равная `null`. Сохраняйте возвращённую ссылку до завершения проверок. |

Условия примера:

- Требуется типизированное извлечение `lwc_error`. Проверьте возвращённую ссылку и после использования освободите её через `lwc_string_unref`.
- Таблица интернирования — общее состояние. Соблюдайте контракт владения и параллельного доступа библиотеки, не копируя сырые указатели строк.

В проверке примера ожидается: `0`.

[Пример на LMX](../../docs/core_catalog/bindings/netsurf_extra_libwapcaplet.help.lmx#L59) · [Тест на LMX](../../docs/core_catalog/bindings/netsurf_extra_libwapcaplet.help.lmx#L91)

<a id="purpose-classification"></a>
## Классы символов и регистр

Предикаты определяют класс символа: цифра, буква, пробел или знак. Байтовые и Unicode-интерфейсы принимают разные единицы; преобразование регистра следует правилам выбранного семейства.

- `text\SDL_isalnum` — Проверить, является ли символ буквой или цифрой.
- `text\SDL_isalpha` — Проверить, является ли символ буквой.
- `text\SDL_isblank` — Проверить, является ли символ пробелом или табуляцией.
- `text\SDL_iscntrl` — Проверить, является ли символ управляющим.
- `text\SDL_isdigit` — Проверить, является ли символ цифрой.
- `text\SDL_isgraph` — Проверить, является ли символ печатным и отличным от пробела.
- `text\SDL_islower` — Проверить, относится ли символ к нижнему регистру.
- `text\SDL_isprint` — Проверить, является ли символ печатным.
- `text\SDL_ispunct` — Проверить, является ли символ знаком пунктуации.
- `text\SDL_isspace` — Проверить, является ли символ пробельным.
- `text\SDL_isupper` — Проверить, относится ли символ к верхнему регистру.
- `text\SDL_isxdigit` — Проверить, является ли символ шестнадцатеричной цифрой.
- `text\SDL_strcasestr` — Найти первое вхождение подстроки в строке UTF-8 без учёта регистра.
- `text\SDL_tolower` — Перевести английские буквы нижнего диапазона ASCII в нижний регистр.
- `text\SDL_toupper` — Перевести английские буквы нижнего диапазона ASCII в верхний регистр.
- `text\apr_collapse_spaces` — Удалить из строки все пробельные символы.
- `text\gb_str_to_lower`
- `text\gb_str_to_upper`
- `text\gb_string_available_space`
- `text\gb_string_make_space_for`
- `text\lmx_ea_isalnum`
- `text\lmx_ea_isalpha`
- `text\lmx_ea_isascii`
- `text\lmx_ea_isblank`
- `text\lmx_ea_iscntrl`
- `text\lmx_ea_isdigit`
- `text\lmx_ea_isgraph`
- `text\lmx_ea_islower`
- `text\lmx_ea_isprint`
- `text\lmx_ea_ispunct`
- `text\lmx_ea_isspace`
- `text\lmx_ea_isupper`
- `text\lmx_ea_isxdigit`
- `text\lmx_ea_toascii`
- `text\lmx_ea_tolower`
- `text\lmx_ea_toupper`
- `text\lwc_string_caseless_hash_value` — Получить хеш содержимого строки без учёта регистра.
- `text\lwc_string_tolower` — Получить вариант `lwc_string` в нижнем регистре.

<a id="purpose-comparison"></a>
## Сравнение и поиск

Сравнение определяет порядок строк, поиск — позицию символа или подстроки. Варианты с ограничением длины читают заданный диапазон; регистронезависимое сравнение выбирают явно.

- `text\SDL_strcasecmp` — Сравнить две строки UTF-8 с завершающим нулём без учёта регистра.
- `text\SDL_strchr` — Найти первое вхождение указанного байта в строке.
- `text\SDL_strcmp` — Сравнить две строки UTF-8 с завершающим нулём.
- `text\SDL_strncasecmp` — Сравнить две строки UTF-8 без учёта регистра в пределах указанного числа байтов.
- `text\SDL_strncmp` — Сравнить две строки UTF-8 в пределах указанного числа байтов.
- `text\SDL_strrchr` — Найти последнее вхождение указанного байта в строке.
- `text\SDL_strstr` — Найти первое вхождение указанной подстроки.
- `text\apr_cstr_casecmp` — Сравнить `atr1` и `atr2` без учёта регистра 26 латинских букв стандартного алфавита C/POSIX.
- `text\apr_cstr_casecmpn` — Сравнить `atr1` и `atr2` без учёта регистра 26 латинских букв стандартного алфавита C/POSIX.
- `text\apr_cstr_match_glob_list`
- `text\apr_cstr_match_list`
- `text\apr_fnmatch` — Сопоставить строку с шаблоном: вернуть `APR_SUCCESS` при совпадении и `APR_FNM_NOMATCH` в противном случае.
- `text\apr_fnmatch_test` — Проверить, является ли заданный шаблон регулярным выражением.
- `text\apr_match_glob` — Найти в каталоге все файлы, соответствующие шаблону.
- `text\apr_strnatcasecmp` — Сравнить две строки в естественном порядке без учёта регистра.
- `text\apr_strnatcmp` — Сравнить две строки в естественном порядке.
- `text\gb_strcmp`
- `text\gb_string_are_equal`
- `text\gb_strncmp`
- `text\lmx_ea_strchr`
- `text\lmx_ea_strchrnul`
- `text\lmx_ea_strcmp`
- `text\lmx_ea_strcspn`
- `text\lmx_ea_strncmp`
- `text\lmx_ea_strrchr`
- `text\lmx_ea_strspn`
- `text\lmx_ea_strstr`
- `text\lwc_string_caseless_isequal` — Сравнить две интернированные строки без учёта регистра.
- `text\re_compile`
- `text\re_match`
- `text\re_matchp`

<a id="example-capi_25f09bf8f4ed9160"></a>
### Пример: `text\re_match`

Поиск a+ в caaab: смещение 1, длина 3 байта.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_extras_tiny_regex_c\capi_25f09bf8f4ed9160(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `pattern` | ASCII-регулярное выражение `"a+"` с завершающим NUL. |
| `text` | ASCII-текст `"caaab"` с завершающим NUL. |
| `matchlength` | Доступный для записи нативный `int`, до вызова установленный в контрольное значение. |

Условия примера:

- Выполняйте пересекающиеся обращения к этой реализации последовательно либо используйте отдельные изолированные экземпляры: `re_compile` использует статическое хранилище.

В проверке примера ожидается: `1`.

[Пример на LMX](../../docs/core_catalog/bindings/extras_tiny_regex_c.help.lmx#L55) · [Тест на LMX](../../docs/core_catalog/bindings/extras_tiny_regex_c.help.lmx#L77)

<a id="purpose-editing"></a>
## Копирование, соединение и изменение

Копирование и соединение требуют достаточной ёмкости назначения. Функции выделения возвращают новый буфер, а ограниченные варианты отдельно сообщают длину или оставшееся место по своему контракту.

- `text\SDL_strdup` — Выделить копию строки.
- `text\SDL_strlcat`
- `text\SDL_strlcpy`
- `text\SDL_strndup` — Выделить копию строки длиной не более `n` символов.
- `text\apr_cpystrn` — При `dst_size > 0` скопировать из `src` в `dst` не более `dst_size - 1` байтов до первого `NUL` и завершить результат `NUL`; при `dst_size == 0` ничего не записывать.
- `text\apr_cstr_split_append` — Разделить строку как `apr_cstr_split()`, добавив элементы в существующий массив.
- `text\apr_pmemdup` — Скопировать блок памяти.
- `text\apr_pstrcat` — Соединить несколько строк, выделив память из пула.
- `text\apr_pstrcatv` — Соединить строки, заданные вектором в стиле `writev`.
- `text\apr_pstrdup` — Скопировать строку в память, выделенную из пула.
- `text\apr_pstrmemdup` — Создать строку с завершающим нулём, скопировав последовательность символов и добавив нулевой байт.
- `text\apr_pstrndup` — Скопировать не более `n` символов строки в память из пула и завершить новую строку `NUL`.
- `text\gb_str_concat`
- `text\gb_strcpy`
- `text\gb_string_allocation_size`
- `text\gb_string_append`
- `text\gb_string_append_fmt`
- `text\gb_string_append_length`
- `text\gb_string_appendc`
- `text\gb_string_duplicate`
- `text\gb_string_trim`
- `text\gb_string_trim_space`
- `text\gb_strlcpy`
- `text\gb_strncpy`
- `text\lmx_ea_strdup`
- `text\lmx_ea_strndup`
- `text\lwc_intern_substring`

<a id="purpose-tokenization"></a>
## Разделение и разбор

Разбиение выделяет части строки по разделителям. Экранирование готовит текст для конкретного формата — URI, XML, shell или LDAP; его правила выбирают по месту последующего использования.

- `text\apr_cstr_split` — Разбить вход на подстроки, используя любой символ из `sep` как разделитель.
- `text\apr_cstr_tokenize` — Получить следующий токен из `*str`, используя любой символ из `sep` как разделитель.
- `text\apr_escape_echo` — Экранировать управляющие символы строки как команда оболочки `echo`.
- `text\apr_escape_entity` — Заменить специальные символы строки сущностями.
- `text\apr_escape_hex` — Преобразовать двоичные данные в шестнадцатеричную запись.
- `text\apr_escape_ldap` — Экранировать двоичные данные по правилам LDAP.
- `text\apr_escape_path` — Преобразовать путь ОС в URL по правилам RFC1808 с учётом платформы.
- `text\apr_escape_path_segment` — Экранировать сегмент пути по RFC1808.
- `text\apr_escape_shell` — Экранировать строку для shell.
- `text\apr_escape_urlencoded` — Закодировать строку для формы HTML в формате URL.
- `text\apr_getopt` — Разобрать параметры, подготовленные `apr_getopt_init()`.
- `text\apr_getopt_init` — Подготовить аргументы для разбора через `apr_getopt()`.
- `text\apr_getopt_long` — Разобрать параметры, подготовленные `apr_getopt_init()`: длинные с `--` и односимвольные с `-`.
- `text\apr_password_get` — Вывести приглашение и прочитать пароль из `stdin`.
- `text\apr_pescape_echo` — Экранировать управляющие символы строки как команда оболочки `echo` и вернуть результат из пула.
- `text\apr_pescape_entity` — Заменить специальные символы строки сущностями и вернуть результат из пула.
- `text\apr_pescape_hex` — Преобразовать двоичные данные в шестнадцатеричную запись и вернуть результат из пула.
- `text\apr_pescape_ldap` — Экранировать двоичные данные по правилам LDAP и вернуть результат из пула.
- `text\apr_pescape_path` — Преобразовать путь ОС в URL по правилам RFC1808 с учётом платформы и вернуть результат из пула.
- `text\apr_pescape_path_segment` — Экранировать сегмент пути по RFC1808 и вернуть результат из пула.
- `text\apr_pescape_shell` — Экранировать строку для shell и выделить результат из пула.
- `text\apr_pescape_urlencoded` — Закодировать строку для формы HTML в формате URL и выделить результат из пула.
- `text\apr_punescape_entity` — Декодировать HTML-сущности и числовые ссылки на символы в строке.
- `text\apr_punescape_hex` — Преобразовать шестнадцатеричную запись в двоичные данные и вернуть результат из пула.
- `text\apr_punescape_url` — Декодировать URL, сохранив зарезервированные символы; выделить результат из пула.
- `text\apr_tokenize_to_argv` — Преобразовать строку аргументов программы в массив строк с завершающим указателем `NULL`.
- `text\apr_unescape_entity` — Декодировать HTML-сущности и числовые ссылки на символы в строке.
- `text\apr_unescape_hex` — Преобразовать шестнадцатеричную строку в двоичные данные.
- `text\apr_unescape_url` — Декодировать URL, сохранив зарезервированные символы.

<a id="purpose-format"></a>
## Форматирование и преобразование чисел

Число можно записать в строку или разобрать из неё с выбранным основанием и форматом. Ryū поддерживает кратчайшую запись, восстанавливающую исходное floating-point значение, и варианты с заданной точностью. Длина результата и завершающий NUL задаются интерфейсом.

### Разбор чисел

- `text\SDL_atof` — Прочитать `double` из строки.
- `text\SDL_atoi` — Прочитать `int` из строки.
- `text\SDL_sscanf` — Разобрать строку как `sscanf()` без зависимости от стандартного runtime C.
- `text\SDL_strtod` — Прочитать `double` из строки.
- `text\SDL_strtok_r` — Разделить строку на токены как `strtok_r()` без зависимости от стандартного runtime C.
- `text\SDL_strtol` — Прочитать `long` из строки.
- `text\SDL_strtoll` — Прочитать `long long` из строки.
- `text\SDL_strtoul` — Прочитать `unsigned long` из строки.
- `text\SDL_strtoull` — Прочитать `unsigned long long` из строки.
- `text\SDL_vsscanf` — Разобрать строку как `vsscanf()` без зависимости от стандартного runtime C.
- `text\apr_atoi64` — Прочитать десятичную строку как 64-битное число.
- `text\apr_cstr_atoi` — Прочитать 32-битное число из строки `str` с завершающим NUL и записать его в `*n`.
- `text\apr_cstr_atoi64` — Прочитать 64-битное число из строки `str` с завершающим NUL и записать его в `*n`.
- `text\apr_cstr_strtoi64` — Прочитать 64-битное число из строки `str` с завершающим NUL и записать его в `*n`.
- `text\apr_cstr_strtoui64` — Прочитать беззнаковое 64-битное число из строки `str` с завершающим NUL и записать его в `*n`.
- `text\apr_strtoff` — Преобразовать строку с числом в значение `apr_off_t`.
- `text\apr_strtoi64` — Прочитать числовую строку как 64-битное число.
- `text\apr_strtok` — Разделить строку на отдельные токены с завершающим NUL.
- `text\gb_strtok`
- `text\lmx_ea_strtok`
- `text\lmx_ea_strtok_r`
- `text\lmx_ea_strtoll`
- `text\lmx_ea_strtoull`

### Кратчайшие и точные десятичные формы

- `text\d2exp`
- `text\d2exp_buffered`
- `text\d2exp_buffered_n`
- `text\d2fixed`
- `text\d2fixed_buffered`
- `text\d2fixed_buffered_n`
- `text\d2s`
- `text\d2s_buffered`
- `text\d2s_buffered_n`
- `text\f2s`
- `text\f2s_buffered`
- `text\f2s_buffered_n`

<a id="example-capi_03546f11cfae0158"></a>
#### Пример: `text\d2s_buffered_n`

Запись double со значением 1 в кратчайшем экспоненциальном формате с точным обратным преобразованием.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_core_helpers_ryu\capi_03546f11cfae0158(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `f` | `1.0` — Точно представимое значение `double`. |
| `result` | Доступный для записи нативный буфер `char` ёмкостью не менее 25 байтов. |

В проверке примера ожидается: `3`.

[Пример на LMX](../../docs/core_catalog/bindings/core_helpers_ryu.help.lmx#L52) · [Тест на LMX](../../docs/core_catalog/bindings/core_helpers_ryu.help.lmx#L74)

### Форматирование в буфер или новую строку

- `text\SDL_asprintf` — Выполнить форматирование как `asprintf()` без зависимости от стандартного runtime C.
- `text\SDL_itoa` — Преобразовать целое число в строку.
- `text\SDL_lltoa` — Преобразовать целое `long long` в строку.
- `text\SDL_ltoa` — Преобразовать целое `long` в строку.
- `text\SDL_snprintf` — Выполнить форматирование как `snprintf()` без зависимости от стандартного runtime C.
- `text\SDL_swprintf` — Выполнить форматирование широких символов как `swprintf()` без зависимости от стандартного runtime C.
- `text\SDL_uitoa` — Преобразовать беззнаковое целое число в строку.
- `text\SDL_ulltoa` — Преобразовать беззнаковое целое `long long` в строку.
- `text\SDL_ultoa` — Преобразовать беззнаковое целое `long` в строку.
- `text\SDL_vasprintf` — Выполнить форматирование как `vasprintf()` без зависимости от стандартного runtime C.
- `text\SDL_vsnprintf` — Выполнить форматирование как `vsnprintf()` без зависимости от стандартного runtime C.
- `text\SDL_vswprintf` — Выполнить форматирование широких символов как `vswprintf()` без зависимости от стандартного runtime C.
- `text\apr_itoa` — Преобразовать `int` в строку, выделенную из пула.
- `text\apr_ltoa` — Преобразовать `long` в строку, выделенную из пула.
- `text\apr_psprintf` — Вывести данные с форматированием в стиле `printf`.
- `text\apr_pvsprintf` — Вывести данные с форматированием в стиле `printf`.
- `text\apr_snprintf` — Выполнить `snprintf` на основе `apr_vformatter`.
- `text\apr_vformatter`
- `text\apr_vsnprintf` — Выполнить `vsnprintf` на основе `apr_vformatter`.
- `text\gb_bprintf`
- `text\gb_bprintf_va`
- `text\gb_fprintf`
- `text\gb_fprintf_va`
- `text\gb_printf`
- `text\gb_printf_err`
- `text\gb_printf_err_va`
- `text\gb_printf_va`
- `text\gb_snprintf`
- `text\gb_snprintf_va`
- `text\stbsp_set_separators`
- `text\stbsp_snprintf`
- `text\stbsp_sprintf`
- `text\stbsp_vsnprintf`
- `text\stbsp_vsprintf`
- `text\stbsp_vsprintfcb`

<a id="purpose-encoding"></a>
## Кодировки и Unicode

UTF-8 представляет кодовую точку одним или несколькими байтами. Функции обхода, длины и копирования различают эти единицы; перед изменением строки проверяют доступную ёмкость в байтах.

- `text\gb_string_append_rune`
- `text\utf8casecmp`
- `text\utf8casestr`
- `text\utf8cat`
- `text\utf8catcodepoint`
- `text\utf8chr`
- `text\utf8cmp`
- `text\utf8codepoint`
- `text\utf8codepointcalcsize`
- `text\utf8codepointsize`
- `text\utf8coll`
- `text\utf8cpy`
- `text\utf8cspn`
- `text\utf8dup`
- `text\utf8dup_ex`
- `text\utf8fry`
- `text\utf8islower`
- `text\utf8isupper`
- `text\utf8len`
- `text\utf8lwr`
- `text\utf8lwrcodepoint`
- `text\utf8makevalid`
- `text\utf8ncasecmp`
- `text\utf8ncat`
- `text\utf8ncmp`
- `text\utf8ncpy`
- `text\utf8ndup`
- `text\utf8ndup_ex`
- `text\utf8nlen`
- `text\utf8nsize_lazy`
- `text\utf8nvalid`
- `text\utf8pbrk`
- `text\utf8rchr`
- `text\utf8rcodepoint`
- `text\utf8size`
- `text\utf8size_lazy`
- `text\utf8spn`
- `text\utf8str`
- `text\utf8upr`
- `text\utf8uprcodepoint`
- `text\utf8valid`

<a id="example-capi_53f1a42c1a9d876a"></a>
### Пример: `text\utf8codepointsize`

Расчёт трёхбайтовой ширины UTF-8 для U+20AC, знака евро.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_text_paths_utf8\capi_53f1a42c1a9d876a(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `arg_chr` | `8364` — Корректное скалярное значение Unicode `U+20AC`. |

Условия примера:

- Передайте корректное скалярное значение. Функция ширины сама по себе не проверяет отрицательные значения, суррогаты и значения выше максимума Unicode.

В проверке примера ожидается: `3`.

[Пример на LMX](../../docs/core_catalog/bindings/text_paths_utf8.help.lmx#L45) · [Тест на LMX](../../docs/core_catalog/bindings/text_paths_utf8.help.lmx#L62)

[Все группы операторов](../operators.ru.md)
